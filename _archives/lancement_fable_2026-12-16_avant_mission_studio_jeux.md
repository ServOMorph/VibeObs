---
description: Aide à formuler le prompt d'une tâche pour Fable, le valide avec l'utilisateur, puis cadre le lancement, le compte rendu et l'auto-amélioration
argument-hint: "[sujet de la tâche]"
---

# /lancement_fable

## Objectif

Produire un prompt autonome, validé par l'utilisateur, qui amène Fable à respecter la demande et à livrer au plus près de l'attente. Cadrer aussi la surveillance, le compte rendu final et l'amélioration de cette commande.

## Procédure

### 1. Formuler le prompt

Poser des questions courtes, une à la fois, en attendant chaque réponse. Argument fourni : l'utiliser comme point de départ de la première question. Ordre :

1. Objectif.
2. Livrable attendu.
3. Critères de réussite.
4. Périmètre de fichiers (ce qui peut être lu, ce qui peut être modifié).
5. Interdits.
6. Ce qui compte le plus.

Puis rédiger un prompt autonome (compréhensible sans cette conversation) qui reprend ces six points, les clauses des points 2, 3 et 5 ci-dessous, et l'exigence de signaler tout écart plutôt que de le combler par une hypothèse. Le présenter à l'utilisateur. Ne rien lancer avant son accord explicite sur le texte exact ; toute correction redemande un accord.

### 2. Compte rendu de fin de travail (clause du prompt)

Exiger de Fable, en fin de travail, un compte rendu : ce qui est fait, ce qui n'a pas pu être fait et pourquoi, les écarts avec la demande, et comment améliorer le processus.

### 3. Auto-amélioration de cette commande (clause du prompt)

Exiger de Fable, en fin de travail, qu'il analyse `.claude/commands/lancement_fable.md` et l'améliore. Conditions impératives :

- archiver l'ancienne version dans `_archives/` avant tout écrasement ;
- lister dans le compte rendu chacune des modifications faites ;
- aucun changement ne doit élargir les droits de cette commande (outils, dossiers, actions) ni affaiblir une règle de sécurité ; en cas de doute, ne pas modifier et le signaler dans le compte rendu ;
- aucune modification de `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, des réglages, hooks ou permissions.

### 4. Surveillance des quotas

Mécanisme de la mission « Fable sous quota » du 14/12, repris tel quel (calcul : fonction `quotaRythme` de `D:\ServOMorph\TableauDeBord\src\components\dashboard\quotas-rythme.js`, lecture seule) :

- Jauge : consommation Fable de la semaine (%), lue par `python scripts/releve_quotas.py` (ligne `claude`, champ `fable` et sa remise à zéro).
- Repère : `prévu = (7 - (remise - maintenant) / 1 jour) × 100 / 7`, part de la semaine écoulée.
- Écart = repère - jauge, en points. La session qui a lancé Fable relève et calcule toutes les 3 minutes (cadence des mesures du 14/12), du lancement à la fin.
- Avant le lancement : faire fixer par l'utilisateur la réserve, en points, qui correspond à un lot utile ; ne jamais la deviner. L'écrire dans le prompt validé.
- Arrêt propre : dès que l'écart est inférieur ou égal à la réserve, demander à Fable de finir l'étape en cours sans en commencer une autre, puis de rendre le compte rendu (point 2).
- Affichage : la page Pilotage du tableau de bord lit `D:\Consignes\tableaudebord\pilotage\etat.json` (champs `fable` et `mesures` : `releve`, `fable`, `blanc`, `ecart`). Cette commande n'écrit ni dans le tableau de bord ni dans ce fichier.

### 5. Arrêt

Sur le message « stop ma poule » (utilisateur ou consigne) : arrêt immédiat de Fable et de cette procédure, aucune nouvelle action, aucun message de suite hormis la confirmation de l'arrêt.
