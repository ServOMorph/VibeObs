"""Banc d'essai Codex : meme taches, plusieurs modeles, test cache applique apres l'appel.

Usage : python bench_codex.py --modeles gpt-6-luna,gpt-6.1-terra --taches t1_fonction,t2_bug [--sortie resultats.jsonl]
Un appel a la fois, via _codex/run_codex.ps1 (qui refuse seul au-dela des seuils de quota). Au premier refus : arret.
Aucune donnee de projet : le brief ne contient que la specification de la tache.
"""

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ICI = Path(__file__).resolve().parent
LANCEUR = ICI.parent.parent / "_codex" / "run_codex.ps1"
TRAVAIL = ICI / "work"
REGEX_TOKENS = re.compile(r"tokens used[^\n]*\n([^\n]*)", re.IGNORECASE)


def preparer(tache: dict, dossier: Path) -> Path:
    dossier.mkdir(parents=True, exist_ok=True)
    for nom, contenu in tache.get("fichiers", {}).items():
        (dossier / nom).write_text(contenu, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=dossier, check=True)
    subprocess.run(["git", "-c", "user.name=bench", "-c", "user.email=bench@local", "add", "-A"], cwd=dossier, check=True)
    subprocess.run(["git", "-c", "user.name=bench", "-c", "user.email=bench@local", "commit", "-q", "--allow-empty", "-m", "base"],
                   cwd=dossier, check=True)
    brief = dossier.parent / (dossier.name + "_brief.md")
    brief.write_text(tache["brief"], encoding="utf-8")
    return brief


def tokens(dossier: Path) -> int | None:
    for log in sorted(dossier.glob("_codex/runs/*/log.txt")):
        trouve = REGEX_TOKENS.findall(log.read_text(encoding="utf-8", errors="replace"))
        valeurs = [re.sub(r"\D", "", t) for t in trouve if re.search(r"\d", t)]
        if valeurs:
            return int(valeurs[-1])
    return None


def evaluer(tache: dict, dossier: Path) -> tuple[int, int]:
    (dossier / "test_cache.py").write_text(tache["test"], encoding="utf-8")
    sortie = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_cache.py"],
                            cwd=dossier, capture_output=True, text=True)
    passes = re.search(r"(\d+) passed", sortie.stdout)
    echecs = re.search(r"(\d+) failed", sortie.stdout)
    erreurs = re.search(r"(\d+) error", sortie.stdout)
    p = int(passes.group(1)) if passes else 0
    return p, p + (int(echecs.group(1)) if echecs else 0) + (int(erreurs.group(1)) if erreurs else 0)


def main() -> None:
    lecture = argparse.ArgumentParser()
    lecture.add_argument("--modeles", required=True)
    lecture.add_argument("--taches", required=True)
    lecture.add_argument("--sortie", type=Path, default=ICI / "resultats.jsonl")
    options = lecture.parse_args()
    taches = {t["id"]: t for t in json.loads((ICI / "taches.json").read_text(encoding="utf-8"))["taches"]}
    for modele in options.modeles.split(","):
        for id_tache in options.taches.split(","):
            tache = taches[id_tache]
            dossier = TRAVAIL / f"{modele.replace('.', '_')}__{id_tache}"
            if dossier.exists():
                print(f"deja present : {dossier.name}, ignore")
                continue
            brief = preparer(tache, dossier)
            debut = time.time()
            exe = subprocess.run(["powershell", "-NoProfile", "-File", str(LANCEUR), "-Brief", str(brief), "-Name", id_tache.replace("_", "-"),
                                  "-Root", str(dossier), "-Sandbox", "workspace-write", "-Model", modele],
                                 capture_output=True, text=True)
            duree = round(time.time() - debut, 1)
            if exe.returncode != 0:
                print(f"ARRET : le lanceur a refuse ou echoue (code {exe.returncode}) : {(exe.stderr or exe.stdout).strip()[:300]}")
                sys.exit(exe.returncode)
            reussis, total = evaluer(tache, dossier)
            ligne = {"modele": modele, "tache": id_tache, "type": tache["type"], "tests_reussis": reussis, "tests_total": total,
                     "secondes": duree, "tokens": tokens(dossier)}
            with open(options.sortie, "a", encoding="utf-8") as f:
                f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
            print(json.dumps(ligne, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
