# VibeObs — Persistance de contexte pour le vibecoding avec Claude Code

Kit de protocole pour travailler avec Claude Code sur des projets qui s'étalent dans le temps.

Stack : **Claude Code** (agent IA), **Markdown** (fichiers de contexte), **Python** (lanceur Ollama en stdlib pur), **Ollama** (délégation locale optionnelle). Zéro infrastructure, zéro dépendance Python — uniquement la bibliothèque standard.

Résout le problème structurel du vibecoding : **le contexte est perdu à chaque nouvelle conversation**. Sans protocole, chaque session repart de zéro, les décisions prises ne sont pas tracées, et l'IA ne sait pas où en est le projet.

État actuel : v9.7. `/close` demande un accord avant de pousser ; centre d'alertes écrit, non activé. Agents lancés et suivis par `/delegue_agents`, maintenance continue des favoris OrguIA (`scripts/maintenance_continue.py`), veille RAM (`scripts/veille_ram.py`). Sous-agents Codex et OpenCode en boucle (`scripts/boucle_delegation.py`, `/stop`), détecteur de sécurité planifié. Quotas gérés par Tableau de bord, interface locale derrière la passerelle (`run_ui.py`), nuit contrôlée entre sessions (`/nuit`), revue de code hebdomadaire par Antigravity (`scripts/revue_agy.py`).

## Ce que ça fait

- `/start [zone] [--complet]` — charge le contexte du projet au démarrage de session (zone implicite si absent) ; affiche la prochaine étape et des compteurs, `--complet` pour tout `signals.md`
- `/close [zone]` — sauvegarde l'état, met à jour les fichiers de contexte, committe (zone implicite si absent)
- `/init_projet` — initialise le protocole dans un nouveau projet en quelques questions
- `/create_projet <nom_projet>` — crée un projet vierge : dossier sous `PROJETS_PARENT_DIR` (défini dans `.env`), Git local ou dépôt GitHub public/privé via `gh`, puis enchaîne `/init_projet` et propose les templates installables ; kit uniquement, s'exécute toujours depuis le kit
- `/update` — met à jour les fichiers de protocole dans un projet déjà initialisé, sans toucher aux données projet
- `/create_memory [alias_zone] [contenu]` — ajoute une entrée dans la mémoire projet persistante (`.claude/memory.md`) ou, si un alias de zone est reconnu, dans la mémoire de cette zone (`<dossier_zone>/_contexte/memory.md`, chargée par `/start`)
- `/create_agent <chemin_projet_cible> <dossier> [rôle]` — crée un agent (zone à rôle : charte `agent_role.md` + `_contexte/` propre, pilotable par `/start`/`/close`) dans un projet cible ; s'exécute toujours depuis le kit, n'est jamais copiée dans les projets cibles
- `/insert_template <chemin_projet_cible> <nom_template> [dossier_destination]` — insère un template (`templates/<nom>/`) dans un projet cible, résout les placeholders génériques (`{{NOM_PROJET}}`/`{{ALIAS_PROJET}}`/`{{DATE}}`) et ne jamais écraser un fichier déjà présent ; s'exécute toujours depuis le kit, jamais copiée dans les projets cibles
- `/init_intercom <chemin_projet_cible>` — installe la messagerie locale append-only Intercom dans un projet déjà initialisé ; kit uniquement
- `/intercom_inbox` — lit la boîte Intercom ; disponible dans le kit et copiée par `/init_intercom` dans le projet cible
- `/intercom_listen` — surveille la boîte Intercom dans un terminal persistant ; disponible dans le kit et copiée par `/init_intercom` dans le projet cible
- `/cherche_meilleure_action [décision]` — commande d'aide à la décision (kit uniquement) : analyse le contexte réel de la zone, évalue les options selon des critères explicites, recommande une action et demande confirmation ; à invoquer quand on ne sait pas quoi faire ensuite
- `/doc_sync` — synchronise toute la documentation du kit (commandes, templates, structure) après une modification
- `/telephone [off]` — mode téléphone : réponses de 6 lignes au plus, un choix numéroté à la fois avec la proposition en avant, chaque demande rangée dans le planning actif ; les corrections de format alimentent l'évolution du mode (copiée par défaut dans tout projet créé par `/init_projet` ou `/create_projet` et réalignée par `/update`)
- `/maintenance` — maintenance d'un projet : contrôles mécaniques, fichiers et Git, nettoyage de la racine, documentation et contexte, code et tests, sécurité, analyse pour refacto ; rapport par lots, suppression par quarantaine seulement après validation, journal `_contexte/maintenance_historique.md`, puis proposition d'améliorer la commande à partir des frictions rencontrées (socle générique et bloc « Spécificités projet »)
- `/cherche_fonction <description>` — recherche une fonctionnalité déjà codée dans d'anciens projets à partir d'une description ; les dossiers cibles sont toujours redemandés à chaque appel (kit uniquement)
- `/delegation [projet]` — active la délégation à Codex, OpenCode et Ollama comme sous-agents (template `delegation`), avec routage par type de tâche et journal `_codex/journal_delegation.md` pour mesurer l'économie de tokens Claude ; OpenCode ignoré tant que son drapeau de blocage existe (kit uniquement)
- `/nuit [directives|rapport|stop]` — nuit, rôle contrôleur : départ donné aux sessions préparées, conformité des actions contrôlée sans lire les données, quotas et rapport du matin ; modèle par rôle dans `templates/nuit/` (kit uniquement)
- `/battement` — lit l'état des quotas écrit par Tableau de bord (qui les gère) et demande aux sessions de ralentir, de faire une pause ou de reprendre ; kit uniquement, jamais copiée dans les projets cibles
- `/delegue_agents [lancer|suivi|clore]` — lance des agents (sessions, sous-agents, Codex, OpenCode, Ollama), les inscrit au registre et les relance jusqu'au bilan ; organigramme dans l'interface (kit uniquement)
- `/stop [codex|veille|lever codex|lever veille]` — affiche, pose ou lève les verrous Codex et veille ; kit uniquement, jamais copiée dans les projets cibles
- `/relais_telephone [stop]` — relais téléphone : démarre si besoin le pont `com_telephone` de Roberto, met VibeObs à l'écoute de son onglet et transmet mot pour mot aux sessions les réponses dictées par l'utilisateur (kit uniquement, lancement manuel)
- `/lancement_fable [sujet]` — formule le prompt d'une mission Fable avec l'utilisateur (onze questions, essai réel des outils, réserve de quota), puis cadre la surveillance du quota, le compte rendu et l'auto-amélioration de la commande (kit uniquement)
- `/poser_commande <commande> <projet>` — copie une commande du kit dans un projet, avec l'accord de sa session (kit uniquement)
- `/audit_commandes [tout|recoupe]` — audit en lecture seule des commandes du kit par lots délégués à Codex, constats recoupés avant présentation (kit uniquement)
- `/echange_sessions <session> <objet>` — échange cadré avec une autre session, puis analyse automatique et règles apprises (kit uniquement)
- `/transfert_competence` — transfère une compétence de VibeObs vers un autre projet, sans coupure de service, un accord par phase (kit uniquement)
- `CLAUDE.md` — règles permanentes appliquées à toutes les conversations
- `AGENTS.md` / `GEMINI.md` (optionnels, sur confirmation) — équivalents `CLAUDE.md` pour les agents non-Claude (Codex, ChatGPT, Gemini...)
- Base de connaissances `DOCUMENTATION/` (optionnelle, via agent dédié créé par `/create_agent`) — documentation métier du projet en `.md`, consultée par tous les agents (`INDEX.md` catalogue + progressive disclosure)
- Support multi-zones (plusieurs sous-projets dans un même repo)
- Intégration Ollama pour les tâches répétitives sans envoyer de données en cloud

## Démarrage rapide

### 1. Cloner ce repo

```bash
git clone https://github.com/ServOMorph/VibeObs.git
```

### 2. Ouvrir ce kit dans Claude Code

Dans Claude Code, ouvrir le dossier du kit (VibeObs).

### 3. Lancer l'initialisation

```
/init_projet <chemin vers le projet à initialiser>
```

Claude pose les questions d'initialisation (alias proposé par défaut avec le nom du projet, objectif, git, zone, données sensibles et fichiers d'instructions ; sans git, une question complémentaire propose un backup miroir Google Drive à chaque `/close`), puis demande si un agent seul ou une équipe doit être créé. La racine du projet cible est l'argument fourni — non demandée. L'agent ou l'équipe est créé dans la même exécution après l'initialisation, sur confirmation du plan interprété.

### 4. Démarrer

```
/start <alias>
```

## Structure du kit

```
VibeObs/
├── README.md                             # ce fichier
├── Protocole_start_close_context.md      # documentation complète
├── CHANGELOG.md                          # historique des versions
├── llms.txt                              # description du dépôt pour agents IA tiers
├── LICENSE                               # MIT
├── DEPLOYMENTS.md                        # registre des projets initialisés (ignoré par git)
├── AGENTS_REGISTRY.md                    # registre des agents créés (ignoré par git)
├── roadmap_*.md                          # chantiers multi-phases en cours (kit lui-même)
├── pilotage.md                           # demandes en cours et règles de l'orchestrateur
├── note_conception_*.md                  # notes de conception non encore tranchées
│
├── .claude/                              # instance du protocole appliquée au kit lui-même
│   ├── CLAUDE.md                         # règles permanentes
│   └── commands/                         # /start /close /update /init_projet /create_memory /telephone
│       │                                 #   + kit uniquement : /create_agent
│       └───────────────────────────────  #                     /cherche_meilleure_action /doc_sync
│                                          #                     /cherche_fonction /delegation /relais_telephone /nuit /lancement_fable
├── _contexte/                            # contexte du kit (contexte, signals, archive_decisions)
├── scripts/
│   ├── backup_file.py                    # sauvegarde horodatée d'un fichier vers Google Drive (rclone)
│   ├── deploy_create_memory.py           # déploiement massif d'un fichier sur les projets de DEPLOYMENTS.md
│   ├── compact_euros.py                  # équivalent API indicatif, en euros, des tokens libérés par /compact
│   ├── garde_vram.py                     # hook PreToolUse : commande GPU bloquée sans jeton VRAM (VertIA_v3)
│   ├── alerte_compact.py                 # hook UserPromptSubmit : alerte /compact au-delà de 600 000 tokens
│   ├── hook_precompact.py                # hook PreCompact : trace le compactage dans le journal de session
│   ├── console_distante.py               # lire une console et envoyer des touches à distance
│   ├── veille_limite.py                  # quotas Claude : niveaux de rythme et d'arrêt (+ test_veille_limite.py)
│   ├── veille_opencode.py                # quota OpenCode Go : relevé et alerte (+ test_veille_opencode.py)
│   ├── releve_quotas.py                  # relevé et veille Claude, Codex, OpenCode, Antigravity (+ test_releve_quotas.py)
│   ├── revue_agy.py                      # revue hebdomadaire du code modifié par Antigravity (+ test_revue_agy.py)
│   └── check_kit.py / check_docs.py       # contrôles mécaniques du kit et de la base documentaire
├── dashboard/                            # sources du dashboard « VibeObs Dev » (artifact)
├── tests/                                # suite unittest du lanceur Ollama
├── base_connaissances/                   # audit des projets déployés + journaux de retex /create_agent
├── _archives/                            # roadmaps closes et documents historiques
└── templates/                            # patron copié dans les projets cibles par /init_projet
    ├── .claude/
    │   ├── CLAUDE.md                     # règles pour l'IA
    │   ├── zones.md                      # table alias → dossiers réels
    │   └── commands/
    │       ├── init_projet.md            # commande /init_projet
    │       ├── start.md                  # commande /start
    │       ├── close.md                  # commande /close
    │       ├── update.md                 # commande /update
    │       ├── create_memory.md          # commande /create_memory
    │       └── telephone.md              # commande /telephone (copiée par défaut)
    ├── _contexte/
    │   ├── contexte.md                   # contexte stable du projet
    │   └── signals.md                    # actions ouvertes, blocages, dernière session
    ├── ollama_call.py                    # délégation vers modèle local
    ├── nuit/                             # modèle de commande /nuit par rôle
    ├── rclone_backup/                    # template de backup miroir Google Drive via rclone
    ├── delegation/                       # template de délégation de tâches à Codex et OpenCode (lanceurs, préambule, brief, installateur)
    ├── ollama/                           # template d'usage d'Ollama local : lanceur ollama_call.py et section de consignes pour le CLAUDE.md
    ├── agent_role_TEMPLATE.md            # template de charte pour /create_agent
    ├── roadmap_TEMPLATE.md               # template pour chantiers multi-phases
    ├── documentation/                    # base DOCUMENTATION indexée (INDEX, glossaire, règles, journal, check_docs.py), tenue par /close
    ├── roadmap_dynamique/                # liste de tâches vivante (boîte d'entrée, une tâche en cours, archive), règle « Roadmap dynamique » de CLAUDE.md
    ├── on_start_TEMPLATE.md              # contrat des sections du hook de zone _contexte/on_start.md
    ├── on_close_TEMPLATE.md              # contrat des sections du hook de zone _contexte/on_close.md
    ├── AGENTS.md                         # équivalent CLAUDE.md pour agents non-Claude (Codex, ChatGPT...), sur confirmation
    └── GEMINI.md                         # équivalent CLAUDE.md spécifique à Gemini, sur confirmation
    ├── control_PC/                       # template local de contrôle visuel, macros et workflows par application
    ├── netlify/                          # déploiement Netlify : CLI, API REST générique et CI Git
    ├── overlay/                          # overlay néon plein écran, signal de fin de tâche d'agent
    └── notification/                     # notification systray (icône + bulle Windows), alternative à overlay
```

Les commandes `/create_agent`, `/insert_template`, `/cherche_meilleure_action`
et `/doc_sync` vivent uniquement dans `.claude/commands/` du kit : elles s'exécutent depuis le kit
et ne sont jamais copiées dans les projets cibles, donc absentes de `templates/`.

## Documentation

Lire `Protocole_start_close_context.md` pour le détail complet : stratégie de gestion du contexte, table des modèles recommandés, formats canoniques, intégration Ollama.

L'historique des versions est consigné dans `CHANGELOG.md`.

## Prérequis

- [Claude Code](https://claude.ai/code)
- Git
- (Optionnel) [Ollama](https://ollama.com) + `python`/`python3` pour la délégation locale

## Dépendances

**Aucune dépendance externe Python.** Le lanceur Ollama utilise uniquement la bibliothèque standard (`urllib`, `json`, `os`, `sys`). Aucun `requirements.txt` nécessaire. Seule exception : `MAINTENANCE/scripts/lancer_sur_bureau.py` (placement de fenêtres sur un bureau virtuel Windows) exige `pyvda`, installé dans un venv hors dépôt.

## État actuel

Kit **v9.7** (2026-12-17) : accord avant push au `/close`, relais téléphone limité, centre d'alertes. Avant (v9.6) : retex de `/create_agent`. Avant (v9.5) : quotas gérés par Tableau de bord (`/lancement_fable`, `/battement`, `/nuit` lisent ses états ; les scripts du kit restent à repointer). Avant (v9.4) : template `documentation` et `/close` qui tient la base sans zone dédiée ; commandes `/audit_commandes`, `/echange_sessions` et `/transfert_competence` ; corrections de l'audit des commandes. Avant (v9.3) : `maintenance`, `roadmap_dynamique` et `delegation` installés d'office à la création de projet et par `/update` ; nouvelle commande `/lancement_fable`. Avant (v9.2, 2026-12-14) : restauration des fenêtres après redémarrage (`scripts/environnement_fenetres.py`), quota Fable lu par la veille. Avant : template `discord_com` et `/init_discord_mode` retirés (v9.1) ; `/create_com_agents` et `/create_parallel_team` retirés, optimisation RAM au lancement de la veille (v9.0) ; `/delegue_agents`, maintenance continue, veille RAM, interface Suivi et Nuit (v8.12).

## Vérifier le lanceur Ollama

La suite est dans `tests/test_ollama_call.py`.

```powershell
python -m unittest discover -s tests -v
$env:OLLAMA_LIVE_TEST = "1"
python -m unittest tests.test_ollama_call.OllamaCallTests.test_live_ollama_returns_a_response -v
```

Le second test appelle réellement Ollama ; il reste désactivé par défaut.

## Licence

MIT — voir [LICENSE](LICENSE).
