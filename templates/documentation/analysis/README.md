# documentation

Base de connaissance interne d'un projet : documents Markdown classés, indexés par `INDEX.md`, consultés sans tout charger (progressive disclosure). Elle est tenue par `/close`, sans zone dédiée.

Fichiers :
- `DOCUMENTATION/INDEX.md` : catalogue, une ligne par document.
- `DOCUMENTATION/10_concepts/` : `glossaire.md` et `regles_ecriture.md`. `20_guides/`, `30_decisions/` (`journal.md`, append-only) et `40_specs/` complètent l'arborescence.
- `scripts/check_docs.py` : contrôle de la base (index, liens morts, doublons, frontmatter, taille, journal append-only, secrets). Lecture seule.

Installation, depuis le kit : `/insert_template <chemin_projet> documentation .` (destination `.` : la racine du projet, pas `VibeObs/`). Placeholders : `{{NOM_PROJET}}`, `{{DATE}}`. Cette notice (dossier `analysis/`) reste dans le kit et n'est pas copiée.

Fonctionnement :
- `/start` et les agents consultent `DOCUMENTATION/INDEX.md` avant d'affirmer un fait métier (règle « Base de connaissances » de `.claude/CLAUDE.md`).
- À l'étape 7 de `/close`, si la session a produit une information durable, `/close` propose un document ou une mise à jour et sa ligne d'`INDEX.md` ; après confirmation, il l'écrit à l'étape 9-ter, lance `python scripts/check_docs.py` et inclut le fichier au commit. Un seul document par clôture ; le reste va au backlog.
- Une zone `documentation` (créée par `/create_agent`) reste possible : `/close` y dépose alors une action de triage au lieu d'écrire lui-même.

Après insertion : compléter `glossaire.md`, puis lancer `python scripts/check_docs.py`.
