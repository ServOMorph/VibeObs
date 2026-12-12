---
description: Relève les quotas Claude, Codex et OpenCode et applique ralentir, pause ou reprise aux sessions
argument-hint: ""
---

# /battement

Depuis le kit uniquement. Un battement tient en une réponse d'une ligne. Pour la nuit, le programmer avec `CronCreate` (`7,27,47 * * * *`).

1. Lire `~/.codex/quotas_etat.json`. Relevé de plus de 15 minutes : lancer `python scripts/releve_quotas.py`. Vérifier qu'un processus `releve_quotas.py --veille` tourne ; sinon le relancer en tâche de fond.
2. Fenêtre Claude de 5 h :
   - 80 % ou plus : message RALENTIR (finir la tâche en cours, déléguer au maximum) aux sessions actives de `ListAgents` (état `busy`) ;
   - 90 % ou plus : message PAUSE jusqu'à la remise à zéro ; noter les sessions dans le fichier sessions_pause.txt du dossier _codex/runs (créé au besoin) ;
   - sous 20 % après une pause : message REPRISE aux sessions de ce fichier, deux tout de suite, les autres au battement suivant, puis vider le fichier.
3. Ne jamais envoyer deux fois le même message pour la même fenêtre (le noter dans `_contexte/journal_session.md`). Roberto n'est jamais mis en pause.
4. Semaine Claude non freinée seulement si l'utilisateur l'a demandé par écrit ; aucun flag (`~/.codex/*.flag`) levé ; seuils Codex et OpenCode inchangés.
5. Une ligne au journal seulement si une action a eu lieu. Réponse : l'heure, les pourcentages Claude (5 h et semaine), l'action menée ou « rien à faire ».
