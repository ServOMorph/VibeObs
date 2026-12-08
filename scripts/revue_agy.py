"""Revue hebdomadaire par Antigravity des fichiers de code modifies depuis la revue precedente.

Usage : python revue_agy.py [--forcer]
Ne fait rien si la derniere revue a moins de 7 jours ou si le quota agy n'est pas NORMAL. Seuls des fichiers
suivis par git (scripts/, ui/, run*.py) sont copies dans un dossier temporaire, seul visible par agy.
Rapport : _contexte/revues_agy/AAAA-MM-JJ.md (ignore par git). Les constats sont a recouper avant d'agir.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import releve_quotas

RACINE = Path(__file__).resolve().parent.parent
ETAT = Path.home() / ".codex" / "revue_agy.json"
RAPPORTS = RACINE / "_contexte" / "revues_agy"
DELAI_JOURS = 7
MODELE = "gemini-4-hydrogen-low"
CONSIGNE = ("Tu relis du code d'un projet Python et HTML (Windows). Le fichier changements.patch montre ce qui a "
            "changé depuis la dernière revue ; les fichiers complets sont à côté. N'écris aucun fichier, n'exécute "
            "aucune commande. Réponds en français : au plus 5 défauts réels (bug ou sécurité) introduits ou touchés "
            "par ces changements, chacun avec fichier, ligne, scénario concret et correctif. Aucun défaut : "
            "écris « aucun ».")


def git(*arguments: str) -> str:
    return subprocess.run(["git", *arguments], cwd=RACINE, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=True).stdout


def lire_etat() -> dict:
    try:
        return json.loads(ETAT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def prochaine(etat: dict) -> datetime | None:
    if "date" not in etat:
        return None
    return datetime.fromisoformat(etat["date"]) + timedelta(days=DELAI_JOURS)


def a_relire(chemin: str) -> bool:
    p = Path(chemin)
    if p.suffix not in (".py", ".html"):
        return False
    return p.parts[0] in ("scripts", "ui") or (len(p.parts) == 1 and p.name.startswith("run"))


def base_revue(etat: dict) -> str:
    return (etat.get("commit") or git("rev-list", "-1", f"--before={DELAI_JOURS} days ago", "HEAD").strip()
            or git("rev-list", "--max-parents=0", "HEAD").split()[0])


def fichiers_modifies(base: str) -> list:
    chemins = git("diff", "--name-only", base).splitlines()
    return [c for c in chemins if a_relire(c) and (RACINE / c).is_file()]


def demander(base: str, fichiers: list) -> str:
    with tempfile.TemporaryDirectory(prefix="revue_agy_") as dossier:
        for chemin in fichiers:
            cible = Path(dossier) / chemin
            cible.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(RACINE / chemin, cible)
        (Path(dossier) / "changements.patch").write_text(git("diff", base, "--", *fichiers), encoding="utf-8")
        resultat = subprocess.run(
            [releve_quotas.binaire_agy(), "-p", CONSIGNE, "--model", MODELE, "--sandbox",
             "--output-format", "json", "--print-timeout", "600s"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=700,
            stdin=subprocess.DEVNULL, cwd=dossier)
    try:
        reponse = json.loads(resultat.stdout)
    except ValueError:
        reponse = {}
    texte = str(reponse.get("response", "")).strip()
    if resultat.returncode != 0 or reponse.get("status") != "SUCCESS" or not texte:
        raise RuntimeError(f"code {resultat.returncode} statut {reponse.get('status')} {resultat.stderr.strip()[-200:]}")
    return texte


def revue(forcer: bool = False, maintenant: datetime | None = None) -> str:
    maintenant = maintenant or datetime.now()
    etat = lire_etat()
    echeance = prochaine(etat)
    if echeance and maintenant < echeance and not forcer:
        return f"REVUE AGY pas due (prochaine le {echeance:%d/%m})"
    niveau = releve_quotas.releve_agy()["niveau"]
    if niveau != "NORMAL":
        return f"REVUE AGY reportee : quota {niveau}"
    base = base_revue(etat)
    fichiers = fichiers_modifies(base)
    if not fichiers:
        return "REVUE AGY inutile : aucun fichier de code modifie"
    commit = git("rev-parse", "HEAD").strip()
    texte = demander(base, fichiers)
    RAPPORTS.mkdir(parents=True, exist_ok=True)
    rapport = RAPPORTS / f"{maintenant:%Y-%m-%d}.md"
    entete = f"# Revue agy du {maintenant:%d/%m/%Y}\n\nBase {base[:7]}. Fichiers : {', '.join(fichiers)}\n\n"
    rapport.write_text(entete + texte + "\n", encoding="utf-8")
    ETAT.write_text(json.dumps({"date": maintenant.isoformat(timespec="seconds"), "commit": commit}),
                    encoding="utf-8")
    return f"REVUE AGY faite sur {len(fichiers)} fichier(s) : {rapport}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(revue(forcer="--forcer" in sys.argv))
    except Exception as erreur:
        print(f"REVUE AGY en echec : {type(erreur).__name__} {erreur}")
        sys.exit(1)


if __name__ == "__main__":
    main()
