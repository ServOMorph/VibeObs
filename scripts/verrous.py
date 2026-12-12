import argparse
import os
from datetime import datetime
from pathlib import Path


def chemins() -> dict[str, Path]:
    base = os.environ.get("VERROUS_HOME")
    domicile = Path(base) if base else Path.home()
    scripts = Path(base) / "scripts" if base else Path(__file__).parent
    return {"codex": domicile / ".codex" / "delegation_bloquee.flag", "veille": scripts / "STOP_VEILLE",
            "maintenance": scripts / "STOP_MAINTENANCE"}


def main() -> None:
    analyseur = argparse.ArgumentParser()
    analyseur.add_argument("action", choices=("etat", "poser", "lever"))
    analyseur.add_argument("cible", nargs="?", choices=("codex", "veille", "maintenance"))
    args = analyseur.parse_args()
    if args.action != "etat" and args.cible is None:
        analyseur.error("une cible est requise pour poser ou lever")
    if args.action == "etat" and args.cible is not None:
        analyseur.error("etat ne prend pas de cible")
    verrous = chemins()
    if args.action == "etat":
        for nom, chemin in verrous.items():
            print(f"{nom} : {'pose' if chemin.exists() else 'leve'}")
    elif args.action == "poser":
        chemin = verrous[args.cible]
        chemin.parent.mkdir(parents=True, exist_ok=True)
        try:
            with chemin.open("x", encoding="utf-8") as fichier:
                fichier.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')} pose par verrous.py\n")
        except FileExistsError:
            pass
    else:
        verrous[args.cible].unlink(missing_ok=True)


if __name__ == "__main__":
    main()
