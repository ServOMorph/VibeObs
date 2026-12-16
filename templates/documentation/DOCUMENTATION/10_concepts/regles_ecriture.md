---
type: concept
description: Règles d'écriture de la base DOCUMENTATION : format, taille, index, journal, contrôle
tags: regles, qualite
maj: {{DATE}}
---

# Règles d'écriture

- Un fichier Markdown par sujet, rangé dans `10_concepts/` (notions), `20_guides/` (procédures), `30_decisions/` (décisions) ou `40_specs/` (spécifications).
- Frontmatter obligatoire : `type`, `description`, `tags`, `maj` (date AAAA-MM-JJ).
- Document de 200 lignes au plus dans `10_concepts/` et `20_guides/`, auto-suffisant, relié aux autres par des liens.
- Chaque document a une ligne dans `INDEX.md` (fichier, description en une phrase, tags, date de mise à jour). Un document absent de l'index est un orphelin.
- `30_decisions/journal.md` est en ajout seul : une ligne `AAAA-MM-JJ — décision — raison`, jamais de ligne réécrite.
- Citer les sources du projet (fichier, décision) ; ne rien affirmer qui n'y figure pas.
- Jamais de donnée sensible : ni secret, ni identifiant, ni donnée personnelle.
- Contrôle : `python scripts/check_docs.py` depuis la racine du projet ; un écart est corrigé ou écarté explicitement avant le commit.
