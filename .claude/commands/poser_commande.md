---
description: Copie une commande du kit dans un projet cible (pose ou mise à jour), avec l'accord de sa session
argument-hint: <commande> "<chemin_projet_cible>"
---

# /poser_commande <commande> <chemin_projet_cible>

Depuis le kit uniquement. Pour les commandes que `/update` ne diffuse pas.

1. Source : `.claude/commands/<commande>.md` du kit. Absente : lister les commandes et s'arrêter.
   Cible : `<projet>/.claude/commands/<commande>.md`. Projet sans `.claude/` : s'arrêter.
2. Lire la source en entier. Signaler tout chemin, script ou fichier propre au kit qui n'existerait pas
   dans la cible ; l'utilisateur tranche avant la copie.
3. Cible présente et différente : montrer le diff et demander s'il faut l'écraser.
4. Session ouverte sur le projet (`ListAgents`) : lui décrire l'effet exact et attendre « validé » ou
   « refusé » (règle « Sessions ouvertes avant modification » de `.claude/memory.md`). Si elle attend
   l'accord de l'utilisateur, le lui demander. Jamais de passage en force.
5. Copier, constater l'identité (`cmp`), ne rien commiter dans la cible.
6. Informer la session cible et inscrire une ligne au journal de session du kit. Répondre en une ligne.
