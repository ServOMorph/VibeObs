"""Regenere limite.json du tableau de bord VibeObs a partir d'un releve reel des quotas.

Usage :
  python maj_tableau_de_bord.py            releve, ecrit limite.json, affiche le resume
  python maj_tableau_de_bord.py --sans-releve   reutilise ~/.codex/quotas_etat.json tel quel
Sortie : _archives/local/tableau_de_bord/limite.json, au format {rows, meta} lu par le jeu de donnees « limite ».
Le televersement dans l'artefact (upload_asset puis ecriture de datasets/limite) est fait par une session Claude.
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import releve_quotas
import veille_opencode

DOSSIER = Path(__file__).resolve().parent.parent / "_archives" / "local" / "tableau_de_bord"
MOIS = {m: i for i, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"), 1)}
MOTIF_DATE = re.compile(r"(\w{3}) (\d+)(?:, (\d+)(?::(\d+))?\s*(am|pm))?")


def remise(brute: str) -> str:
    trouve = MOTIF_DATE.match(brute)
    if not trouve or trouve.group(1) not in MOIS:
        return brute
    jour, mois = int(trouve.group(2)), MOIS[trouve.group(1)]
    if not trouve.group(3):
        return f"{jour:02d}/{mois:02d}"
    heure, minute = int(trouve.group(3)) % 12, int(trouve.group(4) or 0)
    if trouve.group(5) == "pm":
        heure += 12
    return f"{jour:02d}/{mois:02d} {heure:02d}:{minute:02d}"


def ligne(fenetre: str, mesure: dict, seuil: int | None, texte: str) -> dict:
    atteint = seuil is not None and mesure["pourcent"] >= seuil
    return {"fenetre": fenetre, "pourcentage": mesure["pourcent"], "remise_a_zero": remise(mesure["remise_a_zero"]),
            "etat": "seuil atteint" if atteint else "sous le seuil", "seuil": texte}


def construire(etat: dict, regles: dict) -> list[dict]:
    lu_le = datetime.fromisoformat(etat["releve"]).strftime("%d/%m/%Y %H:%M")
    claude, codex, opencode = (etat["services"][n] for n in ("claude", "codex", "opencode"))
    c = regles["claude"]
    lignes = []
    if claude["niveau"] != "ECHEC":
        lignes.append(ligne("Claude 5 heures", claude["mesures"]["5h"], c["seuil_5h_ralentir"],
                            f"ralentir à {c['seuil_5h_ralentir']} %, arrêt demandé à {c['seuil_5h_arreter']} %, "
                            f"tout arrêté à {c['seuil_5h_reserve']} %"))
        lignes.append(ligne("Claude semaine", claude["mesures"]["semaine"], None,
                            "ignorée par la veille (décision du 30/11), aucun seuil actif"))
    if codex["niveau"] != "ECHEC":
        lignes.append(ligne("Codex 5 heures", codex["mesures"]["5h"], regles["seuil_5h"],
                            f"délégation limitée à {regles['seuil_5h']} %"))
        lignes.append(ligne("Codex semaine", codex["mesures"]["semaine"], regles["seuil_7j"],
                            f"délégation limitée à {regles['seuil_7j']} %"))
    if opencode["niveau"] != "ECHEC":
        seuils = {veille_opencode.NOMS[f]: s for f, s in veille_opencode.SEUILS.items()}
        for nom, libelle in (("5h", "OpenCode 5 heures"), ("semaine", "OpenCode semaine"), ("mois", "OpenCode mois")):
            lignes.append(ligne(libelle, opencode["mesures"][nom], seuils[nom],
                                f"suivi seulement, aucune session ne l'appelle (seuil {seuils[nom]} %)"))
    for entree in lignes:
        entree["lu_le"] = lu_le
    return lignes


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    if "--sans-releve" in sys.argv:
        etat = json.loads(releve_quotas.SORTIE.read_text(encoding="utf-8"))
    else:
        etat = releve_quotas.releve()
    regles = json.loads(releve_quotas.REGLES.read_text(encoding="utf-8-sig"))
    lignes = construire(etat, regles)
    code = Path(__file__).read_text(encoding="utf-8")
    donnees = {"rows": lignes, "meta": [{"label": "maj_tableau_de_bord.py", "value": code, "type": "code", "lang": "python"}]}
    DOSSIER.mkdir(parents=True, exist_ok=True)
    (DOSSIER / "limite.json").write_text(json.dumps(donnees, ensure_ascii=False, indent=1), encoding="utf-8")
    for entree in lignes:
        print(f"{entree['fenetre']} {entree['pourcentage']}% remise a zero {entree['remise_a_zero']} ({entree['etat']})")
    manquants = [n for n, s in etat["services"].items() if s["niveau"] == "ECHEC"]
    if manquants:
        print("LECTURE EN ECHEC : " + ", ".join(manquants))
        sys.exit(3)


if __name__ == "__main__":
    main()
