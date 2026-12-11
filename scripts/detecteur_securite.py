#!/usr/bin/env python3
"""Détecte noms de fichiers et contenus sensibles dans un dépôt git (lecture seule)."""

import argparse
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
NOM_SENSIBLE = "NOM_SENSIBLE"
CONTENU = "CONTENU"
MAX_CONTENT_SIZE = 1024 * 1024

CONTENT_PATTERNS = (
    re.compile(r"-----BEGIN .*PRIVATE KEY-----"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    re.compile(r"glpat-[A-Za-z0-9_-]{20}"),
    re.compile(r"xox[baprs]-"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{35}"),
)


class GitError(Exception):
    pass


def git_lines(root, *args):
    try:
        result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    except OSError as exc:
        raise GitError(str(exc)) from exc
    if result.returncode != 0:
        message = result.stderr.decode("utf-8", "replace").strip()
        raise GitError(message or "git a échoué")
    return [item for item in result.stdout.decode("utf-8", "surrogateescape").split("\0") if item]


def nom_sensible(name):
    if name == ".env":
        return True
    if name.startswith(".env.") and not name.endswith(".example"):
        return True
    if name.endswith((".pem", ".key", ".pfx", ".p12", ".jks", ".keystore")):
        return True
    if name.startswith("id_rsa") and not name.endswith(".pub"):
        return True
    return False


def ignore_contenu(rel):
    path = PurePosixPath(rel)
    if "tests" in path.parts:
        return True
    return fnmatch.fnmatchcase(path.name, "*.example*")


def contenu_ecarts(path, rel):
    try:
        data = path.read_bytes()
    except OSError:
        return []
    if len(data) >= MAX_CONTENT_SIZE:
        return []
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return []
    ecarts = []
    for number, line in enumerate(text.splitlines(), start=1):
        if any(pattern.search(line) for pattern in CONTENT_PATTERNS):
            ecarts.append({"chemin": rel, "ligne": number, "regle": CONTENU})
    return ecarts


def analyser_fichier(root, rel, suivi):
    ecarts = []
    if nom_sensible(PurePosixPath(rel).name):
        ecarts.append({"chemin": rel, "ligne": 1, "regle": NOM_SENSIBLE})
    if suivi and not ignore_contenu(rel):
        ecarts.extend(contenu_ecarts(root / rel, rel))
    return ecarts


def analyser(root):
    suivis = git_lines(root, "ls-files", "-z")
    non_suivis = git_lines(root, "ls-files", "--others", "--exclude-standard", "-z")
    ecarts = []
    for rel in suivis:
        ecarts.extend(analyser_fichier(root, rel, suivi=True))
    for rel in non_suivis:
        ecarts.extend(analyser_fichier(root, rel, suivi=False))
    uniques = {(ecart["chemin"], ecart["ligne"], ecart["regle"]): ecart for ecart in ecarts}
    return sorted(uniques.values(), key=lambda item: (item["chemin"], item["ligne"], item["regle"]))


def lire_ignores(root):
    path = root / ".detecteur_ignore"
    if not path.is_file():
        return []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return []
    ignores = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        motif, sep, regle = line.rpartition(":")
        if not sep:
            continue
        motif = motif.strip()
        regle = regle.strip()
        if motif and regle:
            ignores.append((motif, regle))
    return ignores


def est_ignore(ecart, ignores):
    for motif, regle in ignores:
        if ecart["regle"] == regle and fnmatch.fnmatchcase(ecart["chemin"], motif):
            return True
    return False


def separer_ignores(ecarts, ignores):
    restants = []
    nb = 0
    for ecart in ecarts:
        if est_ignore(ecart, ignores):
            nb += 1
        else:
            restants.append(ecart)
    return restants, nb


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Détecteur de secrets et fichiers sensibles.")
    parser.add_argument("--root", default=str(DEFAULT_ROOT), help="racine du dépôt (défaut : racine du dépôt)")
    parser.add_argument("--json", action="store_true", help="sortie JSON")
    args = parser.parse_args(argv)
    root = Path(args.root)
    try:
        ecarts = analyser(root)
    except GitError as exc:
        print(f"ERREUR git : {exc}", file=sys.stderr)
        return 2
    ecarts, nb_ignores = separer_ignores(ecarts, lire_ignores(root))
    if args.json:
        print(json.dumps(ecarts, ensure_ascii=False, indent=2))
    else:
        for ecart in ecarts:
            print(f"{ecart['chemin']}:{ecart['ligne']}: {ecart['regle']}")
        fichiers = len({ecart["chemin"] for ecart in ecarts})
        print(f"Résumé : {len(ecarts)} écart(s) dans {fichiers} fichier(s), {nb_ignores} ignoré(s).")
    return 1 if ecarts else 0


if __name__ == "__main__":
    raise SystemExit(main())
