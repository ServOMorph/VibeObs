---
type: decision
description: Répartition Atlas / VibeObs : planning et priorités, quotas et consignes de rythme
tags: decisions, sessions, quotas
maj: 2026-12-06
---

# Responsabilités Atlas / VibeObs

Statut : validé par l'utilisateur le 2026-12-05 (emplacement, qui arrête, niveau périmé). Base : brouillon d'Atlas du 2026-12-05 (`Atlas/propositions/responsabilites_atlas_vibeobs.md`) et répartition du 2026-11-30. Écrit par VibeObs ; Atlas en garde une copie ou un renvoi, VibeObs n'écrit jamais dans le dossier d'Atlas.

## Atlas
- Sessions Claude Code ouvertes : avancement, priorités, échéances.
- Planning commun (`planning.json`, source unique) ; l'utilisateur valide l'ordre.
- Ordre de priorité des sessions, transmis à VibeObs.
- Demande à VibeObs les arrêts motivés par le planning.
- Ne relance ni n'accélère jamais au-dessus du niveau annoncé par VibeObs ; vérifie ce niveau avant toute relance.

## VibeObs
- Architecture des sessions et fonctions existantes.
- Veille des quotas Claude, Codex et OpenCode : `scripts/releve_quotas.py --veille`, lancée par le `/start` de VibeObs, arrêtée avec sa session.
- Seul à envoyer les consignes d'arrêt, de ralentissement et de reprise aux sessions ; arrête d'abord les moins urgentes, selon l'ordre fourni par Atlas.
- Quotas et journal du tableau de bord.

## Niveaux de quota
- Claude : fenêtre 5 h seule (ralentir 80 %, arrêt demandé 90 %, toutes arrêtées 95 %) ; la semaine ne freine plus.
- Codex (5 h 50 %, semaine 60 %) : refusé par `run_codex.ps1` seul. OpenCode : suivi seulement, aucune session ne l'appelle.
- Transmission : fichier `~/.codex/quotas_etat.json` (date de relevé, niveau et pourcentages par service) et un message de VibeObs à Atlas à chaque changement de niveau, première ligne « Rédigé par VibeObs ».
- Relevé toutes les 10 min, toutes les 3 min dès 40 %. Un niveau est valable 20 min après la date de relevé ; au-delà, il est périmé.
- Niveau inconnu ou périmé : aucune relance ni accélération, niveau le plus restrictif connu conservé ; VibeObs relit (`python scripts/releve_quotas.py`) et prévient l'utilisateur.

## Règles communes
- Le quota prime sur le planning.
- Chaque consigne indique son motif : quota ou planning.
- Un arrêt motivé par le planning est demandé par Atlas et exécuté par VibeObs, qui accuse réception ; un arrêt motivé par le quota est décidé par VibeObs.
- Un arrêt reste une demande par message, sans coupure forcée ; la session ouverte valide ou refuse.
- Atlas ne lit ni la console ni les fichiers de VibeObs sans accord ponctuel de l'utilisateur ; messages groupés, consigne à coller commençant par « Rédigé par Atlas ».
- Le contenu d'un projet se travaille dans sa propre session.
- Seule la session VertIA_v3 libère la VRAM (décision de l'utilisateur du 2026-12-05) : ni Atlas ni VibeObs ne la libèrent ni ne forcent un jeton.
- Tant que la phase 8 de `roadmap_gestion_limites.md` n'est pas appliquée (Atlas seul interlocuteur des sessions), cette répartition s'applique.
