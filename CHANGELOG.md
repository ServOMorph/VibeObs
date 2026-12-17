# Changelog — VibeObs

Toutes les modifications notables du kit sont consignées ici.
Le détail complet par version reste documenté dans `CHANGELOG.md` (ce fichier).

## v9.7 — 2026-12-17

### Ajouté
- Centre d'alertes (`scripts/centre_alertes.py`, `MAINTENANCE/centre_alertes.md`) : registre unique des incidents, non activé.

### Modifié
- `/close` (kit et template) : accord écrit avant `git push`.
- `/telephone` (kit et template) : en mode roberto, une réponse relayée ne vaut jamais accord pour une action sensible ; cas 3 de `prises_de_controle.md` aligné.

## v9.6 — 2026-12-17

### Modifié
- `/create_agent` et `templates/agent_role_TEMPLATE.md` : modèle conseillé (optionnel) et livrables hors du dossier de l'agent.
- `base_connaissances/ameliorations_create_agent.md` : retex de la création des agents `codeur`, `testeur` et `documentation` de studio_jeux.

## v9.5 — 2026-12-16

### Ajouté
- `/poser_commande` : copie d'une commande du kit dans un projet, avec l'accord de sa session.

### Modifié
- `/lancement_fable` : l'utilisateur lance lui-même la requête de démarrage du suivi, aucune session ne lit le jeton.
- `/insert_template` : propose la zone `documentation` après le template `documentation`.
- Quotas gérés par Tableau de bord : `/lancement_fable`, `/battement` et `/nuit` lisent ses états ; le kit ne lance plus de veille. Les scripts de relevé restent jusqu'au retrait (phase 6 du transfert).

## v9.4 — 2026-12-16

### Ajouté
- Template `documentation` (base `DOCUMENTATION/` indexée, `check_docs.py`) ; `/close` étape 7 : sans zone documentation, un document et sa ligne d'`INDEX.md` après confirmation.
- `/audit_commandes`, `/echange_sessions`, `/transfert_competence`.
- `/close` étape 9-ter : améliorations proposées traitées avant le commit.

### Corrigé
- Audit des commandes : renvois d'étapes (`update`, `doc_sync`), droits d'écriture (`close`, `create_agent`, `transfert_competence`), roadmap dynamique (`telephone`), trois validations (`init_intercom`), modèle Codex (`delegation`), ordre des étapes (`start`, `close`), `relais_telephone`, `maintenance`.

## v9.3 — 2026-12-16

### Ajouté
- `/lancement_fable` : formule le prompt d'une mission Fable (onze questions, cinq clauses, essai réel des outils avant la rédaction), cadre la surveillance du quota (relevé transmis à Fable par message, réserve fixée par l'utilisateur, clôture comprise dans la réserve), le compte rendu et l'auto-amélioration de la commande (archive dans `_archives/`).

### Modifié
- `/create_projet` (étape 17) : `maintenance`, `roadmap_dynamique` et `delegation` installés d'office, sans installation immédiate dans les projets existants.
- `/update` : installe ces trois templates s'ils sont absents (`maintenance_retours.md` exclu : `_contexte/` n'est pas touché) ; la délégation passe par `templates/delegation/install.ps1`, qui n'écrase rien.

## v9.2 — 2026-12-14

### Ajouté
- `scripts/environnement_fenetres.py` (enregistrer, restaurer, veille, demarrage, etat) et 11 tests : restauration des fenêtres, de leur bureau virtuel (VirtualDesktopAccessor) et de leur position affichée après redémarrage ; relance des applications absentes hors consoles et lignes de commande sensibles ; raccourci de démarrage local.
- `scripts/veille_limite.py` : lecture du quota Claude Fable et des remises à zéro « day 1 of 7 ».

## v9.1 — 2026-12-13

### Supprimé
- Template `templates/discord_com/` et commande `/init_discord_mode` (décision de l'utilisateur du 2026-12-13) ; branche « Agent Discord » de `/create_agent`, entrée de la liste de `/create_projet`, références de README, `llms.txt`, `protocole_vibecoding.md`, `DEPLOYMENTS.md`, `check_kit.py` et `tests_manuels.md` retirées. Copies déjà installées (Appli_TSA_SDI_TDAH, SérénIATech_dev) et protections associées (`.gitignore`, sondes `check_kit.py`, chemins sensibles de `/maintenance`) conservées.

## v9.0 — 2026-12-13

### Supprimé
- `/create_com_agents` et `/create_parallel_team` (décision de l'utilisateur du 2026-12-12 : développement arrêté), avec `templates/parallel_agents/`, le guide `DOCUMENTATION/20_guides/equipes_paralleles.md` et `tests/test_parallel_team_assets.py` ; références retirées de README, `llms.txt`, `INDEX.md`, `protocole_vibecoding.md`, `/create_projet` et `check_kit.py`.

### Ajouté
- `scripts/optimiser_ram.py` (portage amélioré de TableauDeBord) : vidage de la mémoire de travail des processus de plus de 250 Mo, exclusion de ComfyUI et VertIA par ligne de commande, mode simulation ; 7 tests.
- `scripts/veille_ram.py` : `--optimiser`, `--pause-optim`, `--periode-optim` ; étape 9 de `on_start.md` (optimisation au lancement, toutes les 30 min et sous 20 %).

### Modifié
- `roadmap_dynamique.md` triée : tâches 13 (suivi et audit des agents), 18 et 19 abandonnées ; roadmaps archivées correspondantes marquées ABANDONNÉ ; `roadmap_template_roberto.md` marquée terminée.

## v8.12 — 2026-12-12

### Ajouté
- `/delegue_agents` et `scripts/agents.py` : lancement, registre `_contexte/agents/registre.json`, relance au plus deux fois et suivi des agents au `/start` (étape 7).
- `scripts/maintenance_continue.py` : un tour par jour des favoris OrguIA, contrôles par scripts puis analyse `claude -p` en lecture seule, verrou, reprise, pause à 70 % ; étape 8 de `on_start.md`.
- `scripts/veille_ram.py` : veille RAM, alerte sous 20 % avec les programmes à fermer.

### Modifié
- `run_ui.py` et `ui/index.html` : onglets Suivi et Nuit, `/api/agents`, `/api/ram`, `/api/maintenance`, organigramme des agents.
- `scripts/verrous.py` et `/stop` : cible `maintenance` (`STOP_MAINTENANCE`).

## v8.11 — 2026-12-12

### Ajouté
- `scripts/boucle_delegation.py` : distribue les briefs de `_codex/file/` à Codex et OpenCode (worktrees `auto/<nom>`, verrous, quotas), sans tokens Claude.
- `scripts/detecteur_securite.py`, `scripts/verrous.py` et `/stop` : détecteur sans tokens (planifié 09:00), verrous Codex et veille.
- `scripts/maj_tableau_de_bord.py` et `.opencode/plugins/relais.js` : suivis par le dépôt.

### Modifié
- `run_ui.py` et `ui/` : interface refondue (tuiles dépliables, option `--racine`).
- `templates/nuit/.claude/commands/nuit.md` : une exception aux limites ne vaut que écrite par l'utilisateur dans la session.
- `.claude/commands/maintenance.md` : contrôle pytest avec `--ignore=tests/bench_llm`.
- `scripts/releve_quotas.py`, `scripts/audit_contexte.py`, `_codex/PREAMBULE.md` : quota Codex en direct, seuils par fichier, commande de vérification.

## v8.10 — 2026-12-11

### Ajouté
- `templates/roadmap_dynamique/` : roadmap dynamique (modèle issu de VertIA_v3) — liste vivante, boîte d'entrée, archive des tâches finies, textes à brancher.
- `CLAUDE.md` (section Roadmap) : sous-section « Roadmap dynamique », appliquée si `roadmap_dynamique.md` existe ; statuts tenus en séance.

### Modifié
- `close.md` (étape 6) : archivage du Terminé de `roadmap_dynamique.md` vers `_docs/archives/roadmap_dynamique_fait.md`.
- VibeObs : 6 roadmaps en phases migrées dans `roadmap_dynamique.md`, archivées dans `_docs/archives/`.

## v8.9 — 2026-12-09

### Modifié
- `base_connaissances/ameliorations_create_agent.md` : retex de la création de l'agent `compta` (`SérénIATech_dev`).

## v8.8 — 2026-12-08

### Ajouté
- Quota Antigravity (`agy usage`) dans `releve_quotas.py` et l'interface, alerte à 50 %.
- `scripts/revue_agy.py` : revue hebdomadaire au `/start` du code modifié (dossier temporaire, rapport ignoré par git).
- `templates/nuit/` : commande `/nuit` par rôle ; `audit_contexte.py --phases` et seuils par fichier.
- Tests : `test_releve_quotas.py`, `test_run_ui.py`, `test_revue_agy.py`, `tests/test_audit_contexte.py`.

### Modifié
- `/nuit` : VibeObs contrôle la conformité sans lire les données (cas 9 de `prises_de_controle.md` ; cas 10 ajouté).
- Seuils OpenCode : 80 % sur 5 h, 50 % sur la semaine et le mois.

### Corrigé
- `run_ui.py` : requêtes d'un autre site ou d'un autre hôte refusées, taille bornée, erreurs sans détail interne.

## v8.7 — 2026-12-06

### Ajouté
- `/nuit` (kit uniquement) : ordre de nuit entre sessions, protocole de messages, arbitrage des refus ; cas 7 et 8 de `prises_de_controle.md` ; répartition Atlas / VibeObs.
- `passerelle/`, `ui/`, `run_ui.py` : accès téléphone aux interfaces par un port unique avec jeton, quotas, compte rendu et chronologie de nuit.
- `scripts/releve_quotas.py` (relevé et veille Claude, Codex, OpenCode), `journal_acceleration.py`, `nuit_note.py`, `audit_contexte.py`, `garde_automatisation.py`.
- `tests/bench_llm/` : banc d'essai des modèles Codex ; `run_codex.ps1` accepte `-Model` limité aux modèles de la politique.

### Modifié
- Modèle Codex par défaut `gpt-6.1-terra` ; seuil d'alerte OpenCode à 30 %.
- `check_kit.py` : fichiers produits par `/nuit` exclus du contrôle des références.

## v8.6 — 2026-12-01

### Ajouté
- `scripts/veille_opencode.py` et `scripts/test_veille_opencode.py` : relevé et veille du quota de l'abonnement OpenCode Go (fenêtres 5 h, semaine, mois).

### Modifié
- `pilotage.md`, `roadmap_gestion_limites.md` : demandes et constats du 2026-12-01.

## v8.5 — 2026-11-30

### Modifié
- `scripts/veille_limite.py` et son test : clé `semaine_ignoree`, seule la fenêtre 5 h change alors le niveau.
- `.claude/commands/telephone.md` et son modèle : commande ou prompt à taper donné seul dans un bloc de code.
- `.claude/commands/close.md` : étape 15bis propre au kit, proposition de commandes à créer après la clôture.
- `scripts/check_kit.py` : les commandes de `.claude/commands/` exclues de Git ne sont plus contrôlées (documentation et fichiers cités).
- `pilotage.md`, `roadmap_gestion_limites.md` : demandes et décisions du 2026-11-30 au soir.

## v8.4 — 2026-11-30

### Ajouté
- `scripts/veille_limite.py` et `scripts/test_veille_limite.py` : veille des quotas Claude selon la politique centrale (ralentir, arrêter, réserve, arrêt total, budget hebdomadaire par jour).
- `roadmap_gestion_limites.md`, `roadmap_maintenance_securite.md`, `pilotage.md` : pilotage des sessions selon l'abonnement, maintenance et sécurité (non démarrées), suivi des demandes.
- `DOCUMENTATION/40_specs/delegation_ia_gratuites.md` : étude des IA à quota gratuit (rien testé).

### Modifié
- `_codex/run_opencode.ps1` : blocage par `~/.codex/opencode_bloque.flag` (code 3) ; `_codex/run_codex.ps1` et `.claude/commands/delegation.md` : OpenCode retiré des replis tant qu'il est bloqué.
- `tests_manuels.md` : contrôle du tableau de bord.

## v8.3 — 2026-11-25

### Ajouté
- `DOCUMENTATION/30_decisions/prises_de_controle.md` : cas 6, intégration autonome du module de commande PC (manette, voix) dans Roberto, sur décision de l'utilisateur ; chantier remis à la session Roberto.

### Modifié
- `roadmap_roberto_commande_pc.md` : phases 1 à 5 FAIT, phase 6 TODO (idée, sur demande) ; `tests_manuels.md` : section Roberto retirée (essais validés, test `/manette` transféré chez Roberto).

## v8.2 — 2026-11-25

### Ajouté
- `DOCUMENTATION/30_decisions/prises_de_controle.md` : cas 5, développement de la commande PC (manette, voix) de Roberto dans `Roberto/lot_dictee/`, sur décision de l'utilisateur ; insertion par la session Roberto seule après accord.
- `.claude/memory.md` : règle « Lots Roberto : demander avant envoi ».
- `roadmap_roberto_commande_pc.md` : roadmap du chantier ; `tests_manuels.md` : section d'essais manuels du chantier.

## v8.1 — 2026-11-23

### Ajouté
- `.claude/CLAUDE.md` et `templates/.claude/CLAUDE.md` : section `## IA locale et GPU` (règle proposée par VertIA_v3, acceptée après les trois validations de l'utilisateur) : génération image, musique, voix, vidéo et texte (moins de 20 appels) par le portail `vertia_gen.py` ; texte de 20 appels ou plus : un seul jeton GPU pour le lot, jamais un jeton par appel ; aucun moteur GPU hors portail ou jeton. À diffuser aux projets par `/update`.

### Modifié
- `_contexte/signals.md`, `_contexte/contexte.md`, `_contexte/archive_decisions.md` : action de décision close, action de diffusion étendue, décision archivée par rotation.

## v8.0 — 2026-11-21

### Supprimé
- `INTERCOM_AGENT.md` : protocole de l'Intercom agent abandonné (décision de l'utilisateur du 2026-11-21 ; la messagerie `intercom/` est conservée, Codex n'ayant pas de remplacement testé). Référence retirée de `_contexte/backlog.md`.
- `/create_team` (`.claude/commands/create_team.md`) et son guide `DOCUMENTATION/20_guides/creer_une_equipe.md` : commande abandonnée sur décision de l'utilisateur (2026-11-21). `init_projet.md` (kit et template) : la question Q9 ne propose plus que `/create_agent`, l'étape 6 est réécrite. `create_parallel_team.md` : renvois à `/create_team` remplacés. Références retirées de `README.md`, `llms.txt`, `DOCUMENTATION/INDEX.md`, `protocole_vibecoding.md`, `initialiser_un_projet.md`, `equipes_paralleles.md`, `scripts/check_kit.py` (`KIT_ONLY_COMMANDS`) et de la piste du backlog. Le template `init_projet.md` modifié reste à diffuser aux projets par `/update`.
- `templates/team_TEMPLATE.md` : orphelin depuis la suppression de `/create_team`, mis en quarantaine (`D:\_quarantaine\2026-11-21\VibeObs\templates\`, avec manifeste).
- `skills/chatgpt-orchestrateur/` (skill, scripts et `comptes_google.json`), `_archives/local/roadmap_reprise_multicompte.md`, section `tests_manuels.md` « vol de focus », entrées de backlog correspondantes : abandon sur décision de l'utilisateur du 2026-11-21 ; éléments en quarantaine (`D:\_quarantaine\2026-11-21\VibeObs\`, avec manifeste), purge à valider après 30 jours.

### Modifié
- `_contexte/signals.md`, `_contexte/backlog.md`, `tests_manuels.md` : tri selon le périmètre de VibeObs (actions et entrées de backlog écartées, transférées ou clôturées) ; sections de `tests_manuels.md` validées par l'utilisateur retirées (relais téléphone, registre des artifacts).

## v7.7 — 2026-11-21

### Modifié
- `.claude/commands/maintenance.md` : retours du premier essai réel (5 propositions de `_contexte/maintenance_retours.md`, acceptées par l'utilisateur). `allowed-tools` : `du` et `grep` ajoutés. Étape 3 : repérage des éléments volumineux ignorés par Git. Étape 9 : en-tête de `manifeste.md` fixé, suppression non commitée d'un fichier suivi signalée (commitée par `/close`), action « transférer à la session propriétaire ». Bloc projet, étape 4 : lecture des chemins de `DEPLOYMENTS.md` (suffixe `(github.com/`, tableaux de projets seulement, recherche sous `D:\ServOMorph` avant de conclure à une disparition).

### Ajouté
- `_contexte/maintenance_historique.md` : première ligne (2026-11-21, premier essai réel du kit).

## v7.6 — 2026-11-20

### Modifié
- `.claude/commands/maintenance.md` réécrite : socle générique pour tout projet (étapes 0 à 11 : cadrage, contrôles mécaniques, fichiers et Git, racine et dossiers inutiles, documentation et contexte, code et tests, sécurité, analyse pour refacto, rapport par lots, exécution par lot, journal, amélioration de la commande) et bloc « SPÉCIFICITÉS PROJET » préservé par `/update` ; suppression par quarantaine `D:\_quarantaine\<date>\` avec `manifeste.md`, purge validée à part ; refacto en analyse seule ; `git mv`, `mkdir` et `mv` ajoutés aux outils autorisés.
- `scripts/check_kit.py` : `maintenance_historique.md` et `maintenance_retours.md` ajoutés aux fichiers de sortie des commandes.

### Ajouté
- Fichiers de projet créés par `/maintenance` : `_contexte/maintenance_historique.md` (une ligne par maintenance) et `_contexte/maintenance_retours.md` (frictions et propositions d'amélioration, lus par la maintenance du kit).

## v7.5 — 2026-11-20

### Modifié
- `AGENTS.md` du kit : section « Modèle Codex » ajoutée (renvoi à la politique centrale, aucun nom de modèle), après les trois validations.

### Ajouté
- Périmètre de VibeObs défini dans `_contexte/contexte.md` (dedans, dehors, règles gardées) ; veille IA exclue du périmètre, traitée par `VertIA_v3`.

## v7.4 — 2026-11-20

### Modifié
- Délégation à Codex : modèle imposé `gpt-6.2-sol` par la politique centrale (essais réels du 2026-11-19 et du 2026-11-20, 0 NativeCommandError) ; section « Modèle Codex » de `templates/AGENTS.md` réécrite (renvoi à la politique, aucun nom de modèle), appliquée à 26 `AGENTS.md` de projets et à celui de `VertIA_v3` et de `SérénIATech_dev` après leurs validations.
- `run_codex.ps1` (`_codex/` et `templates/delegation/scripts/`) : stderr de Codex redirigé sans NativeCommandError ; `-DryRun` sort en code 0 et affiche la commande réelle ; `-Statut` se termine par un verdict explicite (BLOQUEE, AUTORISEE ou REFUSEE), le flag primant sur le quota ; wrapper diffusé à `CreaZik_V3` et `VertIA_v3`.
- `delegation.md` et `templates/delegation/README.md` : modèle `gpt-6.2-sol`, verdict de `-Statut`.

### Corrigé
- Deux appels simultanés testés : verrou exclusif sérialisé (codes 0 et 0), flag d'urgence rétabli puis levé sur ordre de l'utilisateur à la clôture.

## v7.3 — 2026-11-20

### Ajouté
- `MAINTENANCE/scripts/migrer_projet.py` : migration d'un dossier de projet vers un autre emplacement en cinq étapes (`analyser`, `copier`, `verifier`, `chemins`, `quarantaine`) ; comparaison SHA-256, détection des processus actifs, option `--sans-lecture`, `.env*` jamais lus, `CLAUDE.md`, `AGENTS.md` et `GEMINI.md` jamais modifiés, quarantaine datée avec `manifeste.md` (exige `--confirmer`) ; 12 tests dans `MAINTENANCE/tests/test_migrer_projet.py`.
- `MAINTENANCE/scripts/lancer_sur_bureau.py` : lance un `.bat` et place ses fenêtres sur un bureau virtuel Windows nommé (dépendance `pyvda`, venv hors dépôt).
- `MAINTENANCE/scripts/balayer_chemins.py` : balayage en lecture seule des chemins vers un ancien dossier racine.
- `MAINTENANCE/_contexte/backlog.md` : dette et pistes de la zone.

## v7.2 — 2026-11-19

### Ajouté
- `run_codex.ps1` (`_codex/` et `templates/delegation/scripts/`) : politique centrale `~/.codex/politique_delegation.json` (modèle, binaire, seuils 50 % sur 5 h et 60 % sur 7 jours lus dans `~/.codex/sessions`, attente du verrou, comportement si le quota est illisible), verrou exclusif `~/.codex/delegation.lock` (code de sortie 4), blocage par seuil (code 5), mode `-Statut`, mode `-Passe` (arguments transmis, `-m` remplacé par le modèle de la politique).
- `_codex/garde_codex.sh` (kit et `templates/delegation/scripts/`, copié par `install.ps1`) : appel gardé de Codex pour les scripts shell (prompt par tube, `--search`).
- Zone `MAINTENANCE/` (alias `maintenance`, agent créé par `/create_agent`) : maintenance du kit et conception du template « maintenance », à faire.

### Modifié
- `.claude/commands/delegation.md` : règle « Politique Codex » ; `templates/delegation/install.ps1` copie aussi `garde_codex.sh`.
- Hors kit : `creation_llm` — `lancer.sh`, `sujet.sh` et `veille.sh` passent par `garde_codex.sh`, `modele.sh` supprimé (commit local `7f71e65`).

## v7.1 — 2026-11-19

### Ajouté
- Interrupteur de blocage de la délégation à Codex : `~/.codex/delegation_bloquee.flag` ; `run_codex.ps1` (`_codex/` et `templates/delegation/scripts/`) sort en code 3 si le fichier existe (hors `-DryRun`) ; ligne Codex de `delegation.md` marquée suspendue.
- `templates/AGENTS.md` : section « Modèle Codex » ; `delegation.md` et le README de la délégation : consigne de modèle et de binaire (l'application, pas le Codex npm 0.154).

### Modifié
- `.claude/commands/relais_telephone.md` (kit uniquement) : « Jamais de silence » (accusé immédiat, résumé après une minute de fragments), « Réponses courtes » (deux phrases, le micro est fermé pendant la réponse vocale), « Points réguliers » (une phrase par minute pendant une action longue, Monitor de cadence de 60 s).
- Consigne « modèle Codex » commitée dans 31 `AGENTS.md` de projets suivis (commits locaux) ; texte final non validé.

## v7.0 — 2026-11-18

### Supprimé
- `/migration_canva` (kit uniquement) : commande retirée, ainsi que ses lignes dans `llms.txt` et `README.md`, à la demande de l'utilisateur après l'abandon du test (migration Canva faite à la main). Les entrées antérieures de ce changelog sont conservées.

### Modifié
- `/update` v6.10 diffusé à `creation_videos`, `WorldModel`, `creation_llm`, `VertIA_v3`, `Appli_TSA_SDI_TDAH` et `Roberto` ; `/update` d'un projet à session ouverte inactive : la session est arrêtée par VibeObs à la demande de l'utilisateur avant la mise à jour.

## v6.10 — 2026-11-17

### Modifié
- `.claude/commands/relais_telephone.md` : arrêt immédiat « fin du relais » (sessions repassées en mode habituel, pont arrêté par Roberto, dernier message, écoute coupée) ; phrases parasites de la reconnaissance vocale ignorées ; « oui » net exigé pour une réponse qui engage ; état d'une session lu aussi dans son fil de conversation ; réponse tapée au clavier traitée comme réponse directe.
- `telephone.md` (mode roberto) diffusé aux projets suivis par le cas 1 de `prises_de_controle.md` ; `send_message.py` versionné côté Roberto (`0f1d4c7`) ; VertIA_v3 confirme `/telephone off`.

## v6.9 — 2026-11-17

### Ajouté
- `.claude/commands/relais_telephone.md` (kit uniquement, lancement manuel) : démarre le pont `com_telephone` de Roberto si besoin, met VibeObs à l'écoute de son onglet, tient une file des questions des sessions (`_contexte/relais_file.md`, gitignoré), relit à l'utilisateur sa réponse avant de la transmettre mot pour mot, n'ouvre jamais le tunnel. Envoi au téléphone par `send_message.py` de Roberto (UTF-8), jamais `curl`. Permissions du relais dans `.claude/settings.json`.
- `/telephone roberto` (kit et `templates/.claude/commands/telephone.md`) : mode vocal sans clic ; la session envoie ses questions à la session `VibeObs` par `SendMessage`, n'accepte comme validation que la réponse de `VibeObs` portant la mention « validée par téléphone », garde au clavier les validations de `CLAUDE.md`.
- `DOCUMENTATION/30_decisions/prises_de_controle.md` : cas 3 (relais par téléphone des réponses de l'utilisateur) et cas 4 (mise en place du relais dans Roberto).

### Modifié
- `scripts/check_kit.py` : `relais_file.md` reconnu comme fichier produit par une commande.
- Essai réel avec VertIA_v3 (2026-11-17) : relais dans les deux sens, questions spontanées de la session, arrêt complet.

## v6.8 — 2026-11-17

### Ajouté
- `scripts/check_docs.py` : avertissement non bloquant sur les guides de `DOCUMENTATION/20_guides/` dont une source citée a un commit utile postérieur à leur `maj` (les commits `close(` et `update:` sont ignorés) ; le code de sortie est inchangé. Tests dans `tests/test_check_docs.py`.
- `scripts/hook_precompact.py` (hook `PreCompact` de `.claude/settings.json`) : ajoute au journal de session une ligne « compactage manual|auto : relire ce journal » et rappelle au résumé de conserver la tâche en cours, les fichiers non commités et la prochaine étape ; n'échoue jamais. Tests dans `tests/test_hook_precompact.py`.

## v6.7 — 2026-11-17

### Corrigé
- `scripts/garde_vram.py` : un texte cité entre guillemets après `echo`, `printf`, `Write-Host` ou `Write-Output` n'est plus analysé (faux positif) ; les substitutions `$(...)` et backticks qu'il contient restent contrôlées. 9 cas ajoutés à `tests/test_garde_vram.py`.
- `/delegation` : chemin du protocole VertIA_v3 rétabli (antislashs manquants).

### Modifié
- `/delegation` § Règles : essai réel de l'outil exigé dans le brief quand un correctif dépend de son format de sortie.
- `/create_agent` étape 10 : si `Set-Clipboard` échoue, le message est affiché dans un bloc de code.

## v6.6 — 2026-11-16

### Ajouté
- `scripts/check_kit.py` : contrôle de la version de `llms.txt` et de ses commandes, des fichiers sensibles suivis par Git, de l'hygiène du contexte (plafond de `signals.md`, catégories du backlog, `réf:` locales) ; une version introuvable est une erreur.
- `tests/test_garde_vram.py`, `tests/test_check_docs.py` (append-only du journal), tests des nouveaux contrôles de `check_kit.py`.
- `/create_agent` : récapitulatif signalant les fichiers non commités du projet cible.

### Modifié
- `ollama_call.py` (kit + templates) : délai lu dans `OLLAMA_TIMEOUT`, 180 s par défaut.
- `_codex/run_opencode.ps1` (kit + template) : sortie JSON, le rapport contient le message final complet.
- `scripts/garde_vram.py` : motif restreint à l'exécution du lanceur Ollama, étendu aux générateurs d'images et de musique locaux et à Blender en ligne de commande.
- `/create_agent` : `contexte.md` propre à l'agent, ordre de recherche du `CLAUDE.md`, étape 4c limitée à un dossier existant sous une autre casse.
- `/maintenance` : renvoie à `check_kit.py` pour les contrôles automatisés, consigne ses propositions au journal de session.
- `llms.txt` : `/delegation` et `/migration_canva` ajoutées ; `.gitignore` : `*.pid`.
- `.claude/CLAUDE.md` du kit : ligne de renvoi vers `prises_de_controle.md` (Spécificités projet, non diffusée).

## v6.5 — 2026-11-15

### Ajouté
- `/close` (kit + template) étape 6-bis : registre `_contexte/artifacts.md` (nom, lien, rôle, source versionnée, date) l'utilisateur est interrogé sur chaque nouvel artifact claude.ai créé ou modifié et choisit de le conserver ou non ; un artifact conservé est inscrit, sa source en dossier temporaire copiée dans le dépôt.
- `/start` (kit + template) étape 2d : chargement du registre des artifacts du projet, pour republier un artifact au même lien après relecture.
- `dashboard/` : sources du dashboard « VibeObs Dev » (`gen_dash.py`, `ds_*.json`).

## v6.4 — 2026-11-15

### Ajouté
- `scripts/garde_vram.py` et hook `PreToolUse` (`.claude/settings.json`) : une commande GPU est bloquée sans jeton VRAM obtenu auprès de VertIA_v3.
- `scripts/alerte_compact.py` et hook `UserPromptSubmit` : alerte `/compact` au-delà de 600 000 tokens de contexte.
- `scripts/console_distante.py` : lecture de l'écran d'une console et envoi de touches à distance, PC verrouillé.
- `DOCUMENTATION/40_specs/protocole_de_test.md`, `DOCUMENTATION/40_specs/systeme_apprentissage.md`, `DOCUMENTATION/30_decisions/prises_de_controle.md` ; `roadmap_apprentissage.md` (système d'apprentissage des sollicitations, v0 en cours).

### Modifié
- `/update` (kit + template) étape 0bis : classement des actions ouvertes du projet cible avant toute mise à jour ; en mode batch, classement obligatoire par projet.
- `/telephone` (kit + template) : lancement de session dans une fenêtre PowerShell, variables `CLAUDE*` nettoyées, option `--remote-control` ; validation à distance par `console_distante.py`, touches envoyées après accord.
- `/delegation` : règle du jeton VRAM, chemin absolu du protocole VertIA.

## v6.3 — 2026-11-15

### Ajouté
- `CLAUDE.md` (kit + template), `AGENTS.md`, `GEMINI.md` § Comportement : toute écriture dans un `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` exige trois validations successives de l'utilisateur (novice, vibecoder, technique) ; propagation d'une modification du kit par `/update` sans nouvelle validation.
- `scripts/compact_euros.py` : équivalent API indicatif, en euros, des tokens libérés par `/compact`.

## v6.2 — 2026-11-14

### Ajouté
- `/migration_canva` (kit uniquement) : copie guidée de dossiers Canva entre deux comptes, pour un novice ; faits vérifiés sur l'aide Canva, 5 points marqués « à vérifier pendant le test ».

### Modifié
- Commandes à lancement manuel seulement (`cherche_fonction`, `cherche_meilleure_action`, `maintenance`, `migration_canva`) : frontmatter `disable-model-invocation: true` — description retirée du contexte du modèle, lancement par `/nom` conservé (doc Claude Code, skills). Remplace le déplacement hors de `.claude/`.

## v6.1 — 2026-11-14

### Ajouté
- `/delegation` (kit uniquement) : active la délégation à Codex, OpenCode et Ollama comme sous-agents (template `delegation` installé dans le projet), routage par type de tâche, sollicitations limitées, journal `_codex/journal_delegation.md`. Premier lot exécuté sur le kit (5 délégations).

### Corrigé
- `close.md` étape 14bis (bloc projet) : modification de `DEPLOYMENTS.md` détectée par date (fichier gitignoré, `git diff` ne la voyait jamais).
- `init_projet.md` (kit + template) étape 5 : `git init` si `.git` absent.
- `update.md` (kit + template) : copie de `Protocole_start_close_context.md` vers `_docs/protocole_vibecoding.md`, incluse au commit et aux contrôles 1 et 6.
- `templates/delegation/scripts/run_*.ps1` : `$Root` par défaut calculé dans le corps (`$PSScriptRoot` vide en valeur par défaut de paramètre sous PowerShell 5.1).

## v6.0 — 2026-11-14

### Modifié
- `init_projet.md` (kit + template) : l'alias de zone (Q1) est proposé par défaut avec le nom du dossier projet ; la question sur la stack technique (Q3) est supprimée, ainsi que le placeholder `{{STACK}}` (tableau et script de remplacement). Numérotation Q4 à Q9 conservée.
- `templates/_contexte/contexte.md` : section « Stack » initialisée à « Non définie à la création : à compléter au fil du projet. ».
- `create_projet.md` : étape 16, alias proposé par défaut avec `<nom_projet>`, aucune question sur la stack.
- `Protocole_start_close_context.md`, `_docs/protocole_vibecoding.md`, `README.md` : placeholder `{{STACK}}` retiré, question d'alias documentée.

## v5.44 — 2026-11-13

### Ajouté
- Journal de session `_contexte/journal_session.md` (gitignoré, ajout seul) : règle dans `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` (kit + template), écriture au fil de l'eau et relecture après chaque `/compact`. Cas d'origine : informations perdues par les `/compact` d'une session longue, écarts dans les fichiers mis à jour par `/close`.

### Modifié
- `close.md` (kit + template) : étape 3 lit le journal avant la synthèse, étape 12 vérifie que chaque ligne est reportée, étape 13 vide le journal après un commit constaté (jamais avant).
- `start.md` (kit + template) : étape 3 charge le journal, étape 4 l'affiche s'il est non vide (session précédente non close).
- `init_projet.md` (kit + template) : `.gitignore` du projet créé avec `**/_contexte/journal_session.md`.
- `update.md` (kit + template) : étape 8bis, ligne `.gitignore` ajoutée dans les projets cibles.
- `scripts/check_kit.py` : `journal_session.md` classé fichier de sortie de commande (contrôle 6, fichier créé dans les projets cibles).
- `tests_manuels.md` : section « Journal de session (v5.44) » ajoutée.

## v5.43 — 2026-11-12

### Modifié
- `create_agent.md` : étape 3, une lecture en échec ou une commande sans sortie ne vaut jamais absence de référence à `agent_role.md` ; contrôle refait avec l'outil de recherche dédié. Propositions (a) mode « agent client » et (b) exception aux MAJUSCULES écartées (journal `ameliorations_create_agent.md`).
- `_docs/protocole_vibecoding.md` : copie du kit réalignée sur `Protocole_start_close_context.md` (elle était restée en v5.0).

## v5.42 — 2026-11-11

### Modifié
- `update.md` (kit + template) : étape 5, relevé des permissions `allowed-tools` ajoutées par le projet dans `start.md` et `close.md`, réinjectées en fin de ligne après la copie du kit et signalées au rapport ; les retraits du projet ne sont pas conservés. Étape 10 : le contrôle « identique au kit » tolère ces ajouts. Cas d'origine : `PowerShell(python *menage_zone.py*)` de `SérénIATech_dev`.

## v5.41 — 2026-11-11

### Modifié
- `close.md` (kit + template) : étape 9, `tests_manuels.md` et `roadmap*.md` rejoignent `_contexte/`, `README.md` et `CHANGELOG.md` dans les fichiers dont la seule modification ne déclenche pas de bump de version (fichiers de suivi). Constat d'origine : le retrait d'une section de `tests_manuels.md` imposait une version.

## v5.40 — 2026-11-11

### Modifié
- `start.md` (kit + template) : étape 4, la ligne de compteurs s'affiche dans tous les modes (défaut, `--complet`, repli) ; une partie sans objet (Backlog, Phase en cours, « dont P1 ») est retirée de la ligne avec son séparateur, jamais remplacée par « omis » ou « aucune ».
- `Protocole_start_close_context.md` : étape 4 alignée.
- `tests_manuels.md` : section « /start — affichage réduit » soldée (cas `<zone> --complet` et repli joués) et retirée.

## v5.39 — 2026-11-11

### Modifié
- `start.md` (kit + template) : étape 4b limitée aux `réf:` des actions citées par la prochaine étape y compris en mode complet ou en affichage intégral (la lecture de toutes les `réf:` est retirée) ; étape 1 : `--complet` ne porte plus que sur l'étape 4.
- `tests_manuels.md` : cas « `/start` racine », « bloc 4c hors partie affichée » et « `/start --complet` » validés et retirés.

## v5.38 — 2026-11-11

### Modifié
- `start.md` (kit + template) : étape 4 réduite par défaut à « Prochaine étape exacte » et « Question bloquante » (mot pour mot) plus une ligne de compteurs ; `signals.md` complet avec `--complet` ou si l'une des deux sections manque ; étape 4b limitée aux `réf:` des actions citées par la prochaine étape ; étape 4c toujours menée sur tout le fichier.
- `Protocole_start_close_context.md` : aligné sur les étapes 4, 4b et 4c.

## v5.37 — 2026-11-11

### Modifié
- `close.md` (kit + template) : étape 14 conditionnelle (aucun `git push` si une règle projet l'interdit ou si `git remote` est vide ; échec affiché tel quel) ; étape 14-ter exécutée après le commit dans tous les cas ; `allowed-tools` : ajout de `git remote`.
- `Protocole_start_close_context.md`, `templates/on_close_TEMPLATE.md` : alignés sur l'étape 14.

## v5.36 — 2026-11-11

### Corrigé
- `llms.txt` : version affichée alignée sur le kit (v5.28 → v5.36).

## v5.35 — 2026-11-10

### Corrigé
- `create_projet.md` [TEMPLATES] 17 : `parallel_agents` exclu de la liste (modèles consommés par `/create_parallel_team`, insertion toujours bloquée par `/insert_template`) ; renvoi vers `/create_parallel_team`.
- `llms.txt` : `parallel_agents` sorti des templates insérables.

## v5.34 — 2026-11-10

### Ajouté
- `templates/.claude/commands/telephone.md` : `/telephone` devient commande par défaut des projets cibles.

### Modifié
- `init_projet.md` (kit + template) : copie de `telephone.md` à l'étape 3 ; étape 5 stage `AGENTS.md` / `GEMINI.md`, étape 7 place la ligne dans le tableau « Projets » de `DEPLOYMENTS.md`.
- `update.md` (kit + template) : `telephone.md` ajouté au mode initialisation, à la table de copie, au contrôle d'identité de l'étape 10 et au message final.
- `README.md`, `llms.txt` : `/telephone` n'est plus « kit uniquement ».

## v5.33 — 2026-11-09

### Modifié
- `roadmap_fondations.md` : phase 3 (agent PEDAGOGIE) retirée sur décision de l'utilisateur, conservée dans `_contexte/backlog.md` ; phase 6 [EN COURS], menée par l'utilisateur dans la session `SérénIATech_dev`.
- `_contexte/signals.md` : bloc roberto du 2026-10-20 clos (déjà présent dans `derniere_session.md` de roberto), action de suivi étendue à la phase 6.

### Corrigé
- `_contexte/signals.md` : ligne des garde-fous « Sous auto-mode » tronquée par la clôture du commit `99edf4f`, restaurée depuis `32bcb96`.

## v5.32 — 2026-11-09

### Modifié
- `roadmap_fondations.md` : phase 5, rapport relayé à la session « Business SerenIA Tech », reformulation validée ; ordre révisé (1 > 2 > 5 > 3, veille en parallèle, totaux SAP après la décision CAE / NOVA).
- `_contexte/signals.md` : action de relais transformée en suivi de l'implémentation par les zones ui, gestion-clients et business.

## v5.31 — 2026-11-09

### Modifié
- `roadmap_fondations.md` : phase 5 (analyse fonctionnelle de `SérénIATech_dev`) [FAIT] ; inventaire du code en lecture seule et rapport validé de 7 fonctionnalités (validité et relance des devis, suivi des paiements Indy, tableau de bord du CA, totaux SAP/NOVA, provenance des contacts, prospection recentrée, veille associations fiabilisée).
- `_contexte/signals.md` : action de relais étendue au rapport de phase 5 et au finding sur `Gestion clients/_contexte/signals.md`.

## v5.30 — 2026-11-08

### Modifié
- `roadmap_fondations.md` : phase 4 (audit de `SérénIATech_dev`) [FAIT] ; test Gmail, Agenda et Drive [reporté] (connecteurs claude.ai non autorisés, entrée de `_contexte/backlog.md`) ; constats relayés à la session ouverte « Business SerenIA Tech », reformulation contrôlée, application validée par l'utilisateur dans sa session.
- `_contexte/signals.md` : action « Clore la phase 4 » remplacée par le suivi de l'application des constats ; backlog à 19 entrées.

## v5.29 — 2026-11-08

### Modifié
- `roadmap_fondations.md` : phase 3 (PEDAGOGIE) mise de côté, phase 4 (audit de `SérénIATech_dev`) en cours ; lots A à F réalisés dans `SérénIATech_dev` (commits locaux `3490278` à `9721fba` : `zones.md` réparé, `.gitignore` complété, 13 commits de sauvegarde par zone, racine nettoyée, `VertIA` détaché, 2 roadmaps terminées archivées).
- `_contexte/signals.md` : action « `check_docs.py` » retirée (contrôle passant), action « Clore la phase 4 » ajoutée avec les constats à transmettre aux zones.

## v5.28 — 2026-11-06

### Corrigé
- `scripts/check_docs.py` : le contrôle append-only du journal compare le corps seul et ignore le frontmatter (la ligne `maj:` modifiée par le commit `26b9cdd4` n'est plus une violation) ; `check_docs.py` repasse.

### Modifié
- `llms.txt` : version v5.27, 9 commandes et 2 scripts de contrôle ajoutés, structure complétée (`DOCUMENTATION/`, `skills/`, `_archives/`, templates). `README.md` : § État actuel ramené à la v5.27, l'historique détaillé reste dans ce fichier.
- `roadmap_fondations.md` : phases 1 et 2 closes. `_contexte/signals.md` ramené à 20 actions P1, 12 actions vers `_contexte/backlog.md`.

## v5.27 — 2026-11-06

### Ajouté
- `/maintenance` (kit uniquement) : maintenance régulière du kit en 10 étapes (contrôles mécaniques, Git, reliquats, roadmaps dormantes, documentation, contexte, sécurité, rapport par lots), décision lot par lot une question à la fois, archivage seulement après validation, analyse de la maintenance proposée une fois les lots tranchés.
- `/telephone [off]` (kit uniquement) : mode téléphone, réponses de 6 lignes au plus, une question à la fois par `AskUserQuestion` (réponse en un clic, proposition recommandée en premier), chaque demande rangée dans la roadmap active, corrections de format écrites en backlog par `/close`. Installé dans `site_internet_ST_v3` et `creation_llm` par leurs sessions, après validation de l'utilisateur dans chacune.
- `roadmap_fondations.md` : roadmap unique en 6 phases (fondations du pilotage, nettoyage du kit, agent PEDAGOGIE, audit SérénIATech_dev, analyse fonctionnelle, plan d'automatisation).

### Modifié
- `/init_discord_mode` étapes 3 et 4 : chemins `discord_com/` préfixés par `<dossier>` (fichiers du projet cible, faux positif de `check_kit.py` masqué par l'ancienne copie racine).

### Sécurité
- `skills/chatgpt-orchestrateur/scripts/comptes_google.json` (13 e-mails) retiré du suivi Git et ignoré ; l'historique public n'est pas réécrit.
- Archives locales ignorées `_archives/local/` : `roadmap_reprise_multicompte.md` (mêmes e-mails) et l'ancienne copie racine `discord_com/` (contient un `.env`).

### Archivé
- `list`, `note_conception_pause_agents.md`, roadmaps `agents_paralleles`, `com_agents`, `messages_zones`, 15 fiches de `base_connaissances/` gelées au 2026-07-17 (les 2 fichiers utilisés par `/create_agent` restent en place). `templates/control_PC/analysis/appli_tsa_sdi_tdah/` ignoré (artefacts d'exécution).

## v5.26 — 2026-11-01

### Ajouté
- `templates/delegation/` : template de délégation de tâches à Codex et OpenCode (lanceurs `run_codex.ps1` / `run_opencode.ps1`, préambule, brief, configuration OpenCode restreinte, installateur idempotent), repris de `CreaZik_V3/_templates/delegation` v1.0.0. Jetons de placeholders à crochets doubles pour que `/insert_template` ne bloque pas l'insertion ; `tests/verify.ps1` passe (syntaxe, installation, idempotence, `-DryRun`). Non vérifié : appels réels à Codex et OpenCode, disponibilité du modèle gratuit.
- `templates/ollama/` : lanceur `ollama_call.py` (copie de `templates/ollama_call.py`), section « Délégation Ollama » pour le `CLAUDE.md` et notice d'usage. Le déploiement par défaut de `ollama_call.py` par `/init_projet` et `/update` reste inchangé.

### Modifié
- `README.md` (structure) et `/create_projet` [TEMPLATES] : liste portée à 10 templates.

## v5.25 — 2026-10-27

### Corrigé
- `/close` (kit + template) étape 4 et étape 3-bis : le doublon se reconnaît à un objet identique, une même `réf:` ne suffit plus (constat en projet jetable : le tri de N1 à N3 vers le backlog était bloqué par des `réf:` communes avec E2 et E6).

### Modifié
- `/close` étape 4 : la ligne de renvoi du backlog ajoute « sans catégorie e » pour que les parties totalisent N ; étape 3-bis : un constat sur une autre zone va dans son `signals.md` (ou `[à transférer vers <alias>]`) ; étape 9 : pas de bump de `CHANGELOG.md` ni d'entrée quand la session n'a modifié aucun fichier hors `_contexte/`, `README.md` et `CHANGELOG.md`.
- `Protocole_start_close_context.md` : étapes 3-bis et backlog précisées.

## v5.24 — 2026-10-27

### Modifié
- `/close` (kit + template) étape 4 : entrées du backlog catégorisées (`[dette]`, `[finding]`, `[amélioration]`, `[piste]`), `réf:` précis vérifié par commande avant écriture (sinon l'entrée reste dans `signals.md`), croisement des `réf:` avec les fichiers modifiés de la session (candidates à la promotion), ligne de renvoi avec catégories et nombre d'entrées sans `réf:` précis ; étape 15 : bilan enrichi.
- `Protocole_start_close_context.md`, `DOCUMENTATION/20_guides/sessions_start_close.md`, `DOCUMENTATION/10_concepts/glossaire.md` : backlog précisé.
- Projets déjà en v5.22 (Appli) : reprendre catégories, contrôle des `réf:`, croisement et nouveau format de la ligne de renvoi ; pas de migration automatique des entrées existantes.

## v5.23 — 2026-10-27

### Corrigé
- `/start` (kit + template) étape 4c : lecture effective du `signals.md` de la zone propriétaire avant de conclure sur le doublon (« non vérifiable » seulement si le fichier n'existe pas, chemin testé indiqué) ; les éléments déjà marqués `[à transférer vers <alias>]` sont résumés en une ligne de comptage au lieu d'être détaillés. Constat : scénario 1 rejoué dans `SérénIATech_dev` le 2026-10-27 (doublon déclaré « non vérifiable » alors que les fichiers existaient).
- `Protocole_start_close_context.md` : étape 4c précisée.

## v5.22 — 2026-10-26

### Ajouté
- `_contexte/backlog.md` (fichier de zone, non chargé par `/start`) : reçoit la dette technique, les findings de revue non corrigés et les pistes différées sortis de `signals.md` ; ligne de renvoi « Backlog : N entrées » dans `signals.md` (hors plafond).

### Modifié
- `/close` (kit + template) : étape 4 (tri des éléments non résolus, retrait des entrées traitées, promotion vers `signals.md`, contrôle de péremption, garde-fou de 20 actions ouvertes), étape 13 (statut Git de `backlog.md`), étape 15 (bilan : actions obsolètes et candidates au tri).
- `templates/_contexte/signals.md` : commentaire de plafond sous « Actions ouvertes ».
- `Protocole_start_close_context.md`, `DOCUMENTATION/20_guides/sessions_start_close.md`, `DOCUMENTATION/10_concepts/glossaire.md` : backlog documenté.
- `scripts/check_kit.py` : `backlog.md` ajouté aux fichiers de sortie connus (créé dans les projets cibles).
- Aucune migration des `signals.md` existants imposée ; à faire projet par projet.

## v5.21 — 2026-10-14

### Modifié
- `/close` (kit + template) : étape 3-bis (attribution de chaque action, décision et point d'attention à sa zone propriétaire avant écriture ; la racine ne garde que la coordination transversale ; écart zone fermée / travail réalisé signalé ; droits lus dans `agent_role.md` ; mise à jour plutôt que doublon ; transfert en deux temps sans perte, marqueur `[à transférer vers <alias>]`), étape 4 (ne reporte que les éléments de la zone), étape 13 (statut Git suivi/ignoré de chaque signal modifié avant d'annoncer un commit), étape 15 (bilan enrichi) ; `allowed-tools` étendu à `git check-ignore`, `ls-files`, `rev-parse`, `show`.
- `/start` (kit + template) : étape 4c, bloc « Éléments possiblement mal classés » après l'affichage intégral de `signals.md`, sans rien déplacer.
- `Protocole_start_close_context.md` : étapes 3-bis, 4c et 13 documentées.
- Déployé dans `SérénIATech_dev` via `/update` (blocs SPECIFICITES PROJET préservés). Validation en conditions réelles en attente (`tests_manuels.md`).

## v5.20 — 2026-10-14

### Ajouté
- `/create_agent` ([PREFLIGHT]) : zone parente = zone englobante la plus proche dans `zones.md` (au lieu de la seule zone racine ou équipe) ; projet cible déduit en remontant jusqu'au premier `.claude/zones.md` si le chemin fourni n'est pas initialisé ; repérage des actions du `signals.md` du parent citant le dossier (migration proposée) ; recherche des références au nom du dossier avant renommage de casse (code, configs, bases de données).
- `/create_agent` ([COLLECTE]) : périmètre de lecture étendu (`{{LECTURE_ETENDUE}}`) et lecture de la section « Données sensibles » du `CLAUDE.md` cible (`{{DONNEES_SENSIBLES}}`).
- `/create_agent` ([ECRITURE]) : migration des actions du parent ; renommage de casse sous Windows en deux temps ; renommage refusé (verrou) → report tracé en action P2 sans terminer de processus.
- `templates/agent_role_TEMPLATE.md` : placeholders `{{LECTURE_ETENDUE}}` (section Périmètre) et `{{DONNEES_SENSIBLES}}` (section Invariants). `/create_team` les résout de la même façon (vides ou selon `/create_agent`).
- Propositions P1 à P6 de l'analyse d'`espace_l-invariable` implémentées et tracées dans `base_connaissances/ameliorations_create_agent.md`.

## v5.19 — 2026-10-13

### Ajouté
- `.claude/CLAUDE.md` + miroir `templates/.claude/CLAUDE.md` § Spécificités projet : règles d'installation sur le lecteur D: quand c'est possible, et de création d'un `run.py` à la racine (`run_<nom>.py` si plusieurs).

## v5.18 — 2026-10-12

### Ajouté
- `/init_projet` (kit + template) étape 4 : méthode de substitution des placeholders prescrite (remplacement littéral en Python, UTF-8 sans BOM, LF conservées, antislashs de `{{RACINE}}` intacts) et contrôle des `{{` résiduels.
- `skills/chatgpt-orchestrateur/scripts/focus_fiable.ps1` : activation de fenêtre avec nouvelles tentatives et contrôle du focus avant clic, branché dans `cliquer_fenetre`, `coller_et_envoyer`, `copier_reponse`, `defiler_fenetre` (non validé en réel, test dans `tests_manuels.md`).

### Corrigé
- `scripts/check_kit.py` : `get_version_from_readme` tolère le gras Markdown (`Kit **v5.18**`) ; le contrôle de version couvre enfin `README.md`.

## v5.17 — 2026-10-12

### Corrigé
- `/init_projet` (kit + template) : crée ou complète un `.gitignore` de sécurité (`.env*`, clés, `credentials*.json`, `*token*.json`, `settings.local.json`) et l'inclut au commit initial ; remplace explicitement `Aucun déclaré.` de `CLAUDE.md` § Données sensibles par la réponse Q6 ; ligne morte `{{DONNEES_SENSIBLES}}` retirée du tableau des placeholders.
- `/close` (kit + template) étape 9 : création de `CHANGELOG.md` en `v0.1` s'il est absent.
- `templates/_contexte/signals.md` : l'action d'amorçage porte `fait quand:` et `réf:` (invariant de `/close`).
- `/create_projet` : liste d'exemple des templates alignée sur les 8 dossiers réels (`parallel_agents` ajouté).
- `/doc_sync` : exemple de placeholder miroir mis à jour (`{{DONNEES_SENSIBLES}}` n'existe plus dans `CLAUDE.md`).

### Ajouté
- Projet test `site_internet_ST_v3` (zone `site_st`, GitHub public) créé via `/create_projet` → `/init_projet` pour exercer le kit en conditions réelles ; écarts relevés corrigés ci-dessus.

## v5.16 — 2026-10-10

### Modifié
- `base_connaissances/ameliorations_create_agent.md` : retour d'expérience de la création de l'agent `jeux` (Appli_TSA_SDI_TDAH) — brief détaillé plus large qu'un rôle durable intégré à la charte, périmètre d'écriture étendu déduit de la demande, faisabilité de `run_jeux.py` sans toucher `src/` non vérifiée. Aucune commande ni template modifiés.

## v5.15 — 2026-10-08

### Modifié
- `base_connaissances/ameliorations_create_agent.md` : retour d'expérience de la création des agents `textes` et `modeles_llm` (CreaZik_V3) — dossier préexistant sans charte, périmètre clarifié par présentation de l'arborescence, stockage hors projet choisi après analyse du disque, exclusion de `tests_ace/`. Aucune commande ni template modifiés.

## v5.14 — 2026-09-26

### Ajouté
- Mémoire projet du kit (`.claude/memory.md`) : piste d'un skill de cohérence `CLAUDE.md`/`AGENTS.md`/`GEMINI.md` (déclenché à chaque modification, tronc commun conservé séparément, section de divergence propre à chaque fichier) — à expérimenter d'abord localement dans un projet tiers (`PromptGuard`) avant toute généralisation au kit.

## v5.13 — 2026-09-16

### Modifié
- Session d'étude uniquement (aucun fichier fonctionnel modifié) : harmonisation `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` analysée (contradiction templates minimaux vs identité v5.3, `/update` étape 7 fige la dérive, skill `harmonize-agent-instructions` introuvable) ; piste source unique `INSTRUCTIONS.md` + wrappers avec portée générique/spécifique demandée avant écriture ; mise en œuvre reportée en P1 sur ordre utilisateur.

## v5.12 — 2026-09-16

### Modifié
- `templates/agent_role_TEMPLATE.md` : la section Invariants réutilise `{{ECRITURE_ETENDUE}}` sur sa ligne « Ne jamais committer hors de », pour rester automatiquement cohérente avec la ligne « Peut écrire » du Périmètre dès qu'un agent a un périmètre d'écriture étendu — friction P14 tranchée (constatée deux fois : `roberto` le 2026-08-18, `documentation` d'Appli_TSA_SDI_TDAH le 2026-09-16), sans changement de `create_agent.md`.

## v5.11 — 2026-09-13

### Corrigé
- `/create_projet` : la liste de sélection des templates (étape `[TEMPLATES]` 17) place désormais `0. Aucun template` en tête (jamais en dernier). Certains rendus Markdown fixent le numéro de départ d'une liste ordonnée sur son premier élément et ignorent les valeurs explicites des éléments suivants — `0` placé en dernier s'affichait donc sous le chiffre suivant la séquence (ex. `8` au lieu de `0`).

## v5.10 — 2026-09-13

### Modifié
- `rclone_backup` : le dossier Drive canonique est désormais configuré dans `rclone_backup.json`; le script exclut les fichiers sensibles usuels et propose `--check` pour contrôler le miroir sans le modifier. `/init_projet`, `/create_projet` et la documentation du template sont alignés ; trois tests automatisés couvrent ce comportement.

## v5.9 — 2026-09-10

### Corrigé
- `templates/rclone_backup/backup_project.py` : `EXCLUDES` étendu aux artefacts régénérables (`test-results`, `playwright-report`, `.pytest_cache`, `.ruff_cache`, `.mypy_cache`, `coverage`, `htmlcov`, `.netlify`, `tmp`) — ils n'étaient plus filtrés et partaient vers Drive. Sorties console rendues tolérantes à l'encodage Windows cp1252 : `sys.stdout`/`sys.stderr.reconfigure(encoding="utf-8", errors="replace")` en tête de `main()` et `subprocess.run` rclone en `encoding="utf-8", errors="replace"`. Sans ce correctif, un chemin non-ASCII (dossiers Playwright avec `—`/`→`) faisait échouer le script en `UnicodeEncodeError` avant l'upload. Correctifs équivalents portés hors kit sur la copie vendored `Appli_TSA_SDI_TDAH/claude-vibecoding-kit/backup_project.py` (+ `test_backup_project.py`, 4 cas).

### Modifié
- Hook de zone « Fin » de `/close` : sous auto-mode, le classifieur de sécurité refuse tout `rclone copy` de secrets vers un cloud, sans être contournable par `permissions.allow`. Le hook backup se limite désormais à `--refresh-list` (manifeste tenu à jour) ; l'upload Drive devient une action manuelle hors session, tracée dans `tests_manuels.md` du projet. Appliqué à `Appli_TSA_SDI_TDAH/_contexte/on_close.md`.

## v5.8 — 2026-09-10

### Ajouté
- Registre « Templates installés » dans `DEPLOYMENTS.md` (kit) : une ligne par couple (projet, template) pour tout template de `templates/<nom>/` inséré dans un projet, avec destination relative, date et note. Alimenté automatiquement par `/insert_template` (nouvelle étape `[SORTIE]` 9, avant le récapitulatif renuméroté en 10), et par héritage `/init_discord_mode` et `/create_projet` qui délèguent à sa procédure. `/init_intercom` (nouvelle étape 6) écrit sa propre ligne `intercom`. Rétro-remplissage initial par scan de signature des projets de `DEPLOYMENTS.md` : Appli_TSA_SDI_TDAH (discord_com, rclone_backup), JeGeekUtile (netlify), Rayonne_Toi (rclone_backup), SérénIATech_dev (discord_com), Meuniers (intercom, netlify, rclone_backup).

## v5.7 — 2026-09-06

### Ajouté
- Remotes rclone dédiés créés : `vibeobs_drive` (compte servomorph14@gmail.com, backup du kit) et `sereniatech_drive` (compte sereniatech33@gmail.com, script `SérénIATech_dev/ClaudeCode/backup_drive.py`, dépôt séparé). Registre « Remotes rclone » de `DEPLOYMENTS.md` finalisé : 4 lignes, `Rayonne_Toi` + `Appli_TSA_SDI_TDAH` marqués `partagé:` sur `rayonne_toi_drive`.

### Corrigé
- Bug multicompte rclone : toutes les sauvegardes de projets atterrissaient dans le compte rayonnetoi@gmail.com. Chaque mécanisme est repointé vers son compte dédié. Données mal placées dans `rayonne_toi_drive:BackUps/` migrées puis purgées : `VibeObs/` (copie + `rclone check` 0 différence vers `vibeobs_drive`), `BACKUPS-SerenIATech_dev/` et `claude-vibecoding-kit/` (purge directe — `sereniatech_drive` porte déjà un backup plus complet). `claude-vibecoding-kit/` également purgé de `sereniatech_drive`. État final `rayonne_toi_drive:BackUps/` = `Rayonne_Toi` + `Appli_TSA_SDI_TDAH` (partage assumé).
- Remote rclone `googledrive:` (doublon du compte rayonnetoi@gmail.com, orphelin après repointage) supprimé.

### Retiré
- `roadmap_rclone_multicompte.md` → `_archives/` (3 phases achevées).

## v5.6 — 2026-09-06

### Ajouté
- Registre « Remotes rclone » dans `DEPLOYMENTS.md` (kit) : une ligne par projet sauvegardé vers Google Drive (template `rclone_backup`, backup du kit, ou script propre au projet), `projet → remote → compte Google`, avec note `partagé:` quand un compte est assumé commun à plusieurs projets.

### Modifié
- `rclone_backup` : un remote rclone est dédié à un seul projet par défaut. `/insert_template` (étape 7bis réécrite a→f) lit le registre, masque les remotes déjà attribués à un autre projet et les refuse — sauf partage explicitement confirmé par l'opérateur, alors tracé `partagé: A + B` sur la ligne de chaque projet. Le remote retenu est écrit dans `rclone_backup.json` puis dans le registre. `/create_projet` (bloc rclone_backup) et `/init_projet` (Q4bis) délèguent à ce contrôle.
- `/init_projet` étape 4bis : la destination annoncée n'est plus codée en dur `googledrive:` mais `<remote de rclone_backup.json>`.
- `templates/rclone_backup/README.md` : règle « dédié par défaut, partage déclaré ». `templates/rclone_backup/analysis/garde_fou_collision.md` : 5 cas verrouillés du garde-fou (dont partage explicitement déclaré).
- Backup du kit repointé : `scripts/backup_file.py` (destination par défaut) et `close.md` étape 14bis passent de `googledrive:` (compte rayonnetoi@gmail.com) au remote dédié `vibeobs_drive` (compte servomorph14@gmail.com). Remote `vibeobs_drive` créé le 2026-09-06.

## v5.5 — 2026-09-06

### Modifié
- `/update` rejoué sur Appli_TSA_SDI_TDAH (kit v3.1 → v5.4) : `create_memory.md` scopé par zone déployé (correctif de l'écart signalé — la cible était sur une version antérieure à v3.31), `CLAUDE.md` fusionné sur le corps kit v5.4 (`### Inbox gateway` déplacée en SPECIFICITES), `start.md`/`close.md` déjà byte-identiques au kit (no-op).
- Écart de `/update` assumé et acté : quand le projet cible a un choix structurant incompatible avec une règle générique (ici : helper Ollama dans `scripts/` et non à la racine), ne pas forcer — documenter l'écart dans `CLAUDE.md` § Spécificités projet, ne pas copier le fichier générique, ne pas toucher `AGENTS.md`/`GEMINI.md` déjà présents.
- `roadmap_migration_close.md` : Phase 3 [FAIT], roadmap achevée (3/3), archivage proposé.
- `DEPLOYMENTS.md` : Appli_TSA_SDI_TDAH → v5.4 / 2026-09-06.

## v5.4 — 2026-09-06

### Ajouté
- Hooks de zone opt-in pour `/start` et `/close` : un fichier `<dossier_zone>/_contexte/on_start.md` ou `on_close.md` peut porter des sections `## Pré-synthèse` / `## Post-synthèse` (start, étapes 3-bis et 5-bis) et `## Pré-synthèse` / `## Fin` (close, étapes 2-bis et 14-ter), exécutées aux points d'ancrage correspondants. Absence de fichier ou de section : cycle inchangé. Non bloquant.
- `templates/on_start_TEMPLATE.md` et `templates/on_close_TEMPLATE.md` : contrats des sections de hook.

### Modifié
- `close.md` étape 10 (`python scripts/check_kit.py`) : exécutée uniquement si `scripts/check_kit.py` existe à la racine du projet, sinon saut direct à l'étape 12. Un `close.md` déployé dans un projet peut désormais aligner son corps générique sur le kit sans référencer de commande inexistante. Renvois « étape 11 » corrigés en « étape 12 ».
- `DOCUMENTATION/20_guides/sessions_start_close.md` : sous-section « Hooks de zone ».

## v5.3 — 2026-09-04

### Modifié
- Les fichiers d’instructions `.claude/CLAUDE.md`, `AGENTS.md` et `GEMINI.md` sont harmonisés à l’identique, après confirmation explicite de la source canonique ; le contrôle final compare leur hash SHA-256.

## v5.2 — 2026-09-04

### Modifié
- Pilote `Appli_TSA_SDI_TDAH` configuré avec les zones `TESTS`, `ONBOARD` et `RETOURS`, worktrees isolés et intégration manuelle ; les premiers cycles agents restent à valider.

## v5.1 — 2026-09-04

### Ajouté
- `/create_parallel_team` et `templates/parallel_agents/` : création d'équipes avec worktrees et branches `agent/<alias>` isolés ; les intégrations restent soumises à une validation explicite.
- Guide `DOCUMENTATION/20_guides/equipes_paralleles.md` et tests de contrat associés.

### Modifié
- `/create_com_agents` : les messages sont relevés via `messages.processing.md` afin de ne pas effacer une arrivée pendant un `/start` ; la racine agrège aussi ses agents directs quand une équipe existe.

## v5.0 — 2026-09-04

### Modifié
- Le kit et son dépôt GitHub sont renommés **VibeObs** ; les chemins, URLs, zones et sauvegarde interne associée sont alignés sur ce nom.
- `/create_projet_public` est remplacée par `/create_projet`, qui permet de choisir entre un dépôt Git local seul ou un dépôt GitHub public ou privé.
- Le backup rclone devient le template `rclone_backup`, avec choix explicite du remote Google Drive lors de l’insertion.

### Ajouté
- Template `netlify` pour initialiser et déployer un projet Netlify par CLI ou API REST.

## v4.7 — 2026-09-04

### Corrigé
- `templates/discord_com/bot.py` : deux sorties produites dans la même seconde ne sont plus confondues par une déduplication sur timestamp ; l’état de `queue.json` garantit l’envoi unique.
- `templates/discord_com/discord_loop.py` : `notify` attend désormais la prise en charge du bot, évitant l’écrasement d’une notification consécutive.

### Modifié
- `templates/discord_com/README_DISCORD_COM.md` : Bot Token documenté dans `.env` uniquement ; configuration JSON et sémantique de `notify` alignées sur le code.

## v4.6 — 2026-09-04

### Modifié
- Clôture de la zone Documentation : contexte et backlog alignés sur la livraison du contrôle qualité ; validation réelle du signal `/close` → Documentation reste à effectuer.

## v4.5 — 2026-09-04

### Ajouté
- `scripts/check_docs.py` : contrôle mécanique de la base `DOCUMENTATION/` (index, liens, doublons, frontmatter, taille, journal append-only et secrets potentiels), intégré comme gate à `/doc_sync`.

### Modifié
- `/close` : une information durable issue d’une autre zone est déposée sans doublon dans la file de triage de Documentation, sans modification automatique des documents de connaissance.
- `check_kit.py` : le contrôle CRLF examine désormais uniquement les fichiers versionnés, conformément à son contrat.

## v4.4 — 2026-09-04

### Modifié
- Protocole Roadmap (`.claude/CLAUDE.md` et son miroir) : lorsqu'une roadmap a toutes ses phases achevées, l'agent propose son archivage à l'utilisateur ; il ne l'effectue jamais sans accord explicite.
- Documentation de session : le guide `DOCUMENTATION/20_guides/sessions_start_close.md` précise cette règle.

## v4.3 — 2026-09-03

### Corrigé
- `templates/discord_com/bot.py` : `queue.json` n'était jamais remis à `idle` après un envoi non interactif (`discord_loop.py send` / `notify`). Dès le premier échange, tout message Discord suivant tombait dans la branche « réponse interactive » de `on_message` et n'était jamais transmis à Claude — un message sur deux perdu. `boucle_polling` repasse maintenant à `idle` sauf si `expect_reply` est posé (uniquement par `claude_bridge.envoyer`).
- `templates/discord_com/discord_loop.py` : `WAIT_TIMEOUT` 10 → 110 s (< timeout Bash 120 s) — supprime un tour de modèle complet entre chaque cycle `wait`, principale source de latence à vide. Poll interne `wait` 1 → 0,3 s.
- `templates/discord_com/bot.py` : `POLL_INTERVAL` 1 → 0,5 s ; ack « occupé » quand une commande est déjà en traitement (au lieu d'un silence).

### Modifié
- `.claude/commands/init_discord_mode.md` : étape 8 réécrite — procédure pas à pas pour récupérer le Bot Token (Developer Portal → application → Bot → Reset Token) et liste explicite de ce que le token n'est pas (Application ID / Client ID, Public Key, Client Secret).
- `templates/discord_com/` : `SETUP.md`, `DISCORD_SECURITY.md`, `README_DISCORD_COM.md`, `.env.example` alignés sur ce guidage.
- `.claude/commands/create_agent.md` : pour un agent Discord (dossier `DISCORD` ou rôle mentionnant Discord/bot), la commande demande désormais si le template `discord_com` doit être inséré dans le dossier de l'agent (défaut oui) ; insertion en [ECRITURE], configuration renvoyée à `/init_discord_mode`.

## v4.2 — 2026-08-31

### Ajouté
- `/create_projet_public` (`.claude/commands/`, kit uniquement) : crée un projet vierge de bout en bout — dossier sous `PROJETS_PARENT_DIR` (lu dans `.env`), dépôt GitHub public via `gh`, `git init` + premier commit + push, saisie d'une courte description appliquée au dépôt (`gh repo edit`), puis enchaînement automatique sur `/init_projet`.
- `.env.example` : gabarit de configuration locale (`PROJETS_PARENT_DIR`). `.env` ajouté au `.gitignore`.

### Modifié
- `roadmap_com_agents.md` : Phase 2 repointée sur `D:\ServOMorph\Meuniers` (`Roberto2` acté supprimé), tests réécrits pour les zones Meuniers.
- `roadmap_messages_zones.md` : Phase 1 mise en pause (pilote de remplacement à désigner, fusion éventuelle avec `roadmap_com_agents.md` à trancher).

### Connu
- Substitution des placeholders de `/init_projet` (étape 4) non robuste aux `\` des chemins Windows quand faite via `sed` : constaté sur l'init réel de `Stop_Motion_IA` (`zones.md` corrigé à la main). Suivi en action ouverte.

## v4.1 — 2026-08-29

### Retiré
- `templates/roberto/` supprimé du kit (`MACROS/`, `UI_WEB/`, `run.py`, `README.md`, `analysis/inventaire.md`, `.claude/zones.md`) : plus d'usage identifié, sa source `D:\ServOMorph\Roberto2` n'existe plus sur le disque. `MACROS/`, `UI_WEB/`, `run.py` (aucun équivalent trouvé dans `D:\ServOMorph\Roberto`) déplacés tels quels dans ce projet plutôt que perdus, note laissée dans son `_contexte/signals.md`.
- `roadmap_template_roberto.md` archivée dans `_archives/` (5/5 phases FAIT, template supprimé).
- `roadmap_workflow_quotidien.md` déplacée vers `D:\ServOMorph\Roberto` (Phases 3-5 encore ouvertes, code déjà hors du kit depuis le 2026-08-20).

### Modifié
- `README.md`, `.claude/commands/insert_template.md`, `tests_manuels.md` : retrait des références à `roberto` comme exemple de template existant.

## v4.0 — 2026-08-23

### Ajouté
- `/create_team` et `templates/team_TEMPLATE.md` : équipes d'agents hiérarchiques avec un coordinateur, manifeste `team.md`, agents et sous-équipes ; les alias, statuts et messages suivent la relation parent-enfant.
- `/init_intercom`, `/intercom_inbox`, `/intercom_listen`, `templates/intercom/` et `INTERCOM_AGENT.md` : messagerie locale inter-projets, à files append-only et traitement explicite des urgences, commune à Claude Code, Codex et autres agents.
- Guides DOCUMENTATION sur les équipes et la messagerie Intercom.

### Modifié
- `/init_projet` demande désormais si un agent seul ou une équipe doit être créée après l'initialisation.
- `/create_agent` accepte `parent=<alias_equipe>` ; le placeholder de zone parente devient `{{ALIAS_PARENT}}` afin de couvrir la racine comme les coordinateurs.
- `AGENTS.md`, README et le protocole de documentation intègrent Intercom.

## v3.40 — 2026-08-20

### Modifié
- `templates/roberto/` réduit : `MASCOTTE/` supprimée (extraite par l'utilisateur en projet standalone, `UI_WEB/mascotte/` conservé) ; `AUTOMATISATIONS/` et `com_telephone/` déplacés hors du kit vers `D:\ServOMorph\Roberto` (nouveau repo git). `templates/roberto/.claude/zones.md` et `README.md` (racine) mis à jour en conséquence.

## v3.39 — 2026-08-20

### Ajouté
- `templates/roberto/com_telephone/voice-code-bridge/server/server.js` : authentification par token (`AUTH_TOKEN`) sur l'UI mobile — cookie posé via `?token=`, WebSocket vérifié via `verifyClient`, `/send` restreint à `127.0.0.1`. Chargement d'un fichier `.env` local (`loadEnvFile`).

### Modifié
- `templates/roberto/com_telephone/voice-code-bridge/README.md` : section Authentification, procédure de lancement.
- `templates/roberto/com_telephone/voice-code-bridge/.gitignore` : `server/.env` ajouté.

## v3.38 — 2026-08-20

### Ajouté
- `templates/roberto/com_telephone/_commands/com_stop.md` : arrêt complet du prototype "assistant vocal" (3 process + Monitor) en une seule commande.
- `templates/roberto/com_telephone/README.md` : règle de style pour les réponses envoyées via `POST /send` (reformulation courte/orale, jamais recopiée d'un fichier).

### Modifié
- `templates/roberto/com_telephone/voice-code-bridge/server/tts_server.py` : débit TTS ralenti (`SynthesisConfig(length_scale=1.25)`).
- `templates/roberto/AUTOMATISATIONS/workflows/quotidien/decisions.md` (+ `quotidien.md`, `AUTOMATISATIONS/README.md`) : la liste de décisions n'est plus jamais réinitialisée ni archivée à chaque lancement — roadmap vivante à cases à cocher, cochée seulement après validation explicite de l'utilisateur.
- `templates/roberto/com_telephone/voice-code-bridge/mobile/app.js` : suppression du timeout de 30s qui fermait automatiquement l'écran vocal.

## v3.37 — 2026-08-19

### Ajouté
- `templates/roberto/com_telephone/_commands/com_manager.py` + `com_manager.md` : commande Claude Code unique pour démarrer/arrêter/vérifier les 3 processus du prototype "assistant vocal" (Node, STT Whisper, TTS Piper), avec activation automatique de la surveillance de `messages.log`.
- `templates/roberto/com_telephone/README.md` : vue d'ensemble du dossier.
- UI vocale du prototype : état "réflexion" (cercle orange), bouton pause micro (suspendre la capture sans quitter l'écran vocal).

### Corrigé
- `com_manager.py` : `taskkill` sans `/T` laissait le vrai serveur Python orphelin après un `stop` (le lanceur `py -3.11` spawn un processus enfant distinct) — corrigé.

## v3.36 — 2026-08-19

### Ajouté
- Prototype "assistant vocal distant pour Claude Code" (`templates/roberto/com_telephone/voice-code-bridge/`) : PWA mobile en chat, WebSocket, capture audio (`MediaRecorder`) avec détection de silence, transcription Whisper locale (`faster-whisper`, port 5001), réponses traitées par Claude Code via surveillance de `messages.log`, synthèse vocale Piper locale (voix `fr_FR-siwis-medium`, port 5002), lecture automatique en boucle conversationnelle continue. Testé de bout en bout en conditions réelles (iPhone/Safari, tunnel Cloudflare existant).

### Corrigé
- Web Speech API du navigateur écartée pour le STT (non supportée sur Safari/iOS) au profit de `MediaRecorder` + Whisper serveur. Lecture audio automatique bloquée par Safari (politique autoplay) contournée par déblocage d'un élément `<audio>` au moment du geste utilisateur initial.

## v3.35 — 2026-08-18

### Modifié
- Mission ROBERTO (`Appli_TSA_SDI_TDAH`, hors dépôt kit) : lecture croisée accordée à la zone `roberto` vers `_contexte/signals.md`/`contexte.md` racine (lecture seule), après constat que la zone travaillait sans le contexte global du projet. Fusion des zones écartée (casserait l'isolation voulue par le système de zones) au profit d'une lecture ciblée. Mission mise en pause à la demande de l'utilisateur après clôture des Phases 1-2 de sa roadmap ; reprise prévue sur la zone globale.

### Corrigé
- Problème réel découvert et corrigé côté `Appli_TSA_SDI_TDAH` : une session `/close roberto` avait écrit sa synthèse dans les fichiers `_contexte/` racine du projet cible au lieu de ceux de la zone `roberto`, laissant la mémoire de cette zone figée depuis sa création — resynchronisée.

## v3.34 — 2026-08-18

### Modifié
- Mission ROBERTO (`Appli_TSA_SDI_TDAH`, hors dépôt kit) réorientée : analyse a posteriori du relai `skills/chatgpt-orchestrateur/` montrant qu'il ne fait pas d'économie de tokens côté Claude sur des tâches courtes (composer une délégation avec code de référence inline coûte autant que l'écrire directement, captures d'écran en surcoût net) — plus-value réelle retenue : test d'autonomie et journalisation. Suite de la mission reprise en travail direct.
- Zone-agent `roberto` créée dans `Appli_TSA_SDI_TDAH` via `/create_agent` (mode création sur un dossier déjà riche en contenu, périmètre étendu à `scripts/`/`_contexte/` racine).

### Corrigé
- Incohérence détectée dans `templates/agent_role_TEMPLATE.md` : la section "Invariants" est un texte fixe non paramétré qui contredit tout périmètre étendu (`{{ECRITURE_ETENDUE}}`) accordé dans la section "Périmètre" — corrigée à la main sur la charte de l'agent `roberto`, template lui-même non modifié (proposition P14 tracée dans `base_connaissances/ameliorations_create_agent.md`).

## v3.33 — 2026-08-18

### Ajouté
- `roadmap_reprise_multicompte.md` : détection de fin de session ChatGPT et reprise automatique multi-compte Google. Phases 1 et 2 terminées.
- Suivi de tokens estimés par agent (`usage.json`, `maj_usage.ps1`) et par compte Google (`comptes_usage.json`/`compte_actif.json`, statuts actif/inactif/epuise, `definir_compte_actif.ps1`/`maj_compte_usage.ps1`), avec alerte de seuil propagée par `log_echange.ps1`.
- `comptes_google.json` (13 comptes Google autorisés, mapping profil Chrome) et `ouvrir_nouveau_compte.ps1` (ouverture automatique d'une nouvelle fenêtre Chrome sur le prochain compte disponible, round-robin).
- `skills/chatgpt-orchestrateur/SKILL.md` : section suivi des tokens/comptes, section sur le risque de vol de focus (`SetForegroundWindow`) découvert en conditions réelles.

### Modifié
- Validation grandeur nature du skill `chatgpt-orchestrateur` sur la mission ROBERTO (`Appli_TSA_SDI_TDAH`, hors dépôt kit) : Flux A de la state machine du testeur Marie implémenté et testé de bout en bout par délégation à ChatGPT (10 étapes, 29 tests).

## v3.32 — 2026-08-18

### Ajouté
- `skills/chatgpt-orchestrateur/` : premier skill Claude Code du kit (dossier `skills/` jusque-là vide). Pilote une boucle où une IA en session web gratuite (ChatGPT en premier, généricisé via un paramètre `-Agent` pour en accueillir d'autres) sert d'orchestrateur donnant des instructions à Claude Code.
- Persistance de l'état de mission en fichiers Markdown par agent (`etat.md`, `decisions.md`, `questions_ouvertes.md`, `echanges/`) et journal léger `log.jsonl` (une ligne par échange) pour analyse ultérieure de la communication propre à chaque agent.
- 5 scripts PowerShell (`skills/chatgpt-orchestrateur/scripts/`) : `init_agent.ps1`, `maj_etat.ps1`, `log_echange.ps1`, `generer_reprise.ps1` (état géré sans réécriture manuelle de fichiers, économie de tokens), `coller_et_envoyer.ps1` (envoi automatique clic + collage + Entrée vers la fenêtre de l'orchestrateur, ciblée par position écran/processus, échec propre sans deviner en cas d'ambiguïté).
- Règle actée : les réponses de l'orchestrateur doivent toujours être en un seul bloc Markdown prêt à copier, sans commentaire hors bloc.

### Corrigé
- `Get-Content -Raw` sans `-Encoding UTF8` corrompait les accents des fichiers relayés à l'orchestrateur — encodage forcé dans tous les scripts du skill.

## v3.31 — 2026-08-18

### Ajouté
- `/create_memory [alias_zone] [contenu]` : mémoire scopée par zone — si le premier mot de l'argument correspond à un alias de `.claude/zones.md`, l'entrée est écrite dans `<dossier_zone>/_contexte/memory.md` au lieu de `.claude/memory.md` racine. Sans alias reconnu, comportement inchangé (mémoire globale).
- `/start` (étape 2c) : charge `_contexte/memory.md` de la zone résolue s'il existe.

### Modifié
- `.claude/CLAUDE.md`, `templates/.claude/CLAUDE.md` : section "Mémoire projet" décrit les deux niveaux (globale / zone).
- `Protocole_start_close_context.md` : section `/create_memory` mise à jour.
- `README.md` : bullet `/create_memory` et section "État actuel" mis à jour.

## v3.30 — 2026-08-18

### Corrigé
- `templates/discord_com/` : faille de sécurité corrigée — le bot token transitait par Claude (lu/écrit dans `config_bot_discord.json`). Déplacé dans `discord_com/.env`, créé/rempli exclusivement par l'utilisateur ; `config_bot_discord.json` réduit à `enabled`/`channel_id`. `bot.py` lit désormais le token via `os.environ`/`python-dotenv`.

### Ajouté
- `templates/discord_com/.env.example` : nouveau fichier exemple pour le token.

### Modifié
- `templates/discord_com/requirements.txt` : ajout de `python-dotenv`.
- `templates/discord_com/config_bot_discord.example.json` : `bot_token` retiré.
- `templates/discord_com/SETUP.md`, `DISCORD_SECURITY.md` : workflow `.env` documenté.
- `.claude/commands/init_discord_mode.md` : règle absolue sur le token (jamais lu/écrit par Claude), vérifications de présence via commande shell à sortie booléenne uniquement.
- `README.md` : section "État actuel" mise à jour.
- `/init_discord_mode` testée en conditions réelles pour la première fois (insertion + configuration + validation confirmées sur un projet cible réel).

## v3.29 — 2026-08-17

### Ajouté
- `.claude/commands/init_discord_mode.md` : commande kit-only `/init_discord_mode <chemin_projet_cible>` — insère `templates/discord_com/` (délègue à `/insert_template`) puis guide la configuration jusqu'à un bot opérationnel (token, Application ID/invitation OAuth2, Message Content Intent, channel_id, dépendances, validation `bot_manager.py status`/`!ping`).

### Modifié
- `scripts/check_kit.py` : `init_discord_mode.md` ajouté à `KIT_ONLY_COMMANDS`.
- `README.md` : ligne `/init_discord_mode` ajoutée à "Ce que ça fait".

## v3.28 — 2026-08-17

### Corrigé
- `templates/discord_com/bot.py` : `CHANNEL_ID` comparé en `str` vs `int` (tout message entrant silencieusement ignoré, quel que soit l'état de l'intent) — corrigé par `int(CONFIG["channel_id"])`.
- `templates/discord_com/bot.py` : ordre de priorité dans `on_message` — la vérification `commands.json == idle` court-circuitait `queue.json == waiting`, cassant `claude_bridge.envoyer()`/`discord_loop.py send` dès que `commands.json` était au repos (état normal). Inversé : `queue.json waiting` vérifié en premier.
- Blocage `403 Forbidden — Missing Access` résolu : cause confirmée, bot jamais invité sur le serveur.

### Modifié
- `templates/discord_com/SETUP.md`, `README_DISCORD_COM.md` : étape d'invitation du bot rendue concrète (Application ID + URL OAuth2), dépannage enrichi (`403`, intent, mismatch `channel_id`).

## v3.27 — 2026-08-17

### Ajouté
- `templates/notification/` : notification systray (icône + bulle Windows), alternative à `templates/overlay/` (template 2) — affiche le nom de l'agent/zone et le message, focus automatique de la fenêtre de l'agent au clic (remontée de la chaîne des processus parents jusqu'au premier disposant d'une fenêtre principale), fermeture au clic. Fermeture auto désactivée par défaut (`-DurationSeconds` = 0). Inclut `_commands/afficher_notification.md`.

### Corrigé
- `templates/notification/start_notification.ps1` : bulle non affichée lorsque `ShowBalloonTip` était appelé immédiatement après création de l'icône (ignoré par l'Explorateur Windows) — appel désormais différé de 300ms.

## v3.26 — 2026-08-17

### Ajouté
- `templates/overlay/` : overlay plein écran, opacité réduite, contour néon bleu foncé animé — affiche le nom de l'agent/zone qui l'a déclenché puis « J'ai fini !!! ». Fermeture par `Esc`/clic ou automatique (5s par défaut). Même stack WinForms/PowerShell que `templates/control_PC/`. Inclut `_commands/afficher_overlay.md`.
- `tests_manuels.md` : file d'attente des contrôles manuels non validés (validation de la nouvelle destination `ROBERTO/` d'`/insert_template`, test du template `overlay` en conditions réelles).

### Modifié
- `.claude/commands/insert_template.md` : sans `dossier_destination` fourni, la destination par défaut devient `<projet_cible>/ROBERTO/` (nom fixe, centralise tous les templates insérés) au lieu de la racine du projet cible.

## v3.25 — 2026-08-16

### Ajouté
- `.claude/commands/cherche_fonction.md` : recherche générique d'une fonctionnalité déjà codée dans d'anciens projets, dossiers cibles toujours redemandés à chaque appel.
- `templates/discord_com/` : intégration Discord ↔ Claude Code généricisée depuis `Agents_IA_V2\Templates\_discord_integration\` (bot.py, bot_manager.py, claude_bridge.py, discord_loop.py, docs, commande `/discord_loop`). Commandes autonomes spécifiques au projet source retirées de `bot.py`.

### Corrigé
- Trois incidents de sécurité traités pendant le test du template (token réel affiché en chat puis régénéré par l'utilisateur, token écrit par erreur dans le fichier `.example.json` du template puis restauré en placeholder, token placé hors du dossier gitignored puis déplacé) — aucun n'a atteint l'historique git. `.gitignore` complété (`discord_com/config_bot_discord.json`, `discord_com/bot.pid`).

## v3.24 — 2026-08-16

### Corrigé
- Corruption d'encodage de `templates/control_PC/database/control_pc.sqlite` (table `discoveries`, 6 lignes `appli_tsa_sdi_tdah` du 2026-08-14, accents remplacés par des `?` littéraux). Cause confirmée : insertion manuelle via CLI shell (codepage non-UTF8) — `discover_right_window.py` n'écrit jamais en base (vérifié par lecture du script). 6 lignes irrécupérables supprimées, 5 ré-observées en conditions réelles sur l'application ouverte (captures + clics confirmés) et réinsérées via le module `sqlite3` Python (encodage vérifié correct). Écran Onboarding restant, non ré-observable sans `Reset DB` assumé.

## v3.23 — 2026-08-15

### Ajouté
- `.claude/commands/insert_template.md` : commande générique d'insertion d'un template (`templates/<nom>/`) dans un projet cible — résolution des placeholders `{{NOM_PROJET}}`/`{{ALIAS_PROJET}}`/`{{DATE}}`, jamais d'écrasement silencieux d'un fichier déjà présent, blocage explicite sur token inconnu.
- `templates/roberto/` : template extrait et généricisé depuis `D:\ServOMorph\Roberto2` (MACROS, MASCOTTE, UI_WEB, scripts racine) — écart détecté vs l'inventaire Phase 1 corrigé (deux scripts `MACROS/tester_*_opencode.py` avaient un chemin absolu en dur, remplacé par une résolution relative `Path(__file__)`).

### Corrigé
- Testé de bout en bout sur un projet cible de test : idempotence vérifiée (fichier déjà présent laissé intact), placeholders résolus sans reste, code Python compilable, aucun chemin résiduel vers `Roberto2`. `roadmap_template_roberto.md` close (5/5 phases FAIT).

## v3.22 — 2026-08-15

### Ajouté
- `roadmap_template_roberto.md` : commande générique d'insertion de template + template `roberto` extrait de `D:\ServOMorph\Roberto2` comme cas d'usage. Phase 1 (inventaire fichier par fichier) FAIT : `templates/roberto/analysis/inventaire.md` produit (noyau fonctionnel identifié, dépendances `pywin32`/`pyautogui`/`pywebview`, aucun chemin absolu en dur dans le code Python source).

## v3.21 — 2026-08-15

### Corrigé
- Template `control_PC` validé en conditions réelles sur la fenêtre LinkedIn : journal vivant confirmé (log ajouté visible immédiatement dans le halo), reconnaissance par empreinte confirmée (titre de fenêtre vs signature `control_pc.sqlite`), macro `linkedin.planifier_un_post` déroulée jusqu'à l'écran de confirmation sans déclencher l'action finale — statut passé à `validée` en base.

### Ajouté
- Signal ouvert : corruption d'encodage détectée dans `control_pc.sqlite` (accents perdus sur des lignes `discoveries` du 2026-08-14), à corriger.

## v3.20 — 2026-08-14

### Ajouté
- Template `control_PC` : halo violet autour de la fenêtre contrôlée, arrêt global `Esc`, journal vivant et détection visuelle prudente.
- Organisation de macros par application, workflows composés et schéma SQLite local pour conserver les applications, constats vérifiés et macros validées.
- Macro LinkedIn de préparation d'un post planifié, arrêtée volontairement avant la confirmation finale.

## v3.19 — 2026-08-13

### Phase 6 — Dé-duplication documentaire (FAIT)
- **Défaut ⑥** : `Protocole_start_close_context.md` : 316 lignes de changelog dupliqué (47 % du fichier) remplacées par un renvoi à `CHANGELOG.md`. Version mise à jour (v2.3 → v3.18).
- **Défaut ⑧** : `README.md` § "État actuel" : réduit de 29 lignes (8 versions empilées) à 5 lignes max, aligné sur `contexte.md`, avec renvoi à `CHANGELOG.md`.
- **Défaut ⑦** : `llms.txt` : ajouté les 4 commandes kit-only (`/create_agent`, `/create_com_agents`, `/cherche_meilleure_action`, `/doc_sync`) et le dossier `scripts/` (`backup_file.py`, `deploy_create_memory.py`).
- **Défaut ⑨** : `base_connaissances/INDEX.md` : mention explicite de la date de gel (2026-07-17, 12 projets) + renvoi à `DEPLOYMENTS.md` pour la liste complète (~22 projets).

## v3.18 — 2026-08-13

### Modifié
- Racine du kit nettoyée (16→10 fichiers) suite à un audit structurel : `scripts/` (`backup_file.py`, `deploy_create_memory.py`) et `_archives/` (`roadmap_agents.md`, `note_conception_create_agent.md`, `roadmap_agents_explained.html`) créés ; `TEST_CREATE_AGENT_RESULTS.md` et `ameliorations_create_agent.md` déplacés dans `base_connaissances/`. Références réparées dans `.claude/commands/create_agent.md` et `close.md`. `README.md` § "Structure du kit" réécrit.
- `roadmap_refacto_kit.md` créée : 6 phases pour traiter la cause commune identifiée (vérité dupliquée sur 5 emplacements sans contrôle mécanique) — normalisation LF, `scripts/check_kit.py`, rotation `signals.md`, correctifs de divergence kit/template, dé-duplication documentaire.
- `_contexte/signals.md` : **rotation appliquée** (Phase 4) — 21 anciennes sessions (508→58 lignes, 46→12.6 KB) déplacées vers `_contexte/archive_sessions.md` (544 lignes, 36 KB, format append-only). Seule la dernière session conservée dans `signals.md`. Historique reste consultable via `archive_sessions.md` (non chargé par `/start`).
- `_contexte/archive_sessions.md` : créé, contient les 21 sessions archivées (2026-07-26 → 2026-08-13).
- `.claude/commands/close.md` et `templates/.claude/commands/close.md` : étape 4 mise à jour pour implémenter la rotation automatique (déplacement vers `archive_sessions.md` si >1 session).
- `Protocole_start_close_context.md` : section "Format canonique de `signals.md`" mise à jour avec la documentation de la rotation.

## v3.17 — 2026-08-13

### Ajouté
- `/init_projet` propose désormais, si le projet cible n'est pas sous git, d'automatiser un backup miroir du dossier vers Google Drive à chaque `/close` (nouveau script `backup_project.py`, `rclone sync` avec exclusions standard). Si accepté : le script est copié dans le projet cible et une étape est injectée dans le bloc `SPECIFICITES PROJET` de son `close.md` (avec le `allowed-tools` correspondant).

## v3.16 — 2026-08-13

### Ajouté
- Nouvelle commande `/create_com_agents <chemin_projet_cible>` : installe un mécanisme de communication en étoile agent↔orchestrateur (`_contexte/statut.md` pull écrasé à chaque `/close` d'une zone-agent, `_contexte/messages.md` push purgé à chaque `/start` de la zone destinataire, agrégation automatique des statuts à chaque `/start` racine) dans un projet cible déjà initialisé — unifie 3 mécanismes existants non propagés (`roadmap_messages_zones.md`, `statut.md` ad hoc de Roberto2/MASCOTTE, `synthese_agents.md` de jeu_zombies). Suivie par `roadmap_com_agents.md` (nouveau).
- Pilote réel effectué sur Roberto2 (Phase 2 de la roadmap, en cours).

### Corrigé
- Bug constaté lors du pilote : une étape conditionnelle de `start.md` placée après un paragraphe de synthèse narrative est sautée à l'exécution réelle. Corrigé en plaçant les deux étapes `create_com_agents` adjacentes, tôt dans la procédure (juste après le chargement de charte), documenté dans `create_com_agents.md` pour éviter la régression sur les futures installations.

## v3.15 — 2026-08-12

### Corrigé
- `create_memory.md` manquait à l'étape 3 d'`init_projet.md` (jamais propagé aux nouveaux projets) : ligne ajoutée.
- Déploiement rattrapé sur les 22 projets réels de `DEPLOYMENTS.md` (2 sans dépôt git, `Open_Code_Apprentissage` toujours introuvable) via nouveau script `deploy_create_memory.py`.

## v3.14 — 2026-08-12

### Ajouté
- Sauvegarde automatique de `DEPLOYMENTS.md` vers Google Drive, intégrée à `/close` du kit (étape 12bis, optionnelle, confirmation utilisateur requise, kit uniquement — non propagée au template générique). Script `backup_file.py` (nouveau, racine du kit) : sauvegarde horodatée d'un fichier via `rclone copyto`, réutilise la configuration Google Drive déjà authentifiée. Destination `googledrive:BackUps/claude-vibecoding-kit/`.

### Corrigé
- Corruption locale de `.claude/commands/close.md` (caractère isolé "e" avant l'étape 12) restaurée.

## v3.13 — 2026-08-11

### Ajouté
- Commande locale `/create_agent` créée dans `jeu_espace` (hors dépôt kit) : donne à l'orchestrateur (zone racine) la capacité de créer lui-même des agents dans son projet, sans passer par le kit. Copie autonome — templates `agent_role_TEMPLATE.md` et `_contexte/` embarqués localement — sans écriture dans les fichiers de bookkeeping du kit (`AGENTS_REGISTRY.md`, `ameliorations_create_agent.md`) ni phase `[AUDIT]`. Expérimentation isolée à `jeu_espace`, aucun template du kit modifié, jamais testée en conditions réelles.

## v3.12 — 2026-08-10

### Ajouté
- Agent `review` créé dans `jeu_zombies` (revue de code continue, sans production de code) via `/create_agent`.
- Feature "synthèse agents pour l'orchestrateur" conçue et implémentée en expérimentation, limitée au projet `jeu_zombies` (hors dépôt kit) : chaque zone-agent écrit une synthèse à `/close` dans un fichier partagé, la zone racine la lit à `/start` et propose des actions. Suivie par `roadmap_synthese_agents.md` (jeu_zombies) ; propagation au kit conditionnée au bilan de sa Phase 3.

## v3.11 — 2026-08-08

### Corrigé
- Vérification réelle (fetch + status) des 18 dépôts concernés par le correctif v3.10 : contrairement à l'état déclaré, 13 d'entre eux (robert-ia, Jeu pour Nino, JeGeekUtile, TableauDeBord, IA-TSA, La Rev, IA_V7, jeux_vibecoder, AutoClaude, Projet_de_reve, site_internet_Sereniatech_V2, jeu_espace, Roberto) avaient un commit local jamais poussé. Poussés sur confirmation utilisateur. `Lieux_Hybrides` reste sans upstream, décision antérieure assumée.

## v3.10 — 2026-08-05

### Corrigé
- Propagation v3.9 du `git push` automatique : l'instruction était restée dans le bloc "Spécificités projet" des 18 close.md concernés (15 propagés + 3 zones test antérieures) au lieu d'une étape native numérotée comme dans `close.md` du kit. Corrigée et commitée sur les 18 fichiers ; push laissé en attente de confirmation utilisateur.
- Corruption locale non commitée du `close.md` du kit (étape 11 "Effectuer un commit git" effacée, jamais commitée) détectée et restaurée via `git checkout` en début de session.

## v3.9 — 2026-08-04

### Ajouté
- `git push` automatique (ex-étape 11bis en test) promu en étape native (12) de la procédure `/close` — décision "garder" actée. Intégré à `templates/.claude/commands/close.md` et `.claude/commands/close.md` du kit.

### Modifié
- Propagation du push automatique à 15 projets déployés avec remote git (`close.md` modifié, bloc "Spécificités projet"), commité dans les 15, poussé dans 14 (`Lieux_Hybrides` sans upstream configuré, laissé en commit local sur décision explicite).

## v3.8 — 2026-08-04

### Ajouté
- `git push` automatique (étape 11bis de `/close`) étendu à une 4ème zone en test : `crea_zik` (hors template, hors dépôt kit).

### Corrigé
- `.claude/commands/doc_sync.md` (kit) : corruption pré-existante du frontmatter (`a---` au lieu de `---`) corrigée.

## v3.7 — 2026-08-02

### Ajouté
- `.claude/commands/close.md` (kit uniquement, hors template) : étape 11bis en test — `git push` automatique après le commit. Même ajout appliqué manuellement dans `Appli_TSA_SDI_TDAH` et `VisioAide` (hors dépôt kit). Décision garder/écarter/propager au template à trancher ultérieurement.

## v3.6 — 2026-08-01

### Ajouté
- `templates/GEMINI.md` : nouveau template, équivalent `CLAUDE.md` spécifique à Gemini.
- `.claude/commands/init_projet.md` : nouvelle question 8 proposant la création de `GEMINI.md` (jamais automatique, jamais écrasé s'il existe déjà — même logique que la question 7 sur `AGENTS.md`).
- `.claude/commands/update.md` : étape 7 renommée "AGENTS.md et GEMINI.md (optionnels)", traite désormais les deux fichiers en parallèle (numérotation des étapes inchangée).

## v3.5 — 2026-07-31

### Ajouté
- `.claude/commands/create_agent.md` : nouvelle étape `[SORTIE]` (étape 10) — propose de copier dans le presse-papier un message court de mise à jour pour l'agent racine du projet cible, résumant les agents créés lors de l'appel (une seule fois même en création en lot) ; n'écrit rien dans les fichiers du projet cible. Renumérotation du récapitulatif final (10→11) et de la phase `[AUDIT]` (11→12).

## v3.4 — 2026-07-31

### Corrigé
- `.claude/commands/create_agent.md` : suppression d'une ligne parasite (`" pl"`) introduite accidentellement, corrompant le marqueur de fin de bloc "Spécificités projet".
- Rattrapage de commit : rétrospectives de sessions antérieures (agents notes/narrateur/data sur Open_Code_Apprentissage, agent communication sur Moulin du Sud) restées non commitées malgré des clôtures annoncées comme terminées, désormais intégrées au dépôt.

## v3.3 — 2026-07-30

### Ajouté
- Base de connaissances `DOCUMENTATION/` (pattern "progressive disclosure" : `INDEX.md` catalogue + docs individuels) introduite comme feature générale du kit. `templates/.claude/commands/close.md` : nouvelle étape 7 conditionnelle proposant une entrée/MAJ dans `DOCUMENTATION/` en fin de session (jamais automatique, sur confirmation). `templates/.claude/CLAUDE.md` : nouvelle section "Base de connaissances".
- `templates/AGENTS.md` : nouveau template, équivalent `CLAUDE.md` pour les agents non-Claude (Codex, ChatGPT, Gemini...). Jamais créé automatiquement : `/init_projet` (nouvelle question 7) et `/update` (nouvelle étape 7) le proposent sur confirmation explicite à chaque exécution (sautée en mode batch `all`), et ne l'écrasent jamais s'il existe déjà.

### Modifié
- `.claude/commands/update.md` : renumérotation des étapes 8→11 suite à l'insertion de l'étape 7 (AGENTS.md).
- `templates/.claude/commands/close.md` : renumérotation des étapes 8→13 suite à l'insertion de l'étape 7 (base de connaissances).

## v3.2 — 2026-07-30

### Modifié
- `.claude/commands/create_agent.md` : le dossier de l'agent (créé ou converti) est désormais normalisé en MAJUSCULES pour une meilleure reconnaissance visuelle dans l'arborescence du projet ; l'alias de zone reste en minuscules. En mode conversion, un dossier existant à la casse non conforme est renommé (`git mv` si suivi par git) et le chemin mis à jour dans `zones.md`.

## v3.1 — 2026-07-28

### Ajouté
- `CLAUDE.md` (kit + template) : nouvelle section "Tests manuels" — utiliser `tests_manuels.md` (racine du projet) comme file d'attente exhaustive des contrôles manuels non validés ; ajout systématique d'un test en attente, suppression immédiate de sa section une fois validé, vidage intégral du fichier quand tous les tests sont validés.
- `CLAUDE.md` (kit + template), section "Honnêteté" : nouvelle sous-section "Déclencheurs de vérification" — règles mécaniques (nommer un fichier implique l'avoir lu dans la session, chiffres de `signals.md`/`contexte.md` datés donc à revérifier, vocabulaire de vérification réservé à un appel d'outil réel, absence d'information à questionner plutôt qu'affirmer), suite à une affirmation non vérifiée faite en session.

## v3.0 — 2026-07-26

### Modifié
- `.claude/commands/create_agent.md` réécrite : procédure structurée en phases nommées (`[PREFLIGHT]`/`[COLLECTE]`/`[ECRITURE]`/`[SORTIE]`/`[AUDIT]`), tous les renvois internes utilisent désormais l'ancre de phase plutôt qu'un numéro d'étape. Une seule interaction utilisateur groupée en `[COLLECTE]` au lieu de plusieurs questions séquentielles.
- Mode **conversion** formalisé (P12) : détection explicite d'une zone déjà enregistrée dans `zones.md` pointant vers le dossier demandé ; ne crée que ce qui manque (`agent_role.md`, `_contexte/`), ne touche jamais `zones.md` ni un `signals.md` déjà présent, propose la mise à jour de la section stack de `contexte.md` seulement si vide/générique.
- Analyse de `{{STACK}}` (P13) conditionnée au mode et à l'état de `contexte.md` — plus de scan systématique du projet cible en mode conversion si le contexte existe déjà.
- Règle `{{ALIAS_RACINE}}` (P11) : ne retient la première ligne de `zones.md` que si elle correspond effectivement à la racine du projet cible ; sinon la ligne "Zone parente" est omise de la charte générée plutôt que laissée vide.
- Nouvelle phase `[AUDIT]` : analyse à froid de `create_agent.md` elle-même (pertinence des ajouts, économie de tokens, construction, régression), déclenchée uniquement sur demande explicite et seulement sur le modèle Opus ; sortie obligatoire dans `ameliorations_create_agent.md`.
- `templates/agent_role_TEMPLATE.md` : placeholder `{{NOM_AGENT}}` renommé en `{{DOSSIER_AGENT}}` (doublon supprimé, un seul placeholder pour le nom du dossier).

## v2.26 — 2026-07-21

### Ajouté
- `AGENTS_REGISTRY.md` (racine du kit, hors git — cf. `.gitignore`) : registre centralisé de tous les agents créés, tous projets confondus (alias, projet, chemin absolu, rôle, date de création, verdict, retex résumé avec renvoi vers `TEST_CREATE_AGENT_RESULTS.md`/`ameliorations_create_agent.md`). Peuplé rétroactivement avec les 4 agents existants (com, memory, web, linkedin).
- `/create_agent` : nouvelle étape 10, ajoute automatiquement une ligne à `AGENTS_REGISTRY.md` à chaque création d'agent (verdict initial "à évaluer", à mettre à jour manuellement ensuite). Étape de rétrospective Opus renumérotée en étape 11.

## v2.25 — 2026-07-21

### Ajouté
- `/cherche_meilleure_action [décision]` (kit uniquement, non propagée) : commande d'aide à la décision. Charge le contexte réel de la zone (`signals.md`, `contexte.md`, `roadmap`), énumère les options candidates sans en inventer, les évalue selon des critères explicites (impact, effort, risque, dépendances, urgence, alignement), applique les garde-fous d'honnêteté de `CLAUDE.md` (méta-travail, prompt theater, option sans valeur), recommande une action et se termine par une question de confirmation à l'utilisateur. Modèle : Opus.

### Corrigé
- `/create_agent` : première ligne du frontmatter corrompue (`u---`) rétablie en `---` — le YAML de la commande était cassé.

## v2.24 — 2026-07-21

### Ajouté
- `/close` : nouvelle étape 11, bilan des résidus non commités (`git status --short`) en fin de session, purement informatif — sans action automatique (Lot 1, proposition 1.3).
- `CLAUDE.md` : section "Données sensibles" activée — `/init_projet` pose désormais une question dédiée (Q6) et `/update` la pose une fois si la section n'a jamais été renseignée ; rappel générique ajouté ("jamais de secret en dur, stockage hors git, accès via service/API") (Lot 1, proposition 1.7).
- `CLAUDE.md` : nouvelle section "Modèles recommandés" (Haiku start / Sonnet close / Opus plans-debug / Opus refacto-migration structurelle) (Lot 1, proposition 2.4).
- `CLAUDE.md` : section Roadmap, "Contenu des phases" — un benchmark reproductible à N cas verrouillés peut servir de gate de phase pour un comportement critique difficile à tester unitairement (Lot 1, proposition 2.5).

### Modifié
- `/close` étape 4 : les sections vides de `signals.md` (Questions ouvertes, Échéances, Blocages, Contexte chaud) sont désormais omises entièrement plutôt qu'affichées sans puce ; recréées seulement si elles redeviennent non vides.
- `/close` étape 5 : limite de 5 lignes par entrée de "Décisions structurantes" dans `contexte.md`.
- `templates/_contexte/signals.md` : sections vides retirées du gabarit initial (ne restent que "Actions ouvertes" et "Dernière session").

## v2.23 — 2026-07-21

### Modifié
- `/create_agent` réécrite pour s'exécuter toujours depuis le kit et prendre le projet cible en premier argument (`<chemin_projet_cible> <dossier> [rôle]`), au lieu de résoudre le working directory courant. Décision utilisateur : la commande n'est plus jamais copiée dans les projets cibles.
- Nouvelle étape 2b : vérifie que le `start.md` du projet cible charge bien la charte automatiquement avant de créer l'agent ; sinon avertit et demande confirmation explicite (P6, friction observée lors du premier test end-to-end réel — friction déjà rencontrée sur La Rev, corrigée après coup via `/update`).
- `agent_role_TEMPLATE.md` : précise que l'agent peut mettre à jour son propre `_contexte/` via `/start`/`/close`.

### Supprimé
- `templates/.claude/commands/create_agent.md` (copie miroir devenue incohérente avec la commande qui ne se copie plus dans les projets). `doc_sync.md` et `update.md` mis à jour en conséquence.

### Ajouté
- `TEST_CREATE_AGENT_RESULTS.md` (racine du kit) : journal réutilisable pour la période de test end-to-end de `/create_agent`, un test par entrée.
- Premier test end-to-end réel de `/create_agent` (agent `web` créé dans La Rev) : détail dans `TEST_CREATE_AGENT_RESULTS.md` et `ameliorations_create_agent.md`. Propositions P6 (implémentée) à P10 (différées, hors périmètre incrémental) consignées.
- `/update` exécuté sur La Rev (v2.13 → v2.22 au moment de l'update), corrigeant l'absence de l'étape 2b dans son `start.md`.

## v2.22 — 2026-07-21

### Modifié
- Phase 4 de `roadmap_agents.md` (rétrospective bootstrap agents) : `create_agent.md` (kit + template) capte désormais le **rôle durable** de l'agent (rejette une formulation en tâche unique, friction observée sur COM) et demande si l'agent doit **écrire hors de son dossier** (friction observée sur MEMORY/`backend/`). Nouveau placeholder `{{ECRITURE_ETENDUE}}` dans `agent_role_TEMPLATE.md`.
- `ameliorations_create_agent.md` créé à la racine du kit : journal des frictions et améliorations de la commande (sortie concrète, décision 6 du cadrage).

### Corrigé
- `templates/.claude/commands/update.md` désynchronisé de sa paire miroir `.claude/commands/update.md` depuis la Phase 3 (mention des zones-agents absente côté template) — resynchronisé.
- `# Changelog` de `Protocole_start_close_context.md` : entrées manquantes v2.19, v2.20, v2.21 rajoutées (miroir de `CHANGELOG.md`).

## v2.21 — 2026-07-21

### Ajouté
- Phases 2 et 3 de `roadmap_agents.md` closes : agents COM et MEMORY créés dans robert-ia (mise en pratique) ; commande `/create_agent <dossier> [rôle]` généralisée dans le kit (`templates/.claude/commands/create_agent.md` + `templates/agent_role_TEMPLATE.md`, charte générique paramétrée par rôle, contrôle d'unicité d'alias, étape finale de rétrospective écrite dans `ameliorations_create_agent.md`).
- `start.md` (kit + template) : nouvelle étape 2b, chargement automatique de `agent_role.md` avant `signals.md` pour les zones-agents.
- `update.md` : documente explicitement que `/update` ne touche jamais les `_contexte/`/`agent_role.md` des zones-agents (déjà vrai de fait, désormais noir sur blanc).

### Décidé
- `/create_agent` n'est pas propagée par `/update` — reste dans le kit, copie manuelle selon les projets où elle est voulue.

## v2.20 — 2026-07-20

### Ajouté
- Phase 1 de `roadmap_agents.md` close : `note_conception_create_agent.md` livre l'analyse de la mécanique zones/start/close/update, l'arborescence d'un agent (`<dossier>/agent_role.md` + `<dossier>/_contexte/`), le format de la charte, et l'insertion prévue de l'étape 2b dans `start.md` (chargement automatique de la charte).
- Nouveau dossier `_docs/` à la racine du kit, dédié à la documentation générée ; première pièce : `roadmap_agents_explained.html`, vulgarisation de `roadmap_agents.md` pour un lecteur novice.

## v2.19 — 2026-07-20

### Ajouté
- `roadmap_agents.md` : cadrage et roadmap d'un futur template de création d'agent (« zone à rôle » : dossier + charte `agent_role.md` + `_contexte/` propre, piloté par `/start`/`/close`), expérimenté sur robert-ia. 6 décisions de conception actées après revue critique croisée (Fable 5) : nommage anti-collision `agent_role.md`, préservation des `_contexte/` de sous-zones par `/update`, unicité d'alias dans `zones.md`, chargement automatique de la charte par `/start`, périmètre déclaratif, rétrospective à sortie écrite obligatoire.

## v2.18 — 2026-07-17

### Corrigé
- `/update` réécrit désormais la version et la date d'une ligne `DEPLOYMENTS.md` existante au lieu de l'ignorer (friction F1) ; `DEPLOYMENTS.md` corrigé manuellement pour les lignes déjà fausses.
- `/update` migre automatiquement (sans poser de question) tout contenu "Spécificités projet" détecté, y compris les sections spécifiques placées hors de la zone dédiée.

### Ajouté
- `/update` : étape de vérification post-update (7 contrôles) avant la confirmation finale, avec statut `⚠️` en cas d'échec.

## v2.17 — 2026-07-17

### Ajouté
- `base_connaissances/` : audit reproductible des 11 projets déployés (historique git, `_contexte/`, roadmaps, mémoire projet, transcripts Claude Code) — `INDEX.md`, une fiche par projet, `ANALYSE.md` (frictions et patterns terrain) et `PROPOSITIONS_AMELIORATION.md` (propositions priorisées, non mises en œuvre).

## v2.16 — 2026-07-17

### Corrigé
- `/doc_sync` ignore désormais le contenu des blocs `SPECIFICITES PROJET` de `start.md` et `close.md` lors de la comparaison des miroirs ; ces règles locales ne sont plus signalées comme une divergence.

## v2.15 — 2026-07-17

### Ajouté
- Suite `unittest` du lanceur Ollama : sérialisation des prompts, sélection du modèle, sortie UTF-8 et gestion des erreurs. Un appel réel est disponible sur demande via `OLLAMA_LIVE_TEST=1`.

### Corrigé
- `ollama_call.py` applique un délai maximal de 60 secondes et remonte explicitement les réponses JSON invalides ou inattendues du service local.

## v2.14 — 2026-07-17

### Corrigé
- La délégation Ollama repose désormais sur `ollama_call.py`, un lanceur Python compatible Windows, sans dépendance à Bash ou WSL. La sortie est écrite en UTF-8 pour éviter les erreurs d'encodage de la console Windows.
- `/init_projet`, `/update`, `CLAUDE.md` et la documentation propagent et utilisent ce nouveau lanceur. Les fichiers bytecode Python sont ignorés par Git.

## v2.13 — 2026-07-17

### Modifié
- `/close` : si le `README.md` du projet cible n'existe pas encore, il est désormais créé automatiquement (sections objectif, stack, structure, état actuel) au lieu de demander confirmation à l'utilisateur.

### Corrigé
- `/update` : suppression des références obsolètes au mécanisme de substitution `{{ALIAS}}`/`{{RACINE}}` dans `start.md`/`close.md` (ces fichiers lisent `zones.md` directement depuis une version antérieure du kit, la doc `/update` ne le reflétait plus). Correction de l'objectif, du message de confirmation (étape 9) et de la liste de fichiers copiés en mode initialisation (étape 2), qui mentionnaient `init_projet.md`/`update.md` comme fichiers propagés vers les projets cibles alors qu'ils restent dans le kit.

## v2.12 — 2026-07-17

### Ajouté
- `/init_projet` : nouvelle étape listant, avant la confirmation finale, tous les fichiers créés ou modifiés au cours de l'initialisation, sous forme de liens cliquables (chemin absolu).

## v2.11 — 2026-07-17

### Modifié
- `/init_projet` : inversion du sens de lancement — la commande se lance désormais depuis le repo du kit (working directory), avec en argument le chemin absolu du projet cible à initialiser (au lieu de se lancer depuis le projet cible avec le chemin du kit en argument). Toutes les opérations de copie référencent désormais explicitement ce chemin, et `DEPLOYMENTS.md`/`CHANGELOG.md` sont lus directement à la racine du kit.

## v2.10 — 2026-07-14

### Corrigé
- `ollama_call.sh` : suppression de la dépendance à `jq` (absente sur certains postes). Le script encode/décode le JSON via `python`/`python3` (déjà requis ailleurs dans le kit), avec remontée explicite des erreurs HTTP Ollama (ex: modèle introuvable) au lieu d'un échec silencieux.
- `/update` : la procédure ne copiait jamais `ollama_call.sh` vers les projets cibles — corrigé, il est désormais inclus dans la table de copie et les commits de sauvegarde/mise à jour.

### Modifié
- `ollama_call.sh` : modèle par défaut changé de `gemma3:4b` (jamais installé) à `gemma4:e4b`. Reste surchargeable via `OLLAMA_MODEL`.

## v2.9 — 2026-07-03

### Modifié
- `/update` : inversion du sens de lancement — la commande se lance désormais depuis le repo du kit (working directory), avec en argument le chemin absolu du projet cible à mettre à jour (au lieu de se lancer depuis le projet cible avec le chemin du kit en argument). Toutes les opérations sur le projet cible référencent désormais explicitement ce chemin (`git -C <cible> ...`), et `DEPLOYMENTS.md`/`CHANGELOG.md` sont lus directement à la racine du kit.

## v2.8 — 2026-07-03

### Ajouté
- `CLAUDE.md` : nouvelle section "Spécificités projet", préservée intégralement par `/update` (comme "Données sensibles").
- `start.md` / `close.md` : bloc `SPECIFICITES PROJET` en fin de fichier, préservé par `/update` (extraction/réinjection). Convention de référencement explicite par étape/section pour limiter la perte de position logique.
- `/update` : si la zone "Spécificités projet" est absente (fichier jamais migré), détection par diff contre le fichier kit et question à l'utilisateur (migrer / ignorer / décider ligne par ligne) — y compris en mode `/update all`, qui se met en pause ciblée sur le projet concerné sans interrompre le reste du batch.
- `.claude/commands/close.md` (kit) : lancement de `/doc_sync` ajouté entre l'étape 8 et l'étape 9, via la zone "Spécificités projet".

## v2.7 — 2026-07-03

### Ajouté
- `/update` : nouveau mode batch `/update all` — met à jour tous les projets listés dans `DEPLOYMENTS.md` en une seule commande, exécution silencieuse avec résumé final, sans interrompre le batch en cas de projet introuvable ou non-git.

## v2.6 — 2026-07-03

### Ajouté
- `CLAUDE.md` : nouvelle section "Roadmap" — critères de création, format canonique (nommage, phase `[EN COURS]` unique, checkpoint `/compact`), et sous-section "Contenu des phases" (tests intégrés à la phase fonctionnelle, phase de refacto dédiée uniquement si dette technique visible). Règle appliquée en permanence via CLAUDE.md plutôt que via une commande dédiée, pour couvrir les demandes de roadmap formulées en cours de session.

## v2.5 — 2026-07-03

### Ajouté
- `/close` : nouvelle étape 9 — vérification explicite que les étapes 3 à 8 ont bien été exécutées (pas seulement planifiées) avant le commit, avec exécution immédiate de toute commande de génération non encore lancée. Étapes 9-10 deviennent 10-11. Corrige un cas observé où une étape de régénération listée dans une commande `/close` dérivée avait été committée après coup plutôt qu'avant.

## v2.4 — 2026-06-29

### Modifié
- Pattern roadmap unifié : `roadmap_*.md` → `roadmap*.md` dans `/start`, `/close` et `Protocole_start_close_context.md`.

## v2.3 — 2026-06-21

### Ajouté
- Commande `/update` : met à jour les fichiers de protocole (`start.md`, `close.md`, `init_projet.md`) dans un projet déjà initialisé, sans toucher aux données projet.
- `zones.md` : table centralisée des alias → dossiers réels, copiée par `/init` et `/update`.

### Modifié
- `/close` : utilise désormais la zone **implicite** (working directory courant) si aucun argument n'est fourni, alignant le comportement avec `/start`.
- Build : `DEPLOYMENTS.md` ajouté au `.gitignore` pour permettre à chaque clone du kit d'avoir son propre registre de déploiements.

## v2.2 — 2026-06-20

### Modifié
- `/start` (étape 5) : `signals.md` est désormais affiché **intégralement**, sans résumé ni reformulation. La synthèse précédente pouvait omettre des actions ouvertes, échéances ou blocages ; l'affichage intégral garantit qu'aucun signal de pilotage n'est perdu au démarrage. Les autres fichiers (roadmap, contexte) restent résumés en complément.
- Fichiers touchés : `templates/.claude/commands/start.md`, `Protocole_start_close_context.md`.

## v2.1 — 2026-06-12

### Corrigé
- `ollama_call.sh` : correction du bug d'échappement JSON. Le payload est désormais construit avec `jq -n --arg` et passé à curl via `-d @-`.

### Modifié
- Suppression du champ "Résumé de démarrage" du manifest (écrit par `/close`, jamais lu par `/start`). Le manifest se réduit à la liste "Charger au démarrage".
- Fusion de `derniere_session.md` dans `signals.md` (section "Dernière session").
- `/close` passe de 10 à 9 étapes ; `/start` charge 2 fichiers au lieu de 3 (hors roadmap).
- Frontmatter des commandes : `start.md` (`model: haiku`), `close.md` (`model: sonnet` + `allowed-tools` git).

## v2 — 2026

### Ajouté
- Section "Structure `_contexte/`" : formats canoniques stricts pour `_manifest.md`, `contexte.md`, `signals.md`.
- Commande `/init` : initialisation basée sur un kit de templates avec substitution de placeholders.

### Modifié
- `/start` : ordre de lecture hiérarchisé (`signals.md` → `contexte.md` → roadmap).
- `/close` : gestion des priorités [P1/P2], section "Contexte chaud", structure fixe de `contexte.md` avec règle d'archivage, étape git renforcée.
- Table des modèles : "Debug → Sonnet" (Fable retiré, non disponible publiquement).
- `ollama_call.sh` : vérification de disponibilité du service, gestion d'erreur, modèle `gemma3:4b`.
