# Signals — VibeObs (MAJ 2026-12-11)

## Actions ouvertes — pilotage

### P1 — à traiter avant le backlog
- Diffuser la roadmap dynamique du kit (v8.10, règle validée le 2026-12-11) : demandes envoyées le 11/12 à VertIA_v3 [87c714] (`/update`, retrait de son doublon en Spécificités projet et de son complément de `close.md`) et à Atlas [03aa24] (`/update`, conversion de `roadmap_pilotage_sessions.md`, retrait de sa règle de `_contexte/memory.md`) ; reformulations non reçues. Chaque session valide chez elle, jamais de passage en force.
  - fait quand: VertIA_v3 et Atlas ont appliqué la règle sans doublon (relecture de leurs `CLAUDE.md`), ou leur refus est tracé.
  - réf: `roadmap_dynamique.md` tâche 1 ; `templates/roadmap_dynamique/` ; `DEPLOYMENTS.md`.
- `/nuit` par rôle : faire valider la commande dans Atlas, Orga, Roberto et VertIA_v3 ; trancher le départ chez Atlas (« lance la nuit » contre `NUIT DEPART`) ; ajouter « pas de commit » chez VertIA_v3 ; écrire au modèle qu'une exception ne vaut que tapée dans la session visée. Reste aussi A6 (numpy et librosa chez VertIA, par l'utilisateur) et E1 à E3, seulement si cochées.
  - fait quand: les commandes sont validées, une nuit les a exercées et ces points sont tranchés.
  - réf: `_docs/archives/roadmap_nuit_chaine.md` phase 6 ; `templates/nuit/` ; `_contexte/nuit/synthese.json`.
- Revue hebdomadaire par Antigravity au `/start` : l'appel réel n'est pas essayé (quota épuisé le 08/12, retour le 15/12 18:46) ; carte Antigravity et boutons de l'interface sécurisée à contrôler à l'écran.
  - fait quand: un premier rapport de `revue_agy.py` est lu et trié, et les deux sections de `tests_manuels.md` du 08/12 sont validées.
  - réf: `scripts/revue_agy.py` ; `_contexte/on_start.md` étape 6 ; `tests_manuels.md`.
- Surveiller l'agent AUTOMATISATION de `SérénIATech_dev` comme Atlas (ordre du 06/12) : envois externes en brouillon puis accord, fichier `STOP`, registre et journal dans sa charte (consignes, pas de blocage technique). La garde est une tâche de fond liée à la session VibeObs, à relancer à chaque `/start`. Moteur d'e-mails de campagne en mode test (relevé du 06/12), liens sur `localhost`. 09/12 : alertes hors périmètre (cv, `signals.md`, `fin_presta.md`, images WhatsApp) classées attendues par l'utilisateur ; garde non relancée, à relancer au prochain `/start`.
  - fait quand: les cas de `tests_manuels.md` (garde) sont exercés et la relance de la garde est automatique ou écartée.
  - réf: `scripts/garde_automatisation.py` ; `tests_manuels.md` ; `C:\Users\raph6\Documents\SerenIATech\SérénIATech_dev\AUTOMATISATION\agent_role.md`.
- Travaux n°2 (modèle d'organisation réutilisable), n°3 (relecture du suivi des agents, lignes 401-838) et n°4 (onglet Sessions) : sans décision. N°1 (quota OpenCode) fait le 01/12 (`scripts/veille_opencode.py`).
  - fait quand: les travaux 2, 3 et 4 sont faits ou écartés.
  - réf: `pilotage.md` ; `_docs/archives/roadmap_gestion_limites.md` phases 2, 4, 5 et 6.
- Demande du 30/11 22:24 (relancer de nuit les sessions qui en ont besoin) : feu vert GPU donné à VertIA_v3 le 30/11 23:50 ; VertIA_v3 et Atlas accompagnées jusqu'au 01/12 ; aucune décision pour les autres sessions liées à la formation. Retrait proposé à l'utilisateur.
  - fait quand: les relances restantes sont faites ou écartées, ou le retrait est accepté.
  - réf: `pilotage.md` demandes 16 à 23.
- Valider en conditions réelles les nouveaux `/start` (étape 4c) et `/close` (étapes 3-bis, 13, 15) déployés dans `SérénIATech_dev` par `/update` le 2026-10-14. Scénario 1 (`/start` racine) : sortie reçue, aucun bloc 4c affiché, `roadmap_actions_ouvertes_luna.md` laissée à la racine sur décision de l'utilisateur ; scénarios 2 à 6 non rejoués. 2026-10-27 : scénarios 1 et 2 validés en v5.23 (correctif 4c, commit `03b5a54`) ; scénarios 3 à 6 restants (dont le `/close` racine après travail dans SHORTS). 2026-10-27 : `/close` racine sans travail dans SHORTS observé (commit `ca0b2c0` de SérénIATech_dev), deux divergences à trancher consignées dans `tests_manuels.md`. 2026-10-27 : `close.md` de `SérénIATech_dev` mis à jour en v5.22 ; le test « /close v5.22 » peut se jouer dans la même session. 2026-10-29 : `close.md` en v5.25 et `start.md` en v5.23 dans `SérénIATech_dev` (`/update`, permission `menage_zone.py` conservée à la main) ; scénarios 3 à 6 toujours non rejoués.
  - fait quand: les 6 scénarios de `tests_manuels.md` (section « /start et /close — attribution par zone ») sont rejoués et leurs divergences transmises au kit, traitées ou écartées.
  - réf: `tests_manuels.md` ; `.claude/commands/close.md` étapes 3-bis et 13 ; `.claude/commands/start.md` étape 4c ; `SérénIATech_dev` commit « update: protocole vibecoding — zone racine — kit v5.20 ».
- Exécuter le backup réel de `SérénIATech_dev` vers `sereniatech_drive` et vérifier les `/close` des projets partageant `rayonne_toi_drive`.
  - fait quand: `tests_manuels.md` sections « rclone multicompte » toutes validées et retirées.
  - réf: `tests_manuels.md`.
- Suivre l'implémentation du rapport de phase 5 (`_docs/archives/roadmap_fondations.md` phase 5) : relayé le 2026-11-09 à « Business SerenIA Tech », reformulation validée, ordre révisé ; implémentation par les zones ui et gestion-clients (1, 2, 5, 3, 6) et business (7), la 4 attendant la décision CAE ; lignes orphelines de `Gestion clients/_contexte/signals.md` à reclasser par cette zone. Suivre aussi l'application, par la session ouverte « Business SerenIA Tech », des constats de l'audit de `SérénIATech_dev` (phase 4 close, constats transmis le 2026-11-08, reformulation contrôlée). Annoncé par cette session : renommage indexé non commité de `20261016_1830_reunion.md` (gestion-clients) et copies `.opencode/commands/` archivées dans `_archives/racine_2026-11-08/opencode_commands/`, avec l'accord de l'utilisateur. Restent : modification du 2026-11-07 9h11 (linkedin, roberto) qualifiée de rangement par la session Business, origine toujours inconnue (ce n'est pas elle) ; `contexte.md` de `linkedin` ligne 20 périmée ; 13 zones sauvegardées hors `/close` (signals non mis à jour) ; `VertIA` signalé seulement. Suivre aussi la phase 6 (plan d'automatisation), menée par l'utilisateur dans la session SérénIATech_dev (décision du 2026-11-09) : plan à relire à son retour pour la validation de la phase. Le bloc « Dernière session 2026-10-20 » de `roberto` est clos : il figure dans `derniere_session.md` de roberto (relu le 2026-11-09).
  - fait quand: la session Business a tracé l'échange de phase 5 dans son `signals.md` et les zones ui / gestion-clients ont repris les fonctionnalités dans leurs signaux, chaque constat de phase 4 est appliqué ou écarté par l'utilisateur dans la session concernée, et la session a tracé l'échange dans son propre `signals.md`, et le plan de la phase 6 est présenté à l'utilisateur et validé.
  - réf: `_docs/archives/roadmap_fondations.md` phases 4, 5 et 6 ; `C:\Users\raph6\Documents\SerenIATech\SérénIATech_dev\.claude\zones.md`.
- Propager le journal de session (kit v5.44) et les `/start` récents aux projets suivis. 2026-11-14 : v5.44 écrite dans le kit (journal gitignoré ; `/start` l'affiche s'il est non vide ; `/close` l'intègre puis le vide ; `/update` étape 8bis). 9 sessions Claude Code ouvertes ont reçu une version unique (reformulation contrôlée, accord de l'utilisateur dans chaque session) ; application confirmée par creation_3d, XMage, zone UI SérénIa Tech, VertIA_v3, World Model, Creation video, Creation llm et Site Internet v3 ; correctif `.gitignore` confirmé par creation_3d, VertIA_v3, zone UI, Creation video, XMage et Site Internet v3 (appliqué d'emblée), non confirmé par Creation llm et World Model ; Sécurité (nettoyage_pc, hors Git) sans retour d'application. `/update` v5.44 sur 21 projets sans session ouverte, un par un, 7 contrôles passés (commits `update: protocole vibecoding` dans chaque dépôt ; Moulin du Sud commité à la main : son dépôt est `Lieux_Hybrides`, dossier suivi sous `lieux/`). Restent : `SérénIATech_dev` (v5.42) ; les projets à session ouverte (`Nettoyage_PC`, `site_internet_ST_v3`, `creation_llm`, `VertIA_v3`, `creation_3d`, `WorldModel`, `creation_videos`, `xmage-test`), dont les blocs projet portent la règle mais dont le `/update` complet reste à faire à la fermeture des sessions (relever les sessions ouvertes avant). L'association nom de session / dossier est supposée, non vérifiée (hors VertIA_v3). `telephone.md` : `Nettoyage_PC` (v3.10) ne l'a pas, `/update` le copiera. Reste aussi l'observation d'un `/start` en réel dans un projet suivi. 2026-11-15 : `/update` v6.5 proposé aux sessions ouvertes VertIA_v3, Moulin du Sud et World Model : refus des trois (travail en cours, `CLAUDE.md` sans les trois validations dans leur session) ; à reproposer après leur `/close`. 2026-11-16 : `/update` de VertIA_v3 v5.25 → v6.5 terminé (commit `b7230f6`, CLAUDE.md après trois validations, 7 contrôles passés, ses 7 actions classées « Plus tard »), `DEPLOYMENTS.md` à v6.5 ; restent Moulin du Sud et World Model, puis `SérénIATech_dev` (via la session gardienne). Règle ajoutée à `.claude/memory.md` : la session ouverte valide ou refuse, jamais de passage en force. 2026-11-17 : World Model v5.33 → v6.6 (commit `ba4d382`) et Moulin du Sud v5.44 → v6.6 (commit `ed28cb8` dans `Lieux_Hybrides`, git à interroger depuis la racine du dépôt avec le chemin `lieux/` en minuscules), `CLAUDE.md` écrit par chaque session après les trois validations, 7 contrôles passés ; reste `SérénIATech_dev`. 2026-11-18 : `/update` v6.10 fait pour `creation_videos`, `WorldModel`, `creation_llm`, `VertIA_v3`, `Appli_TSA_SDI_TDAH` et `Roberto` (sessions inactives arrêtées par VibeObs à la demande de l'utilisateur, leurs 58 actions classées « Plus tard » en bloc, 7 contrôles passés, commits poussés) ; restent `creation_3d` (session active), `site_internet_ST_v3` (session en attente d'un clic, actions non classées), `Nettoyage_PC` (pas de dépôt git), `xmage-test` (session non relevée), `SérénIATech_dev` (gardienne) ; la session `chants-de-no-l-45` n'est pas dans `DEPLOYMENTS.md`.
  - fait quand: les projets restants sont mis à jour par `/update` en v5.44 (ou leur report est tracé), un cycle réel du journal a été observé dans un projet suivi (`tests_manuels.md`) et le `/start` de l'un des projets suivis a été observé en réel.
  - réf: `DEPLOYMENTS.md` ; `tests_manuels.md` section « Journal de session (v5.44) » ; `.claude/commands/update.md` étape 8bis ; `.claude/commands/start.md` étapes 3 et 4.
- Exercer `/delegation` sur un second lot et mesurer l'économie de tokens Claude (usage des sous-agents disponible, Codex et OpenCode non mesurés). 2026-11-15 : second lot tracé avec son bilan dans `_codex/journal_delegation.md` (correctif délai/rapport validé par essai réel, retex `/maintenance`, exercice `/create_agent`) ; 2026-11-17 : règle de routage écrite dans `delegation.md` § Règles (essai réel exigé pour tout outil externe) ; lot du 2026-11-17 (5 tâches H à L, OpenCode et Codex en parallèle, aucune relance) tracé avec son bilan ; économie de tokens toujours non mesurée (relever `/cost` avant et après le prochain lot).
  - fait quand: l'économie de tokens Claude est mesurée sur au moins un lot.
  - réf: `.claude/commands/delegation.md` ; `_codex/journal_delegation.md`.
- Suivre la phase 1 (v0) du système d'apprentissage : la session gardienne `sereniatech_dev` implémente le journal et les règles ; VibeObs les applique à ses propres sollicitations.
  - fait quand: les critères 1 à 5 de la fiche sont exercés sur des cas réels, journalisés, et le bilan v0 est écrit.
  - réf: `_docs/archives/roadmap_apprentissage.md` ; `tests/apprentissage/fiche.md` ; `DOCUMENTATION/40_specs/systeme_apprentissage.md`.
- Mesurer le gain de RAM et de VRAM d'un passage des sessions de VS Code en CLI, quand plus aucune session ne tourne (décision de l'utilisateur du 2026-11-16 : pas maintenant). Relevé du 2026-11-15 : VS Code 69 processus pour environ 17,8 Go de RAM, 9 processus `claude` pour environ 2,6 Go, GPU RTX 4060 à 7485 sur 8188 Mio ; la part de VRAM de VS Code n'est pas mesurable par `nvidia-smi` seul. Méthode : relever `nvidia-smi` et la RAM avant et après la fermeture de VS Code.
  - fait quand: les relevés avant et après fermeture de VS Code sont consignés avec le gain mesuré, et une décision de passage en CLI est prise.
  - réf: `ListAgents` ; `.claude/commands/telephone.md` (lancement en CLI).
- Terminer la délégation à Codex (2026-11-19 à 2026-11-21). Fait : politique centrale `~/.codex/politique_delegation.json` (modèle `gpt-6.2-sol`, seuils 50 % sur 5 h et 60 % sur 7 jours, verrou exclusif), `run_codex.ps1` corrigé, consigne « Modèle Codex » dans les `AGENTS.md` de `D:\ServOMorph` et de `SérénIATech_dev`, flag levé le 2026-11-20 (interrupteur d'urgence : lui seul le repose ou le retire), section ajoutée à `VibeObs/AGENTS.md` (`28bd2a1`). 2026-11-21 : `.gitattributes` `* text=auto eol=lf` créé dans `creation_llm` (non commité, sa session informée par message) ; `AGENTS.md` de `Moulin du Sud` commité dans `Lieux_Hybrides` (`3b41aac`), non poussé sur décision de l'utilisateur (le dépôt distant n'a pas de branche `main`, le push publierait tout l'historique) ; `Nettoyage_PC` sans dépôt git, rien à commiter. Reste : `creation_llm` commite son `.gitattributes` et clôt son action P2 sur le binaire 0.154 (probablement obsolète).
  - fait quand: `creation_llm` a commité son `.gitattributes`, ou l'utilisateur écarte ce commit.
  - réf: `D:\ServOMorph\creation_llm\.gitattributes` ; `.claude/commands/delegation.md` ; `_codex/run_codex.ps1` ; `~/.codex/politique_delegation.json`.
- Diffuser par `/update` aux projets déployés (dont `run_codex.ps1` modifié les 05 et 06/12, et vérifier la ligne 48 du README de `templates/delegation` sur `-m`) : le template `init_projet` modifié (question 9 limitée à `/create_agent`, étape 6 réécrite ; `/create_team` n'était pas déployée, seul `init_projet` l'est) et la section `## IA locale et GPU` ajoutée le 2026-11-23, après les trois validations, aux `CLAUDE.md` du kit et du template. Réserves de la règle : le portail refuse les sessions non déclarées dans `vram_lock.py`, seuil de 20 appels non mesuré, chemins propres à cette machine, fonctionnement de `vertia_gen.py` non relu.
  - fait quand: les projets de `DEPLOYMENTS.md` reçoivent `init_projet` et la section `IA locale et GPU` à jour par `/update` (sessions ouvertes proposées une par une), ou le report à la prochaine diffusion est décidé par l'utilisateur. 2026-11-24 : `/update` v8.1 diffusé à 23 projets sans session (actions classées « Plus tard ») ; VertIA_v3 refuse provisoirement (à reproposer après son `/close`), Creation llm sans réponse ; restent les projets à session ouverte et Nettoyage_PC (sans git). 2026-11-25 : les fichiers diffusés n'ont pas changé entre v8.1 et v8.3 hors en-tête de version du protocole. 2026-11-30 : v8.5 ajoute à `telephone.md` la règle « commande à taper en bloc de code », non diffusée.
  - réf: `templates/.claude/commands/init_projet.md` ; `templates/.claude/CLAUDE.md` ; `DEPLOYMENTS.md` ; `CHANGELOG.md` v8.0 et v8.1 ; `D:\ServOMorph\VertIA_v3\_docs\benchmark_texte_methodes.md`.
### P2 — suite identifiée
- Atlas : répartition validée le 05/12 (`DOCUMENTATION/30_decisions/responsabilites_atlas_vibeobs.md`) ; antérieurement, répartition rapportée par Atlas (VibeObs garde quotas et journal du tableau, Atlas reprend le classement des sessions), à confirmer par l'utilisateur ; relevé et actions envoyés le 30/11 23:51 ; bascule de la phase 8 à décider.
  - fait quand: la répartition est confirmée ou écartée, et la phase 8 appliquée ou écartée.
  - réf: `_docs/archives/roadmap_gestion_limites.md` phase 8 ; `pilotage.md` demandes 7, 12, 13 et 18.
- IA gratuite pour la délégation : Antigravity installé le 08/12 et limité à la revue hebdomadaire (pas de délégation) ; le reste de l'étude sans décision.
  - fait quand: un autre service est choisi et essayé, ou la phase 7 est abandonnée.
  - réf: `DOCUMENTATION/40_specs/delegation_ia_gratuites.md` ; `_docs/archives/roadmap_gestion_limites.md` phase 7.
- Maintenance et sécurité permanentes (audit seul) : phase 1 en attente d'accord.
  - fait quand: l'utilisateur lance la phase 1 ou écarte le chantier.
  - réf: `_docs/archives/roadmap_maintenance_securite.md`.
- Proposer la règle d'orchestration (orchestrateur et agents) pour `CLAUDE.md`, avec les trois validations.
  - fait quand: règle écrite après les trois validations, ou proposition écartée.
  - réf: `pilotage.md` § Règles.
- Registre des prises de contrôle : les titres des six cas ne portent pas sur le pilotage des quotas (consignes, arrêts et reprises, lancement de sessions) ; trancher aussi la lecture, le 28/11, des historiques de trois sessions sans nouvel accord.
  - fait quand: un cas est ajouté ou refusé par l'utilisateur et la lecture des historiques est tranchée.
  - réf: `DOCUMENTATION/30_decisions/prises_de_controle.md`.
- Dépôt GitHub public : commits du 06/12 et du 08/12 poussés le 09/12 ; des fichiers déjà publiés citent des adresses ou comptes personnels.
  - fait quand: l'utilisateur décide de retirer ou de laisser ces adresses.
  - réf: `tests_manuels.md` ; `_contexte/signals.md` § Garde-fous permanents.
Backlog : 12 entrées (finding 1, amélioration 6, piste 4, telephone 1) — `_contexte/backlog.md`

### Backlog P2
Voir [`signals_backlog_2026-09-04.md`](signals_backlog_2026-09-04.md) : validations secondaires, décisions de conception, maintenance et contexte historique.

## Garde-fous permanents
- Secrets Discord uniquement dans `.env` gitignoré ; vérifier `git check-ignore` et `git status` avant un commit qui touche `discord_com/`.
- Écriture dans `control_pc.sqlite` via Python `sqlite3` paramétré, jamais par `INSERT` shell.
- Atlas : ne jamais lire, lister ni écrire dans `D:\ServOMorph\Atlas\data` ; l'exclure de toute recherche ou script parcourant `D:\ServOMorph` et signaler tout passage ; aucune écriture de VibeObs dans le dossier d'Atlas.
- OpenCode Go : aucune session de VibeObs n'appelle l'abonnement (exception du 08/12 terminée) ; la clé n'est lue que par `scripts/veille_opencode.py`, pour le relevé, sans affichage.
- rclone : un remote = un projet, compte Google dédié par projet. Partage entre projets seulement s'il est déclaré explicitement à l'insertion du template et tracé `partagé: A + B` dans `DEPLOYMENTS.md` § Remotes rclone. Remotes actifs : `vibeobs_drive` (servomorph14), `sereniatech_drive` (sereniatech33), `rayonne_toi_drive` (rayonnetoi — partagé Rayonne_Toi + Appli_TSA_SDI_TDAH).
- Sous auto-mode, le classifieur bloque tout upload cloud de secrets (`rclone copy` de `.env` et assimilés). Un hook `/close` « Fin » qui sauvegarde demande le passage en mode manuel et attend une confirmation écrite avant toute copie ; sans réponse, il ne lance rien et trace l'upload restant. Le classifieur n'est pas désactivable par `permissions.allow`.

## Contexte chaud
- 09/12 (daté) : dépôt à jour avec `origin/main` (`92a3de9`). Tâches de fond liées à la session : veille des quotas, garde AUTOMATISATION, attente du relais téléphone.
- Passerelle sur 5000 (`D:/ServOMorph/Roberto/PASSERELLE/`), interface VibeObs sur 5101.
- Promesse à VertIA_v3 : la prévenir si OpenCode passe à SEUIL ou BLOQUE, ou Codex à SEUIL ou ECHEC répété. OpenCode : blocage manuel en place, levée par l'utilisateur seul.
- `opencode.json` (modifié) et `.opencode/` (non suivi) : constatés le 11/12, origine inconnue, laissés hors commit.
- `scripts/maj_tableau_de_bord.py` : non suivi, auteur non identifié, laissé hors commit.
- `D:/essai_agy/` : livrables d'Antigravity non repris (revues, tests) ; son changement de `garde_vram.py` retire une exception, à ne pas reprendre sans décision.

## Dernière session

# Session du 2026-12-11 (suite)

## Décisions prises
- Roadmap dynamique intégrée au kit après les trois validations : sous-section « Roadmap dynamique » de `CLAUDE.md` (kit et VibeObs), archivage à l'étape 6 de `close.md` ; elle s'applique si `roadmap_dynamique.md` existe, sinon les roadmaps en phases restent la règle.
- VibeObs : les 6 roadmaps en phases remplacées par `roadmap_dynamique.md` (16 tâches) ; anciennes archivées dans `_docs/archives/`.
- Panneau « Quotas IA » ajouté au tableau de bord (relevé à la demande, pas d'actualisation automatique) ; arrêt de VertIA_v3 seule à 95 % de la semaine Claude, moniteur de fond actif.

## Livrables produits ou modifiés
- `templates/roadmap_dynamique/` (4 fichiers), `templates/.claude/CLAUDE.md`, `.claude/CLAUDE.md`, les deux `close.md` : commités.
- `roadmap_dynamique.md`, `_docs/archives/` (6 roadmaps, archive des tâches finies), `README.md`, `CHANGELOG.md` v8.10, `llms.txt`, `Protocole_start_close_context.md` : commités.
- `D:\ServOMorph\TableauDeBord` (panneau Quotas IA) : non commité, dépôt avec fichiers modifiés étrangers.

## Hypothèses validées / invalidées
- EN ATTENTE : reformulations de VertIA_v3 et d'Atlas sur la diffusion de la règle.
- EN ATTENTE : origine de `opencode.json` modifié, de `.opencode/`, de `scripts/maj_tableau_de_bord.py` et de `scripts/test_run_ui.py` (non lus, hors commit).

## Prochaine étape exacte
Traiter les reformulations de VertIA_v3 et d'Atlas (contrôler, renvoyer validées), puis relancer la garde AUTOMATISATION, lancer `/start compta` dans `SérénIATech_dev` et valider les `/nuit` par rôle (`roadmap_dynamique.md` tâches 1 et 2).

## Question bloquante pour la session suivante
Le seuil Claude semaine à 95 % pour arrêter VertIA_v3 contredit la décision du 30/11 (la semaine ne freine plus) : le confirmer ou l'écarter.
