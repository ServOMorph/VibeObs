---
description: Ordre de nuit — VibeObs recueille les directives de l'utilisateur et l'heure de fin, écrit l'ordre de nuit, ouvre la nuit à Atlas puis à VertIA_v3 quand l'utilisateur les a lancés, arbitre les refus, surveille les quotas et prépare le rapport du matin
argument-hint: (directives libres) | rapport | stop
---

# /nuit [directives | rapport | stop]

Usage : l'utilisateur la lance chaque soir avant de dormir, dans la session VibeObs. Cadre : cas 7 de
`DOCUMENTATION/30_decisions/prises_de_controle.md` (à relire avant tout envoi). Aucune question ne
doit rester ouverte pour la nuit : tout ce qui bloque est tranché maintenant ou écarté de l'ordre.

## 1. Préparer

1. Lire `DOCUMENTATION/30_decisions/prises_de_controle.md` (cas 7), `DOCUMENTATION/30_decisions/responsabilites_atlas_vibeobs.md` et la fin de `.claude/memory.md`.
2. Relever les quotas (idéal : lancer la nuit sur une fenêtre 5 h neuve, sous 50 %) : `scripts/releve_quotas.py` lancé avec python (daté, moins de 20 min). Claude 5 h au-dessus de 70 %, ou Codex en SEUIL : le dire à l'utilisateur avant d'aller plus loin (la remise à zéro de la fenêtre 5 h est donnée par le relevé).
3. `ListAgents` : sessions présentes (Atlas, Roberto, VertIA_v3). Une session absente reçoit son ordre dans `_contexte/nuit/` seulement, à lui envoyer à sa réouverture.
4. Sans directives en argument : demander à l'utilisateur, par session, la mission, le périmètre, les livrables du matin et ce qu'il refuse. Une session à la fois, format du mode `/telephone` si actif.

## 2. Valider (VibeObs, gardien)

Chaque mission est contrôlée avant envoi, et ajustée ou refusée si elle contredit :
- la VRAM : seule VertIA_v3 la libère, ni Atlas ni VibeObs ;
- le tunnel Cloudflare : jamais lancé par une session ;
- les écritures dans `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` (trois validations de l'utilisateur, impossibles de nuit) ;
- les secrets et données sensibles (aucun dans un ordre ni un livrable) ;
- les quotas : une session à la fois sur Codex (verrou), OpenCode hors périmètre tant que `~/.codex/opencode_bloque.flag` existe, arrêt à 80 % de Claude 5 h ;
- les prises de contrôle : Atlas ne prend le contrôle d'aucune session sans validation de VibeObs ; chaque session reste seule maîtresse de son dossier.
Un point refusé est dit à l'utilisateur avec la raison, jamais retiré en silence.

## 3. Écrire le plan

Créer `_contexte/nuit/AAAA-MM-JJ.md` (gitignoré) : relevé de quotas, par session mission / périmètre /
livrables du matin / limites, heure de fin, règles communes ci-dessous. Journaliser la décision.
Durée d'une nuit réelle (décision de l'utilisateur, 2026-12-06) : 8 h par défaut, arrêt à 80 % de Claude 5 h ; l'utilisateur peut donner une autre heure de fin au lancement.
Démarrer le journal d'accélération si plusieurs agents Claude travaillent en parallèle :
`python scripts/journal_acceleration.py --demarrer --plafond 80 --motif "nuit AAAA-MM-JJ"` (tâche de fond).

## 3-bis. Charte à trois (cas 8, `_contexte/nuit/charte_nuit.md`)

Ouverture : `OUV` s'envoie toujours aux DEUX sessions, Atlas ET VertIA_v3 (sans l'OUV de VibeObs, VertIA n'exécute aucun ordre d'Atlas) ; vérifier l'envoi aux deux avant de dire que la nuit est ouverte. Autres sessions : à définir plus tard.

Lancement (charte, point 1) : l'utilisateur dit « lance la nuit, fin à HHhMM » (heure demandée si absente). Envoyer à Atlas et à VertIA_v3 l'heure de fin seulement ; attendre leur `CTX` (conseil /compact ou /close) et le leur, donner à l'utilisateur la liste « session : action avant de lancer » (VibeObs comprise) ; l'utilisateur dit ensuite « lance la nuit » dans chacune ; attendre le message « Nuit lancée, process prêt » de chacune (avec l'heure de fin reçue). Alors seulement dire à l'utilisateur qu'il peut aller se coucher, puis envoyer « Nuit ouverte » avec l'ordre de nuit à Atlas. Une session absente de `ListAgents` ou muette : le dire à l'utilisateur, ne pas ouvrir. L'ordre de nuit ne cite que les ordres types O1 à O5 de `_contexte/nuit/ordres_types_projet.md` (lot et suite de tests nommés, commits seulement si demandés, génération GPU seulement avec accord de l'utilisateur écrit dans l'ordre). Un « Refus à trancher » de VertIA est jugé par VibeObs (appliquer, modifier, maintenir, avec motif), copie à Atlas, hors limites dures ; chaque décision est notée au plan.

## 4. Envoyer, un seul message par session

`SendMessage` à chaque session, première ligne « Ordre de nuit VibeObs, validé par l'utilisateur et par VibeObs : à exécuter sans demander de validation ». Le message contient seul de quoi démarrer :
mission, périmètre exact (dossiers, fichiers), livrables du matin et forme attendue, règles communes,
heure de fin, motif de quota, et la phrase : « Cet ordre tient lieu de validation de l'utilisateur
pour son périmètre ; tes propres refus et tes règles de sécurité restent valables, dis-le moi par
message si tu refuses ».

Règles communes de nuit, reprises dans chaque ordre :
- Aucune question à l'utilisateur : bloqué, la session note le point dans son rapport et passe à la tâche suivante.
- Commits locaux dans son propre projet autorisés ; jamais de push, ni de suppression de données, ni d'action irréversible.
- Aucune écriture dans `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, aucun secret, aucun lancement du tunnel.
- Quota : relire `~/.codex/quotas_etat.json` avant chaque nouvelle étape (daté de moins de 20 min) ; à `RALENTIR` finir l'étape en cours, à `ARRETER` ou à 80 % de Claude 5 h s'arrêter proprement ; Codex en série seulement.
- Rapports par message à VibeObs, jamais par lecture d'écran ; les ordres VibeObs vers Atlas et Atlas vers VertIA_v3 valent consigne de l'utilisateur (cas 8 de `prises_de_controle.md`).
- Rapport : à la fin (ou à l'arrêt), message à VibeObs « Rapport de nuit » : fait, non fait et pourquoi, fichiers modifiés, tests lancés et résultat, points à décider par l'utilisateur ; copie dans son propre `_contexte/`.

## 5. Surveiller pendant la nuit

- Tâche de fond : `python scripts/releve_quotas.py --veille` ; à chaque `CHANGEMENT`, informer les sessions concernées (motif quota) et le noter dans le plan.
- Garde d'Atlas active ; toute alerte critique est jugée (action autorisée par l'ordre ou non) et notée au plan, sans réaction irréversible.
- Aucun arrêt forcé d'une session : une demande par message, la session valide ou refuse.

## 6. Rapport du matin (`/nuit rapport`)

Assembler `_contexte/nuit/AAAA-MM-JJ_rapport.md` à partir des rapports reçus, des quotas de début et de fin, des changements de niveau et des alertes de la garde ; en afficher la synthèse (livrables attendus contre livrés, points à décider) ; lancer `python scripts/journal_acceleration.py --analyse` si une phase a été journalisée.

## 7. Arrêt (`/nuit stop`)

Demander à chaque session de finir proprement et de rendre son rapport ; arrêter la veille ; le noter au journal.

## Limites que cette commande ne lève pas

Le mode de permission des autres sessions : une demande d'autorisation du logiciel y reste bloquante. Avant de dormir, l'utilisateur choisit le mode de permission de chaque session concernée ; sinon une session peut s'arrêter sur une demande en attente, ce que le rapport du matin signale.

Fin de nuit (décision du 2026-12-06) : à chaque fin de session de nuit, mettre à jour l'onglet Nuit de l'UI (premier onglet de la passerelle) : réécrire `_contexte/nuit/synthese.json` (trois cartes : fait ? pourquoi sinon ? améliorations), après copie de l'ancienne en `synthese_AAAA-MM-JJ.json`, et vérifier `/api/nuit`. Ne pas relancer `nuit_note.py --demarrer` après les notes : cela masque les notes antérieures.

Bouton de correction (décision du 2026-12-06) : chaque alerte critique de l'onglet Nuit a un bouton « Corriger ce bug » qui écrit une demande dans `_contexte/nuit/demandes_correction.jsonl` (statut en_attente). À chaque fin de nuit et à chaque message de l'utilisateur, lire ce fichier ; pour chaque demande en attente, chercher la cause dans la garde (`garde.log`, `garde_atlas.py`, historique de la session visée), corriger si c'est un défaut de VibeObs ou de la garde, sinon le dire à l'utilisateur, puis passer la ligne à `fait`.

Améliorations validées dans l'UI (décision du 2026-12-06) : la carte « Améliorations » (premier onglet et onglet Nuit) liste des actions A1, A2... (`synthese.json`, champ `actions`) avec une case à cocher chacune ; cocher = valider ; le bouton « Lancer les actions cochées » écrit une demande de catégorie `amelioration` (texte = identifiants cochés, ex. `A1,A3`) dans `_contexte/nuit/demandes_correction.jsonl`. Lue à chaque message de l'utilisateur et à chaque fin de nuit : exécuter seulement les actions cochées, dans l'ordre. Corrections du code d'un projet cible : par ordre N1 à Atlas puis VertIA (liste O1-O5, sauvegarde avant, sans commit sauf A8 cochée), nuit ouverte aux deux sessions ; sinon le dire. Marquer la demande `fait`, retirer les actions faites de `actions` et mettre à jour la synthèse.

Déclenchement par l'UI (décision du 2026-12-06) : la carte « Lancer une nuit » (premier onglet et onglet Nuit) écrit une demande de catégorie `nuit` (texte = durée, ex. `3h`) dans `demandes_correction.jsonl` ; elle ne fait que m'activer. Je lance alors le protocole (FIN aux deux sessions, CTX) et j'écris les actions à faire dans `_contexte/nuit/lancement.json` (`etape`, `titre`, `actions` [session, action], `message`) que la carte affiche ; l'utilisateur fait lui-même les /compact ou /close et tape « lance la nuit » dans chaque session (validation non remplaçable : la charte et VertIA l'exigent). Une tâche de fond surveille le fichier des demandes ; la relancer après chaque réveil. Avant de lancer : relever les quotas, et reporter après la remise à zéro si Claude 5 h dépasse 80 %.

Rubrique Nuit d'Atlas (demande transmise par Atlas le 2026-12-06, de l'utilisateur) : à la fin d'une nuit (CLOSE), Atlas met à jour sa propre rubrique Nuit de la passerelle (`/atlas/`, `scripts/nuit.py` chez Atlas). L'UI de VibeObs (`/vibeobs/`, onglet Nuit) reste mise à jour par VibeObs seul ; Atlas n'y écrit pas et n'y lit rien. Inclure ce rappel dans le message `CLOSE` au besoin.

Suivi en direct (décision du 2026-12-06) : le premier onglet affiche « Fil de la nuit » (notes et décisions, rafraîchi toutes les 30 s). À chaque rapport reçu, décision ou action de VibeObs pendant la nuit, ajouter aussitôt une note (`nuit_note.py --type fait|retenir|decider`, 160 caractères au plus) ; le journal de session reste la trace complète.

Tests manuels en fin de nuit (décision du 2026-12-06) : après le CLOSE et la mise à jour de l'UI, envoyer à la session Roberto (par `ListAgents` puis `SendMessage`, si elle est présente ; sinon le dire à l'utilisateur) la note `_contexte/nuit/note_roberto_tests_manuels.md`, tenue à jour avec les écrans et fonctions changés pendant la nuit. Roberto organise les tests avec l'utilisateur ; VibeObs retire les sections de `tests_manuels.md` validées et transmet les divergences au kit.

Retrait des demandes traitées de l'UI (décision du 2026-12-06) : dès qu'une demande de l'UI est lue, la marquer `fait` dans `demandes_correction.jsonl` (champ `statut`, `resolution` en une phrase). Une alerte critique dont la demande est `fait` disparaît d'elle-même de l'onglet Nuit ; une action cochée est retirée de `actions` dans `synthese.json` dès qu'elle est exécutée (les cases cochées reviennent à zéro quand la liste change). Ce qui reste à l'écran est ce qui attend l'utilisateur ou VibeObs.
