# Archive des décisions — VibeObs

## Décisions archivées le 2026-09-26 (rotation contexte.md > 10 entrées)

- 2026-09-04 : une équipe à écriture parallèle est créée via `/create_parallel_team`, distinct de `/create_team` ; chaque membre a son worktree et sa branche, sans merge, rebase ou déploiement automatique.

## Décisions archivées le 2026-09-16 (rotation contexte.md > 10 entrées)

- 2026-09-04 : les aliases de zone destinés à être utilisés par les personnes sont en majuscules (`TESTS`, `ONBOARD`, `RETOURS`) ; les noms de branches Git peuvent rester en minuscules sur Windows.

## Décisions archivées le 2026-09-10 (rotation contexte.md > 10 entrées)

- 2026-09-03 : `/create_agent` propose systématiquement l'insertion du template `discord_com` pour un agent Discord (défaut oui, config renvoyée à `/init_discord_mode`). Le Bot Token (`DISCORD_BOT_TOKEN`) est distingué explicitement de l'Application ID / Public Key / Client Secret partout dans la doc Discord. Correctif du template `discord_com` : `queue.json` repasse à `idle` après un envoi non interactif (fin du bug « un message Discord sur deux avalé »), `WAIT_TIMEOUT` de `discord_loop.py` porté à 110 s (moins de tours de modèle à vide). Non testé en conditions réelles.
- 2026-08-31 : `/create_projet_public` est une commande `.claude/commands/` (pas un skill `skills/`), de la même famille que `/init_projet`/`/create_agent`, invoquée explicitement. Le dossier parent des nouveaux projets vit dans `.env` (`PROJETS_PARENT_DIR`, gitignoré) avec `.env.example` versionné ; la commande s'arrête proprement si `.env` est absent ou la clé vide. Elle crée un dépôt GitHub **public** via `gh` sur le compte connecté, puis enchaîne `/init_projet`.
- 2026-08-31 : `Roberto2` acté définitivement supprimé. `roadmap_com_agents.md` Phase 2 est repointée sur `D:\ServOMorph\Meuniers` (pas de `statut.md` ad hoc à convertir sur ce pilote). `roadmap_messages_zones.md` Phase 1 mise en pause, choix du pilote de remplacement et fusion éventuelle avec `roadmap_com_agents.md` reportés.

- 2026-08-20 : `templates/roberto/MASCOTTE/` supprimée du kit (extraite par l'utilisateur en projet standalone) ; `UI_WEB/mascotte/` conservé. `templates/roberto/AUTOMATISATIONS/` et `templates/roberto/com_telephone/` déplacés vers `D:\ServOMorph\Roberto` (nouveau repo git, premier push). Les processus verrouillant les fichiers ont été arrêtés avec autorisation explicite ; les services doivent être relancés depuis leur nouvel emplacement si nécessaire.
- 2026-08-20 : authentification par token ajoutée à l'UI mobile du prototype « assistant vocal » (`voice-code-bridge/server.js`) ; token stocké dans `server/.env` gitignoré. L’accès est protégé, pas les actions ultérieures de l’agent.
- 2026-08-20 : `decisions.md` du workflow `quotidien` reste une roadmap vivante, cochée après validation explicite ; les réponses vocales sont reformulées de façon courte et le débit TTS est ralenti.

## Décisions archivées le 2026-08-29 (session suppression templates/roberto)

- 2026-08-18 : Lecture croisée accordée à la zone `roberto` (`Appli_TSA_SDI_TDAH`) vers `_contexte/signals.md`/`contexte.md` racine (lecture seule), après constat que la zone travaillait sans le contexte global du projet. Fusion des deux zones écartée (casserait l'isolation de contexte voulue par le système de zones) au profit d'une lecture ciblée. Problème réel découvert au passage : une session `/close roberto` avait écrit sa synthèse dans les fichiers `_contexte` racine au lieu de ceux de la zone, mémoire figée depuis la création de l'agent — corrigé. Mission mise en pause, reprise prévue sur la zone globale. Généralisation du pattern au kit non tranchée.
- 2026-08-18 : Mission ROBERTO (`Appli_TSA_SDI_TDAH`) réorientée après analyse a posteriori du relai `chatgpt-orchestrateur` (composer une délégation avec code de référence inline coûte autant que l'écrire directement, captures d'écran en surcoût net) — plus-value retenue : test d'autonomie, journalisation, pas l'économie de tokens. Zone-agent `roberto` créée via `/create_agent` (mode création sur dossier déjà riche en contenu, périmètre étendu à `scripts/`/`_contexte/` racine). Incohérence détectée dans `agent_role_TEMPLATE.md` (section Invariants fixe contredisant tout périmètre étendu) — corrigée à la main, proposition P14 tracée pour paramétrer le template.
- 2026-08-18 : Roadmap `roadmap_reprise_multicompte.md` créée et Phases 1/2 terminées : suivi de tokens estimés par agent (`usage.json`) et par compte Google (`comptes_usage.json`/`compte_actif.json`, statut actif/inactif/epuise), `comptes_google.json` (13 comptes autorisés, mapping profil Chrome), `ouvrir_nouveau_compte.ps1` (ouverture automatique round-robin). Risque de vol de focus (`SetForegroundWindow` peut échouer silencieusement, le clic part vers une autre fenêtre) découvert et documenté dans `SKILL.md`, bloquant avant la Phase 3. En parallèle, délégation réelle testée sur la mission ROBERTO (`Appli_TSA_SDI_TDAH`) : Flux A de la state machine (testeur Marie) implémenté et testé de bout en bout par ChatGPT (10 étapes, 29 tests verts), Claude Code se limitant à appliquer/vérifier — validation grandeur nature du principe de délégation.
- 2026-08-18 : `skills/chatgpt-orchestrateur/` généricisé (paramètre `-Agent`, plusieurs IA orchestratrices possibles, ChatGPT en premier) et doté d'un journal léger (`log.jsonl`, une ligne/échange) pour analyse ultérieure de la communication par agent. Gestion de l'état exclusivement via 5 scripts PowerShell dédiés (`init_agent`, `maj_etat`, `log_echange`, `generer_reprise`, `coller_et_envoyer`), jamais par écriture manuelle — économie de tokens. `coller_et_envoyer.ps1` automatise l'envoi (clic + collage + Entrée dans la fenêtre orchestrateur, ciblée par position écran), testé en conditions réelles avec succès ; presse-papier reste le repli si la fenêtre n'est pas trouvée. Règle actée : les réponses de l'orchestrateur doivent être en un seul bloc Markdown sans commentaire hors bloc. Bug corrigé : encodage UTF-8 non forcé sur `Get-Content -Raw`.

## Décisions archivées le 2026-08-20 (session retrait MASCOTTE + extraction AUTOMATISATIONS/com_telephone)

- 2026-08-18 : mémoire scopée par zone ajoutée à `/create_memory` : `[alias_zone] [contenu]` écrit dans `<dossier_zone>/_contexte/memory.md` si le premier mot correspond à un alias de `.claude/zones.md`, sinon comportement global inchangé (`.claude/memory.md`). `/start` charge la mémoire de zone résolue (étape 2c). Demande initiale : mémoire dédiée à la zone `linkedin` de SérénIATech_dev — implémenté au niveau kit (approche retenue par l'utilisateur parmi 3 options), jamais testé en conditions réelles, nécessite un `/update` sur ce projet. `Protocole_start_close_context.md`, `README.md`, `CHANGELOG.md` synchronisés. Kit v3.31.
- 2026-08-18 : `/init_discord_mode` testée en conditions réelles pour la première fois (ROBERTO, `C:\Users\raph6\Documents\SerenIATech\SérénIATech_dev\ROBERTO`) : insertion + configuration (token, Application ID/URL OAuth2, Message Content Intent, channel_id) + validation (`bot_manager.py status`, `!ping`) confirmées par l'utilisateur. Faille de sécurité détectée en cours de test : le workflow initial faisait passer le bot token (secret) par Claude, lu et écrit dans `config_bot_discord.json`. Corrigée : token déplacé dans `discord_com/.env` (créé/rempli par l'utilisateur lui-même, jamais lu ni écrit par Claude — vérifications de présence uniquement via commande shell à sortie booléenne) ; `config_bot_discord.json` réduit à `enabled`/`channel_id`. Fichiers mis à jour : `bot.py` (lecture via `os.environ`/`python-dotenv`), `requirements.txt`, `config_bot_discord.example.json`, `.env.example` (nouveau), `SETUP.md`, `DISCORD_SECURITY.md`, `.claude/commands/init_discord_mode.md`. Token exposé pendant le test régénéré par l'utilisateur côté Developer Portal. Bot de test antérieur oublié ("vibecoder", PID local, `discord_com/bot.py` racine du kit) repéré et arrêté. Kit v3.30.

## Décisions archivées le 2026-08-20 (session authentification UI com_telephone)

- 2026-08-17 : commande `/init_discord_mode <chemin_projet_cible>` créée — kit uniquement, délègue l'insertion de fichiers à `/insert_template <chemin_projet_cible> discord_com` puis guide la configuration jusqu'à un bot opérationnel : token, Application ID + URL OAuth2 (invitation), Message Content Intent, channel_id, `pip install`, validation via `bot_manager.py status` et `!ping`. `check_kit.py`/`README.md` mis à jour en cohérence (commande kit-only). Jamais testée en conditions réelles. Kit v3.29.
- 2026-08-16 : template `templates/discord_com/` créé (source `Agents_IA_V2\Templates\_discord_integration\`, généricisé — commandes autonomes spécifiques au projet source retirées de `bot.py`) via la commande `/insert_template` existante. Commande `/cherche_fonction` ajoutée pour retrouver ce type de fonctionnalité dans d'anciens projets. Trois incidents de sécurité traités pendant le test (token réel affiché en chat puis régénéré, token écrit par erreur dans le fichier `.example.json` du template puis restauré, token placé hors du dossier gitignored puis déplacé) — aucun n'a atteint git. Test bloqué en fin de session : accès au salon Discord refusé (`403 Missing Access`) et toggle "Message Content Intent" du portail Discord qui ne persiste pas (cause non identifiée). Kit v3.25.

## Décisions archivées le 2026-08-19 (session assistant vocal com_telephone, suite)

- 2026-08-17 : template `templates/overlay/` créé (overlay plein écran opacité réduite, contour néon bleu foncé animé, texte nom agent/zone + "J'ai fini !!!", même stack WinForms/PowerShell que `control_PC`), testé en isolation (compilation + affichage). Convention `/insert_template` modifiée : sans `dossier_destination` fourni, la destination par défaut devient `<projet_cible>/ROBERTO/` (nom fixe pour tous les projets, décidé après clarification utilisateur) au lieu de la racine du projet cible — non encore testé en conditions réelles, ajouté à `tests_manuels.md`. Kit v3.26.
- 2026-08-16 : template `templates/discord_com/` créé (source `Agents_IA_V2\Templates\_discord_integration\`, généricisé — commandes autonomes spécifiques au projet source retirées de `bot.py`) via la commande `/insert_template` existante. Commande `/cherche_fonction` ajoutée pour retrouver ce type de fonctionnalité dans d'anciens projets. Trois incidents de sécurité traités pendant le test (token réel affiché en chat puis régénéré, token écrit par erreur dans le fichier `.example.json` du template puis restauré, token placé hors du dossier gitignored puis déplacé) — aucun n'a atteint git. Test bloqué en fin de session : accès au salon Discord refusé (`403 Missing Access`) et toggle "Message Content Intent" du portail Discord qui ne persiste pas (cause non identifiée). Kit v3.25.

## Décisions archivées le 2026-08-19 (session assistant vocal com_telephone)

- 2026-08-17 : `templates/discord_com/` débloqué et validé de bout en bout. Cause du `403 Forbidden` confirmée : bot jamais invité sur le serveur — résolu via URL OAuth2 (`SETUP.md`/`README_DISCORD_COM.md` mis à jour avec l'étape concrète, Application ID + URL). Message Content Intent activé côté portail (le toggle a tenu cette fois, cause de la non-persistance antérieure toujours non identifiée). Deux bugs réels trouvés et corrigés dans `bot.py` (template + copie de test) : (1) `CHANNEL_ID` comparé en `str` vs `int` — tout message entrant silencieusement ignoré ; (2) ordre de priorité dans `on_message` — `commands.json == idle` court-circuitait `queue.json == waiting`, cassant `claude_bridge.envoyer()` dès que `commands.json` était au repos (état normal), reproduit puis corrigé (queue vérifiée en premier). Flux entrant/sortant complet (`!ping`, `!help`, commande libre, `notify`, `notifier()`, `envoyer()`) et cycle de vie `bot_manager.py` testés en conditions réelles. Kit v3.28.
- 2026-08-17 : template `templates/notification/` créé (template 2, alternative à `overlay` = template 1) : notification systray (icône + bulle Windows) au lieu d'un overlay plein écran, focus automatique de la fenêtre de l'agent au clic (remontée de la chaîne des processus parents), fermeture auto désactivée par défaut (`-DurationSeconds` = 0, portée limitée à ce template). Bug constaté et corrigé (bulle non affichée, `ShowBalloonTip` appelé trop tôt) mais correctif et comportement de disparition de la bulle pas encore validés par l'utilisateur. Kit v3.27.

## Décisions archivées le 2026-08-18 (session réorientation ROBERTO + agent roberto)

- 2026-08-16 : corruption d'encodage de `control_pc.sqlite` corrigée. Cause confirmée : insertion manuelle via CLI shell (codepage non-UTF8), `discover_right_window.py` n'écrit jamais en base (vérifié par lecture du script). 6 lignes `discoveries` corrompues supprimées (irrécupérables), 5 ré-observées en conditions réelles sur `appli_tsa_sdi_tdah` ouverte et réinsérées via `sqlite3` Python. Règle retenue : toute écriture future en base passe par le module Python, jamais par un `INSERT` shell. Onboarding restant (nécessite `Reset DB`). Kit v3.24.

## Décisions archivées le 2026-08-18 (session roadmap multi-compte + délégation ROBERTO)

- 2026-08-15 : `roadmap_template_roberto.md` close (5/5 phases FAIT). Commande `/insert_template <chemin_projet_cible> <nom_template> [dossier_destination]` créée (générique, réutilisable pour `control_PC` et futurs templates). Template `roberto` extrait et généricisé (30 fichiers hors `analysis/`). Écart détecté vs l'inventaire Phase 1 : deux scripts `MACROS/tester_*_opencode.py` avaient un chemin absolu en dur, corrigés par résolution relative. Testé de bout en bout sur un projet cible de test : idempotence, placeholders, code Python compilable, aucun chemin résiduel vers `Roberto2` — bilan garder tel quel. Kit v3.23.
- 2026-08-15 : `roadmap_template_roberto.md` créée — aucune commande n'automatise actuellement l'insertion d'un template (`control_PC` copié manuellement, vérifié par grep). Portée : commande générique `.claude/commands/` d'insertion de `templates/<nom>/` dans un projet cible + template `roberto` extrait de `D:\ServOMorph\Roberto2` comme cas d'usage. Traçage dans `templates/roberto/` (décidé par l'utilisateur). Phase 1 (inventaire de Roberto2) FAIT : noyau fonctionnel identifié (`MACROS/`, `UI_WEB/`, `MASCOTTE/`), aucun chemin absolu en dur dans le code Python, dépendances `pywin32`/`pyautogui`/`pywebview` sans `requirements.txt` source. Kit v3.22.

## Décisions archivées le 2026-08-18 (session mémoire scopée par zone)

- 2026-08-15 : template `control_PC` validé en conditions réelles sur la fenêtre LinkedIn — journal vivant confirmé, reconnaissance par empreinte confirmée (titre de fenêtre vs signature `control_pc.sqlite`), macro `linkedin.planifier_un_post` déroulée jusqu'à l'écran de confirmation sans déclencher l'action finale, statut passé à `validée`. Corruption d'encodage détectée en marge (accents perdus, lignes `discoveries` du 2026-08-14), non corrigée. Kit v3.21.
- 2026-08-14 : template `control_PC` ajouté : halo de fenêtre violet avec arrêt `Esc`, journal de session affiché dans la barre basse, détection visuelle prudente, base SQLite locale et macros indexées par application. Parcours LinkedIn de planification documenté jusqu'avant programmation finale ; aucune donnée personnelle ni publication enregistrée. Kit v3.20.
- 2026-08-13 : `roadmap_refacto_kit.md` close (6/6 phases FAIT), exécutée en autonomie par un agent devstral puis relue et clôturée par Claude (l'agent n'a pas pu lancer `/close` lui-même, problème de connexion). Kit v3.19, `check_kit.py` au vert.
- 2026-08-13 : audit structurel du kit (9 défauts identifiés) — vérité dupliquée sur 5 emplacements (`.claude/commands/`, `templates/.claude/commands/`, `README.md`, `CHANGELOG.md`, `Protocole_start_close_context.md`) sans aucun contrôle mécanique. Racine nettoyée (16→10 fichiers, `git mv` vers `scripts/`/`_archives/`/`base_connaissances/`, références réparées, `README.md` § Structure réécrit). `roadmap_refacto_kit.md` créée : normalisation LF, `check_kit.py` (contrôle mécanique), rotation `signals.md`, correctifs de divergence kit/template, dé-duplication doc. Kit v3.18.
- 2026-08-13 : `/init_projet` propose un backup Google Drive automatique (`backup_project.py`, rclone sync) pour les projets sans git — Q4bis, injection conditionnelle de l'étape dans le `close.md` du projet cible. Init de `Capafy_AI` (zone `capafy_ai`), mis sous git a posteriori par l'utilisateur, commit initial + push faits. Kit v3.17.
- 2026-08-13 : commande `create_com_agents` créée (mécanisme en étoile agent↔orchestrateur, `statut.md`/`messages.md`) et installée en pilote réel sur Roberto2. Bug trouvé en conditions réelles : étape conditionnelle placée après une synthèse narrative dans `start.md` est sautée à l'exécution — corrigée par un placement adjacent à une étape courte déjà fiable, appliquée dans Roberto2 et dans la commande source du kit. Kit v3.16.
- 2026-08-12 : étape 12bis de `/close` (sauvegarde `DEPLOYMENTS.md` vers Google Drive) validée en conditions réelles pour la première fois — confirmation demandée, upload déclenché via `backup_file.py`, fichier horodaté déposé dans `googledrive:BackUps/claude-vibecoding-kit/`.
- 2026-08-11 : commande locale `/create_agent` créée dans `jeu_espace` — donne à l'orchestrateur (zone racine) la capacité de créer lui-même des agents dans son projet, sans passer par le kit. Copie autonome (templates embarqués localement, pas de bookkeeping kit, pas de phase `[AUDIT]`). Test isolé, aucun template du kit modifié ; propagation à trancher après retour d'expérience (~2026-08-25). Kit v3.13.

## Décisions archivées le 2026-08-15 (session clôture roadmap_template_roberto)

- 2026-08-08 : vérification réelle (fetch + status) des 18 dépôts + le kit — 13 dépôts avaient un commit local jamais poussé malgré l'apparence de clôture du 2026-08-05. Poussés sur confirmation utilisateur, action P1 close. `Lieux_Hybrides` reste sans upstream, assumé. Kit v3.11.
- 2026-08-10 : agent `review` créé dans `jeu_zombies` (revue de code continue) via `/create_agent`. Feature "synthèse agents pour l'orchestrateur" (agents écrivent à `/close`, racine lit à `/start` et propose des actions) conçue et implémentée en expérimentation limitée à `jeu_zombies` uniquement — pas de modification des templates du kit, propagation différée au bilan de sa roadmap dédiée. Kit v3.12.

## Décisions archivées le 2026-08-15 (session validation control_PC)

- 2026-08-12 : sauvegarde automatique de `DEPLOYMENTS.md` vers Google Drive ajoutée à `/close` du kit (étape 12bis, optionnelle) — script `backup_file.py` (rclone `copyto`, réutilise la config déjà authentifiée), destination `googledrive:BackUps/claude-vibecoding-kit/`. Kit v3.14.
- 2026-08-12 : `create_memory.md` ajouté à l'étape 3 d'`init_projet.md` (gap : fichier jamais propagé aux nouveaux projets) et déployé sur les 22 projets réels de `DEPLOYMENTS.md` via nouveau script `deploy_create_memory.py`. Clôture faite a posteriori après un `/clear` accidentel avant `/close` — synthèse reconstruite depuis le commit `57a3522` et l'état réel des dépôts (4 projets recommis lors de la clôture : `site_internet_Sereniatech_V2`, `jeu_espace`, `Participation_GitHub`, `Roberto2`). Kit v3.15.

## Décisions archivées le 2026-08-13 (session audit + refacto racine du kit)

- 2026-08-04 : décision "garder" actée pour `git push` automatique après validation réelle sur les 4 zones test. Promu en étape native (12) de `close.md` (kit + template). Propagé à 15 projets déployés avec remote git. Kit v3.9.
- 2026-08-05 : correctif de la propagation v3.9 — l'instruction `git push` était restée dans le bloc "Spécificités projet" des 18 close.md concernés au lieu d'une étape native, corrigée. Corruption locale du `close.md` du kit restaurée. Kit v3.10.

**Note (2026-08-13) :** la décision 2026-08-04 (`crea_zik`, Kit v3.8) présente à la fois dans "Décisions structurantes" actives de `contexte.md` et déjà archivée ci-dessous (session backup Google Drive) — doublon pré-existant, non recréé ici, retiré de la liste active sans nouvelle copie.

## Décisions archivées le 2026-08-13 (session backup Google Drive projets sans git)

- 2026-08-04 : `git push` automatique (étape 11bis) propagé à une 4ème zone, `crea_zik`. Corruption pré-existante corrigée dans `.claude/commands/doc_sync.md` (frontmatter `a---`). Kit v3.8.

## Décisions archivées le 2026-08-12 (session conception messages kit→zone)

- 2026-07-31 : `/init_projet` exécuté sur Open_Code_Apprentissage (zone `orchestrateur`) avec reformulation + questions préalables demandées explicitement par l'utilisateur avant tout lancement. 3 agents validés par échange (notes, NARRATEUR, data) avant toute création. Gap découvert : `/init_projet` ne gère pas `GEMINI.md` (créé manuellement sur demande).
- 2026-07-31 : `/init_projet` exécuté sur `jeu_espace` (zone `orchestrateur`) — jeu 3D Godot, `AGENTS.md` créé. Corruption accidentelle corrigée dans `create_agent.md` ; rattrapage de commits de sessions antérieures restées non commitées.
- 2026-07-31 : Agents `dev`/`design` créés dans jeu_espace via `/create_agent`. `/create_agent` étape `[SORTIE]` enrichie d'un message presse-papier pour l'agent racine. Kit v3.5.
- 2026-08-01 : `GEMINI.md` intégré à `/init_projet` (Q8) et `/update` (étape 7 étendue), sur le même modèle qu'`AGENTS.md`. Étape 7 de `/close` (base de connaissances) validée en conditions réelles pour la première fois sur Moulin du Sud. Kit v3.6.
- 2026-08-02 : `git push` automatique (étape 11bis de `/close`) ajouté en test sur 3 zones avec remote GitHub (kit, `Appli_TSA_SDI_TDAH`, `VisioAide`), hors template. Kit v3.7.

## Décisions archivées le 2026-08-12 (session sauvegarde automatique DEPLOYMENTS.md)

- 2026-07-30 : `/create_agent` — dossier de l'agent normalisé en MAJUSCULES (création et conversion), alias inchangé (minuscules) — décision utilisateur pour la reconnaissance visuelle dans l'arborescence. Testé en mode création sur l'agent `editeur` (crea_zik, périmètre étendu à `frontend/`/`backend/`). Kit v3.2.
- 2026-07-30 : base de connaissances `DOCUMENTATION/` (pattern progressive disclosure, validé par recherche web) adoptée comme feature générale du kit — d'abord implémentée dans Moulin du Sud (agent `documentation`), puis dans `templates/.claude/commands/close.md` (étape 7 conditionnelle) et `templates/.claude/CLAUDE.md`. `AGENTS.md` introduit en parallèle comme équivalent CLAUDE.md pour agents non-Claude, jamais créé automatiquement (`/init_projet` Q7, `/update` étape 7, toujours sur confirmation). Kit v3.3.

## Décisions archivées le 2026-08-05 (session correctif étape push native + corruption close.md kit)

- 2026-07-28 : `CLAUDE.md` (kit + template) enrichi de deux sections — "Tests manuels" (`tests_manuels.md`, chemin relatif générique après refus d'un chemin absolu jeu_zombies-spécifique) et "Déclencheurs de vérification" sous "Honnêteté" (règles mécaniques suite à une affirmation non vérifiée en session sur le contenu de `DEPLOYMENTS.md`). Kit v3.1.

## Décisions archivées le 2026-08-04 (session décision garder + propagation git push à 15 projets)

- 2026-07-26 : agent `design` créé dans `jeu_zombies/DESIGN` (design artistique/UX complet du jeu) — cas de conversion d'une zone déjà enregistrée, traité manuellement ; `contexte.md` alimenté avec la stack réelle du projet (Godot 4.5, GDD) plutôt que le stub générique.

## Décisions archivées le 2026-08-04 (session propagation git push crea_zik + correctif doc_sync.md)

- 2026-07-21 : nouvelle commande `/cherche_meilleure_action` créée (kit uniquement, modèle Opus) — décision utilisateur : sortie = recommandation unique + question de confirmation, jamais de décision tranchée seule par la commande.
- 2026-07-21 : `AGENTS_REGISTRY.md` créé pour centraliser agents + retex — décision utilisateur : un seul fichier, hors git (paths locaux, repo public MIT), au prix de ne pas partager les retex si le kit s'ouvre un jour à d'autres contributeurs.
- 2026-07-26 : `/create_agent` réécrite en phases nommées ancrées (au lieu de numéros d'étape) par un agent externe, relue et corrigée. P11/P12/P13 implémentées. Décision utilisateur : ajouter une phase `[AUDIT]` dédiée à l'analyse à froid de la commande elle-même, jamais automatique, Opus imposé.

## Décisions archivées le 2026-07-31 (session étape presse-papier /create_agent + agents dev/design jeu_espace)

- 2026-07-21 : Test 2 `/create_agent` — conversion d'une zone déjà mature (`linkedin`, SérénIATech_dev) en agent, cas non couvert par la procédure standard ; traité par déviation manuelle validée par l'utilisateur (charte seule, `_contexte/`/`zones.md` existants préservés). Frictions P11/P12 consignées, non tranchées.

## Décisions archivées le 2026-07-31 (session /init_projet jeu_espace)

- 2026-07-21 : Lot 1 de `PROPOSITIONS_AMELIORATION.md` implémenté (1.3, 1.7, 2.4, 2.5, 3.1) — décision utilisateur de tout retenir, aucune n'a justifié d'être écartée. Kit v2.24.

## Décisions archivées le 2026-07-31 (session init Open_Code_Apprentissage)

- 2026-07-21 : premier test end-to-end réel de `/create_agent` (agent `web`, La Rev) — friction majeure trouvée (charte silencieusement non chargée si `start.md` cible obsolète) et corrigée (P6). Ouverture d'une période de test tracée dans `TEST_CREATE_AGENT_RESULTS.md`.

## Décisions archivées le 2026-07-30 (session base de connaissances)

- 2026-07-21 : décision utilisateur — `/create_agent` ne se copie plus jamais dans les projets cibles, elle s'exécute toujours depuis le kit avec le projet cible en argument. Revient sur la décision Phase 3 (copie manuelle projet par projet).

## Décisions archivées le 2026-07-30 (session /create_agent MAJUSCULES + agent editeur)

- 2026-07-21 : Phase 3 de `roadmap_agents.md` close — `/create_agent` généralisée (kit + template), charte générique `agent_role_TEMPLATE.md`, étape 2b dans `start.md`, `update.md` documente l'exclusion des zones-agents. Décision utilisateur : `/create_agent` n'est pas propagée par `/update`, copie manuelle projet par projet.
- 2026-07-21 : Phase 4 de `roadmap_agents.md` close (rétrospective sur Opus) — constat que `/create_agent` n'a jamais tourné réellement ; P1 (rôle durable) et P2 (question périmètre d'écriture, `{{ECRITURE_ETENDUE}}`) implémentées suite à des frictions observées sur COM/MEMORY ; validation end-to-end reportée. Sortie écrite dans `ameliorations_create_agent.md`.

## Décisions archivées le 2026-07-26 (session create_agent v3.0 + agent design)

- 2026-07-20 : dossier `_docs/` introduit à la racine du kit, à la demande de l'utilisateur, comme emplacement pour la documentation générée (première pièce : `roadmap_agents_explained.html`).
- 2026-07-21 : Phase 2 de `roadmap_agents.md` close — agents COM et MEMORY créés manuellement dans robert-ia (avant l'existence de `/create_agent`) ; MEMORY a produit un prompt de passation (`prompt_multi_contexte_knowledge.md`) plutôt que de modifier `backend/` directement, périmètre déclaratif préservé.

## Décisions archivées le 2026-07-21 (session /cherche_meilleure_action + AGENTS_REGISTRY)

- 2026-07-20 : nouvelle initiative « template de création d'agent » — un agent = une zone à rôle (dossier + charte `agent_role.md` + `_contexte/` propre, enregistrée dans `zones.md`, pilotée par `/start`/`/close`), explicitement pas un subagent Claude Code. Expérimentée d'abord sur robert-ia (agents COM et MEMORY pour la démo du 25/07/2026), généralisée ensuite en commande `/create_agent`.
- 2026-07-20 : revue critique du plan par un second modèle (Fable 5) avant tout code, 6 décisions de conception actées : charte `agent_role.md` (anti-collision `AGENTS.md`), `/update` n'touche jamais les `_contexte/` de sous-zones, unicité d'alias contrôlée dans `zones.md`, charte chargée automatiquement par `/start`, périmètre déclaratif, rétrospective de fin de commande avec sortie écrite obligatoire.
- 2026-07-20 : Phase 1 de `roadmap_agents.md` close — note de conception écrite, arborescence d'agent et format de charte figés, insertion de l'étape 2b dans `start.md` actée pour la Phase 3.

## Décisions archivées le 2026-07-21 (session Lot 1 PROPOSITIONS_AMELIORATION)

- 2026-07-17 : `/update` migre désormais automatiquement tout contenu "Spécificités projet" détecté (lignes ou sections orphelines) sans poser de question — décision actée après un cas réel sur robert-ia (sections opérationnelles placées hors de la zone dédiée).
- 2026-07-17 : `/update` intègre une étape de vérification post-update (7 contrôles) avant confirmation ; échec → statut `⚠️` avec détail, en individuel comme en mode batch.

## Décisions archivées le 2026-07-21 (session test create_agent)

- 2026-07-17 : proposition 1.1 (F1) implémentée — `/update` réécrit désormais version/date d'une ligne `DEPLOYMENTS.md` existante au lieu de l'ignorer.

## Décisions archivées le 2026-07-21

- 2026-07-14 : `ollama_call.sh` réécrit sans dépendance `jq` (python), modèle par défaut `gemma4:e4b` ; `/update` corrigé pour propager ce fichier ; 6 projets déployés synchronisés en v2.10
- 2026-07-17 : `/init_projet` inversé — même logique que `/update` (lancement depuis le kit, argument = projet cible) ; ajout d'une étape de liste des fichiers modifiés avant confirmation ; TableauDeBord initialisé comme 7e projet déployé
- 2026-07-17 : `/close` crée automatiquement le README du projet cible s'il est absent (au lieu de demander confirmation)
- 2026-07-17 : `/update` corrigé — suppression du mécanisme de substitution `{{ALIAS}}`/`{{RACINE}}` obsolète dans la doc (start.md/close.md lisent `zones.md` directement) ; correction des mentions erronées d'`init_projet.md`/`update.md` comme fichiers copiés vers les projets cibles
- 2026-07-17 : `/update all` exécuté sur les 9 projets déployés (kit v2.13), IA-TSA migré vers le mécanisme "Spécificités projet" (jamais fait auparavant)
- 2026-07-17 : `ollama_call.py` remplace le lanceur Bash pour une délégation Ollama compatible Windows sans Bash ni WSL.
- 2026-07-17 : `ollama_call.py` durci (timeout 60s, gestion JSON invalide/réponse inattendue) + suite `unittest` dédiée ; `/doc_sync` exclut les blocs "Spécificités projet" de la comparaison start.md/close.md.
- 2026-07-17 : `base_connaissances/` créé comme audit reproductible de la flotte de projets déployés (git + `_contexte/` + roadmaps + transcripts) ; `PROPOSITIONS_AMELIORATION.md` priorise 16 correctifs/évolutions du kit, en attente de décision sur la mise en œuvre.

## Décisions archivées le 2026-07-17 (session base_connaissances)

- 2026-07-03 : Règles de roadmap intégrées à CLAUDE.md (pas de commande /roadmap) pour s'appliquer même hors démarrage de commande explicite.
- 2026-07-03 : Contenu des phases de roadmap précisé — tests intégrés à la phase fonctionnelle, refacto en phase dédiée seulement si dette technique visible et trop large pour la suivante.
- 2026-07-03 : `/update all` ajouté (mode batch), pause ciblée par projet uniquement si migration "Spécificités projet" nécessaire.
- 2026-07-03 : Mécanisme "Spécificités projet" créé (CLAUDE.md + start.md/close.md) pour protéger les lignes propres à un projet lors de `/update`, avec migration assistée par diff quand la zone est absente.
- 2026-07-03 : `/update` inversé — se lance depuis le repo du kit, argument = chemin absolu du projet cible (au lieu de l'inverse).

## Décisions archivées le 2026-07-17

- 2026-01-15 : Multizone support implémenté.
- 2026-04-10 : Adoption token economy stricte (max 3 sections par file).
- 2026-06-21 : v2.3 release — amélioration robustesse close/start.
- 2026-06-29 : JeGeekUtile v2.3 déployé avec support C:\Users\raph6\Documents.

## Décisions archivées le 2026-09-03 (rotation contexte.md > 10 entrées ; `templates/roberto/` supprimé du kit le 2026-08-29)

- 2026-08-19 : Pilotage du prototype "assistant vocal Claude Code" centralisé dans un script unique (`com_telephone/_commands/com_manager.py`, start/stop/restart/status des 3 process) plutôt que 3 commandes manuelles séparées — bug réel trouvé en le testant (le lanceur `py -3.11` spawn un processus enfant distinct, `taskkill` sans `/T` laissait le vrai serveur orphelin). La commande Claude Code associée (`com_manager.md`) active aussi automatiquement la surveillance de `messages.log`, le watcher ne survivant pas à un changement de session contrairement aux process serveur eux-mêmes (constaté : messages reçus mais non vus tant que la surveillance n'est pas relancée). UI vocale enrichie (état "réflexion" orange, pause micro) à la demande de l'utilisateur.
- 2026-08-19 : Prototype "assistant vocal distant pour Claude Code" (`templates/roberto/com_telephone/voice-code-bridge/`) construit selon une spécification fournie (PDF) : PWA + WebSocket + STT/TTS locaux plutôt que cloud (stratégie gratuite retenue). Web Speech API du navigateur écartée en cours de route (non supportée sur Safari/iOS) au profit de `MediaRecorder` + Whisper local (faster-whisper, déjà installé) côté serveur. TTS via Piper local (voix `fr_FR-siwis-medium`, déjà installé). Accès distant via un tunnel Cloudflare déjà configuré par l'utilisateur (`vertia-test.serenia-tech.fr`) plutôt qu'un nouvel hébergement — proposition d'héberger l'UI sur le site de production SérénIATech écartée (risque de mélanger un outil de dev expérimental avec un site commercial). Le traitement des messages reste manuel (Claude Code, via un `Monitor` sur `messages.log`), confirmé suffisant par l'utilisateur plutôt qu'un branchement automatisé.

## Décisions archivées le 2026-09-06 (rotation contexte.md > 10 entrées)

- 2026-08-29 : `templates/roberto/` supprimé du kit (plus d'usage identifié, demande explicite utilisateur) — plus aucun template `roberto` disponible pour `/insert_template`. Son launcher `MACROS/`/`UI_WEB/` (pywebview, macros PC, capture écran, communication OpenCode) et `roadmap_workflow_quotidien.md` (Phases 3-5 ouvertes), sans équivalent dans `D:\ServOMorph\Roberto` (source `Roberto2` disparue du disque), déplacés vers ce projet plutôt que perdus — note laissée dans son `_contexte/signals.md`. `roadmap_template_roberto.md` archivée (`_archives/`, 5/5 phases FAIT).
- 2026-08-23 : une équipe d'agents est toujours représentée par un coordinateur dans son propre dossier ; son `team.md` est le manifeste des membres directs et son alias est hiérarchique. Les messages et statuts ne circulent qu'entre un parent et ses enfants directs, sans communication latérale.
- 2026-08-23 : Intercom est indépendant de Claude Code et sert de protocole partagé par Codex, Claude Code ou un autre agent. Les urgences sont relevées aux points de contrôle de l'agent ; un processus externe ne peut pas interrompre un appel d'outil déjà en cours.

## Décisions archivées le 2026-09-10 (rotation contexte.md > 10 entrées)

- 2026-09-04 : une roadmap achevée déclenche une proposition d'archivage à l'utilisateur ; l'archivage reste soumis à son accord explicite. Règle ajoutée au protocole et à sa documentation de session.

## Décisions archivées le 2026-09-13 (rotation contexte.md > 10 entrées)

- 2026-09-04 : le kit est renommé VibeObs. La commande `/create_projet` remplace `/create_projet_public` et couvre Git local ou GitHub public/privé ; les sauvegardes rclone sont distribuées comme template avec un remote explicite.
- 2026-09-04 : `discord_com` ne déduplique pas les sorties sur un timestamp à la seconde ; l'état de la file est l'unique garde contre le renvoi. `notify` attend l'ack du bot afin de sérialiser les notifications consécutives. Le Bot Token reste exclusivement dans `.env` local gitignoré.

## Décisions archivées le 2026-10-12 (rotation contexte.md > 10 entrées)

- 2026-09-06 : rclone — un remote est dédié à un seul projet, chaque projet sauvegarde vers un compte Google distinct. Partage entre projets seulement s'il est déclaré explicitement à l'insertion du template et tracé `partagé: A + B` au registre « Remotes rclone » de `DEPLOYMENTS.md`. `/insert_template` 7bis (a→f) lit ce registre, masque et refuse tout remote déjà attribué à un autre projet sauf confirmation de partage ; `/create_projet` et `/init_projet` y délèguent. Backup du kit sur `vibeobs_drive`. `googledrive:` (doublon du compte rayonnetoi) supprimé après repointage de tous les usages et migration/purge des données mal placées.
- 2026-09-06 : `/update` peut légitimement dévier d'une règle générique du kit quand le projet cible a un choix structurant incompatible (ex. helper Ollama dans `scripts/` et non à la racine) : ne pas forcer, documenter l'écart dans `CLAUDE.md` § Spécificités projet, ne pas toucher `AGENTS.md`/`GEMINI.md` déjà présents. `roadmap_migration_close.md` achevée : le corps générique de `start.md`/`close.md` d'un projet déployé peut rester byte-identique au kit, le comportement projet vivant en SPECIFICITES.
- 2026-09-06 : `/start` et `/close` exposent quatre points d'ancrage de hook de zone (`on_start.md` : Pré-synthèse étape 3-bis, Post-synthèse 5-bis ; `on_close.md` : Pré-synthèse 2-bis, Fin 14-ter), opt-in, non bloquants, contrats dans `templates/on_*_TEMPLATE.md`. L'étape 10 de `close.md` (check_kit.py) devient conditionnelle à la présence du script ; corollaire : `close.md` d'un projet déployé peut être migré vers le mécanisme SPECIFICITES sans que `/update` casse la clôture.
- 2026-09-04 : quand un projet utilise les trois fichiers `.claude/CLAUDE.md`, `AGENTS.md` et `GEMINI.md`, ils portent strictement le même contenu ; l’harmonisation attend le choix explicite de la source canonique et se vérifie par hash.
- 2026-09-13 : `/create_projet` place `0. Aucun template` en tête de la liste de sélection des templates (jamais en dernier) — les rendus Markdown fixent le numéro de départ d'une liste ordonnée sur son premier élément et ignorent les valeurs explicites suivantes, ce qui provoquait un décalage d'affichage (`0` rendu comme le chiffre suivant, ex. `8`).
- 2026-09-13 : `rclone_backup.json` porte `remote` et `folder` ; le dossier Drive ne dépend plus de la casse du chemin local. Le script exclut `.env*`, clés, certificats, credentials, tokens, configurations rclone et paramètres locaux ; `--check` réalise un contrôle rclone à sens unique.
- 2026-09-10 : le hook « Fin » de `/close` ne tente plus d'upload cloud sous auto-mode — le classifieur de sécurité refuse systématiquement `rclone copy` de secrets, sans être contournable par `permissions.allow` ni un réglage local. Le hook se limite à `--refresh-list` (manifeste tenu à jour), l'upload Drive devient une action manuelle hors session, tracée dans `tests_manuels.md` du projet. Correctifs `backup_project.py` (template kit + copie vendored Appli) : exclusion élargie des artefacts régénérables (match sur segment de chemin) et sorties robustes à l'encodage — `sys.stdout/stderr.reconfigure(encoding="utf-8", errors="replace")` + `subprocess.run(..., encoding="utf-8", errors="replace")` — pour ne plus crasher sur un nom de fichier non-ASCII (Windows cp1252).
- 2026-09-10 : les templates de `templates/<nom>/` insérés dans un projet sont tracés dans une section « Templates installés » de `DEPLOYMENTS.md` (kit, gitignoré, même régime que « Remotes rclone »), une ligne par couple (projet, template) avec destination relative, date et note. `/insert_template` l'écrit à l'étape `[SORTIE]` 9 (si au moins un fichier créé, pas de doublon sur couple existant) ; `/init_discord_mode` et `/create_projet` héritent via délégation à cette procédure ; `/init_intercom` écrit sa ligne à sa nouvelle étape 6. `doc_sync` ne touche pas ce fichier (déjà exclu).
- 2026-09-16 : `agent_role_TEMPLATE.md` § Invariants réutilise `{{ECRITURE_ETENDUE}}` (P14) pour rester cohérent avec le Périmètre de tout agent à écriture étendue, sans changement de `create_agent.md`.
- 2026-09-26 : nouveau projet `PromptGuard` (retrait des données sensibles avant envoi à un LLM cloud) créé via `/create_projet`→`/init_projet` ; 3 agents (`securite`, `qa`, `documentation`) créés en lot. Idée de skill de cohérence CLAUDE/AGENTS/GEMINI (tronc commun + section propre par fichier) mémorisée pour expérimentation locale côté PromptGuard, pas de généralisation au kit pour l'instant.
- 2026-10-08 : agents d'un projet cible qui stockent des modèles lourds hors dépôt suivent la convention `D:\AI\<domaine>\` et le cache `HF_HOME` existant ; un dossier réservé à un autre outil (ex. `tests_ace/`) est exclu du périmètre d'écriture.
- 2026-10-12 : projet `site_internet_ST_v3` = un seul agent (zone racine `site_st`), sert à la fois de refonte de serenia-tech.fr et de banc d'essai VibeObs ; mise à jour automatique du site uniquement via `site_com.md` par projet suivi + brouillon validé ; `creation_superagent.md` écrit après le MVP.
- 2026-10-10 : un agent dont le périmètre d'écriture déborde de son dossier le déclare au minimum (ici `run_jeux.py`) ; le code applicatif (`src/`) reste en lecture seule tant que l'utilisateur n'a pas validé l'intégration.

- 2026-10-12 : `/init_projet` crée ou complète un `.gitignore` de sécurité (motifs ciblés `*token*.json`, `credentials*.json`, jamais `token*` qui masquerait des design tokens). Les données sensibles sont inscrites dans `CLAUDE.md` par remplacement explicite de `Aucun déclaré.`, pas par placeholder : `check_kit.py` retire les lignes à placeholder et un placeholder sans équivalent côté kit décale la comparaison miroir.

- 2026-10-13 : les règles « installation sur D: » et « `run.py` à la racine » sont posées dans `CLAUDE.md` § Spécificités projet du kit ET du template (miroir exigé par `check_kit.py`), donc déployées dans les futurs projets.

- 2026-10-12 : la substitution des placeholders de `/init_projet` se fait par remplacement littéral Python (UTF-8 sans BOM, LF), jamais par regex/`sed`/`-replace` qui interprètent `\` et `$`.

- 2026-10-14 : `/create_agent` résout le parent par la zone englobante la plus proche (pas seulement la zone racine) et lit les « Données sensibles » du `CLAUDE.md` cible pour les exclure de la lecture étendue de l'agent ; un renommage de casse refusé par le système est reporté et tracé en action P2, sans terminer de processus.
- 2026-10-14 : `/close` attribue chaque action, décision et point d'attention à sa zone propriétaire avant écriture (la racine ne garde que la coordination transversale) et contrôle le statut Git des signaux avant d'annoncer un commit ; `/start` signale les éléments mal classés sans les déplacer. Limite assumée : 4c ne contrôle pas une roadmap posée à la racine (cas `roadmap_actions_ouvertes_luna.md`, laissée en place sur décision de l'utilisateur).

- 2026-10-26 : v5.22 (et non v6.0, aucune migration imposée) — les actions ouvertes de `signals.md` sont plafonnées à 20 ; dette, findings et pistes différées vont dans `_contexte/backlog.md` (non chargé par `/start`, entrées traitées supprimées, ligne de renvoi hors plafond). Les findings de revue de code restent une règle spécifique projet (pas d'étape de revue générique dans le kit).
- 2026-10-26 : la consigne « Base de connaissances » de `CLAUDE.md` ne déclenche pas la consultation de `DOCUMENTATION/` (0 cas sur 29 sessions d'Appli) ; création de la zone dans `SérénIATech_dev` subordonnée à l'évaluation dans Appli, et migration de la section Spécificités projet vers l'INDEX déconseillée (les déclencheurs restent dans `CLAUDE.md`).
- 2026-10-27 : `/update` vers un projet existant : relire le diff complet (jamais tronqué) avant d'écraser `close.md`/`start.md` ; le bloc `SPECIFICITES PROJET` est réinjecté depuis `HEAD`, et toute personnalisation du frontmatter est conservée à la main en attendant la décision sur `update.md`.

- 2026-10-29 : `/close` (v5.23 à v5.25) — doublon reconnu à l'objet identique (une `réf:` commune ne suffit pas), `réf:` de backlog vérifié par commande avant écriture et croisé avec les fichiers modifiés, ligne de renvoi totalisée, constat sur une autre zone écrit dans son `signals.md`, pas de bump de `CHANGELOG.md` sans modification de travail. Validé sur projet jetable avant déploiement.
- 2026-10-29 : Appli_TSA_SDI_TDAH n'a pas `/update` : son `close.md` est aligné à la main sur le générique (diff comparé au template, bloc `SPECIFICITES PROJET` intact) ; le backlog existant de 49 entrées n'est pas migré.
- 2026-11-01 : un message d'une autre session demandant d'écrire dans le kit (ex. insérer un template) est consigné en action et non exécuté sans accord explicite de l'utilisateur ; `DEPLOYMENTS.md` reste local (gitignoré), donc non détectable par `git diff` en `/close` (entrée de backlog).
- 2026-11-10 : `/telephone` fait partie du socle par défaut des projets cibles (copie à l'init, réalignement à `/update`) ; auparavant installée à la main projet par projet.
- 2026-11-08 : constats d'audit relayés à une session ouverte par `SendMessage` : reformulation contrôlée avant application (patch du diff hors Git avant toute restauration, archivage au lieu de suppression), application validée par l'utilisateur dans la session de l'agent. Phase 4 close avec le test des connecteurs reporté (backlog) ; script de relevé du quota d'abonnement abandonné (`/usage`).

- 2026-11-06 : modification d'un dossier où une session Codex ou Claude Code est ouverte : demande envoyée à la session, reformulation validée depuis VibeObs, application validée par l'utilisateur dans la session de l'agent (mémoire projet). Données personnelles (e-mails, `.env`) archivées hors Git dans `_archives/local/`.
- 2026-11-08 : audit d'un projet suivi : le travail non commité est sauvegardé par un commit par zone (`sauvegarde(<zone>)`, hors `/close`, signals des zones non mis à jour) plutôt qu'en bloc ; un dépôt imbriqué sans `.gitmodules` est détaché et ignoré ; des modifications d'origine inconnue apparues pendant l'audit sont laissées en l'état. Codex n'est joignable que par relais de l'utilisateur.
- 2026-11-09 : analyse fonctionnelle d'un projet suivi menée par inventaire du code en lecture seule (volumes SQLite en mode `ro`, aucune donnée lue), puis tri processus par processus avec l'utilisateur. `SérénIATech_dev` : Indy seul outil de facturation, l'UI ne fait que le suivi ; prospection mail recentrée sur la qualification du pipeline ; une fonctionnalité dite absente est vérifiée dans le code avant d'être classée nouvelle.
- 2026-11-10 : `templates/parallel_agents` n'est pas un template insérable (modèles par agent remplis par `/create_parallel_team`) : exclu de la liste de `/create_projet` plutôt que d'étendre les placeholders d'`/insert_template`.
- 2026-11-11 : `/close` ne pousse jamais sans condition : `git remote` vide ou règle projet (`SPECIFICITES PROJET`, `.claude/memory.md`) = pas de push, rien au bilan ; un projet sans remote voulu n'a pas à personnaliser le corps de `close.md`.

- 2026-11-11 : `/start` (v5.38) n'affiche par défaut que la prochaine étape, la question bloquante et des compteurs (mot pour mot) ; `signals.md` complet sur `--complet` ou si une section manque ; le bloc 4c analyse toujours tout le fichier. La qualité de « Prochaine étape exacte » devient critique.
- 2026-11-11 : `/start` étape 4b (v5.39) : lecture des `réf:` limitée aux actions citées par la prochaine étape, même en `--complet` (lire toutes les `réf:` d'un fichier de 19 actions était trop coûteux en tokens).
- 2026-11-11 : `/start` étape 4 (v5.40) : la ligne de compteurs termine l'affichage dans tous les modes ; une partie sans objet est retirée de la ligne, jamais écrite « omis » (écart constaté au test du repli).
- 2026-11-11 : `/close` étape 9 (v5.41) : `tests_manuels.md` et `roadmap*.md` sont des fichiers de suivi, exclus du déclencheur de bump de version (le statut de roadmap est mis à jour par `/close` lui-même).
- 2026-11-11 : `/update` (v5.42) : `allowed-tools` de `start.md`/`close.md` = liste du kit + ajouts du projet (signalés) ; retraits du projet non conservés ; étape 10 tolère les ajouts en fin de ligne.
- 2026-11-12 : `/create_agent` reste générique : pas de mode « agent client » (besoin couvert par une commande projet), pas d'exception à la règle des MAJUSCULES ; un contrôle en échec ou sans sortie est refait avant toute conclusion d'absence (v5.43).
- 2026-11-14 : `/init_projet` (v6.0) ne demande plus la stack et propose l'alias par défaut avec le nom du projet ; le champ « Stack » du `contexte.md` d'un projet créé se remplit au fil du travail.
- 2026-11-14 : journal de session (v5.44) gitignoré (un fichier versionné vidé par `/close` laisserait un résidu à chaque clôture et risquerait des données sensibles en dépôt public) ; seul `/close` écrit `signals.md` / `contexte.md`. Règle diffusée aux sessions ouvertes par message unique contrôlé, application validée dans chaque session. Limites assumées : perdu avec le disque, écriture dépendante de la discipline de l'agent (un `/compact` n'est pas détectable sans hook).
- 2026-11-14 : `/delegation` — Claude orchestre et délègue selon la tâche : Ollama (texte mécanique fourni, local), OpenCode gratuit (lecture et petite édition dans le dépôt), Codex (correctif multi-fichiers, revue), sous-agent Haiku (web, doc). Écriture dans le kit en worktree, aucun secret vers un exécutant cloud, journal de chaque délégation pour améliorer le routage.
- 2026-11-14 : commandes à lancement manuel marquées `disable-model-invocation: true` (description retirée du contexte, `/nom` conservé) au lieu d'être sorties de `.claude/` ; critère : lancement manuel seulement, appelée par aucune autre commande.
- 2026-11-15 : GPU — jeton VRAM obligatoire auprès de VertIA_v3 avant tout usage ; hook `PreToolUse` (`scripts/garde_vram.py`) bloque la commande sans jeton ; alerte `/compact` à 600 000 tokens (fenêtre 1 M).
- 2026-11-15 : accès à `SérénIATech_dev` uniquement par demande à la session gardienne `sereniatech_dev` (ni lecture ni écriture directe) ; `/update` classe les actions ouvertes du projet cible avant toute mise à jour (étape 0bis, obligatoire en batch).
- 2026-11-15 : une session ouverte valide ou refuse toute modification de son projet (refus : ne rien toucher, la recontacter après sa clôture) ; registre des artifacts du kit gitignoré car le dépôt est public et les titres citent des clients.
- 2026-11-16 : garde VRAM (`scripts/garde_vram.py`) étendu aux générateurs d'images et de musique locaux et à Blender ; diffusion aux autres projets par hook de zone, session nommée (`VRAM_SESSION`), appliqué par la session propriétaire après son accord (première : SHORTS de `SérénIATech_dev`, commit `2169a1a`).
- 2026-11-16 : `.claude/CLAUDE.md` du kit porte la ligne de renvoi vers `prises_de_controle.md` dans § Spécificités projet (kit seul, non diffusée) ; `check_kit.py` ignore cette section en miroir.
- 2026-11-17 : `/update` d'un projet à session ouverte : VibeObs écrit les fichiers de protocole et prépare le `CLAUDE.md` fusionné ; la session cible l'écrit après les trois validations de l'utilisateur, puis VibeObs commite et lance les 7 contrôles.
- 2026-11-17 : la poussée des commits d'un projet suivi se fait projet par projet, après `git fetch`, avec la confirmation de l'utilisateur à chaque push, jamais automatiquement.
- 2026-11-17 : relais téléphone — VibeObs raccordé directement au pont de Roberto, transmet les réponses de l'utilisateur mot pour mot après relecture, ne décide jamais seul (cas 3 du registre) ; mise en place chez Roberto sur dérogation (cas 4) ; envoi UTF-8 par `send_message.py`, jamais `curl`.
- 2026-11-17 : le tunnel du pont est ouvert par l'utilisateur seul ; ni VibeObs ni aucune session ne le connaît ni ne l'ouvre ; modes de session : PC (`/telephone off`), écran (`/telephone`), voix (`/telephone roberto`, activé par l'utilisateur seul pour l'instant).
- 2026-11-17 : `telephone.md` du kit diffusé aux projets suivis par le cas 1 (copie directe, commits locaux), sans activer le mode roberto (activé par l'utilisateur seul) ; `SérénIATech_dev` exclu (session gardienne).
- 2026-11-17 : push de tous les projets suivis sur ordre explicite de l'utilisateur, en fast-forward après `git fetch`, jamais de force ; un projet qui diverge est laissé à sa décision.
- 2026-11-18 : `/migration_canva` supprimé du kit (test abandonné, migration Canva faite à la main ; automatisation impossible, `playwright` hors service) ; historique du `CHANGELOG.md` conservé.
- 2026-11-18 : `/update` d'un projet à session ouverte inactive : VibeObs arrête la session (processus `claude`) à la demande de l'utilisateur puis met à jour ; actions classées « Plus tard » en bloc sur son choix ; session active ou en attente de clic laissée de côté.
- 2026-11-18 : projet Shorts extrait de `SérénIATech_dev/Communication/SHORTS` vers `D:\ServOMorph\Shorts` (copie, rôle généralisé à tout demandeur, git local, jeton VRAM `shorts` conservé) ; `SérénIATech_dev` supprime son dossier après validation dans sa session.
- 2026-11-19 : délégation à Codex bloquée par l'utilisateur le temps de limiter l'usage de l'abonnement Plus ; l'interrupteur est un fichier (`~/.codex/delegation_bloquee.flag`), le lever se fait par l'utilisateur seul.

## Décisions archivées le 2026-11-22 (rotation contexte.md > 10 entrées)

- 2026-11-19 : veille IA lancée à la voix, exécutée par VertIA_v3 sans accord préalable à chaque lancement (périmètre : sources officielles, aucun Codex) ; VibeObs décide des téléchargements de modèles de 20 Go ou moins pour les essais, jamais de l'acceptation d'une licence ni de l'installation d'un logiciel.

## Décisions archivées le 2026-11-23 (rotation contexte.md > 10 entrées)

- 2026-11-19 : délégation à Codex régie par une politique centrale (`~/.codex/politique_delegation.json`) : modèle et binaire imposés, seuils 50 % (5 h) et 60 % (7 jours) lus dans les rollout, verrou exclusif par appel, blocage par défaut si le quota est illisible ; wrapper déterministe, pas de session LLM gardienne ; flag manuel conservé comme interrupteur d'urgence.

## Décisions archivées le 2026-11-25 (rotation contexte.md > 10 entrées)

- 2026-11-19 : zone `MAINTENANCE/` créée (rôle sans nom de projet suivi ; écriture sur tout le dépôt du kit, lecture des projets de `DEPLOYMENTS.md`) ; template « maintenance » à concevoir plus tard.
- 2026-11-20 : modèle Codex `gpt-6.2-sol` imposé par la politique centrale ; consigne « Modèle Codex » des `AGENTS.md` écrite sans nom de modèle (trois validations) et diffusée : écriture directe par lot sur les projets sans session ouverte, proposition par message aux sessions ouvertes ; `-Statut` donne un verdict explicite, le flag prime sur le quota ; flag levé par l'utilisateur, conservé comme interrupteur d'urgence.

## Décisions archivées le 2026-11-30 (rotation contexte.md > 10 entrées)

- 2026-11-20 : périmètre de VibeObs validé comme base (§ Périmètre) : kit de protocole, zones documentation/pedagogie/maintenance, relais, délégation ; hors périmètre : travail et décisions métier des projets suivis ; règles gardées : session ouverte validée avant modification, trois validations pour `CLAUDE.md`/`AGENTS.md`/`GEMINI.md`.
- 2026-11-20 : veille IA traitée par `VertIA_v3` seule ; en relais Roberto, VibeObs relaie sans garder en mémoire le contenu des sessions, sauf impact sur le kit ou template réutilisable ; section « Modèle Codex » ajoutée à `VibeObs/AGENTS.md` (trois validations).
- 2026-11-21 : Intercom agent abandonné (les sessions communiquent par `ListAgents` et `SendMessage`) ; premier essai réel de `/maintenance` : 5 améliorations appliquées (v7.7), écart `AGENTS.md` / `GEMINI.md` / `CLAUDE.md` assumé (section « Modèle Codex » propre à `AGENTS.md`).
- 2026-11-21 : maintenance = fichiers et Git, documentation et contexte, code et tests, sécurité, suppression des obsolètes, analyse pour refacto, nettoyage de la racine ; limite avec l'évolution fixée par projet. Suppression par quarantaine puis purge validée (30 jours) ; refacto en analyse seule ; retours des projets collectés par le kit (`maintenance_retours.md`) puis diffusés par `/update` ; journal court versionné `maintenance_historique.md`.
- 2026-11-21 : `/create_team` supprimé du kit (commande, guide, template d'équipe en quarantaine), kit v8.0 ; `init_projet` ne propose plus que `/create_agent` ; `INTERCOM_AGENT.md` supprimé, messagerie `intercom/` conservée.
- 2026-11-21 : tri des actions et du backlog selon le périmètre : travaux de projets suivis écartés ou transférés à leur propriétaire ; action de la Maintenance (`_docs`, `control_PC`) en attente de la décision de l'utilisateur ; règle d'IA locale de VertIA_v3 à instruire pour le `CLAUDE.md` du kit (trois validations).
- 2026-11-22 : skill `chatgpt-orchestrateur` abandonné (quarantaine, purge validée à part après 30 jours) ; hook PreCompact validé en manuel ; backlog réduit à 6 entrées.

- 2026-11-23 : règle d'IA locale de VertIA_v3 ajoutée aux `CLAUDE.md` du kit et du template (section `## IA locale et GPU`, trois validations) : portail `vertia_gen.py` pour image, musique, voix, vidéo et texte sous 20 appels ; un seul jeton GPU pour un lot de texte de 20 appels ou plus, jamais un jeton par appel ; diffusion par `/update` en attente.

- 2026-11-24 : `/update` v8.1 reconnu par VertIA_v3 (section ajoutée à son `CLAUDE.md` par elle-même) ; `/update` complet à reproposer après son `/close`, sans écriture dans VertIA.
- 2026-11-25 : chantier Roberto « commande du PC » mené depuis VibeObs (cas 5) puis intégré et remis à la session Roberto (cas 6 : intégration autonome) ; module, `/manette`, hook de lecture vocale et suivi vivent chez Roberto ; VibeObs ne garde que le registre et la roadmap.
- 2026-11-29 : VibeObs ne relaie plus les demandes des sessions ; il gère leurs arrêts, reprises et rythme selon l'abonnement, avec des seuils validés (5 h et semaine) ; les règles ne changent que sur ordre de l'utilisateur ; OpenCode bloqué.
- 2026-11-30 : Atlas gère organisation et timing des sessions, VibeObs leur architecture et les quotas ; « le quota prime » sur tout planning ; cible : Atlas seul interlocuteur, après réponse juste à « où en est VertIA_v3 » (phase 8 non appliquée).
- 2026-11-30 (soir) : la limite hebdomadaire Claude ne freine ni n'arrête plus les sessions (limite atteinte : abonnement supérieur) ; la fenêtre 5 h reste tenue à 80 / 90 / 95 %. [remplacée le 2026-12-11 : Claude Max, semaine réactivée]
- 2026-12-01 : abonnement OpenCode Go réservé à l'usage manuel de l'utilisateur, aucune session ne l'appelle ; VibeObs en suit le quota comme celui de Codex. [remplacée le 2026-12-11 : OpenCode ouvert à VibeObs, arrêt à 30 %]
- 2026-12-06 : chaîne de nuit VibeObs → Atlas → VertIA_v3 (ordres valables comme consignes, garde-fous maintenus, seule VertIA_v3 libère la VRAM) ; interface locale derrière la passerelle à la place de l'artifact ; agent AUTOMATISATION surveillé, tout envoi externe en brouillon puis accord.
- 2026-12-07 : nuit refondue : Atlas orchestre et détient mission et données ; VibeObs contrôle la conformité sans les lire ; une commande `/nuit` par rôle ; aucune session ne doit pouvoir prendre le contrôle de toutes.

- 2026-12-08 : Antigravity limité à une revue de code hebdomadaire (quota hebdomadaire épuisé en 43 petites tâches), sans délégation ; alertes à 50 % (Antigravity) et 80 / 50 / 50 % (OpenCode).
- 2026-12-09 : agent `compta` créé dans `SérénIATech_dev` (écrit `COMPTA/`, lit `Administratif/Comptabilité` et `Impots`) ; il prépare les déclarations URSSAF, l'utilisateur les soumet.
- 2026-12-11 : roadmap dynamique du kit (règle de `CLAUDE.md`, statuts tenus en séance, archive par `/close`) ; VibeObs migre ses 6 roadmaps ; diffusion à VertIA_v3 et Atlas via leurs sessions ; panneau Quotas IA au tableau de bord, arrêt de VertIA_v3 seule à 95 % de la semaine Claude (retiré le même jour avec le passage à Claude Max).
- 2026-12-11 : sous-agents Codex et OpenCode en boucle (`scripts/boucle_delegation.py`, file `_codex/file/`, branches `auto/<nom>`), économie maximale de tokens Claude ; main fusionnée sur accord, jamais poussée.

- 2026-12-11 : tableau de bord gardé par VibeObs ; départ de nuit chez Atlas = `NUIT DEPART` ; une exception aux limites ne vaut que écrite par l'utilisateur dans la session.

- 2026-12-11 : Jeux_Claude (test de l'abonnement) : session dédiée, OpenCode en parallèle, Codex sérialisé par le verrou global, pause à 60 % du 5 h, livraison avant samedi 12/12 17h.
