import argparse
import ctypes
import os
import subprocess
import sys
import time
from ctypes import wintypes

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from veille_ram import PROTEGES, memoire

TH32CS_SNAPPROCESS = 0x2
PROCESS_SET_QUOTA = 0x0100
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
PROCESS_VM_READ = 0x0010
MIN_MO = 250
EXCLUS_CHEMIN = ("comfyui", "vertia")


class Entree(ctypes.Structure):
    _fields_ = [
        ("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD),
        ("th32ProcessID", wintypes.DWORD), ("th32DefaultHeapID", ctypes.c_size_t),
        ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD),
        ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", ctypes.c_long),
        ("dwFlags", wintypes.DWORD), ("szExeFile", ctypes.c_wchar * 260),
    ]


class Compteurs(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t),
    ]


k32 = ctypes.WinDLL("kernel32", use_last_error=True)
k32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
k32.OpenProcess.restype = wintypes.HANDLE
k32.SetProcessWorkingSetSize.argtypes = [wintypes.HANDLE, ctypes.c_size_t, ctypes.c_size_t]
k32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(Compteurs), wintypes.DWORD]
k32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                           ctypes.POINTER(wintypes.DWORD)]
k32.CloseHandle.argtypes = [wintypes.HANDLE]


def lister():
    snap = k32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    e = Entree()
    e.dwSize = ctypes.sizeof(Entree)
    res = []
    ok = k32.Process32FirstW(snap, ctypes.byref(e))
    while ok:
        res.append((e.th32ProcessID, e.szExeFile))
        ok = k32.Process32NextW(snap, ctypes.byref(e))
    k32.CloseHandle(snap)
    return res


def session(pid):
    s = wintypes.DWORD()
    return s.value if k32.ProcessIdToSessionId(pid, ctypes.byref(s)) else -1


def taille_mo(h):
    c = Compteurs()
    c.cb = ctypes.sizeof(Compteurs)
    return c.WorkingSetSize // 2**20 if k32.K32GetProcessMemoryInfo(h, ctypes.byref(c), c.cb) else 0


def chemin(h):
    buf = ctypes.create_unicode_buffer(1024)
    n = wintypes.DWORD(1024)
    return buf.value if k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(n)) else ""


def lignes_commande():
    cmd = ("Get-CimInstance Win32_Process | ForEach-Object { \"$($_.ProcessId)`t$($_.CommandLine)\" }")
    try:
        sortie = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", cmd],
                                capture_output=True, text=True, encoding="utf-8", errors="replace",
                                timeout=30).stdout
    except (OSError, subprocess.TimeoutExpired):
        return None
    res = {}
    for ligne in sortie.splitlines():
        pid, _, texte = ligne.partition("\t")
        if pid.strip().isdigit():
            res[int(pid)] = texte
    return res


def exclu(nom, texte, exclusions):
    if nom.lower() in PROTEGES:
        return True
    bas = texte.lower()
    return any(m in bas for m in exclusions)


def optimiser(min_mo=MIN_MO, exclusions=EXCLUS_CHEMIN, simulation=False):
    cmds = lignes_commande()
    if cmds is None:
        return {"erreur": "lignes de commande illisibles : optimisation annulee par prudence"}
    _, avant = memoire()
    ma_session = session(os.getpid())
    vides, echecs, exclus, details = 0, 0, [], []
    for pid, nom in lister():
        if pid in (0, 4, os.getpid()) or session(pid) != ma_session:
            continue
        h = k32.OpenProcess(PROCESS_SET_QUOTA | PROCESS_QUERY_LIMITED_INFORMATION | PROCESS_VM_READ,
                            False, pid)
        if not h:
            continue
        try:
            mo = taille_mo(h)
            if mo < min_mo:
                continue
            if exclu(nom, chemin(h) + " " + cmds.get(pid, ""), exclusions):
                exclus.append(f"{nom} ({mo} Mo)")
                continue
            if simulation:
                details.append((nom, pid, mo, mo))
                continue
            if k32.SetProcessWorkingSetSize(h, ctypes.c_size_t(-1), ctypes.c_size_t(-1)):
                vides += 1
                details.append((nom, pid, mo, taille_mo(h)))
            else:
                echecs += 1
        finally:
            k32.CloseHandle(h)
    time.sleep(0 if simulation else 1)
    total, apres = memoire()
    return {"avant_mo": avant, "apres_mo": apres, "gain_mo": apres - avant, "total_mo": total,
            "vides": vides, "echecs": echecs, "exclus": exclus, "details": details,
            "simulation": simulation}


def resume(r):
    if "erreur" in r:
        return "OPTIMISATION RAM ANNULEE : " + r["erreur"]
    mode = "SIMULATION " if r["simulation"] else ""
    lignes = [f"{mode}OPTIMISATION RAM : {r['avant_mo']} -> {r['apres_mo']} Mo disponibles "
              f"(gain {r['gain_mo']:+d} Mo, {r['vides']} processus vides, {r['echecs']} echecs)"]
    for nom, pid, av, ap in sorted(r["details"], key=lambda d: d[3] - d[2])[:8]:
        lignes.append(f"  {nom} [{pid}] : {av} -> {ap} Mo")
    if r["exclus"]:
        lignes.append("  Exclus : " + ", ".join(r["exclus"]))
    return "\n".join(lignes)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--min-mo", type=int, default=MIN_MO)
    p.add_argument("--exclure", action="append", default=[])
    p.add_argument("--simulation", action="store_true")
    a = p.parse_args()
    excl = EXCLUS_CHEMIN + tuple(m.lower() for m in a.exclure)
    print(resume(optimiser(a.min_mo, excl, a.simulation)))


if __name__ == "__main__":
    main()
