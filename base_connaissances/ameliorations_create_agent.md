# Améliorations — /create_agent

Journal des frictions et améliorations de la commande `/create_agent` et de la charte `agent_role.md`.
Sortie concrète de l'étape [ECRITURE] de la commande et des rétrospectives de `roadmap_agents.md` (décision 6 du cadrage).

## Propositions ouvertes

- P7 — Enrichir la sous-étape stack pour produire un `contexte.md` réellement pertinent (au-delà
  du stub générique). Partiellement couvert depuis la révision du 2026-07-26 de `create_agent.md`
  (analyse conditionnelle du projet cible), à confirmer sur un prochain test.
- P8 — Garde-fou d'écriture hors dossier : non spécifiable en l'état (pas de portée technique sans
  hook/permission OS), contredirait le périmètre déclaratif. À reclarifier avant tout chiffrage.
- P9 (hors périmètre) — `agent_role.md` comme prompt de spécialisation (tokens, alignement,
  efficacité). Session de conception dédiée.
- P10 (hors périmètre) — Apprentissage automatique des agents au fil de l'usage ; tension directe
  avec la règle du kit (mémoire jamais écrite automatiquement). À concevoir séparément si retenu.
- P11 — [Implémentée le 2026-07-26] `{{ALIAS_RACINE}}` : la commande ne retient plus la première
  ligne de `zones.md` par défaut, seulement si elle correspond effectivement à la racine du projet.
- P12 — [Implémentée le 2026-07-26] Mode conversion explicite pour une zone déjà enregistrée
  (charte seule, sans toucher `zones.md`/`_contexte/` existants) — intégré à l'étape [PREFLIGHT]/[ECRITURE].
- P13 — [Implémentée le 2026-07-26] Analyse du projet cible pour `{{STACK}}`, désormais conditionnée
  au mode et à l'état de `contexte.md` (évite le scan systématique en conversion).
- P14 — [Implémentée le 2026-09-16] `agent_role_TEMPLATE.md` § Invariants, ligne "Ne jamais
  committer hors de" : réutilise désormais `{{ECRITURE_ETENDUE}}` (déjà substitué en [ECRITURE]),
  pour rester automatiquement cohérente avec la ligne "Peut écrire" du Périmètre — plus besoin de
  patch manuel à chaque agent à périmètre étendu.

## Historique

## 2026-12-15 — agent design (D:\ServOMorph\studio_jeux)
Bien : start.md du projet charge la charte ; zone racine unique, alias dérivé sans ambiguïté ; périmètre par défaut accepté.
Clarification manuelle : dossier non fourni par /create_projet (question 9 = oui sans nom ni rôle), demandé en deux tours ; rôle proposé en options car le nom DESIGN était ambigu (game design ou direction artistique). Projet vierge : stack « hérite du parent ».

## 2026-10-30 — agent marion-pargade (SérénIATech_dev)
- A bien fonctionné : le précédent `espace_l-invariable` (charte, `_contexte/`) a servi de modèle direct ; parent `gestion-clients` résolu sans ambiguïté ; migration d'actions sans objet (aucune citation du dossier).
- Détournement de la procédure : l'utilisateur a demandé une commande projet réutilisable (`Gestion clients/_commands/nouveau_client.md` + `creer_client.py`) plutôt qu'une création unique ; la création a été faite par cette commande, pas par `/create_agent`. Étapes registre et journal initialement oubliées, rattrapées sur demande.
- Friction : la règle « nom de dossier en MAJUSCULES » ([PREFLIGHT]) entre en conflit avec le slug stocké en base (`clients.dossier`, généré par `sereniatech.clients_fs`) ; casse du slug conservée, comme pour `espace_l-invariable`.
- Friction : l'ordre base puis dossier n'est pas couvert par `/create_agent`. Un dossier créé avant le client en base ferait générer un second slug (`<slug>-2`) par l'app ; création en base + dossier faite d'abord via le code de l'app.
- Erreur de l'assistant : la vérification [PREFLIGHT] « start.md référence agent_role.md » a échoué en silence (commande sans sortie) et a été interprétée à tort comme une absence ; contrôle refait avec un outil dédié, référence bien présente.
- Collecte : les informations métier (email, adresse, type de structure) n'ont pas été demandées avant la création ; email et type fournis après coup, adresse toujours vide.
- Propositions à trancher : (a) prévoir dans `/create_agent` un mode « agent client » avec création en base préalable ; (b) exception documentée à la règle des majuscules quand le dossier est lié à une base ; (c) un échec de lecture de `start.md` ne doit jamais valoir absence de référence.
- Arbitrage du 2026-11-12 : (a) écartée, besoin propre à SérénIATech_dev, déjà couvert par sa commande projet `nouveau_client.md` ; (b) écartée, règle des MAJUSCULES conservée stricte, cas traités au cas par cas en [COLLECTE] ; (c) implémentée à l'étape 3 de `create_agent.md`.

## 2026-09-16 — agent documentation (Appli_TSA_SDI_TDAH)

Création de l'agent DOCUMENTATION, mode création simple (alias `documentation` absent de
`zones.md`, dossier inexistant). Rôle collecté en amont via question groupée (AskUserQuestion, 4
questions séquentielles à la demande de l'utilisateur) plutôt qu'en une seule interaction
[COLLECTE] : rôle couvrant métier + technique (plutôt que deux agents séparés), structure calquée
sur celle du kit (10_concepts/20_guides/30_decisions/40_specs), migration du contenu de `CLAUDE.md`
§ Spécificités projet différée à une session dédiée (pas immédiate), périmètre d'écriture étendu à
`CLAUDE.md` en conséquence.

Friction confirmée (P14, déjà notée sur l'agent roberto du 2026-08-18) : la section "Invariants" du
template (`agent_role_TEMPLATE.md`) est un texte fixe non paramétré, incohérent avec tout périmètre
étendu accordé en "Périmètre" — corrigé à la main dans la charte produite, template non modifié
(pas d'accord explicite de l'utilisateur).

`{{STACK}}` produit à partir de `package.json` (React 19, Vite 8, TypeScript, Dexie/IndexedDB, PWA,
Vitest/Playwright) — `README.md` absent à la racine du projet.

`{{ALIAS_PARENT}}` correct (`Appli_TSA_SDI_TDAH`, vraie racine dans `zones.md`). `start.md` du
projet charge déjà `agent_role.md` (pas de warning).

## 2026-09-16 — suite : implémentation P14

Friction P14 (ci-dessus) tranchée dans la foulée plutôt que reportée : `agent_role_TEMPLATE.md`
§ Invariants réutilise `{{ECRITURE_ETENDUE}}` sur sa première ligne. Aucun changement nécessaire à
`create_agent.md` (le placeholder était déjà substitué globalement, pas restreint à la ligne
"Peut écrire"). Non répercuté sur les chartes déjà écrites (DESIGN, DISCORD d'Appli_TSA_SDI_TDAH,
etc.) — hors périmètre de cette session, pas de rétroactivité demandée.

## 2026-09-10 — agent communication (Rayonne_Toi)

Création de l'agent COMMUNICATION avec un dossier préexistant mais non enregistré dans `zones.md` : mode création normale. Le rôle durable et le périmètre limité à `COMMUNICATION/` ont été confirmés en une interaction groupée. Le projet ne définit pas de stack technique exploitable pour ce rôle ; le contexte indique qu'il hérite de la stack parente.

## 2026-08-23 — équipe communication (Meuniers)

Création via `create_team` d'un coordinateur et de trois agents directs. Le parent explicite,
les alias hiérarchiques et `team.md` conservent une remontée de statut lisible sans permettre de
communication latérale.

## 2026-08-18 — agent roberto (Appli_TSA_SDI_TDAH)

Création de l'agent ROBERTO (implémenter et faire évoluer le système d'orchestration de workflow
ROBERTO — flux testeur JSON / Google Drive / sync-marie, moteur de décision, releases — puis en
extraire un skill générique), mode création simple, alias `roberto` absent de `zones.md`. Dossier
`ROBERTO/` existait déjà avec un contenu substantiel (code du Flux A + `_docs/` de cadrage,
produits lors de sessions précédentes hors protocole zone-agent) — traité en création normale
(alias absent = création, quelle que soit la richesse du contenu déjà présent), pas en conversion.

Rôle fourni durable et déjà rédigé (roadmap existante, `roadmap_roberto_workflow.md`) — question
groupée réduite à confirmation du rôle + arbitrage du périmètre d'écriture, plutôt qu'une collecte
complète.

**Incohérence de template détectée et corrigée manuellement** : le périmètre étendu
(`{{ECRITURE_ETENDUE}}`) a été accordé (`scripts/`, `_contexte/` racine) pour rester cohérent avec
des fichiers déjà écrits par une session précédente hors de `ROBERTO/`. Mais la section
"Invariants" du template (`agent_role_TEMPLATE.md`) est un texte fixe non paramétré
("Ne jamais committer hors de {{DOSSIER_AGENT}}/") — elle contredit directement tout périmètre
étendu accordé juste au-dessus dans "Périmètre". Corrigé à la main dans la charte produite ;
`agent_role_TEMPLATE.md` lui-même n'a pas été modifié (pas d'accord explicite de l'utilisateur pour
ce faire). Proposition P14 : paramétrer la section Invariants avec un placeholder cohérent avec
`{{ECRITURE_ETENDUE}}`, pour que toute future création avec périmètre étendu ne reproduise pas
cette incohérence silencieusement.

Alias `roberto` déjà utilisé par un agent homonyme sans rapport sur un autre projet
(SérénIATech_dev, cf. entrée du 2026-08-16 ci-dessous) — pas un conflit (alias scopé par projet
dans `zones.md`), mais confusion potentielle en lecture de `AGENTS_REGISTRY.md`. Collision de nom
déjà documentée côté projet (`ROBERTO/synthese_analyse.md`).

`{{STACK}}` produit à partir du code déjà présent (pas de `README.md`/config dédiés à ROBERTO) :
Python 3.13 stdlib + pytest, pas de `requirements.txt` formalisé, journal réel
`_contexte/marie_tests_journal.json` (racine projet), roadmap et docs de cadrage déjà écrits.

## 2026-08-17 — agent design (IA_Life)

Création de l'agent DESIGN (design du jeu IA_Life : mécaniques de simulation, environnement,
caméra/UI, en cohérence avec l'objectif d'étude comportementale des IA pilotées par LLM), mode
création simple, alias `design` absent de `zones.md`, dossier `DESIGN/` inexistant. Rôle fourni en
argument déjà durable et sans ambiguïté ("gère tout le design du jeu") — aucune question groupée
nécessaire en [COLLECTE] (rôle clair, périmètre par défaut, mode création). `{{ALIAS_RACINE}}`
correct (première ligne de `zones.md` = `ia_life`, vraie racine). `start.md` charge déjà
`agent_role.md` (pas de warning).

`{{STACK}}` produit à partir de `README.md`, `project.godot`, `AGENTS.md` et `_docs/but du
projet.txt` : Godot 4.5/GDScript, scène construite par code, personnages lowpoly pilotés par LLM
externe, mécaniques faim/vieillissement/mort/vitesse, caméra libre + caméras par perso prévues,
UI panneaux stats. Filtrage par rôle simple (peu de bruit à écarter, projet encore petit).

## 2026-08-16 — agent roberto (SérénIATech_dev)

Création de l'agent ROBERTO (agent toujours actif ou à intervalle régulier, communication par
Discord, exécution d'actions sur le PC selon un cadre défini par l'utilisateur), mode création
simple, alias `roberto` absent de `zones.md`. Dossier `ROBERTO/` existait déjà (un seul fichier
`but du dossier.txt`, non enregistré comme zone) — traité en création normale, pas en conversion.

Friction confirmée (pas nouvelle, P11) : `{{ALIAS_RACINE}}` non déterminable — aucune ligne de
`zones.md` ne pointe vers la racine du projet elle-même (la zone `orchestrateur` existe d'après
`AGENTS.md` mais n'est pas dans `zones.md`). Ligne "Zone parente" omise de la charte générée,
conformément à la règle de l'étape [ECRITURE].

`{{STACK}}` : rôle sans rapport technique avec la stack Flask/UI existante du dépôt (aucune
infrastructure Discord/bot présente) — "Hérite de la stack du projet parent." signalé tel quel,
aucune information exploitable trouvée pour filtrer par rôle.

## 2026-08-15 — agent 1_jour_moins_numerique (site_internet_Sereniatech_V2)

Création mode simple (alias absent de `zones.md`), à partir d'un dossier déjà existant à la
racine du projet cible (`1_jour_moins_numerique/`, contenant un audit technique + 2 docx de
cadrage), non enregistré comme zone — traité en création normale, pas en conversion (la
conversion ne s'applique qu'à un alias déjà dans `zones.md`). Dossier untracked par git : le
renommage en MAJUSCULES a utilisé `mv` simple, pas `git mv` (règle de casse toujours respectée).
`{{ALIAS_RACINE}}` correct (première ligne de `zones.md` = `sereniatech-web`, vraie racine).
`start.md` du projet charge déjà `agent_role.md` (pas de warning).

`{{STACK}}` produit à partir d'un `AUDIT.md` déjà présent dans le dossier (audit technique du
dépôt réalisé en amont, hors `/create_agent`) : site statique HTML/CSS/JS vanilla + backend
Express monofichier, aucun système de comptes/DB/modération existant, déploiement scindé
Vercel/Render. Cas notable : le rôle collecté (implémentation complète de la feature, donc
code applicatif hors du dossier de l'agent) contredit la réponse "dossier propre uniquement"
donnée à la question de périmètre d'écriture — incohérence signalée à l'utilisateur après
création plutôt que résolue silencieusement par une extension de périmètre non demandée.

## 2026-08-10 — agent jeux (D:\ServOMorph\robert-ia)

Création de l'agent JEUX (créer des jeux vidéo vintage), mode création simple, alias `jeux` absent
de `zones.md`. `{{ALIAS_RACINE}}` correct (première ligne = `robert-ia`, vraie racine). `start.md`
charge déjà `agent_role.md` (pas de warning). Périmètre par défaut (JEUX/ uniquement). Cas notable :
rôle sans rapport avec la vocation du projet parent (assistant conversationnel air-gap, aucune stack
jeu vidéo) — signalé explicitement à l'utilisateur avant écriture, confirmation obtenue. STACK non
inventée, repli sur "hérite de la stack du projet parent" avec la mention de l'absence de rapport.

## 2026-08-10 — agent review (D:\ServOMorph\jeu_zombies)

Création de l'agent REVIEW (revue de code continue, sans production de code), mode création simple,
alias `review` absent de `zones.md`. `{{ALIAS_RACINE}}` correct (première ligne de `zones.md` =
`jeu_zombies`, vraie racine). `start.md` de jeu_zombies charge déjà `agent_role.md` (pas de warning).
Périmètre par défaut (REVIEW/ uniquement, pas d'extension). Stack filtrée sur le rôle : Godot 4.5,
GDScript typé, `check.py` (QA), dossier `tests/`, roadmaps actives en référence.

## 2026-08-02 — agent opencode (D:\ServOMorph\Roberto)

Création de l'agent OPENCODE (orchestrer les tâches déléguées à l'outil OpenCode), mode création
simple, alias absent de `zones.md`. `{{ALIAS_RACINE}}` correct (première ligne de `zones.md` =
`roberto`, vraie racine). `start.md` de Roberto charge déjà `agent_role.md` (pas de warning).

Friction (pas nouvelle, P1) : rôle initial fourni dans l'argument de la commande formulé de façon
circulaire ("gérer l'agent OPENCODE"), reformulé sur question explicite vers le rôle durable réel.

`{{STACK}}` : projet Roberto (Macrodesk, app Python de macros clavier/souris) sans rapport
technique avec le rôle de l'agent (orchestration d'un outil externe, OpenCode) — aucune information
exploitable trouvée pour filtrer par rôle, "Hérite de la stack du projet parent." signalé tel quel.

## 2026-08-01 — agent orchestrateur (SérénIATech_dev)

Création d'une zone-agent à la **racine du projet** (l'agent EST la zone racine, pas un
sous-dossier) — cas de figure : conversion de la racine en agent orchestrateur. Traité en
procédure manuelle sur place : `agent_role.md` à la racine, `_contexte/` racine complété
(objectif + stack), alias `orchestrateur` ajouté dans `zones.md` pointant vers la racine,
ligne "Zone parente" supprimée (pas de parent : l'agent est la racine elle-même).

Périmètre : recommandation "racine + Orga/" retenue (équilibre entre efficacité et respect
des périmètres des zones-agents). `start.md` du projet chargeait déjà `agent_role.md` (étape 2b)
— aucune modification nécessaire. Friction notée : `{{DOSSIER_AGENT}}`/`{{ALIAS_RACINE}}` du
template pensés pour un sous-dossier, non adaptés au cas "agent = racine".

## 2026-07-31 — agents dev, design (jeu_espace)

Deuxième création en lot de plusieurs agents dans un même appel (après notes/narrateur/data).
Mode création simple pour les 2, alias absents de `zones.md`, alias racine correct
(`orchestrateur`, première ligne de `zones.md` = racine réelle du projet, vérifié).

Périmètre : question groupée unique posée pour les 2 agents (une sous-question par agent,
un seul appel) plutôt que 2 questions séparées — réponse : `dev` étendu aux dossiers de code
Godot à la racine (scripts/, scenes/, project.godot — aucun de ces dossiers n'existe encore,
extension déclarative anticipée), `design` restreint au périmètre par défaut.

`{{STACK}}` filtré par rôle à partir de `_contexte/contexte.md` de la zone racine et de
`_DOCS/idée de base.txt` (pas de `project.godot` ni de `README.md` à la racine du projet à ce
stade) : bloc technique (Godot 4, résolution, contrôle caméra, mécaniques cockpit/coupole,
orbite) pour `dev` ; bloc visuel (assets 2D Codex, low poly, environnement réaliste, coupole)
pour `design` — deux blocs distincts plutôt que le même stack brut pour les deux agents.

## 2026-07-31 — agents notes, narrateur, data (Open_Code_Apprentissage)

Première création en lot de 3 agents dans un même appel (jusqu'ici toujours un agent par
session). Mode création simple pour les 3, alias absents de `zones.md`, alias racine correct
(`orchestrateur`, première ligne de `zones.md` = racine réelle du projet). Rôles déjà validés
avec l'utilisateur en amont (décision consignée dans `contexte.md` de la zone orchestrateur
avant même l'appel de `/create_agent`) — aucune reformulation nécessaire à [COLLECTE].

Périmètre : question groupée unique posée pour les 3 agents à la fois plutôt que 3 questions
séparées (économie de tokens) — réponse : périmètre par défaut pour les 3, aucune extension.

`{{STACK}}` limité : projet jeune, pas de README ni de fichier de config type `package.json`
à la racine, seul `ollama_call.py` exploitable. Bloc stack réduit à "Python, Ollama local
(gemma4:12b) via ollama_call.py à la racine" plutôt que le stub générique "Hérite de la stack
du projet parent" — jugé plus utile pour l'agent `data` en particulier.

Anomalie hors périmètre de la commande, signalée mais non corrigée ici : `signals.md` de la
zone orchestrateur et `.claude/CLAUDE.md` du projet affirment que `ollama_call.py` utilise
`gemma4:e4b` par défaut ; le code réel (ligne 17) utilise `gemma4:12b`. Renvoyé à l'action P3
déjà ouverte dans `signals.md` de la zone orchestrateur.

## 2026-07-30 — agent documentation (crea_zik)
Création directe, sans friction. Rôle durable clair dès la demande initiale (doc du projet, priorité inventaire des styles musicaux en lien avec l'éditeur). Périmètre resserré à `DOCUMENTATION/` uniquement sur choix explicite de l'utilisateur, malgré la présence d'un `_docs/` existant à la racine — signalé dans `contexte.md` comme référence hors périmètre d'écriture. `{{ALIAS_RACINE}}` correctement résolu (`crea_zik`, première ligne de `zones.md` = racine du projet).

## 2026-07-21 — Rétrospective Phases 1-3 (bootstrap, agents COM + MEMORY de robert-ia)

### Constat central
La commande `/create_agent` n'a jamais été exécutée. Les agents COM et MEMORY ont été créés
manuellement en Phase 2, avant que la commande existe (Phase 3). Le template est donc validé sur
le principe, pas sur l'exécution end-to-end. Validation réelle = créer un 3e agent avec la commande.

### Frictions observées (création manuelle)
- Conflit périmètre/rôle (MEMORY) : rôle = ajuster le contexte de robert (code dans `backend/`),
  charte par défaut interdit `backend/`. Détecté en cours de route, résolu par pivot manuel
  (prompt de passation `MEMORY/prompt_multi_contexte_knowledge.md`).
- Charte trop centrée sur la tâche (COM) : premier jet = tâche WhatsApp ; corrigé vers le rôle
  durable (com générale). L'étape 1 capte le besoin immédiat, pas le rôle pérenne.
- Incohérence cosmétique : template mentionne `AGENTS.md/CLAUDE.md`, instances `AGENTS.md` seul.

### Propositions
- P1 [retenue] — Étape 1 : distinguer rôle durable / tâche courante dans la question posée.
- P2 [retenue] — Étape 1 : demander si l'agent doit écrire hors de son dossier (code applicatif),
  répercuter dans `Peut écrire`/`Ne doit pas toucher` de la charte.
- P3 [retenue] — Créer un agent test end-to-end avec la commande (valide l'étape 10).
- P4 [écartée] — `contexte.md` dédié agent : faible valeur, différé.
- P5 [retenue] — Corriger l'incohérence `AGENTS.md/CLAUDE.md` du template (trivial).

### État d'implémentation (2026-07-21)
- P1 implémentée : étape 1 de `create_agent.md` capte le rôle **durable**, rejette une formulation
  en tâche unique.
- P2 implémentée : étape 1 demande si l'agent écrit hors de son dossier ; nouveau placeholder
  `{{ECRITURE_ETENDUE}}` dans `agent_role_TEMPLATE.md` (ligne `Peut écrire`) + tableau de
  substitution étape 5.
- P3 retenue mais non exécutée cette session (validation end-to-end reportée).
- P5 abandonnée à l'implémentation : sans objet. Le template est générique, `AGENTS.md/CLAUDE.md`
  (les deux cas possibles) est correct ; l'incohérence était côté instance robert-ia, pas côté template.

## 2026-07-21 — agent web (La Rev) — premier test end-to-end réel (P3)

Détail complet du déroulé dans `TEST_CREATE_AGENT_RESULTS.md` (Test 1). Ce qui a bien fonctionné :
la commande, réécrite pour prendre un projet cible en argument et s'exécuter toujours depuis le
kit, résout correctement un projet externe, vérifie l'unicité de l'alias, écrit l'arborescence et
enregistre la zone.

Frictions marquantes de ce premier run réel :
- `create_agent.md` (kit) prenait en argument uniquement `<dossier> [rôle]`, en supposant une
  exécution depuis le projet cible. Réécrite pour accepter `<chemin_projet_cible> <dossier>
  [rôle]` et s'exécuter depuis le kit — décision utilisateur : la commande ne doit jamais être
  copiée dans les projets cibles. La copie miroir `templates/.claude/commands/create_agent.md`
  (destinée à l'usage local) a été supprimée en conséquence, `doc_sync.md`/`update.md` mis à jour.
- `agent_role_TEMPLATE.md` ne mentionnait pas explicitement le droit d'écrire dans son propre
  `_contexte/`, alors que ce cycle est nécessaire à `/start`/`/close`. Ligne ajoutée au template.
- **Friction majeure** : le bénéfice principal de la charte (chargement automatique par `/start`,
  décision 4 du cadrage) est silencieusement absent si le projet cible n'a pas reçu `/update`
  depuis la Phase 3 du kit (étape 2b de `start.md`). `/create_agent` ne le vérifie pas. Constaté
  concrètement sur La Rev (kit v2.13) : `/start web` n'affichait pas la charte. Corrigé en
  lançant `/update` sur La Rev avant de retester — fonctionne après coup.
- Le `contexte.md` généré par le template reste un stub générique ; une vraie valeur nécessite une
  analyse manuelle du projet cible (faite hors procédure sur demande explicite pour cet agent).

Propositions ouvertes (non implémentées, à trancher dans une session dédiée) :
- P6 — `/create_agent` devrait vérifier que le projet cible a un `start.md` à jour (étape 2b
  présente) avant de créer l'agent, ou au minimum avertir si ce n'est pas le cas.
- P7 — Enrichir l'étape 5 d'une sous-étape d'analyse du projet cible pour produire un `contexte.md`
  réellement pertinent, au lieu du stub générique actuel.
- P8 — Mécanisme de garde-fou pour l'écriture hors dossier : validation écrite dans un fichier
  tenu en lecture seule pour le LLM, plutôt que la simple liste de chemins actuelle
  (`{{ECRITURE_ETENDUE}}`). Idée soulevée par l'utilisateur, non spécifiée.
- P9 (hors périmètre de `/create_agent`) — Travail dédié sur `agent_role.md` comme "prompt de
  spécialisation" de l'agent (au-delà du champ Rôle), testé sur trois axes : économie de tokens,
  alignement, rapidité/efficacité.
- P10 (hors périmètre) — Idée d'un système d'apprentissage automatique des agents au fil de leur
  usage (accès à `/create_memory` ou équivalent) ; tension avec la règle actuelle du kit
  (mémoire jamais écrite automatiquement, uniquement via `/create_memory` déclenché par
  l'utilisateur). À concevoir séparément si retenu.

### Arbitrage du 2026-07-21 sur P6-P10
P6 retenue et implémentée immédiatement (faible effort, risque faible, corrige directement la
friction majeure observée). P7 retenue mais différée (valeur moyenne, alourdit chaque création).
P8 non spécifiable en l'état : un fichier "lecture seule pour le LLM" n'a pas de portée technique
réelle sans hook/permission OS, ce qui contredirait la décision 5 du cadrage (périmètre déclaratif,
pas isolé) — à clarifier avant tout chiffrage. P9 et P10 renvoyées à des sessions de conception
dédiées, hors périmètre incrémental de `/create_agent` (P10 entre en tension directe avec la règle
du kit sur la mémoire jamais écrite automatiquement).

- P6 [implémentée] — `create_agent.md` (kit) : nouvelle étape 2b, vérifie que
  `<projet_cible>/.claude/commands/start.md` contient le chargement automatique de la charte avant
  de créer l'agent ; sinon avertit et demande confirmation explicite plutôt que de créer
  silencieusement un agent inopérant.

## 2026-07-21 — agent linkedin (SérénIATech_dev) — Test 2, conversion d'une zone existante

Détail complet dans `TEST_CREATE_AGENT_RESULTS.md` (Test 2). Différence majeure avec Test 1 : la
zone `linkedin` (`Communication/Linkedin`) était **déjà enregistrée** dans `zones.md`, avec un
`_contexte/` réel et mature (pas un stub). La procédure `/create_agent` ne couvre pas ce cas
(étape 4 refuse par principe un alias déjà pris ; étape 5 écraserait `_contexte/` avec le
template générique). Décisions utilisateur ad hoc pour ce test : ne pas toucher `zones.md` ni
`signals.md`/`contexte.md` existants, ajouter uniquement `agent_role.md` + une section de renvoi
en fin de `contexte.md`.

Étape 2b déclenchée normalement : `start.md` de SérénIATech_dev (v2.13) n'avait pas le chargement
de charte. Corrigé par un `/update` individuel du projet (v2.13 → v2.24) avant de créer l'agent —
confirme que la friction P6 est bien détectée par la vérification, pas seulement documentée après
coup comme sur La Rev.

Friction nouvelle observée : `{{ALIAS_RACINE}}` (« première ligne de zones.md ») n'a de sens que
si cette première ligne est la zone racine du projet. Ici la première ligne est `administratif`
(une zone parmi d'autres, le projet n'a pas d'alias racine explicite) — le champ "Zone parente"
de la charte générée est donc trompeur. Non corrigé pour ce test, à trancher :

- P11 — Clarifier `{{ALIAS_RACINE}}` : soit exiger qu'un projet ait un alias racine explicite
  avant d'utiliser `/create_agent`, soit reformuler le champ "Zone parente" de la charte pour ne
  plus supposer que la première ligne de `zones.md` est forcément la racine.
- P12 — Ajouter un chemin explicite dans `/create_agent` pour convertir une zone déjà enregistrée
  en agent (charte seule, sans toucher `zones.md`/`_contexte/` existants), au lieu de traiter ce
  cas uniquement par déviation manuelle comme ici.

## 2026-07-26 — agent design (D:\ServOMorph\jeu_zombies)

Création d'un agent DESIGN (design artistique et UX de Nox Protocol), périmètre limité à `DESIGN/`.

A bien fonctionné : étape 2b OK (le `start.md` de jeu_zombies charge bien `agent_role.md`),
template `agent_role_TEMPLATE.md` directement exploitable, `{{ALIAS_RACINE}}` correct ici
(première ligne de `zones.md` = `jeu_zombies`, vraie racine).

Frictions :
- P12 rencontrée à nouveau : l'alias `design` existait déjà dans `zones.md` et pointait sur un
  dossier `DESIGN/` vide (zone déclarée sans charte ni `_contexte/`). L'étape 4 ne prévoit que
  "refuser / renommer" ; ici la bonne action était de compléter la zone existante sans toucher
  `zones.md`. Traité par question explicite à l'utilisateur. Confirme la nécessité de P12.
- P13 — `{{STACK}}` est figé à "Hérite de la stack du projet parent." (étape 5). Insuffisant :
  l'utilisateur a dû demander explicitement d'analyser le projet cible pour renseigner la stack
  réelle dans `contexte.md`. Or c'est précisément ce qui rend l'agent économe en tokens ensuite
  (pas besoin de re-scanner le projet à chaque session). Proposition : ajouter à l'étape 5 une
  analyse du projet cible (README, fichiers de config type `project.godot`/`package.json`,
  arborescence, docs de cadrage) pour produire un `{{STACK}}` réel, filtré par le rôle de l'agent.

## 2026-07-30 — agent explo (D:\ServOMorph\crea_zik)

Création d'un agent explo (recherches/explorations sonores : synthèse, DSP, composition
algorithmique), périmètre limité à `explo/`. Mode création, alias absent de `zones.md`.

A bien fonctionné : [PREFLIGHT] a résolu le chemin cité entre guillemets sans ambiguïté, `start.md`
de crea_zik charge déjà `agent_role.md` (pas de warning), `{{ALIAS_RACINE}}` correct (première
ligne de `zones.md` = `crea_zik`, vraie racine du projet). Le rôle fourni par l'utilisateur était
déjà formulé de façon durable (pas de tâche unique) — aucune reformulation nécessaire.

L'analyse [COLLECTE] du projet cible (README.md, `_docs/index_recherches_audio.md`, AGENTS.md) a
produit un bloc `{{STACK}}` réellement exploitable dès la création (contrainte "pas de son externe",
moteurs Csound 7/pyo/Faust, recherches déjà produites à consulter) — confirme la valeur de P13
implémentée le 2026-07-26. Aucune friction nouvelle observée.

## 2026-07-30 — agent editeur (D:\ServOMorph\crea_zik)

Création de l'agent EDITEUR (éditeur de son et de musique du projet : Sound Designer, Music
Composer, Adaptive Lab, Analyse & Export), premier test de la règle « dossier agent en
MAJUSCULES » ajoutée le jour même à `create_agent.md`.

A bien fonctionné : dossier `EDITEUR` créé directement en majuscules (mode création, pas de
renommage à tester ici) ; alias dérivé en minuscules (`editeur`) sans confusion. [COLLECTE] a
identifié `_docs/specification_ui_studio_audio.md` en plus du README pour produire un `{{STACK}}`
détaillé (architecture UI/backend, navigation cible, packaging).

Friction confirmée (pas nouvelle) : le rôle « créer l'éditeur » impliquait d'écrire dans le code
applicatif existant (`frontend/`, `backend/`), hors du dossier de l'agent — la question groupée de
l'étape [COLLECTE] sur le périmètre d'écriture a correctement capté ce besoin plutôt que de
supposer par défaut un périmètre limité à `EDITEUR/`. `{{ECRITURE_ETENDUE}}` et la liste "Ne doit
pas toucher" de la charte mis à jour en conséquence.

Non testé ici : le cas de renommage d'un dossier existant à la casse non conforme (mode
conversion) — aucun projet actuel n'a de dossier d'agent en minuscules à convertir pour vérifier
cette branche ajoutée à `create_agent.md`.

## 2026-07-30 — agent documentation (Moulin du Sud)

Création de l'agent DOCUMENTATION (centraliser/structurer la doc du projet en .md, base de
connaissance interne façon RAG léger), mode création simple, aucun `_docs`/README exploitable
pour `{{STACK}}` (projet vibecoding pur, pas de code applicatif) → "Hérite de la stack du projet
parent." signalé sans forcer un contenu.

Friction nouvelle : l'argument passé à la commande contenait, en plus du rôle durable, une
demande de recherche web/GitHub sur les systèmes de doc type RAG et une demande d'implémentation
ultérieure comme template dans le kit — deux tâches hors périmètre de `/create_agent`. Traité par
question groupée : rôle durable extrait et confirmé séparément, recherche explicitement reportée
à une session `/start documentation` dédiée plutôt qu'enchaînée dans le même appel de commande.
Aucune ligne de la commande n'a besoin de changer pour ce cas — c'est un usage détourné de
l'argument, pas une lacune de la procédure.

Point à surveiller (pas encore une proposition P<n>, pas assez d'occurrences) : le template
`agent_role.md` limite la lecture à « dossier agent + racine (README, AGENTS.md/CLAUDE.md) »,
alors que le rôle même d'un agent documentaliste est de lire l'ensemble du projet pour agréger.
La charte générée reste donc silencieuse sur ce point — periscope déclaratif, pas bloquant
techniquement, mais à corriger si un deuxième agent de ce type confirme le besoin.

## 2026-07-30 — agent communication (Moulin du Sud)

Création de l'agent COMMUNICATION (gérer toute la communication du projet), mode création simple.
Dossier `COMMUNICATION/` existait déjà (vide, créé en amont par l'utilisateur) mais l'alias
`communication` était absent de `zones.md` — traité en mode création normale, pas en conversion
(la conversion ne s'applique qu'à un alias déjà enregistré).

A bien fonctionné : `{{ALIAS_RACINE}}` correct (première ligne de `zones.md` = `moulin_du_sud`,
vraie racine). L'analyse [COLLECTE] a exploité l'agent `documentation` déjà en place (son
`agent_role.md` et `DOCUMENTATION/INDEX.md`) pour produire un `{{STACK}}` réel : identité du lieu,
huit axes, règle de signature de charte, deux exclusions de périmètre à ne pas communiquer comme
actives (accueil handicap hors V1, association/partenariats pas encore en place), et les sources
canoniques (VISION/CHARTE/PRESENTATION/DECISIONS_METIER) à consulter avant toute production.
Aucune friction nouvelle observée.

## 2026-08-12 — agent mascotte (D:\ServOMorph\Roberto2)

Création de l'agent MASCOTTE (affichage visuel de la mascotte animée dans l'UI web pywebview,
migration `roadmap_migration_ui_web.md` Phase 2), mode création simple, alias `mascotte` absent
de `zones.md`. `{{ALIAS_RACINE}}` correct (première ligne de `zones.md` = `roberto2`, vraie
racine). `start.md` de Roberto2 charge déjà `agent_role.md` (pas de warning).

Friction confirmée (pas nouvelle, P1) : rôle initial fourni ("développer l'affichage visuel
mascotte qui bouge quand on charge quelque chose") formulé sans contexte projet ; l'utilisateur a
redirigé vers "regarde le dossier pour mieux comprendre" plutôt que de préciser lui-même — lecture
de `_contexte/contexte.md` et de l'arborescence (`UI_WEB/`, ancienne mascotte dans `UI/lanceur.ahk`
en cours de remplacement) nécessaire avant de pouvoir formuler un rôle durable exploitable.
`{{STACK}}` filtré en conséquence : UI web (pywebview, HTML/CSS/JS) + référence à l'ancienne
mascotte AHK comme repère de comportement, pas de code à reprendre.

## 2026-08-21 — agent documentation (claude-vibecoding-kit)

Creation en mode creation simple (alias `documentation` absent de `zones.md`), dossier `DOCUMENTATION/`
pre-existant mais vide. Particularite : le projet cible etait le kit lui-meme, non initialise
(pas de `.claude/zones.md`) — le flux s'est arrete en [PREFLIGHT] et a necessite un `/init_projet`
prealable sur le kit (decision utilisateur : initialiser le kit d'abord), sans quoi la creation
n'aurait pas pu avoir lieu. La question a ete posee via une question groupsee plutot qu'un arret sec.

A bien fonctionne : `{{ALIAS_RACINE}}` correct (premiere ligne de `zones.md` = `kit`, vraie racine —
ligne creee par l'init du kit). `start.md` du kit charge deja `agent_role.md` (pas de warning).
L'analyse stack a exploite README.md et le bloc base de connaissances du CLAUDE.md pour produire
un `{{STACK}}` reel (format INDEX.md, progressive disclosure, sources canoniques).

Friction a noter : cree dans le kit lui-meme, l'agent DOCUMENTATION a un role deja defini par le
CLAUDE.md du kit (base de connaissance interne) — le role durable a ete confirme par l'utilisateur
plutot qu'invente, mais la frontiere avec `base_connaissances/` (deja existant a la racine du kit,
qui joue un role similaire) reste a clarifier au premier /start.

## 2026-08-29 — agent vertia (JeGeekUtile)
Création directe, sans clarification manuelle : la demande formulait un rôle durable (conception et évolution de VertIA) et identifiait explicitement la priorité initiale (recruter des personnes intéressées avec une landing page MVP 1). Le dossier `VERTIA/` existait mais était vide et non référencé dans `zones.md` : création normale, sans conversion ni écrasement. Le périmètre est resté limité à `VERTIA/`, ce qui permet de produire la roadmap et la landing page sans modifier prématurément les applications existantes de Je Geek Utile.

## 2026-09-02 — agents design + discord (Appli_TSA_SDI_TDAH)
Création en lot (2 agents) depuis une seule invocation. Les deux rôles étaient fournis en argument mais courts ("il va s'occuper du desing de l'appli", faute de frappe incluse) — reformulés en rôle durable sans invention (design d'appli / spécialiste automation Discord), pas d'aller-retour nécessaire sur ce point.
Un seul aller-retour groupé (AskUserQuestion, 2 questions) sur le périmètre d'écriture : DESIGN étendu à `src/ui/` + `src/app/` (rôle touchant le code d'interface), DISCORD étendu à `scripts/`. Le périmètre par défaut aurait été incohérent avec un rôle qui "s'occupe du design de l'appli".
A bien fonctionné : `start.md` du projet charge déjà `agent_role.md` (étape 3b, pas de warning). Zone racine déterminable (`Appli_TSA_SDI_TDAH` → racine), `{{ALIAS_PARENT}}` fiable. Aliases `design` et `discord` absents de `zones.md` → mode création propre. Stack DESIGN filtrée depuis package.json + README (React 19/Vite 8/Dexie, contrainte accessibilité AuDHD, budget bundle). Stack DISCORD : aucune infra Discord trouvée (grep), "hérite de la stack parente" + pointeur vers le template kit `discord_com/` / skill `init_discord_mode`.

## 2026-09-02 — suite : template Discord + évolution de la commande
Après création, l'utilisateur a demandé d'insérer le template `templates/discord_com/` dans l'agent `discord` d'Appli_TSA_SDI_TDAH et d'ajouter à `create_agent.md` une question systématique sur ce point pour tout agent Discord.
Fait : template copié dans `DISCORD/discord_com/` (14 fichiers, copie brute, aucun placeholder), `config_bot_discord.json` (`enabled: false`) et `.env` créés depuis les exemples, `.env` bien couvert par le `.gitignore` du projet (pattern `.env`). Configuration bot renvoyée à `/init_discord_mode` (actions Developer Portal impossibles en session).
Friction relevée : le template embarque `.claude/commands/discord_loop.md`. Placé sous `DISCORD/discord_com/.claude/commands/`, ce slash command n'est pas chargé par Claude Code (il faut `.claude/commands/` à la racine du projet, hors périmètre agent). Signalé, décision laissée à l'utilisateur — pas de copie automatique à la racine.
Évolution `create_agent.md` : bullet ajouté en [COLLECTE] (question groupée, défaut oui pour dossier `DISCORD` ou rôle mentionnant Discord/bot) + bloc en [ECRITURE] (insertion brute, création config+.env depuis exemples, renvoi à `/init_discord_mode`, avertissement `/discord_loop`). À répercuter dans la doc du kit via `/doc_sync`.

## 2026-09-26 — agents securite, qa, documentation (D:\ServOMorph\PromptGuard)
Création en lot enchaînée depuis `/create_projet` → `/init_projet` (Q9). Rôles proposés par Claude après analyse de la stack (recherche web + analyse IA_V7), validés par l'utilisateur ; un seul aller-retour groupé (texte libre) pour rôles + périmètres.
A bien fonctionné : `start.md` charge `agent_role.md` (pas de warning), zone racine `PromptGuard` déterminable, aliases absents → mode création propre.
Friction : projet vierge (README d'une ligne) → étape 6 sans matière ; stack filtrée dérivée de `_contexte/contexte.md` racine et de `_docs/brief_initial.md` créé pendant l'init. Périmètres croisés à délimiter explicitement (`benchmarks/adversarial/` à securite, reste de `benchmarks/` à qa) pour éviter un chevauchement d'écriture.

## 2026-10-08 — agents textes, modeles_llm (D:\ServOMorph\CreaZik_V3)
A bien fonctionné : `start.md` charge `agent_role.md`, zone racine déterminable, création en lot.
Frictions : dossier TEXTES/ préexistant avec fichiers mais sans alias ni charte (ni création pure ni conversion au sens de la commande) ; traité comme création sans toucher aux fichiers. Périmètre TEXTES clarifié par l'utilisateur après présentation de l'arborescence (la question de périmètre brute était insuffisante). Chemin de stockage des modèles hors projet imprécis ("dans d:") : D:\AI\Musique\ D:\Modeles_IA\ proposé puis remplacé par D:\AI\Musique\ après analyse de D: (D:/AI/ existant, HF_HOME déjà sur D:).
Correction : périmètre webradio/tests_ace/ retiré pour modeles_llm (réservé aux tests du modèle ACE) ; l'option avait été proposée par Claude sans savoir cette réservation.

## 2026-10-10 — agent jeux (D:\ServOMorph\Appli_TSA_SDI_TDAH)
A bien fonctionné : start.md charge agent_role.md, alias absent, mode création, périmètre étendu déduit de la demande (run_jeux.py) sans question groupée.
Friction : le brief contenait un workflow détaillé (sources, 5 jeux, mode test) bien plus large qu un rôle durable ; intégré dans la section Rôle de la charte. Faisabilité de run_jeux.py (accueil sans onboarding) sans toucher src/ non vérifiée.

## 2026-10-13 — agent shorts (SérénIATech_dev)
Syntaxe d'appel inversée (dossier puis "dans <chemin>") : le projet cible a dû être déduit en remontant de Communication/ jusqu'au .claude/zones.md. Aucune zone racine dans zones.md et Communication sans team.md : parent non déterminable, ligne Zone parente supprimée. Besoin de lecture étendue à tout le dépôt non prévu par le template (déclaré dans Périmètre/Invariants, pas de placeholder dédié).

## 2026-10-13 — agent espace_l-invariable (SérénIATech_dev)
Appel avec le chemin d'un sous-dossier non initialisé : projet cible déduit en remontant jusqu'au .claude/zones.md de SérénIATech_dev. Aucune zone racine : ligne Zone parente supprimée. Lecture étendue au dépôt entier déclarée en Périmètre (pas de placeholder dédié).
Friction : la normalisation en MAJUSCULES du [PREFLIGHT] n'a pas pu s'appliquer (git mv Permission denied, sous-dossiers verrouillés par un processus non identifié) ; reportée sur décision utilisateur, tracée en P2 dans signals.md. Dépendance non prévue par la commande : le nom du dossier est stocké en base (UI/sereniatech.db, clients.dossier) ; la commande ne prévoit aucune recherche de références au nom du dossier avant renommage.
Analyse à froid (Opus, 2026-10-13) :
- Erreur d'application : zone `gestion-clients` (dossier `Gestion clients/`) contient le dossier de l'agent → zone imbriquée non détectée, parent déclaré « non déterminé ». Conséquences : double propriété du dossier, actions L'Invariable (P1/P2) dupliquées dans `Gestion clients/_contexte/signals.md`.
- Erreur d'application : lecture « dépôt entier » sans exclure `Gestion clients\Devis\devis_créés`, déclaré sensible dans le CLAUDE.md du projet.
- Conflit de périmètre : `/ecoute_commentaires` (zone shorts) écrit dans `Espace_L-Invariable/Ateliers/17 octobre 2026/clip_promo/diffusion`. Recouvrement de rôle avec la zone `ateliers` (ateliers L'Invariable).
- Hypothèse non vérifiée sur le verrou : deux `python -m http.server` actifs (8765, 8781), répertoire courant non identifié.
- Propositions :
  - P1 [Implémentée le 2026-10-14] [PREFLIGHT] : résoudre comme parent la zone englobante la plus proche (préfixe de chemin dans zones.md), pas seulement racine/équipe.
  - P2 [Implémentée le 2026-10-14] [PREFLIGHT] : chemin sans .claude/zones.md → remonter les parents et proposer le projet trouvé (2 cas : shorts, espace_l-invariable).
  - P3 [Implémentée le 2026-10-14] [ECRITURE] : avant renommage, rechercher les références au nom du dossier (fichiers, base de données, configs) ; si Permission denied → proposer le report au lieu d'un arrêt.
  - P4 [Implémentée le 2026-10-14] [COLLECTE] : lire la section « Données sensibles » du CLAUDE.md cible et l'injecter en exclusion dans le Périmètre.
  - P5 [Implémentée le 2026-10-14] Template : placeholder `{{LECTURE_ETENDUE}}` (2 cas : shorts, espace_l-invariable).
  - P6 [Implémentée le 2026-10-14] [PREFLIGHT] : repérer les actions des signals.md du parent qui citent le dossier et proposer leur migration.
Suite (2026-10-14) : charte espace_l-invariable corrigée (parent gestion-clients, exclusion données sensibles, écriture partagée clip_promo/diffusion avec shorts, aussi déclarée dans la charte shorts) ; 2 actions L'Invariable migrées depuis gestion-clients.

## 2026-11-06 — agent pedagogie (D:\ServOMorph\VibeObs)
Premier agent créé dans le kit lui-même (parent kit). Bien fonctionné : lecture étendue et périmètre d'écriture validés chacun en une question. Clarifications manuelles : dossier `PEDAGOGIE/` déjà présent mais vide (cas non prévu par la commande : ni création ni conversion, traité en création) ; le rôle fourni mélangeait rôle durable et description du livrable, condensé à la main ; l'interdiction de publier et l'absence de donnée personnelle n'ont pas de placeholder dédié, ajoutées à la ligne des données sensibles ; création découpée par un `/compact`, dont la reprise a exigé de relire l'historique pour retrouver la lecture étendue validée.

## 2026-11-17 — agent qualite (D:\ServOMorph\_jetable_agent)
Exercice de bout en bout sur projet jetable (supprimé ensuite), étapes 8-9 comprises. Bien fonctionné : préflight (start.md charge la charte, mode création, action du parent citant QUALITE repérée), collecte en une question, migration de l'action et ligne [info] chez le parent. Clarifications manuelles : « Aucun déclaré. » dans Données sensibles traité comme section vide (5b ne le précise pas) ; en-tête de AGENTS_REGISTRY.md renvoie à « l'étape 10 » alors que l'inscription est l'étape 8 ; la migration n'indique pas comment rendre relative une réf: égale au dossier de l'agent (écrit `./`).

## 2026-11-19 — agent maintenance (D:\ServOMorph\VibeObs)
Deuxième agent créé dans le kit (parent kit). Bien fonctionné : préflight (start.md charge la charte, mode création, dossier absent, aucune action du parent ne vise le dossier), recette de la charte et du `_contexte/` sans clarification sur les placeholders. Friction : la règle de `.claude/memory.md` « questions une par une » contredit la question unique groupée de [COLLECTE] ; la collecte a été faite en trois questions successives (rôle, écriture, lecture), la mémoire projet l'emportant. Correction demandée par l'utilisateur en cours de collecte : le rôle ne nomme aucun projet suivi, pour pouvoir en ajouter. Constat : une commande `/maintenance` existe déjà dans le kit, à relever avant de concevoir le template. Proposition à trancher : préciser dans [COLLECTE] que la question groupée cède devant une consigne de mémoire projet « une question à la fois ».

## 2026-12-06 — agent automatisation (SérénIATech_dev)
Bien fonctionné : préflight (start.md charge la charte, mode création, dossier absent), une seule question de collecte (périmètre d'écriture). Clarifications manuelles : zones.md de la cible utilise des chemins relatifs, ligne ajoutée dans ce style ; zone racine sans ligne dans zones.md, parent pris dans agent_role.md racine (orchestrateur) ; section Données sensibles du CLAUDE.md contient des chemins absolus, recopiés sous forme relative.

## 2026-12-09 — agent compta (SérénIATech_dev)
Bien fonctionné : préflight (start.md charge la charte, mode création, dossier absent), une seule question de collecte (périmètre). Clarifications manuelles : zones.md cible en chemins relatifs, ligne ajoutée dans ce style ; zone parente prise dans agent_role.md racine (orchestrateur) ; données sensibles recopiées du CLAUDE.md cible ; garde-fous propres au domaine (pas de soumission, pas de chiffre inventé) ajoutés à la charte hors template.

## 2026-12-11 — agent performance (OrguIA)
Créé en lot (5 agents) à partir des rôles validés par l'utilisateur ; stack non analysée (projet vide, héritage du parent).

## 2026-12-11 — agent qualite_maintenance (OrguIA)
Créé en lot (5 agents) à partir des rôles validés par l'utilisateur ; stack non analysée (projet vide, héritage du parent).

## 2026-12-11 — agent securite_production (OrguIA)
Créé en lot (5 agents) à partir des rôles validés par l'utilisateur ; stack non analysée (projet vide, héritage du parent).

## 2026-12-11 — agent organisation_pilotage (OrguIA)
Créé en lot (5 agents) à partir des rôles validés par l'utilisateur ; stack non analysée (projet vide, héritage du parent).

## 2026-12-11 — agent design_ui (OrguIA)
Créé en lot (5 agents) à partir des rôles validés par l'utilisateur ; stack non analysée (projet vide, héritage du parent).

## 2026-12-16 — agent documentation (SérénIATech_dev)
Créé après insertion du template documentation ; pas de zone racine dans zones.md, ligne « Zone parente » omise.

## 2026-12-17 — modèle et livrables [Implémentée le 2026-12-17]
Placeholders `{{MODELE}}` et `{{LIVRABLES}}` ajoutés au template et à la commande, après la friction du lot studio_jeux.

## 2026-12-17 — agent codeur (studio_jeux)
Créé en lot à la demande de l'utilisateur, relayée par la session du projet. Friction : le template suppose des livrables dans le dossier de l'agent et aucun champ de modèle (ajouté au rôle ; invariant adapté pour codeur).

## 2026-12-17 — agent testeur (studio_jeux)
Créé en lot à la demande de l'utilisateur, relayée par la session du projet. Friction : le template suppose des livrables dans le dossier de l'agent et aucun champ de modèle (ajouté au rôle ; invariant adapté pour codeur).

## 2026-12-17 — agent documentation (studio_jeux)
Créé en lot à la demande de l'utilisateur, relayée par la session du projet. Friction : le template suppose des livrables dans le dossier de l'agent et aucun champ de modèle (ajouté au rôle ; invariant adapté pour codeur).

## 2026-12-17 — agent recherche (studio_jeux)
Demande relayée par la session du projet puis approuvée par l'utilisateur dans VibeObs ; rôle fourni complet, aucune clarification. Invariants de contrôle (rien d'installé, rien envoyé) ajoutés à la main dans la charte.
