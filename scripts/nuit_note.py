"""Ajoute une note au compte rendu de nuit de l'UI VibeObs.

Usage : python nuit_note.py --type retenir|decider|fait "texte court"
        python nuit_note.py --demarrer "titre de la nuit"    (debut de nuit = maintenant)
Fichiers : _contexte/nuit/notes.jsonl (notes), ~/.codex/nuit_etat.json (debut de la nuit).
Un texte = une idee, 160 caracteres au plus : la page est faite pour une lecture rapide.
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

NOTES = Path(__file__).resolve().parent.parent / "_contexte" / "nuit" / "notes.jsonl"
ETAT = Path.home() / ".codex" / "nuit_etat.json"


def maintenant() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    lecture = argparse.ArgumentParser()
    lecture.add_argument("--type", choices=["retenir", "decider", "fait"])
    lecture.add_argument("--demarrer", metavar="TITRE")
    lecture.add_argument("texte", nargs="?")
    options = lecture.parse_args()
    if options.demarrer is not None:
        ETAT.write_text(json.dumps({"debut": maintenant(), "titre": options.demarrer}, ensure_ascii=False, indent=2),
                        encoding="utf-8")
        print("nuit demarree")
        return
    if not options.type or not options.texte:
        lecture.error("--type et texte obligatoires")
    if len(options.texte) > 160:
        lecture.error("texte trop long (160 caracteres au plus)")
    NOTES.parent.mkdir(parents=True, exist_ok=True)
    with open(NOTES, "a", encoding="utf-8") as fichier:
        fichier.write(json.dumps({"date": maintenant(), "type": options.type, "texte": options.texte}, ensure_ascii=False) + "\n")
    print("note ajoutee")


if __name__ == "__main__":
    main()
