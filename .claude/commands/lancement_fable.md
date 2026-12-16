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
3. Critères de réussite. Si un critère dépend d'un tiers (personne, machine), demander qui, quand et sur quelle machine ; le prompt distingue « critère constaté » de « critère préparé, contrôle manuel à faire ».
4. Périmètre de fichiers (ce qui peut être lu, ce qui peut être modifié).
5. Interdits.
6. Ce qui compte le plus.
7. Outils, comptes et connexions dont la tâche dépend (moteur, navigateur connecté, autre agent, modèle nommé). Pour chacun : qui l'installe ou le connecte, et qui le vérifie.
8. Délégation : Fable peut-il confier du travail à d'autres agents ou services, lesquels, avec quels plafonds de quota. Sans réponse : aucune délégation.
9. Absence : si le prompt prévoit des questions en cours de route et que l'utilisateur n'est plus là pour y répondre, Fable s'arrête-t-il ou continue-t-il. Sans réponse : il s'arrête et attend.
10. Fin de mission : que fait Fable quand le livrable passe ses contrôles automatiques mais que le critère de réussite attend un humain. L'utilisateur fournit une liste ordonnée de travaux de repli. Sans réponse : Fable s'arrête et le dit.
11. Disponibilité : créneau pendant lequel l'utilisateur répond. Toutes les étapes de questions du prompt sont placées dans ce créneau ; sinon elles sont regroupées au début.

Avant de rédiger le prompt, essayer réellement chaque outil du point 7 par un appel minimal, sans achat, sans publication et sans écriture hors de la zone de travail : modèle appelable avec le binaire qui sera utilisé, niveau d'effort existant pour ce modèle, modèle présent dans `modeles_autorises` de la politique de délégation, navigateur connecté au bon compte. Le prompt ne cite que des outils dont l'essai a réussi ; un outil en échec est signalé à l'utilisateur, qui tranche avant la rédaction. Un modèle absent de `modeles_autorises` est signalé avant la rédaction : l'utilisateur tranche (autoriser ce modèle lui-même dans la politique, ou en choisir un autre). La commande ne modifie jamais la politique de délégation.

Puis rédiger un prompt autonome (compréhensible sans cette conversation) qui reprend ces onze points, les clauses des points 2, 3 et 5 ci-dessous, et l'exigence de signaler tout écart plutôt que de le combler par une hypothèse. Le prompt contient aussi ces cinq clauses :

- avant tout autre travail, Fable teste chaque outil du point 7 par un essai réel et minimal, puis rend compte du résultat ; un outil qui échoue arrête la mission jusqu'à la décision de l'utilisateur ;
- tout changement d'outil ou de technologie par rapport au prompt (moteur, modèle, source d'assets) demande l'accord de l'utilisateur avant d'être appliqué ;
- si Fable continue en l'absence de l'utilisateur (point 9), chaque choix qu'il fait à sa place est consigné dans une liste « à valider », jamais présenté comme acquis.
- Fable ne lance la clôture que si la liste de travaux de repli (point 10) est épuisée ou si la réserve de quota est atteinte ; tant que l'écart de quota dépasse la réserve et qu'un travail de repli reste faisable, il continue ; il écrit laquelle des deux raisons déclenche la clôture ;
- à la clôture, le journal de session n'est vidé qu'après constat que le commit a abouti.

Les chemins cités dans le prompt sont absolus. Le présenter à l'utilisateur. Ne rien lancer avant son accord explicite sur le texte exact ; toute correction redemande un accord.

### 2. Compte rendu de fin de travail (clause du prompt)

Exiger de Fable, en fin de travail, un compte rendu : ce qui est fait, ce qui n'a pas pu être fait et pourquoi, les écarts avec la demande, et comment améliorer le processus. Pour chaque élément fait, le compte rendu dit s'il a été vérifié et par quel moyen (commande lancée, résultat observé), ou s'il ne l'a pas été. Un critère de réussite que Fable ne peut pas constater lui-même est annoncé comme non constaté, avec le contrôle manuel qui reste à faire.

### 3. Auto-amélioration de cette commande (clause du prompt)

Exiger de Fable, en fin de travail, qu'il analyse `.claude/commands/lancement_fable.md` et l'améliore. Conditions impératives :

- archiver l'ancienne version dans `_archives/` avant tout écrasement ;
- lister dans le compte rendu chacune des modifications faites ;
- aucun changement ne doit élargir les droits de cette commande (outils, dossiers, actions) ni affaiblir une règle de sécurité ; en cas de doute, ne pas modifier et le signaler dans le compte rendu ;
- aucune modification de `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, des réglages, hooks ou permissions.

### 4. Surveillance des quotas

Les quotas sont gérés par **Tableau de bord** (décision de l'utilisateur du 2026-12-16). La session qui lance Fable ne relève aucun quota elle-même : ni `releve_quotas.py`, ni `claude /usage`, ni veille locale.

- Démarrage du suivi, avant de lancer Fable : **l'utilisateur lance lui-même la requête**. La session ne lit jamais le jeton (`jeton.txt`), ne le demande pas et n'appelle aucune route non-GET du tableau de bord. Lui donner la commande PowerShell ci-dessous ; il confirme ensuite à l'écran (120 s au plus, donc devant le PC).

  ```powershell
  Invoke-RestMethod -Method Post -Uri http://127.0.0.1:4000/api/pilotage/mission/demarrer -ContentType 'application/json' -Body '{}' -Headers @{'X-TableauDeBord'=(Get-Content "$env:LOCALAPPDATA\TableauDeBord\jeton.txt" -Raw).Trim()}
  ```

  Constater ensuite par `GET http://127.0.0.1:4000/api/pilotage/mission` que `enCours` vaut `true`. Sinon (refus, serveur injoignable) : ne pas lancer Fable. Mission déjà en cours avant la commande : le dire à l'utilisateur, qui tranche. Arrêt à la fin : donner à l'utilisateur la même commande avec `/mission/arreter`.
- Mesures : lire `GET http://127.0.0.1:4000/api/pilotage/etat` (ou `D:\Consignes\tableaudebord\pilotage\etat.json`), champ `mesures` : `releve`, `fable` (jauge), `blanc` (repère), `ecart` (repère - jauge, en points). Lecture toutes les 3 minutes ; ne rien écrire dans ce fichier.
- Avant le lancement : faire fixer par l'utilisateur la réserve, en points, qui correspond à un lot utile ; ne jamais la deviner. L'écrire dans le prompt validé.
- Arrêt propre : dès que l'écart est inférieur ou égal à la réserve, demander à Fable de finir l'étape en cours sans en commencer une autre, puis de rendre le compte rendu (point 2).
- Relevés transmis : à chaque mesure nouvelle, la session envoie à Fable, par message inter-sessions, une ligne « relevé HH:MM (heure de la mesure), jauge X %, repère Y %, écart Z points » et constate que l'envoi a abouti ; un échec d'envoi est signalé à l'utilisateur. Fable ne lit aucun fichier de relevé. Un relevé de plus de 10 minutes est périmé : Fable n'en tient pas compte, ne commence aucune nouvelle étape et attend un relevé frais. S'il ne reçoit aucun relevé pendant la mission, il l'écrit dans le compte rendu.
- Autres quotas : niveau par service dans `~/.codex/etat_rythme.json` (écrit par Tableau de bord, valable 20 minutes ; périmé = `RESERVE`). Si le point 8 fixe un plafond pour un autre service, le prompt donne le plafond et ce fichier comme mesure à consulter avant chaque appel.

### 5. Arrêt

Sur le message « stop ma poule » (utilisateur ou consigne) : arrêt immédiat de Fable et de cette procédure, aucune nouvelle action, aucun message de suite hormis la confirmation de l'arrêt.
