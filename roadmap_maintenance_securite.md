# Roadmap — Maintenance et sécurité permanentes

Créée le 2026-11-29. Demande de l'utilisateur au téléphone.

## But

Éviter que les projets développés en vibe coding se dégradent : un agent de maintenance et un agent de
sécurité réguliers, dirigés par VibeObs selon l'avancement des sessions, les urgences et les tokens.

## Décisions actées

- Autonomie : audit seul. Les agents analysent et classent les urgences ; toute correction attend
  l'accord de l'utilisateur.
- La surveillance permanente est faite sans tokens ; un agent n'est lancé qu'en cas d'urgence ou
  d'échéance, dans le respect des seuils de quota.
- Un projet à session ouverte n'est que lu.
- Aucun secret n'est affiché, journalisé ni envoyé à un service externe.
- Chaque phase attend l'accord de l'utilisateur avant de commencer.

## Phase 1 — Cadrage [TODO]

- Lecture de la maintenance existante du kit (`/maintenance`, `templates/maintenance`).
- Indicateurs et échelle d'urgence ; liste des projets couverts choisie par l'utilisateur.
- Tests : indicateurs appliqués à la main sur un projet, résultat relu avec l'utilisateur.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 2 — Détecteur sans tokens [TODO]

- Script en lecture seule : travail depuis le dernier audit, échéance, tests, secrets, dépendances.
- Tests : cas sains et cas dégradés sur un projet jetable ; aucun secret affiché.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 3 — Agent de maintenance [TODO]

- Audit lancé par VibeObs selon l'urgence et le quota ; rapport et file des urgences.
- Tests : un audit réel, aucun fichier du projet audité modifié.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 4 — Agent de sécurité [TODO]

- Contrôle récurrent : secrets, dépendances vulnérables, permissions ; même file des urgences.
- Tests : défauts factices placés dans un projet jetable et retrouvés.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 5 — Fonctionnement permanent et suivi [TODO]

- Planification indépendante des sessions, verrou d'arrêt, suivi au tableau de bord.
- Tests : déclenchement planifié, arrêt par le verrou, urgence visible au tableau.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.
