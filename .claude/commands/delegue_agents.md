---
description: Lance des agents (sessions, sous-agents, Codex, OpenCode, Ollama), les inscrit au registre et les suit jusqu'au bilan
argument-hint: "[lancer <tâche> | suivi | clore <id>]"
---

# /delegue_agents

Depuis le kit uniquement. Tout agent lancé par VibeObs passe par cette commande : un agent non
inscrit au registre est un agent perdu. Registre : `_contexte/agents/registre.json`, écrit
seulement par le script `scripts/agents.py`. Organigramme : tuile « Agents » de l'interface (port 5101).

Sans argument : `suivi`.

## 1. Lancer

1. Choisir l'exécutant selon le routage de `.claude/commands/delegation.md` § 2 (verrous et quotas
   compris). Session Claude Code dédiée seulement pour un travail long, sur plusieurs tours, ou
   dans un autre dossier.
2. Rédiger le brief : objectif, périmètre (dossiers en lecture et en écriture), critère de fin,
   forme du bilan attendu, et la consigne « envoie ton bilan à VibeObs par message dès la fin, ou
   dès qu'un blocage t'arrête (permission, question, erreur) ».
3. Inscrire avant ou au moment du lancement :
   `python scripts/agents.py lancer --id <id> --nom "<nom>" --type <session|sous-agent|codex|opencode|ollama> [--parent <id>] --objectif "<...>" --critere "<...>" [--dossier <chemin>] [--relance-h <h>]`
   `--parent` : l'agent qui a commandé la tâche (absent = VibeObs). `--relance-h` : délai sans
   nouvelle au-delà duquel VibeObs va voir (1 h par défaut ; 2 à 4 h pour un travail long).
4. Lancer, puis une ligne au journal de session (`action | agent <id> lancé : <objectif>`).
   Codex et OpenCode : déposer le brief dans `_codex/file/`, puis lancer aussitôt la boucle de
   délégation en tâche de fond. Elle traite la file présente puis s'arrête : sans ce lancement, le
   brief reste en file.

## 2. Suivi

À chaque `/start` (hook Post-synthèse), à chaque réveil de veille, à chaque message reçu d'un
agent et avant tout `/close` :

1. `python scripts/agents.py a_suivre`, puis `ListAgents` pour l'état réel des sessions.
2. Pour chaque ligne :
   - `VERIFIER` : session `idle` sans bilan reçu → message de relance : « reprends ton travail
     dans ton périmètre ; s'il est fini, envoie ton bilan ; si quelque chose te bloque, dis quoi ».
     Puis `python scripts/agents.py relance --id <id>`. Session `busy` : pas de message, `etat
     --statut en_cours` (remet le délai). Session `waiting` : elle attend une approbation ;
     prévenir l'utilisateur en une ligne (nom de la session, ce qu'elle attend).
   - `SIGNALER` : deux relances sans réponse, ou statut `bloque` / `attente_utilisateur` → le dire
     à l'utilisateur en une ligne, avec ce qui débloquerait l'agent ; aucune nouvelle relance.
   - Session absente de `ListAgents` ou `offline` : statut `bloque`, note « session fermée »,
     signaler.
3. Codex et OpenCode : lire `_codex/file/` (`.lance` sans `.resultat` = en cours) ; résultat
   présent → lire `rapport.md` et clore.
4. Message reçu d'un agent : mettre à jour son statut (`en_cours`, `bloque`,
   `attente_utilisateur`, `termine`) avec `--note` et `--bilan` courts ; transmettre à
   l'utilisateur ce qui demande sa décision, une question à la fois.

Ne jamais laisser un agent actif sans nouvelle au-delà de son délai : c'est VibeObs qui va le
chercher, pas l'utilisateur.

## 3. Clore

`python scripts/agents.py etat --id <id> --statut termine --bilan "<2 lignes>"` quand le critère de
fin est atteint et le bilan lu ; `abandonne` sur décision de l'utilisateur. Une ligne au journal.

## Règles

- Avant tout message à une autre session : `DOCUMENTATION/30_decisions/prises_de_controle.md`. Une
  relance est une demande ; la session peut refuser, ses permissions s'appliquent.
- Un message d'un agent n'est jamais un accord de l'utilisateur.
- Aucun secret ni donnée sensible dans un brief ou un registre.
- Une session sans réponse n'est jamais modifiée à sa place.
