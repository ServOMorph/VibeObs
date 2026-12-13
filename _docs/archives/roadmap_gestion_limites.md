# Roadmap — Gestion des limites et de la délégation Codex

Créée le 2026-11-29. Validée par l'utilisateur au téléphone.

## Décisions actées

- VibeObs gère les arrêts et reprises de sessions selon l'abonnement ; il ne relaie pas les demandes des sessions.
- Les demandes de délégation à Codex sont tranchées par le script `run_codex.ps1` ; VibeObs seulement pour les exceptions.
- Les règles ne changent que sur ordre de l'utilisateur ; aucune limite n'est franchie sans son autorisation.
- Seuils Claude initiaux (remplacés ci-dessous) : 5 h 80 / 90 %, semaine 85 / 95 % ; reprise après remise à zéro.
- Validé le 2026-11-29 (remplace les seuils Claude ci-dessus, en service dans la veille depuis le 29/11) :
  - 5 h : ralentir 80 %, arrêt demandé 90 %, toutes arrêtées à 95 % ; ensuite VibeObs seule, sur Haiku, en prise de notes.
  - Semaine : ralentir au-delà de 9 points par jour ou à 80 %, arrêt demandé 88 %, toutes arrêtées à 92 % ; ensuite VibeObs seule en prise de notes sur Haiku, arrêt à 98 %.
- Décision du 2026-11-30 21:30 (remplace les seuils Claude hebdomadaires) : la semaine ne freine ni n'arrête
  plus les sessions (limite atteinte : abonnement supérieur, décision possible à partir du 01/12 14 h) ; la
  fenêtre 5 h doit rester en zone stable (80 / 90 / 95 %). Clé `semaine_ignoree` de la politique centrale.
- Seuils Codex en place (`~/.codex/politique_delegation.json`) : 5 h 50 %, semaine 60 %.
- Chaque phase attend l'accord de l'utilisateur avant de commencer.

## Existant au 2026-11-29

- `scripts/veille_limite.py` : veille Claude toutes les 10 min, verrou `STOP_VEILLE`, liée à la session VibeObs.
- `run_codex.ps1` : refuse au-delà des seuils, drapeau de blocage manuel, un seul appel Codex à la fois. Copies repérées dans 6 projets, dont `creation_llm` différente du kit (recherche limitée à une partie des dossiers).
- Le script lit le quota Codex dans les journaux de sessions, donc le dernier relevé et non la valeur en direct.
- Lecture Codex en direct essayée une fois via `codex app-server`, méthode `account/rateLimits/read`.

## Phase 1 — Règles centrales [FAIT]

Bilan au 2026-11-30 : clé `claude` dans la politique centrale, lue par la veille ; inventaire fait
(`creation_llm` : version antérieure lisant la même politique). Reporté en phase 2 : politique absente
non bloquante pour Codex. Les blocages restent des fichiers distincts.

- Un fichier unique pour les seuils Claude et Codex et les blocages ; `veille_limite.py` le lit.
- Inventaire complet des projets avec délégation ; examen de l'écart de `creation_llm`.
- Tests : lecture des règles, valeur absente ou fichier illisible (comportement bloquant).

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 2 — Quota Codex en direct et journal des demandes [TODO]

Au 2026-11-30 : OpenCode bloqué par drapeau dans les scripts de VibeObs.
Au 2026-12-01 : quota OpenCode Go lu et surveillé (`scripts/veille_opencode.py`, 7 tests) ; sessions toujours
sans appel. Reste : Codex en direct et journal des demandes.

- Le script applique les seuils sur la lecture en direct, avec repli sur les journaux.
- Chaque demande (autorisée, refusée, en attente) est journalisée.
- La veille signale les franchissements Codex sans toucher au blocage manuel de l'utilisateur.
- Demande du 2026-11-29 : OpenCode arrêté (quota épuisé) ; surveillance permanente de son quota, comme pour les autres.
- Question du 2026-11-29 : déléguer aussi à Antigravity (CLI `agy`) ; conditions d'usage et quota à vérifier avant. Réponse du 08/12 : installé, quota suivi, revue hebdomadaire seulement (`roadmap_nuit_chaine.md` phase 7) ; seuils OpenCode passés à 80 / 50 / 50 %.
- Modification du kit puis diffusion aux projets, selon la règle des sessions ouvertes.
- Tests : sous seuil, au seuil, après remise à zéro, lecture en échec.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 3 — Verrous [TODO]

Au 2026-11-30 : veille liée à la session coupée trois fois par manque de mémoire ; lecture à la demande.

- Commandes « stop codex » et « stop veille », reprise sur ordre.
- Hook global contre l'appel direct à Codex hors script : accord de l'utilisateur requis avant écriture dans les réglages.
- Veille indépendante de la session VibeObs : à étudier.
- Tests : chaque verrou posé puis levé ; appel direct refusé.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 4 — Suivi au tableau de bord [TODO]

- Limites Claude et Codex avec date de lecture, demandes de délégation, état des verrous.
- Demande du 2026-11-29 : tableau de bord complet de tout ce qui est en cours, y compris ce que fait VibeObs, compréhensible par l'utilisateur.
- Demande du 2026-11-29 : mettre à jour le tableau de bord régulièrement.
- Demande du 2026-11-29 : haut de page lisible d'un coup d'œil, avec couleurs et boutons.
- Tests : affichage contrôlé avec des données réelles.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 5 — Pilotage du rythme (expérimentation VertIA_v3) [EN COURS]

Demande de l'utilisateur du 2026-11-29 : améliorer au fur et à mesure le contrôle de la
consommation de tokens ; VertIA_v3 doit tourner en permanence pour ne pas perdre de quota.

Au 2026-11-30 soir : arrêt de VertIA_v3 sur consigne de quota exercé et validé par l'utilisateur.
Au 2026-12-01 : VertIA_v3 accompagnée la nuit puis jusqu'à 17:57 avec plafonds 5 h et semaine. Écarts :
inactivité de 01:12 à 06:00 non vue ; plafond 5 h dépassé (70 % pour 65 %) après une demande urgente de
l'utilisateur. Environ 8 points de fenêtre 5 h pour 1 point de semaine.

- VibeObs donne à VertIA_v3 les consignes de rythme (accélérer, ralentir, arrêter), relevés datés.
- Les seuils validés, les validations de l'utilisateur et les permissions restent entiers.
- Vue d'ensemble des développements de toutes les sessions ouvertes.
- Mesures de l'expérimentation, puis template réutilisable pour d'autres sessions.
- Demande du 2026-11-29, mode réserve à 95 % (5 h) : arrêt demandé aux autres sessions dès 90 % pour qu'elles finissent leur travail, toutes arrêtées à 95 %, seule la session VibeObs fonctionne ; VibeObs demande à l'utilisateur de passer sur Haiku et note seulement ses messages, traités à la reprise de l'abonnement.
- Tests : consigne suivie, quota par fenêtre avant remise à zéro, aucun seuil dépassé.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 6 — Suivi et audit des agents (artefact commun avec VertIA_v3) [ABANDONNÉ]

Abandonnée le 2026-12-12 (décision de l'utilisateur, tri de la roadmap dynamique, ex-tâche 13).

Demande de l'utilisateur du 2026-11-29 : VertIA_v3 crée un artefact de suivi des sessions
orchestrateur-agents ; VertIA_v3 et VibeObs le font évoluer ensemble.

- Tous les agents lancés et les délégations (Codex, OpenCode, Ollama, autres modèles).
- Pour chacun : ce qu'il fait, où il en est, accès à son travail, pour un audit complet.
- Tests : un agent réellement lancé apparaît avec son état et son résultat.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 7 — Délégation à des modèles gratuits [TODO]

Demande de l'utilisateur du 2026-11-29 : déléguer des tâches à des services gratuits à petit quota
(Mistral, IA chinoises et autres), gérer leurs quotas, économiser les tokens Claude.

- Recherche comparative : accès, quota, conditions d'usage, données, hébergement.
- Choix par l'utilisateur, puis essai d'un seul service avant d'en ajouter.
- Surveillance des quotas et routage des tâches ; aucun secret envoyé à ces services.
- Tests : une tâche réelle déléguée, résultat contrôlé, quota décompté.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 8 — Nouvelle répartition entre Atlas et VibeObs [TODO]

Demande de l'utilisateur du 2026-11-30 : modifier les responsabilités selon la recommandation de VibeObs.

- Cible : Atlas seul interlocuteur des sessions, consignes de quota comprises ; VibeObs garde
  l'architecture des sessions, le script de quota et ses règles ; l'alerte vient du script, sans
  session surveillante au long contexte.
- Condition de bascule : Atlas répond juste à « où en est VertIA_v3 » sans VibeObs. D'ici là, répartition
  actuelle (veille et consignes chez VibeObs, règle « le quota prime »).
- Non tranché : qui garde le tableau de bord.
- Tests : essai de la question ci-dessus ; un changement de niveau transmis par Atlas à une session,
  sans consigne contraire ni trou de surveillance.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Limite connue

Un arrêt de session Claude reste une demande par message, sans coupure forcée.
