# Pilotage — VibeObs

Créé le 2026-11-29 à la demande de l'utilisateur, sur le modèle essayé avec VertIA_v3.
La session principale est l'orchestrateur : elle seule questionne l'utilisateur et relaie.

## Règles

1. Toute demande reçoit une ligne ci-dessous avant tout lancement.
2. Planning : la rattacher à une phase d'une `roadmap_*.md` ; grande demande nouvelle, sa propre roadmap après une courte passe de conception sans sous-agent.
3. Délégation : Codex d'abord (`_codex/run_codex.ps1`) ; OpenCode arrêté ; agent Claude seulement sur demande de l'utilisateur, limites fixées avant lancement.
4. Brief, bloc obligatoire : quotas et plafonds en place, moteurs déjà installés, conditions d'usage, interdits, format et taille du retour.
5. Un fichier = un exécutant. Pas de nouveau producteur quand 2 livraisons attendent d'être branchées.
6. « Livré » = relu, programme redémarré, test complet sans échec écarté ; sinon « livré non vérifié ».
7. Avant une question à l'utilisateur, désigner la tâche indépendante qui avance pendant l'attente.
8. Heure lue par commande à chaque ligne. Quotas et consigne en cours non recopiés ici : `python scripts/veille_limite.py --une-fois`.
9. Coût de chaque agent en tokens noté à son retour.
10. `/compact` après un bloc relu, avant un gros bloc, près d'un seuil ; `/close` après livraison validée.

## Demandes

| N° | Demande | État | Suite | Fichiers pris | Roadmap |
|---|---|---|---|---|---|
| 1 | Maîtriser la consommation des sessions, VertIA_v3 en continu, puis modèle réutilisable | en cours | mesures, modèle | | limites, ph. 5 |
| 2 | Organisation orchestrateur et agents, échanges avec VertIA_v3 | en cours | essai, retours à VertIA_v3 | `pilotage.md` | limites, ph. 5 |
| 3 | Tableau de bord complet, lisible, mis à jour régulièrement | livré non vérifié (version 28, 30/11 : travaux classés par urgence en tête d'accueil) | onglet Sessions encore noté sur les réponses du 28/11 ; rythme de mise à jour | artefact Dashboard | limites, ph. 4 |
| 4 | Seuils validés et mode réserve (notes sur Haiku) | seuils en service | mode réserve appliqué à la main | `scripts/veille_limite.py` | limites, ph. 5 |
| 5 | Suivi et audit des agents, page commune avec VertIA_v3 | relecture partielle envoyée le 30/11 (6 remarques) | retour de VertIA_v3 ; reste de la page à relire | page tenue par VertIA_v3 | limites, ph. 6 |
| 6 | OpenCode arrêté, surveillance de son quota | bloqué dans les scripts de VibeObs (flag), testé | lire son quota ; copies des autres projets et modèle du kit inchangés | `_codex/`, `delegation.md` | limites, ph. 2 |
| 7 | Agent collecteur Atlas, toutes les sessions (nouveau projet) | projet créé, session ouverte le 30/11, agent à concevoir | session Atlas (`atlas-82`) : conception et roadmap ; déclarer Atlas à `vram_lock.py` | | à créer dans le projet |
| 8 | Déléguer à Antigravity | écarté selon l'étude (FAQ Google, offres grand public) | information à l'utilisateur | | limites, ph. 7 |
| 9 | Recherche d'IA gratuites pour déléguer | rapport rendu, rien testé (agent : 70 407 tokens) | choix d'un service par l'utilisateur | `DOCUMENTATION/40_specs/delegation_ia_gratuites.md` | limites, ph. 7 |
| 10 | Un artefact par session reprenant ses artefacts (28/11) | plus tard | | | |
| 11 | Maintenance permanente et agent de sécurité récurrent, dirigés par VibeObs selon l'avancement, les urgences et les tokens | roadmap créée, audit seul | accord pour la phase 1 | | `roadmap_maintenance_securite.md` |
| 12 | Répartition (30/11) : Atlas pilote organisation et timing des sessions ; VibeObs l'architecture, les fonctions établies, la veille des quotas et les consignes de rythme | décidé, règle « le quota prime » | attendre l'ordre de priorité d'Atlas ; sort du tableau de bord à trancher | | |
| 13 | Modifier les responsabilités selon la recommandation : Atlas seul interlocuteur des sessions ; VibeObs architecture, script de quota et règles (30/11) | notée, pas appliquée | bascule quand Atlas répond juste à « où en est VertIA_v3 » | | limites, ph. 8 |
| 14 | /close de VibeObs : proposer, une fois la clôture faite, des commandes à créer dans `.claude/commands/` (30/11) | ajouté (étape 15bis), exercé au `/close` du 30/11 au soir | accord sur les commandes proposées ; diffusion aux projets non demandée | `.claude/commands/close.md` | |
| 15 | Sprint jusqu'au 01/12 12 h (rapporté par Atlas) : six questions sur téléphone, répartition, quotas, délégation, nuit, mot de passe ; copie des commandes au téléphone | réponse envoyée à Atlas le 30/11 ; rien modifié | décidé : travaux 1 et 2 seuls (3/9), réveil probablement perdu ; `telephone.md` modifié avec accord | | à définir |
| 16 | Relancer de nuit les sessions qui en ont besoin (30/11 22:24) | partiel : VertIA_v3 et Atlas accompagnées (demandes 19, 20, 23) | autres sessions sans décision |  | à définir |
| 17 | Libérer la VRAM et faire attendre VertIA_v3 (30/11) | fait ; feu vert donné le 30/11 23:50 |  |  |  |
| 18 | Atlas : relevé de quota et actions ouvertes jusqu'au 02/12 (30/11) | envoyé le 30/11 23:51 avec accord | lecture non confirmée | | |
| 19 | Accompagner et guider Atlas sur sa tâche autonome jusqu'au 01/12 08:00, contrôle économe en tokens (30/11) | terminé le 01/12 08:00 ; suite traitée par l'utilisateur avec Atlas (01/12) |  |  | limites, ph. 5 |
| 20 | Accompagner VertIA_v3 jusqu'au 01/12 08:00 ; économiser les tokens, priorité à VibeObs puis à la formation du 02/12 (30/11) | terminé ; discuté le 01/12 (inactivité 01:12-06:00 non vue) |  | messages de consigne, relevés de quota | limites, ph. 5 |
| 21 | Bilan vérifiable de la nuit, prêt à partir du 01/12 08:00, à discuter avec l'utilisateur (01/12) | fait ; discuté le 01/12 |  | fichier de bilan, journal, relevés de quota | limites, ph. 5 |
| 22 | OpenCode Go : interdit aux sessions pour le moment ; suivre son quota comme Codex (01/12) | relevé et veille faits (scripts/veille_opencode.py, accord du 01/12) ; sessions toujours sans appel, usage manuel par l'utilisateur | page officielle lue (relevé par l'API avec la clé de l'abonnement), base locale lue | | limites, ph. 2 |
| 23 | Suivre VertIA_v3 en autonomie jusqu'au 01/12 18:00 et répondre à ses demandes (01/12) | terminé à 17:57 ; plafond 5 h dépassé une fois (70 % pour 65 %) après une demande urgente de l'utilisateur | `/close` de VertIA_v3 dans sa session | messages, relevés de quota, notification d'inactivité | limites, ph. 5 |
| 24 | Vérifier que les arrêts et reprises ne parasitent pas le pré-entraînement de creation_llm (01/12) | fait : pas de parasite mesurable (code et journal de validation) ; un arrêt brutal peut coûter jusqu'à 15 min | | lecture seule | |
| 25 | Surveiller les quotas Claude et OpenCode, alerte à 90 % de la semaine Claude (01/12) | en service, lié à la session ouverte | surveillance durable à choisir | `scripts/veille_limite.py`, `scripts/veille_opencode.py` | limites, ph. 3 |
| 26 | Finaliser la veille des quotas Claude, Codex et OpenCode, suivie par VibeObs au lancement (05/12 19:20) | fait : `scripts/releve_quotas.py --veille`, `_contexte/on_start.md` ; changement de niveau réel non observé | test manuel ; surveillance sans session à choisir | `scripts/releve_quotas.py`, `_contexte/on_start.md` | limites, ph. 3 |
| 27 | Codex sur gpt-6.1-terra au lieu de gpt-6.2-sol (05/12 19:35) | fait, essai réel read-only (`model: gpt-6.1-terra`) | copies de `run_codex.ps1` des projets par `/update` | politique centrale, `run_codex.ps1`, `delegation.md` | limites, ph. 2 |
| 28 | Fichier commun de responsabilités Atlas / VibeObs (05/12 19:40, relayé par Atlas) | fait : `DOCUMENTATION/30_decisions/responsabilites_atlas_vibeobs.md`, consigne NORMAL accusée par Atlas | consignes de vitesse à Atlas à chaque changement de niveau | fichier commun | limites, ph. 8 |
| 29 | Tableau de bord : abandon de l'artefact, interface sur le port 5000 (05/12 19:54, ordre de l'utilisateur) | interface quotas en service (`run_ui.py`, `ui/index.html`), galerie VertIA arrêtée | autres informations à guider par l'utilisateur ; vue téléphone par le tunnel à contrôler | `run_ui.py`, `ui/`, port 5000 | limites, ph. 4 |
| 30 | Système d'accès rapide aux sessions pour Atlas, modèle pour VibeObs (05/12 19:50, relayé par Atlas) | proposition à envoyer à Atlas | validation d'Atlas après discussion | | à ranger : nouvelle phase |
| 31 | Passerelle du port 5000 (Roberto, VibeObs, VertIA derrière une adresse, jeton, accueil, lien Accueil) (05/12) | en service, testée en local ; accès téléphone et WebSocket applicatifs à valider (`tests_manuels.md`) | validation de l'utilisateur sur téléphone | | phase en cours |
| 32 | Gardien d'Atlas, VRAM réservée à VertIA, bascule des UI du port 5000 (05/12) | mémorisés ; garde sans modèle active | aucune | | permanent |
| 33 | LLM choisi par VibeObs pour chaque délégation, benchmarks, économie de tokens ; OpenCode arrêté à 30 % utilisés (05/12) | liste des modèles établie ; benchmarks publics insuffisants ; méthode retenue : banc d'essai sur tâches réelles | choisir comment faire tourner Ollama (VRAM : VertIA seule la libère) et si run_codex.ps1 reçoit une option de modèle par appel ; levée du blocage OpenCode par l'utilisateur | | nouvelle phase |

## Points de reprise

- Agent recherche (demande 9) : `aa2e0a086322a9c1c`, rapport `recherche_delegation_gratuite.md` dans le scratchpad de la session.
- 01/12 : veilles de quota en tâche de fond, liées à la session ouverte ; à relancer dans une nouvelle session.

## Livré en attente de contrôle

- Tableau de bord : affichage sur téléphone (`tests_manuels.md`).
