# INDEX — Documentation du kit VibeObs

Base de connaissance interne de l'équipe d'agents, progressive disclosure. Toujours lire ce fichier en premier : une ligne par document, n'ouvrir que le(s) document(s) pertinent(s), jamais tout le dossier.

## Documents

| Fichier | Description | Tags | MAJ |
|---|---|---|---|
| [10_concepts/protocole_vibecoding.md](10_concepts/protocole_vibecoding.md) | Synthèse du protocole : contexte entre sessions, modèles, _contexte/, roadmap, Ollama | protocole, contexte | 2026-08-21 |
| [10_concepts/glossaire.md](10_concepts/glossaire.md) | Vocabulaire du kit : zones, signals, checkpoints, snapshot vs append-only | glossaire, vocabulaire | 2026-10-26 |
| [20_guides/initialiser_un_projet.md](20_guides/initialiser_un_projet.md) | /init_projet : initialiser le protocole dans un projet | guide, init | 2026-11-21 |
| [20_guides/mettre_a_jour_un_projet.md](20_guides/mettre_a_jour_un_projet.md) | /update : réaligner un projet déployé sur le kit, préalable repo propre, déviation sur choix structurant | guide, update, spécificités | 2026-11-21 |
| [20_guides/sessions_start_close.md](20_guides/sessions_start_close.md) | Travailler en session : /start, /close, /compact, journal de session, roadmap et archivage proposé | guide, session, roadmap, journal | 2026-11-14 |
| [20_guides/creer_un_agent.md](20_guides/creer_un_agent.md) | /create_agent : créer un agent (zone à rôle) | guide, agent | 2026-11-14 |
| [20_guides/equipes_paralleles.md](20_guides/equipes_paralleles.md) | /create_parallel_team : créer une équipe Git isolée par worktree | guide, équipe, worktree, git | 2026-09-04 |
| [20_guides/messagerie_interprojets.md](20_guides/messagerie_interprojets.md) | Installer et utiliser Intercom entre projets locaux | guide, communication, urgence | 2026-08-23 |
| [20_guides/sauvegarde_rclone.md](20_guides/sauvegarde_rclone.md) | Sauvegarde Google Drive par rclone : un remote par projet, limite de l'auto-mode sur l'upload | guide, backup, rclone, sécurité | 2026-11-14 |
| [20_guides/maintenance_du_kit.md](20_guides/maintenance_du_kit.md) | /maintenance : maintenance d'un projet, quarantaine, rapport par lots validés un à un, amélioration de la commande, template et règles de validation | guide, maintenance, qualité, template | 2026-11-22 |
| [20_guides/mode_telephone.md](20_guides/mode_telephone.md) | /telephone : réponses courtes, un choix à la fois, demandes rangées dans le planning | guide, telephone, session | 2026-11-14 |
| [30_decisions/journal.md](30_decisions/journal.md) | Journal append-only des décisions structurantes de la base | decisions | 2026-09-06 |
| [30_decisions/prises_de_controle.md](30_decisions/prises_de_controle.md) | Registre des cas où l'utilisateur autorise VibeObs à agir sur une autre session (/telephone, diffusion /delegation) et des limites non dépassables | decisions, sessions, dérogation | 2026-12-06 |
| [30_decisions/responsabilites_atlas_vibeobs.md](30_decisions/responsabilites_atlas_vibeobs.md) | Répartition Atlas / VibeObs : planning et priorités, quotas et consignes de rythme, transmission des niveaux | decisions, sessions, quotas | 2026-12-06 |
| [40_specs/delegation_ia_gratuites.md](40_specs/delegation_ia_gratuites.md) | Étude : IA à quota gratuit pour déléguer (accès, quotas, conditions, données) ; rien testé | spec, délégation | 2026-11-29 |
| [40_specs/controle_qualite_base.md](40_specs/controle_qualite_base.md) | Spec : contrôle qualité de la base (check_docs.py + phase doc_sync) | spec, qualité | 2026-08-21 |
| [40_specs/protocole_de_test.md](40_specs/protocole_de_test.md) | Spec : protocole obligatoire de test (v0, v1 testeurs, import) pour toute nouvelle fonction | spec, tests | 2026-11-15 |
| [40_specs/systeme_apprentissage.md](40_specs/systeme_apprentissage.md) | Spec : apprentissage des sollicitations (journal, règles validées, jamais par règle) | spec, apprentissage | 2026-11-15 |

## Sources canoniques

La documentation compile des sources du kit, jamais l'inverse. En cas de doute ou pour le détail : [`../README.md`](../README.md), [`../_docs/protocole_vibecoding.md`](../_docs/protocole_vibecoding.md), [`../CHANGELOG.md`](../CHANGELOG.md), [`../base_connaissances/`](../base_connaissances/) (fiches projets, jamais dupliquées), [`../_contexte/`](../_contexte/) (contexte du kit).
