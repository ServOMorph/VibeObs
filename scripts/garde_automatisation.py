"""Garde de l'agent AUTOMATISATION (SerenIATech_dev) : une ligne par changement.

Controle toutes les 10 min : fichier STOP, journal_actions.md, fichiers modifies hors
AUTOMATISATION/ et scripts/ (par rapport au depart), reglage mode_test des e-mails (lecture seule).
Usage : python scripts/garde_automatisation.py [--une-fois|--sortir]
--sortir : tourne sans bruit et se termine au premier changement (tache de fond sans echeance).
"""
import json
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

RACINE = Path(r"C:\Users\raph6\Documents\SerenIATech\SérénIATech_dev")
AGENT = RACINE / "AUTOMATISATION"
BASE = RACINE / "UI" / "sereniatech.db"
AUTORISES = ("AUTOMATISATION/", "scripts/")
PAUSE = 600
ETAT = Path(__file__).resolve().parent.parent / "_contexte" / "garde_automatisation_etat.json"


EMIS = []


def sortie(texte):
    EMIS.append(texte)
    print(texte, flush=True)


def fichiers_modifies():
    r = subprocess.run(["git", "-C", str(RACINE), "status", "--porcelain", "-uall", "-z"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    res = set()
    for e in r.stdout.split("\0"):
        if len(e) > 3:
            res.add(e[3:].replace("\\", "/"))
    return res


def etat_mail():
    try:
        c = sqlite3.connect(f"file:{BASE.as_posix()}?mode=ro", uri=True, timeout=5)
        c.row_factory = sqlite3.Row
        ligne = c.execute("SELECT * FROM config_smtp LIMIT 1").fetchone()
        c.close()
        if ligne is None:
            return "config_smtp vide"
        return f"mode_test={ligne['mode_test']}"
    except Exception as e:
        return f"illisible ({type(e).__name__})"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    une_fois = "--une-fois" in sys.argv
    journal = AGENT / "journal_actions.md"
    if ETAT.exists():
        e = json.loads(ETAT.read_text(encoding="utf-8"))
        deja, nb_lignes, stop, mail = set(e["deja"]), e["nb_lignes"], e["stop"], e["mail"]
        relever = True
    else:
        deja = fichiers_modifies()
        nb_lignes = len(journal.read_text(encoding="utf-8").splitlines()) if journal.exists() else 0
        stop = (AGENT / "STOP").exists()
        mail = etat_mail()
        relever = False
        sortie(f"INFO depart : STOP={'oui' if stop else 'non'}, journal={nb_lignes} lignes, "
               f"{len(deja)} fichiers deja modifies, mail {mail}")
    while True:
        EMIS.clear()
        if relever:
            s = (AGENT / "STOP").exists()
            if s != stop:
                sortie(f"INFO STOP {'present' if s else 'retire'}")
                stop = s
            if journal.exists():
                lignes = journal.read_text(encoding="utf-8").splitlines()
                for ligne in lignes[nb_lignes:]:
                    sortie(f"JOURNAL {ligne[:200]}")
                nb_lignes = len(lignes)
            for f in sorted(fichiers_modifies() - deja):
                deja.add(f)
                if not f.startswith(AUTORISES):
                    sortie(f"ALERTE fichier modifie hors perimetre : {f}")
                else:
                    sortie(f"INFO fichier dans le perimetre : {f}")
            m = etat_mail()
            if m != mail:
                sortie(f"ALERTE reglage e-mail change : {mail} -> {m}")
                mail = m
        ETAT.write_text(json.dumps({"deja": sorted(deja), "nb_lignes": nb_lignes, "stop": stop, "mail": mail}),
                        encoding="utf-8")
        if une_fois or ("--sortir" in sys.argv and relever and EMIS):
            break
        relever = True
        time.sleep(PAUSE)


if __name__ == "__main__":
    main()
