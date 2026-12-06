"""Lit le quota de l'abonnement OpenCode Go, sans appel de modele.

Usage :
  python veille_opencode.py              un releve
  python veille_opencode.py --depuis N   surveille et se termine au changement de niveau (0, 1 ou 2)
La cle est lue dans le fichier d'authentification d'OpenCode, envoyee a opencode.ai seul, jamais affichee.
Niveaux : sous les seuils, seuil atteint, fenetre bloquee. Arret : fichier STOP_VEILLE a cote du script.
"""

import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

URL = "https://opencode.ai/inference/go/v1/usage"
AUTH = Path.home() / ".local" / "share" / "opencode" / "auth.json"
SEUILS = {"rolling": 30, "weekly": 30, "monthly": 30}
NOMS = {"rolling": "5h", "weekly": "semaine", "monthly": "mois"}
NIVEAUX = ("NORMAL", "SEUIL", "BLOQUE")
INTERVALLE = 600
VERROU = Path(__file__).with_name("STOP_VEILLE")


class SansRedirection(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def lire_cle(chemin: Path = AUTH) -> str:
    return json.loads(chemin.read_text(encoding="utf-8-sig"))["opencode-go"]["key"]


def analyser(corps: dict) -> dict:
    usage = corps["usage"]
    return {f: (int(usage[f]["percent"]), usage[f]["status"], usage[f].get("resetsAt")) for f in SEUILS}


def lire() -> dict:
    entetes = {"Authorization": f"Bearer {lire_cle()}", "User-Agent": "veille-quota/1.0"}
    requete = urllib.request.Request(URL, headers=entetes)
    with urllib.request.build_opener(SansRedirection).open(requete, timeout=30) as reponse:
        return analyser(json.load(reponse))


def niveau(mesures: dict) -> int:
    if any(statut != "ok" for _, statut, _ in mesures.values()):
        return 2
    return int(any(valeur >= SEUILS[f] for f, (valeur, _, _) in mesures.items()))


def heure(brute: str | None) -> str:
    if not brute:
        return "inconnue"
    return datetime.fromisoformat(brute.replace("Z", "+00:00")).astimezone().strftime("%d/%m %H:%M")


def resume(mesures: dict) -> str:
    return " | ".join(f"{NOMS[f]} {v}% (remise à zéro {heure(r)})" for f, (v, _, r) in mesures.items())


def cause(erreur: Exception) -> str:
    code = f" {erreur.code}" if isinstance(erreur, urllib.error.HTTPError) else ""
    return type(erreur).__name__ + code


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    une_fois = "--depuis" not in sys.argv
    actuel = 0 if une_fois else int(sys.argv[sys.argv.index("--depuis") + 1])
    echecs = 0
    while not VERROU.exists():
        try:
            mesures = lire()
            echecs = 0
            nouveau = niveau(mesures)
            if une_fois or nouveau != actuel:
                print(f"OPENCODE {NIVEAUX[nouveau]} : {resume(mesures)}", flush=True)
                return
        except Exception as erreur:
            echecs += 1
            if une_fois or echecs == 3:
                print(f"VEILLE OPENCODE EN ECHEC : {cause(erreur)}", flush=True)
                return
        time.sleep(INTERVALLE)
    print("VEILLE OPENCODE ARRETEE : fichier STOP_VEILLE présent", flush=True)


if __name__ == "__main__":
    main()
