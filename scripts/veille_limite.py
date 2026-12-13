"""Surveille la limite d'usage Claude et se termine au premier changement de niveau.

Usage :
  python veille_limite.py [--une-fois | --depuis 0|1|2|3|4]
Seuils et blocage : clé "claude" de ~/.codex/politique_delegation.json, relue à chaque mesure.
Niveaux : 5 h ralentir, arrêter, réserve ; semaine les mêmes puis arrêt total.
Budget semaine : RALENTIR au-delà de seuil_7j_budget_jour points depuis la première mesure du jour.
"semaine_ignoree": true : la semaine (seuils et budget) ne change plus le niveau, seule la fenêtre 5 h compte.
Règles absentes ou illisibles : sortie immédiate avec une alerte ARRETER.
Arrêt : "veille_bloquee": true, fichier STOP_VEILLE à côté du script, ou arrêt du processus.
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

INTERVALLE = 600
INTERVALLE_PROCHE = 180
MARGE_PROCHE = 10
ETAT = Path.home() / ".codex" / "veille_etat.json"
REGLES = Path.home() / ".codex" / "politique_delegation.json"
CLES = {
    "5h": ("seuil_5h_ralentir", "seuil_5h_arreter", "seuil_5h_reserve"),
    "semaine": ("seuil_7j_ralentir", "seuil_7j_arreter", "seuil_7j_reserve", "seuil_7j_arret_total"),
}
MOTIFS = {
    "5h": r"Current session: (\d+)% used(?:[^\n]*?· resets ([^\n]+))?",
    "semaine": r"Current week \(all models\): (\d+)% used(?:[^\n]*?· resets ([^\n]+))?",
    "fable": r"Current week \(Fable\): (\d+)% used(?:[^\n]*?· resets ([^\n]+))?",
}
NIVEAUX = ("NORMAL", "RALENTIR", "ARRETER", "RESERVE", "ARRET_TOTAL")
VERROU = Path(__file__).with_name("STOP_VEILLE")


class AppelFacture(Exception):
    pass


class ReglesInvalides(Exception):
    pass


def charger_regles(chemin: Path = REGLES) -> tuple[dict, int, bool]:
    try:
        regles = json.loads(chemin.read_text(encoding="utf-8-sig"))["claude"]
        seuils = {f: tuple(regles[c] for c in cles) for f, cles in CLES.items()}
        budget = regles["seuil_7j_budget_jour"]
        bloquee = regles["veille_bloquee"]
        sans_semaine = regles.get("semaine_ignoree", False)
    except (OSError, ValueError, KeyError, TypeError) as erreur:
        raise ReglesInvalides(f"{type(erreur).__name__} {erreur}") from erreur
    for fenetre, valeurs in seuils.items():
        entiers = all(type(v) is int for v in valeurs)
        croissants = entiers and all(x < y for x, y in zip(valeurs, valeurs[1:]))
        if not (croissants and 0 < valeurs[0] and valeurs[-1] <= 100):
            raise ReglesInvalides(f"seuils {fenetre} incohérents : {valeurs}")
    if not (type(budget) is int and 0 < budget <= 100):
        raise ReglesInvalides(f"budget du jour incohérent : {budget}")
    if type(bloquee) is not bool:
        raise ReglesInvalides("veille_bloquee doit valoir true ou false")
    if type(sans_semaine) is not bool:
        raise ReglesInvalides("semaine_ignoree doit valoir true ou false")
    if sans_semaine:
        del seuils["semaine"]
        budget = 100
    return seuils, budget, bloquee


def lire() -> dict:
    commande = [shutil.which("claude"), "-p", "/usage", "--output-format", "json", "--no-session-persistence"]
    sortie = subprocess.run(commande, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                            encoding="utf-8", timeout=90, cwd=tempfile.gettempdir())
    reponse = json.loads(sortie.stdout)
    if reponse.get("total_cost_usd") or reponse.get("num_turns"):
        raise AppelFacture()
    mesures = {}
    for fenetre, motif in MOTIFS.items():
        trouve = re.search(motif, reponse.get("result", ""))
        if trouve:
            mesures[fenetre] = (int(trouve.group(1)), (trouve.group(2) or "inconnue").strip())
    if not mesures:
        raise ValueError("aucun pourcentage dans la réponse")
    return mesures


def consommation_du_jour(valeur: int, jour: str, chemin: Path = ETAT) -> int:
    try:
        etat = json.loads(chemin.read_text(encoding="utf-8"))
        base = min(int(etat["base"]), valeur) if etat["date"] == jour else valeur
    except (OSError, ValueError, KeyError, TypeError):
        base = valeur
    chemin.write_text(json.dumps({"date": jour, "base": base}), encoding="utf-8")
    return valeur - base


def niveau(mesures: dict, seuils: dict, budget: int = 100, du_jour: int = 0) -> int:
    atteint = max((sum(valeur >= seuil for seuil in seuils[fenetre])
                   for fenetre, (valeur, _) in mesures.items() if fenetre in seuils), default=0)
    return max(atteint, int(du_jour > budget))


def intervalle(mesures: dict, seuils: dict) -> int:
    proche = any(valeur >= seuils[f][0] - MARGE_PROCHE for f, (valeur, _) in mesures.items() if f in seuils)
    return INTERVALLE_PROCHE if proche else INTERVALLE


def resume(mesures: dict) -> str:
    return " | ".join(f"{f} {v}% (remise à zéro {r})" for f, (v, r) in mesures.items())


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    une_fois = "--une-fois" in sys.argv
    actuel = int(sys.argv[sys.argv.index("--depuis") + 1]) if "--depuis" in sys.argv else 0
    echecs = 0
    while not VERROU.exists():
        attente = INTERVALLE_PROCHE
        try:
            seuils, budget, bloquee = charger_regles()
            if bloquee:
                print("VEILLE ARRETEE : veille_bloquee dans les règles", flush=True)
                return
            mesures = lire()
            echecs = 0
            du_jour = 0
            if "semaine" in mesures:
                du_jour = consommation_du_jour(mesures["semaine"][0], date.today().isoformat())
            nouveau = niveau(mesures, seuils, budget, du_jour)
            attente = intervalle(mesures, seuils)
            suite = f"{du_jour}/{budget}" if "semaine" in seuils else f"{du_jour} (semaine sans limite)"
            detail = f"{resume(mesures)} | semaine consommée ce jour {suite}"
            if une_fois:
                print(f"{NIVEAUX[nouveau]} : {detail}", flush=True)
                return
            if nouveau != actuel:
                etiquette = "REPRENDRE" if nouveau == 0 else NIVEAUX[nouveau]
                print(f"{etiquette} : {detail}", flush=True)
                return
        except ReglesInvalides as erreur:
            print(f"ARRETER : règles illisibles ({erreur})", flush=True)
            return
        except AppelFacture:
            print("VEILLE ARRETEE : la lecture de la limite est devenue payante", flush=True)
            return
        except Exception as erreur:
            echecs += 1
            if une_fois or echecs == 3:
                print(f"VEILLE EN ECHEC : {type(erreur).__name__} {erreur}", flush=True)
                return
        time.sleep(attente)
    print("VEILLE ARRETEE : fichier STOP_VEILLE présent", flush=True)


if __name__ == "__main__":
    main()
