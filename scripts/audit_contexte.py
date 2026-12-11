"""Audit de poids des fichiers lus par les sessions (lecture seule) : un projet par ligne, un fichier par ligne.

Usage : python audit_contexte.py [--json | --phases]
--phases : octets des phases [FAIT] par roadmap de VibeObs, candidates à l'archivage (rien n'est déplacé).
Seuil indicatif : 1 octet de texte = environ 0,3 token. Alerte au-dessus des seuils de SEUILS (octets) et SEUILS_LIGNES (lignes).
"""

import json
import sys
from pathlib import Path

RACINE = Path("D:/ServOMorph")
PROJETS = {"VibeObs": RACINE / "VibeObs", "Atlas": RACINE / "Atlas", "VertIA": RACINE / "VertIA_v3"}
SEUILS = {"CLAUDE.md": 12000, "memory.md": 8000, "signals.md": 10000, "contexte.md": 10000,
          "journal_session.md": 6000, "agent_role.md": 6000, "on_start.md": 4000}
SEUIL_ROADMAP = 10000
SEUILS_LIGNES = {"roadmap_dynamique.md": 150}
CHARGES = [".claude/CLAUDE.md", ".claude/memory.md", "_contexte/signals.md", "_contexte/contexte.md", "_contexte/memory.md",
           "_contexte/journal_session.md", "_contexte/on_start.md", "agent_role.md"]


def seuil(nom: str) -> int:
    if nom in SEUILS:
        return SEUILS[nom]
    if "roadmap" in nom:
        return SEUIL_ROADMAP
    return 10000


def auditer(dossier: Path) -> list:
    fichiers = [dossier / c for c in CHARGES] + sorted(dossier.glob("roadmap*.md"))
    lignes = []
    for f in fichiers:
        if f.is_file():
            taille = f.stat().st_size
            nb_lignes = len(f.read_text(encoding="utf-8", errors="replace").splitlines())
            plafond_lignes = SEUILS_LIGNES.get(f.name)
            lignes.append({"fichier": str(f.relative_to(dossier)).replace("\\", "/"), "octets": taille,
                           "tokens": int(taille * 0.3), "alerte": taille > seuil(f.name), "lignes": nb_lignes,
                           "alerte_lignes": plafond_lignes is not None and nb_lignes > plafond_lignes})
    return lignes


def phases_faites(texte: str) -> list:
    sections = []
    for bloc in texte.split(chr(10) + "## ")[1:]:
        titre = bloc.split(chr(10), 1)[0].strip()
        if titre.endswith("[FAIT]"):
            sections.append((titre[: -len("[FAIT]")].strip(), len(("## " + bloc).encode("utf-8"))))
    return sections


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    if "--phases" in sys.argv:
        for f in sorted(PROJETS["VibeObs"].glob("roadmap*.md")):
            faites = phases_faites(f.read_text(encoding="utf-8"))
            if faites:
                print(f"{f.name} : {sum(n for _, n in faites)} octets sur {f.stat().st_size} dans {len(faites)} phase(s) [FAIT]")
        return
    resultat = {nom: auditer(d) for nom, d in PROJETS.items() if d.is_dir()}
    if "--json" in sys.argv:
        print(json.dumps(resultat, ensure_ascii=False, indent=1))
        return
    for nom, lignes in resultat.items():
        total = sum(x["octets"] for x in lignes)
        print(f"{nom} : {total} octets, environ {int(total * 0.3)} tokens a chaque /start")
        for x in sorted(lignes, key=lambda x: -x["octets"]):
            print(f"  {'!' if x['alerte'] else ' '} {x['octets']:>6}o  {x['lignes']:>4}l{'!' if x['alerte_lignes'] else ' '}  {x['fichier']}")


if __name__ == "__main__":
    main()
