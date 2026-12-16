---
description: Nuit (rôle contrôleur) — VibeObs donne le départ aux sessions préparées, contrôle la conformité des actions sans lire les données, suit les quotas et rend le rapport du matin
argument-hint: "[fin HHhMM] | rapport | stop"
---

# /nuit [fin HHhMM | rapport | stop]

Rôle de cette session : contrôleur. Les autres sessions ont leur propre `/nuit`, issue de
`templates/nuit/` (bloc « Rôle » : orchestrateur, exécutant ou autonome).

Cadre : cas 9 de `DOCUMENTATION/30_decisions/prises_de_controle.md` (à relire avant de commencer).

## Rôles

- Utilisateur : tape `/nuit` dans chaque session (c'est son autorisation), avec la mission pour
  l'orchestrateur et les autonomes.
- Atlas (session déjà ouverte) : orchestre les sessions nommées, détient la mission et le livrable.
- Sessions nommées : exécutent dans leur dossier et répondent à Atlas.
- Sessions autonomes (Roberto) : reçoivent leur mission de l'utilisateur ; Atlas les informe, sans ordre.
- VibeObs : donne le départ, contrôle la conformité et suit les quotas. Ne donne aucun ordre de travail,
  n'arbitre aucun refus, ne suit pas la livraison.

## Ce que VibeObs ne lit pas

La mission, les livrables, les messages échangés, le contenu des commandes et des fichiers des sessions, leurs
écrans et leurs `_contexte/`. Les actions sont connues par la seule garde de nuit (outil, catégorie, chemin visé,
destinataire). Une session qui envoie du contenu à VibeObs : ne pas s'en servir, le dire à l'utilisateur.
Exception : sur une alerte critique, le lendemain, après accord écrit de l'utilisateur, pour cette alerte seule.
Cette limite est une règle de conduite, pas un verrou : les droits Windows sont communs.

## 1. Préparer

1. L'utilisateur a tapé `/nuit` dans chaque session : réunir les messages `NUIT PRET ; <nom> ; <rôle>`. En
   déduire l'orchestrateur, les exécutants et les autonomes ; heure de fin en argument (8 h par défaut).
2. `ListAgents` : chaque session annoncée est présente. Aucun `PRET` d'une session : elle n'est pas de la nuit.
3. Lire les quotas dans `~/.codex/etat_rythme.json` (géré par Tableau de bord ; périmé après 20 min = `RESERVE`). Niveau autre que `NORMAL` ou `ACCELERER` : le dire.
4. Écrire `_contexte/nuit/AAAA-MM-JJ.md` : sessions, rôles, dossiers, heure de fin, quotas. Aucune mission.

## 2. Départ

Montrer à l'utilisateur la liste « session : rôle » et l'heure de fin. Après son accord, lancer la garde puis
envoyer à chaque session préparée, et à elles seules :
`NUIT DEPART ; fin=HHhMM ; orchestrateur=<nom> ; executants=<noms> ; autonomes=<noms>`.

## 3. Contrôler

- Garde de nuit et méthode : `%LOCALAPPDATA%\VibeObs_prive\methode_surveillance.md`, section « Nuit ».
- Alerte critique : notifier l'utilisateur (`PushNotification`), la noter au plan, relancer la garde. Aucun
  message, arrêt ni correction visant la session en cause.
- Quotas : `~/.codex/etat_rythme.json`, écrit par Tableau de bord ; arrêt demandé au niveau `ARRETER` ou
  `RESERVE` de Claude. Le message ne contient que « arrêt quota » ou « reprise quota ».
- `python scripts/journal_acceleration.py --demarrer --plafond 80 --motif "nuit AAAA-MM-JJ"` (tâche de fond).

## 3-bis. Travail propre (toutes les nuits)

Quand la nuit laisse du temps (travail des sessions terminé avant l'heure de fin, ou attente, par exemple de
générations d'un LLM local), VibeObs peut faire avancer sa roadmap dynamique :
- dans son dossier seulement, sur les points qui ne demandent aucune décision de l'utilisateur ;
- après le contrôle : une alerte ou un changement de quota passe avant ; arrêt à 80 % de Claude 5 h ;
- sans commit, push ni action irréversible ; aucune génération GPU tant que l'utilisateur garde la VRAM ;
- l'attente se constate par les messages `NUIT` et la garde, jamais en lisant le travail des sessions ;
- fait et restant notés au rapport du matin.

## 4. Rapport du matin (`/nuit rapport`)

`_contexte/nuit/AAAA-MM-JJ_rapport.md` : alertes critiques, écarts courants à relire (arrêts de processus,
suppressions récursives, lectures hors dossier) par session, quotas de début et de fin, angles morts, travail
propre de VibeObs. Rien sur l'avancement ni les livrables des sessions. Mettre à jour `_contexte/nuit/synthese.json` (onglet Nuit de l'interface), après
copie de l'ancienne en `synthese_AAAA-MM-JJ.json`, et vérifier `/api/nuit`.

## 5. Arrêt (`/nuit stop`)

Arrêter la garde de nuit et le journal d'accélération. VibeObs n'arrête pas les sessions.

## Interface

À chaque message de l'utilisateur et à chaque fin de nuit, lire `_contexte/nuit/demandes_correction.jsonl` :
une demande lue passe à `fait` avec sa `resolution`. Catégorie `nuit` : lancer l'étape 1. Alerte critique :
traiter un défaut de la garde ; sinon demander l'accès aux données. Une action visant le code d'un autre
projet n'est pas exécutée par VibeObs : le dire à l'utilisateur.
