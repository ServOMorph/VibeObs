import argparse
import ctypes
import json
import os
import re
import subprocess
import sys
import time
from ctypes import wintypes
from datetime import datetime
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from optimiser_ram import chemin, k32

DOSSIER = Path(__file__).resolve().parent.parent / "_contexte" / "fenetres"
HISTORIQUE = 12
INTERVALLE = 120
ATTENTE_DEMARRAGE = 60
DUREE_PLACEMENT = 180
EXCLUS_EXE = {
    "textinputhost.exe", "shellexperiencehost.exe", "startmenuexperiencehost.exe",
    "searchhost.exe", "lockapp.exe", "systemsettings.exe", "applicationframehost.exe",
}
EXCLUS_TITRE = ("Program Manager", "VeilleQuotasPerso")
SANS_RELANCE_EXE = {
    "explorer.exe", "powershell.exe", "pwsh.exe", "cmd.exe", "windowsterminal.exe",
    "openconsole.exe", "conhost.exe", "python.exe", "pythonw.exe", "claude.exe", "node.exe",
    "taskmgr.exe", "mmc.exe", "regedit.exe",
}
MOTIF_SECRET = re.compile(r"token|passw|secret|api[-_]?key|bearer|auth", re.I)
GWL_EXSTYLE = -20
WS_EX_TOOLWINDOW = 0x80
GW_OWNER = 4
DWMWA_CLOAKED = 14
DWM_CLOAKED_SHELL = 2
DLL_BUREAUX = Path(r"D:\Outils\VirtualDesktopAccessor\VirtualDesktopAccessor.dll")
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

u32 = ctypes.WinDLL("user32", use_last_error=True)
dwm = ctypes.WinDLL("dwmapi")


class Placement(ctypes.Structure):
    _fields_ = [
        ("length", wintypes.UINT), ("flags", wintypes.UINT), ("showCmd", wintypes.UINT),
        ("ptMinPosition", wintypes.POINT), ("ptMaxPosition", wintypes.POINT),
        ("rcNormalPosition", wintypes.RECT),
    ]


ENUM = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
u32.EnumWindows.argtypes = [ENUM, wintypes.LPARAM]
u32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
u32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
u32.IsWindowVisible.argtypes = [wintypes.HWND]
u32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
u32.GetWindow.restype = wintypes.HWND
u32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
u32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
u32.GetWindowPlacement.argtypes = [wintypes.HWND, ctypes.POINTER(Placement)]
u32.SetWindowPlacement.argtypes = [wintypes.HWND, ctypes.POINTER(Placement)]
u32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
u32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                             ctypes.c_int, wintypes.UINT]
SWP_NOZORDER_NOACTIVATE = 0x0004 | 0x0010
dwm.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD]


def dpi():
    try:
        u32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    except (AttributeError, OSError):
        pass


def titre(h):
    n = u32.GetWindowTextLengthW(h)
    buf = ctypes.create_unicode_buffer(n + 1)
    u32.GetWindowTextW(h, buf, n + 1)
    return buf.value


def masquage(h):
    v = ctypes.c_int(0)
    dwm.DwmGetWindowAttribute(h, DWMWA_CLOAKED, ctypes.byref(v), ctypes.sizeof(v))
    return v.value


_vda = []


def bureaux():
    if not _vda:
        try:
            v = ctypes.WinDLL(str(DLL_BUREAUX))
            for n in ("GetDesktopCount", "GetCurrentDesktopNumber"):
                getattr(v, n).restype = ctypes.c_int
            for n in ("GetWindowDesktopNumber", "IsPinnedWindow", "PinWindow"):
                getattr(v, n).argtypes = [wintypes.HWND]
                getattr(v, n).restype = ctypes.c_int
            v.MoveWindowToDesktopNumber.argtypes = [wintypes.HWND, ctypes.c_int]
            v.MoveWindowToDesktopNumber.restype = ctypes.c_int
            v.CreateDesktop.restype = ctypes.c_int
            _vda.append(v if v.GetDesktopCount() > 0 else None)
        except (OSError, AttributeError):
            _vda.append(None)
    return _vda[0]


def visible_ailleurs(cloak, bureau):
    return cloak == 0 or (cloak == DWM_CLOAKED_SHELL and bureau >= 0)


def exe_de(pid):
    h = k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return ""
    try:
        return chemin(h)
    finally:
        k32.CloseHandle(h)


def retenue(exe, texte):
    if not exe or not texte:
        return False
    if os.path.basename(exe).lower() in EXCLUS_EXE:
        return False
    return not any(m.lower() in (texte + "|" + exe).lower() for m in EXCLUS_TITRE)


def fenetres():
    res, v = [], bureaux()

    def rappel(h, _):
        if not u32.IsWindowVisible(h) or u32.GetWindow(h, GW_OWNER):
            return True
        if u32.GetWindowLongW(h, GWL_EXSTYLE) & WS_EX_TOOLWINDOW:
            return True
        bureau = v.GetWindowDesktopNumber(h) if v else -1
        epingle = bool(v and v.IsPinnedWindow(h) == 1)
        if not (epingle or visible_ailleurs(masquage(h), bureau)):
            return True
        t = titre(h)
        pid = wintypes.DWORD()
        u32.GetWindowThreadProcessId(h, ctypes.byref(pid))
        exe = exe_de(pid.value)
        if not retenue(exe, t):
            return True
        p = Placement()
        p.length = ctypes.sizeof(Placement)
        if not u32.GetWindowPlacement(h, ctypes.byref(p)):
            return True
        r = p.rcNormalPosition
        e = wintypes.RECT()
        u32.GetWindowRect(h, ctypes.byref(e))
        res.append({"hwnd": h, "pid": pid.value, "exe": exe, "titre": t, "etat": p.showCmd,
                    "rect": [r.left, r.top, r.right, r.bottom], "ecran": [e.left, e.top, e.right, e.bottom],
                    "max": [p.ptMaxPosition.x, p.ptMaxPosition.y], "bureau": bureau, "epingle": epingle})
        return True

    u32.EnumWindows(ENUM(rappel), 0)
    return res


def relancable(exe, ligne):
    if os.path.basename(exe).lower() in SANS_RELANCE_EXE:
        return False
    return not (ligne and MOTIF_SECRET.search(ligne))


def lignes_commande(pids):
    if not pids:
        return {}
    filtre = " or ".join(f"ProcessId={p}" for p in sorted(pids))
    cmd = f"Get-CimInstance Win32_Process -Filter '{filtre}' | ForEach-Object {{ \"$($_.ProcessId)`t$($_.CommandLine)\" }}"
    try:
        sortie = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", cmd],
                                capture_output=True, text=True, encoding="utf-8", errors="replace",
                                timeout=30, creationflags=0x08000000).stdout
    except (OSError, subprocess.TimeoutExpired):
        return {}
    res = {}
    for ligne in sortie.splitlines():
        pid, _, texte = ligne.partition("\t")
        if pid.strip().isdigit():
            res[int(pid)] = texte
    return res


def instantane():
    liste = fenetres()
    lignes = lignes_commande({f["pid"] for f in liste})
    for f in liste:
        ligne = lignes.get(f["pid"], "")
        f["relance"] = ligne if relancable(f["exe"], ligne) else None
        del f["hwnd"], f["pid"]
    return {"date": datetime.now().isoformat(timespec="seconds"), "fenetres": liste}


def enregistrer(dossier=DOSSIER, donnees=None):
    dossier.mkdir(parents=True, exist_ok=True)
    donnees = donnees or instantane()
    if not donnees["fenetres"]:
        return None
    nom = dossier / ("fenetres_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".json")
    tmp = nom.with_suffix(".tmp")
    tmp.write_text(json.dumps(donnees, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, nom)
    for vieux in sorted(dossier.glob("fenetres_*.json"))[:-HISTORIQUE]:
        vieux.unlink()
    return nom


def dernier(dossier=DOSSIER):
    fichiers = sorted(dossier.glob("fenetres_*.json"))
    return json.loads(fichiers[-1].read_text(encoding="utf-8")) if fichiers else None


def apparier(sauves, actuelles):
    res, libres, pris = [], list(actuelles), set()
    for passe in ("titre", "ordre"):
        for i, s in sauves:
            if i in pris:
                continue
            for c in libres:
                if c["exe"].lower() != s["exe"].lower():
                    continue
                if passe == "titre" and c["titre"] != s["titre"]:
                    continue
                res.append((i, s, c))
                pris.add(i)
                libres.remove(c)
                break
    return res


def ranger_bureau(hwnd, s, v):
    if not v:
        return
    if s.get("epingle"):
        v.PinWindow(hwnd)
    elif s.get("bureau", -1) >= 0 and v.GetWindowDesktopNumber(hwnd) != s["bureau"]:
        v.MoveWindowToDesktopNumber(hwnd, s["bureau"])


def completer_bureaux(sauves, v):
    besoin = max((s.get("bureau", -1) for s in sauves), default=-1) + 1
    while v and v.GetDesktopCount() < besoin:
        if v.CreateDesktop() < 0:
            break


def deja_en_place(s, c):
    if c.get("etat") != s["etat"] or c.get("bureau", -1) != s.get("bureau", -1):
        return False
    if s["etat"] == 1 and s.get("ecran"):
        return c.get("ecran") == s["ecran"]
    return s["etat"] in (2, 3) or c.get("rect") == s["rect"]


def placer(hwnd, s, c=None):
    if c and deja_en_place(s, c):
        return True
    ranger_bureau(hwnd, s, bureaux())
    p = Placement()
    p.length = ctypes.sizeof(Placement)
    p.flags = 0
    p.showCmd = s["etat"] if s["etat"] in (1, 2, 3) else 1
    p.ptMaxPosition = wintypes.POINT(*s["max"])
    p.rcNormalPosition = wintypes.RECT(*s["rect"])
    ok = bool(u32.SetWindowPlacement(hwnd, ctypes.byref(p)))
    if ok and p.showCmd == 1 and s.get("ecran"):
        x1, y1, x2, y2 = s["ecran"]
        ok = bool(u32.SetWindowPos(hwnd, None, x1, y1, x2 - x1, y2 - y1, SWP_NOZORDER_NOACTIVATE))
    return ok


def a_lancer(sauves, exes_actifs):
    vus, res = set(), []
    for s in sauves:
        cle = s["exe"].lower()
        if cle in vus or cle in exes_actifs or not s.get("relance"):
            continue
        vus.add(cle)
        res.append((os.path.basename(s["exe"]), s["relance"]))
    return res


def lancer(ligne):
    try:
        subprocess.Popen(ligne, creationflags=0x00000008 | 0x00000200, close_fds=True)
        return True
    except OSError:
        return False


def restaurer(donnees, relancer=True, duree=DUREE_PLACEMENT, journal=print):
    sauves = donnees["fenetres"]
    completer_bureaux(sauves, bureaux())
    if relancer:
        actifs = {f["exe"].lower() for f in fenetres()}
        for nom, ligne in a_lancer(sauves, actifs):
            journal(("lancé : " if lancer(ligne) else "échec du lancement : ") + nom)
    places, fin = set(), time.time() + duree
    while time.time() < fin and len(places) < len(sauves):
        restants = [(i, s) for i, s in enumerate(sauves) if i not in places]
        for i, s, c in apparier(restants, fenetres()):
            if placer(c["hwnd"], s, c):
                places.add(i)
        if len(places) < len(sauves):
            time.sleep(5)
    journal(f"fenêtres replacées : {len(places)} sur {len(sauves)}")
    return len(places), len(sauves)


def veille(intervalle=INTERVALLE):
    while True:
        enregistrer()
        time.sleep(intervalle)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=("enregistrer", "restaurer", "veille", "demarrage", "etat"))
    p.add_argument("--sans-relance", action="store_true")
    p.add_argument("--intervalle", type=int, default=INTERVALLE)
    p.add_argument("--attente", type=int, default=ATTENTE_DEMARRAGE)
    a = p.parse_args()
    dpi()
    if a.action == "enregistrer":
        print(enregistrer() or "aucune fenêtre")
    elif a.action == "etat":
        d = dernier()
        if not d:
            print("aucun enregistrement")
            return
        compte = {}
        for f in d["fenetres"]:
            n = os.path.basename(f["exe"]) + (" (tous bureaux)" if f.get("epingle") else f" (bureau {f.get('bureau', -1) + 1})")
            compte[n] = compte.get(n, 0) + 1
        print(d["date"], sum(compte.values()), "fenêtres")
        for n, c in sorted(compte.items()):
            print(f"  {n} : {c}")
    elif a.action == "restaurer":
        d = dernier()
        if d:
            restaurer(d, relancer=not a.sans_relance)
    elif a.action == "veille":
        veille(a.intervalle)
    else:
        d = dernier()
        DOSSIER.mkdir(parents=True, exist_ok=True)
        log = DOSSIER / "demarrage.log"

        def journal(texte):
            with log.open("a", encoding="utf-8") as f:
                f.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S ") + texte + "\n")

        if d:
            time.sleep(a.attente)
            journal("restauration de l'enregistrement du " + d["date"])
            restaurer(d, relancer=not a.sans_relance, journal=journal)
        veille(a.intervalle)


if __name__ == "__main__":
    main()
