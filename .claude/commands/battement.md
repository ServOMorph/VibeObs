---
description: Lit l'état des quotas écrit par Tableau de bord et applique ralentir, pause ou reprise aux sessions
argument-hint: ""
---

# /battement

Depuis le kit uniquement. Un battement tient en une réponse d'une ligne. Pour la nuit, le programmer avec `CronCreate` (`7,27,47 * * * *`).

1. Lire `~/.codex/etat_rythme.json` (écrit par Tableau de bord, qui gère les quotas ; aucun relevé ni veille lancé par VibeObs). Relevé plus vieux que `valide_s` (20 min) : le traiter comme `RESERVE`, le dire à l'utilisateur et proposer d'activer la veille dans Tableau de bord.
2. Niveau `claude` :
   - `RALENTIR` : message RALENTIR (finir la tâche en cours, déléguer au maximum) aux sessions actives de `ListAgents` (état `busy`) ;
   - `ARRETER` ou `RESERVE` : message PAUSE ; noter les sessions dans le fichier sessions_pause.txt du dossier _codex/runs (créé au besoin) ;
   - `NORMAL` ou `ACCELERER` après une pause : message REPRISE aux sessions de ce fichier, deux tout de suite, les autres au battement suivant, puis vider le fichier.
3. Ne jamais envoyer deux fois le même message pour la même fenêtre (le noter dans `_contexte/journal_session.md`). Roberto n'est jamais mis en pause.
4. Semaine Claude non freinée seulement si l'utilisateur l'a demandé par écrit ; aucun flag (`~/.codex/*.flag`) levé ; seuils Codex et OpenCode inchangés.
5. Une ligne au journal seulement si une action a eu lieu. Réponse : l'heure du relevé, les niveaux, l'action menée ou « rien à faire ».
