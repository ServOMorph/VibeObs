"""Journal d'une phase d'acceleration : releves frequents des quotas et evenements, puis analyse.

Usage :
  python journal_acceleration.py --demarrer --plafond 70 --motif "texte"   boucle de releves (toutes les 2 min)
  python journal_acceleration.py --evenement "texte"                       ajoute une ligne d'evenement
  python journal_acceleration.py --analyse                                 resume de la phase en cours ou derniere
Fichiers : ~/.codex/acceleration_journal.jsonl (releves et evenements), ~/.codex/acceleration_etat.json (phase).
La boucle se termine quand Claude 5 h atteint le plafond (sortie PLAFOND ATTEINT), a la creation du fichier
scripts/STOP_ACCELERATION, ou apres 3 echecs de lecture de Claude de suite. Aucune consigne n'est envoyee par ce script.
"""

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import releve_quotas

JOURNAL = Path.home() / ".codex" / "acceleration_journal.jsonl"
ETAT = Path.home() / ".codex" / "acceleration_etat.json"
VERROU_CODEX = Path.home() / ".codex" / "delegation.lock"
ARRET = Path(__file__).parent / "STOP_ACCELERATION"
INTERVALLE = 120


def maintenant() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def ecrire(ligne: dict) -> None:
    with open(JOURNAL, "a", encoding="utf-8") as fichier:
        fichier.write(json.dumps(ligne, ensure_ascii=False) + "\n")


def compter(nom: str) -> int:
    sortie = subprocess.run(["powershell", "-NoProfile", "-Command", f"@(Get-Process {nom} -ErrorAction SilentlyContinue).Count"],
                            capture_output=True, text=True)
    try:
        return int(sortie.stdout.strip())
    except ValueError:
        return -1


def pourcent(service: dict, fenetre: str):
    return service.get("mesures", {}).get(fenetre, {}).get("pourcent")


def echantillon() -> dict:
    etat = releve_quotas.releve()
    s = etat["services"]
    return {"type": "releve", "date": etat["releve"],
            "claude_5h": pourcent(s["claude"], "5h"), "claude_semaine": pourcent(s["claude"], "semaine"),
            "codex_5h": pourcent(s["codex"], "5h"), "codex_semaine": pourcent(s["codex"], "semaine"),
            "opencode_5h": pourcent(s["opencode"], "5h"),
            "niveaux": {n: v["niveau"] for n, v in s.items()},
            "processus_claude": compter("claude"), "processus_codex": compter("codex"),
            "verrou_codex": VERROU_CODEX.exists()}


def demarrer(plafond: int, motif: str) -> None:
    ETAT.write_text(json.dumps({"actif": True, "debut": maintenant(), "plafond_claude_5h": plafond, "motif": motif},
                               ensure_ascii=False, indent=2), encoding="utf-8")
    ecrire({"type": "evenement", "date": maintenant(), "texte": f"debut de phase, plafond Claude 5 h {plafond} %, motif : {motif}"})
    echecs = 0
    while not ARRET.exists():
        point = echantillon()
        ecrire(point)
        print(f"{point['date']} claude5h={point['claude_5h']} codex5h={point['codex_5h']} "
              f"claude.exe={point['processus_claude']} codex.exe={point['processus_codex']}", flush=True)
        echecs = echecs + 1 if point["claude_5h"] is None else 0
        if point["claude_5h"] is not None and point["claude_5h"] >= plafond:
            ecrire({"type": "evenement", "date": maintenant(), "texte": f"plafond atteint : Claude 5 h {point['claude_5h']} %"})
            print(f"PLAFOND ATTEINT : Claude 5 h {point['claude_5h']} % (plafond {plafond} %)", flush=True)
            break
        if echecs >= 3:
            ecrire({"type": "evenement", "date": maintenant(), "texte": "arret : lecture Claude en echec 3 fois"})
            print("LECTURE CLAUDE EN ECHEC", flush=True)
            break
        time.sleep(INTERVALLE)
    else:
        ecrire({"type": "evenement", "date": maintenant(), "texte": "arret : fichier STOP_ACCELERATION"})
        print("ARRET : fichier STOP_ACCELERATION", flush=True)
    etat = json.loads(ETAT.read_text(encoding="utf-8"))
    etat.update({"actif": False, "fin": maintenant()})
    ETAT.write_text(json.dumps(etat, ensure_ascii=False, indent=2), encoding="utf-8")


def analyser() -> None:
    lignes = [json.loads(l) for l in JOURNAL.read_text(encoding="utf-8").splitlines() if l.strip()]
    releves = [l for l in lignes if l["type"] == "releve" and l["claude_5h"] is not None]
    print(f"{len(releves)} releves, {len(lignes) - len(releves)} evenements")
    if len(releves) < 2:
        return
    par_nombre: dict[int, list[float]] = {}
    for a, b in zip(releves, releves[1:]):
        minutes = (datetime.fromisoformat(b["date"]) - datetime.fromisoformat(a["date"])).total_seconds() / 60
        if minutes <= 0 or b["claude_5h"] < a["claude_5h"]:
            continue
        par_nombre.setdefault(b["processus_claude"], []).append((b["claude_5h"] - a["claude_5h"]) / minutes)
    print("Consommation Claude 5 h (points par minute) selon le nombre de processus claude.exe :")
    for n in sorted(par_nombre):
        v = par_nombre[n]
        print(f"  {n} processus : {sum(v) / len(v):.3f} pt/min sur {len(v)} intervalles")
    debut, fin = releves[0], releves[-1]
    print(f"Claude 5 h : {debut['claude_5h']} % -> {fin['claude_5h']} % ; Codex 5 h : {debut['codex_5h']} % -> {fin['codex_5h']} %")
    for l in lignes:
        if l["type"] == "evenement":
            print(f"  {l['date']} {l['texte']}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    lecture = argparse.ArgumentParser()
    lecture.add_argument("--demarrer", action="store_true")
    lecture.add_argument("--plafond", type=int, default=70)
    lecture.add_argument("--motif", default="")
    lecture.add_argument("--evenement")
    lecture.add_argument("--analyse", action="store_true")
    options = lecture.parse_args()
    if options.evenement:
        ecrire({"type": "evenement", "date": maintenant(), "texte": options.evenement})
    elif options.demarrer:
        demarrer(options.plafond, options.motif)
    elif options.analyse:
        analyser()
    else:
        lecture.print_help()


if __name__ == "__main__":
    main()
