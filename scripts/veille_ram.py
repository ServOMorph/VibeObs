import argparse
import csv
import ctypes
import io
import subprocess
import sys
import time
from collections import defaultdict
from datetime import datetime

PROTEGES = {
    "system", "registry", "memory compression", "smss.exe", "csrss.exe", "wininit.exe",
    "services.exe", "lsass.exe", "winlogon.exe", "svchost.exe", "dwm.exe", "explorer.exe",
    "msmpeng.exe", "fontdrvhost.exe", "conhost.exe", "system idle process",
}


class Etat(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


def memoire():
    e = Etat()
    e.dwLength = ctypes.sizeof(Etat)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(e))
    return e.ullTotalPhys // 2**20, e.ullAvailPhys // 2**20


def processus():
    sortie = subprocess.run(["tasklist", "/fo", "csv", "/nh"], capture_output=True,
                            text=True, encoding="cp850", errors="replace").stdout
    groupes = defaultdict(lambda: [0, 0])
    for ligne in csv.reader(io.StringIO(sortie)):
        if len(ligne) < 5:
            continue
        chiffres = "".join(c for c in ligne[4] if c.isdigit())
        groupes[ligne[0]][0] += 1
        groupes[ligne[0]][1] += int(chiffres or 0) // 1024
    return sorted(((n, c, mo) for n, (c, mo) in groupes.items()), key=lambda x: -x[2])


def rapport(total, dispo, seuil):
    heure = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lignes = [f"ALERTE RAM {heure} : {dispo} Mo disponibles sur {total} Mo (seuil {seuil} Mo)",
              "Candidats a fermer (nom, instances, Mo) :"]
    for nom, nb, mo in processus():
        if nom.lower() in PROTEGES or mo < 200:
            continue
        lignes.append(f"  {nom} x{nb} : {mo} Mo")
        if len(lignes) >= 14:
            break
    return "\n".join(lignes)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seuil-mo", type=int, default=0)
    p.add_argument("--seuil-pct", type=float, default=20.0)
    p.add_argument("--intervalle", type=int, default=10)
    p.add_argument("--sortir", action="store_true")
    p.add_argument("--etat", action="store_true")
    p.add_argument("--optimiser", action="store_true")
    p.add_argument("--pause-optim", type=int, default=300)
    p.add_argument("--periode-optim", type=int, default=0)
    a = p.parse_args()
    derniere_optim = 0.0
    if a.periode_optim:
        from optimiser_ram import optimiser, resume
        derniere_optim = time.monotonic()
        print(datetime.now().strftime("%Y-%m-%d %H:%M:%S ") + resume(optimiser()), flush=True)
    total, dispo = memoire()
    seuil = a.seuil_mo or int(total * a.seuil_pct / 100)
    if a.etat:
        print(rapport(total, dispo, seuil).replace("ALERTE RAM", "ETAT RAM"))
        return
    print(f"Veille RAM : seuil {seuil} Mo, controle toutes les {a.intervalle} s", flush=True)
    en_alerte = False
    while True:
        total, dispo = memoire()
        if a.periode_optim and time.monotonic() - derniere_optim >= a.periode_optim:
            from optimiser_ram import optimiser, resume
            derniere_optim = time.monotonic()
            print(datetime.now().strftime("%Y-%m-%d %H:%M:%S ") + resume(optimiser()), flush=True)
            total, dispo = memoire()
        if dispo < seuil and not en_alerte and a.optimiser and \
                time.monotonic() - derniere_optim >= a.pause_optim:
            from optimiser_ram import optimiser, resume
            derniere_optim = time.monotonic()
            print(datetime.now().strftime("%Y-%m-%d %H:%M:%S ") + resume(optimiser()), flush=True)
            total, dispo = memoire()
        if dispo < seuil and not en_alerte:
            print(rapport(total, dispo, seuil), flush=True)
            if a.sortir:
                sys.exit(2)
            en_alerte = True
        elif dispo >= seuil * 1.1:
            en_alerte = False
        time.sleep(a.intervalle)


if __name__ == "__main__":
    main()
