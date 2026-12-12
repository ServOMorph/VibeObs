# Contexte — VibeObs

## Objectif (immuable sauf décision explicite)
Fournir un kit reproductible pour gérer le vibecoding sur des projets multi-sessions, avec contexte persistant via `/start`/`/close` et support multi-zones.

### Périmètre (décision du 2026-11-20, validée comme base)
- Dedans : le kit de protocole vibecoding (commandes, templates, `/update`, `DEPLOYMENTS.md`) ; les zones `documentation`, `pedagogie` et `maintenance` ; les relais (téléphone/Roberto, Intercom) ; la délégation Codex, OpenCode et Ollama.
- Dehors : le travail et les décisions métier des projets suivis (veille IA : `VertIA_v3`). En relais, VibeObs ne retient que ce qui touche le kit ou donne un template réutilisable.
- Règles gardées : session ouverte validée avant toute modification ; trois validations pour `CLAUDE.md`, `AGENTS.md` et `GEMINI.md`.

## Stack / contraintes techniques
- **Langage** : Markdown + Bash/PowerShell pour scripts
- **Framework** : Claude Code CLI + Agent SDK
- **Gestion git** : commits automatiques depuis `/close`
- **Modèles recommandés** : Haiku (start), Sonnet (close), Opus (plans/debug)
- **Intégration** : Ollama pour tâches sensibles/templated
- **Déploiement** : copie template vers projets via `/init`, tracking dans DEPLOYMENTS.md

## État actuel
- 2026-12-12 : kit v8.11 ; quotas Claude, Codex, OpenCode et Antigravity suivis ; interface refondue (tuiles dépliables, option `--racine`).
- Sous-agents Codex et OpenCode en boucle (`scripts/boucle_delegation.py`, `/stop`, détecteur de sécurité planifié à 09:00) ; OpenCode ouvert à VibeObs.
- Jeux_Claude créé (jeu Godot, session dédiée, livraison samedi 12/12 17h) ; pilote de maintenance sur Orga en cours.
- Roadmap : `roadmap_dynamique.md` seule liste (en cours : `/nuit` par rôle ; accord d'Atlas attendu pour la diffusion).
- En attente : `/nuit` par session, première revue Antigravity, bilan du pilote Orga, amendement « sessions ouvertes », `/update` des projets restants.

## Décisions structurantes
_Décisions antérieures au 2026-10-10 archivées dans `_contexte/archive_decisions.md`._

- 2026-12-06 : chaîne de nuit VibeObs → Atlas → VertIA_v3 (ordres valables comme consignes, garde-fous maintenus, seule VertIA_v3 libère la VRAM) ; interface locale derrière la passerelle à la place de l'artifact ; agent AUTOMATISATION surveillé, tout envoi externe en brouillon puis accord.
- 2026-12-07 : nuit refondue : Atlas orchestre et détient mission et données ; VibeObs contrôle la conformité sans les lire ; une commande `/nuit` par rôle ; aucune session ne doit pouvoir prendre le contrôle de toutes.
- 2026-12-08 : Antigravity limité à une revue de code hebdomadaire (quota hebdomadaire épuisé en 43 petites tâches), sans délégation ; alertes à 50 % (Antigravity) et 80 / 50 / 50 % (OpenCode).
- 2026-12-09 : agent `compta` créé dans `SérénIATech_dev` (écrit `COMPTA/`, lit `Administratif/Comptabilité` et `Impots`) ; il prépare les déclarations URSSAF, l'utilisateur les soumet.
- 2026-12-11 : roadmap dynamique du kit (règle de `CLAUDE.md`, statuts tenus en séance, archive par `/close`) ; VibeObs migre ses 6 roadmaps ; diffusion à VertIA_v3 et Atlas via leurs sessions ; panneau Quotas IA au tableau de bord, arrêt de VertIA_v3 seule à 95 % de la semaine Claude (retiré le même jour avec le passage à Claude Max).
- 2026-12-11 : sous-agents Codex et OpenCode en boucle (`scripts/boucle_delegation.py`, file `_codex/file/`, branches `auto/<nom>`), économie maximale de tokens Claude ; main fusionnée sur accord, jamais poussée.
- 2026-12-11 : tableau de bord gardé par VibeObs ; départ de nuit chez Atlas = `NUIT DEPART` ; une exception aux limites ne vaut que écrite par l'utilisateur dans la session.
- 2026-12-11 : Jeux_Claude (test de l'abonnement) : session dédiée, OpenCode en parallèle, Codex sérialisé par le verrou global, pause à 60 % du 5 h, livraison avant samedi 12/12 17h.
- 2026-12-11 : maintenance multi-projets : tourne session ouverte, par clone hors projet et lots transmis à la session propriétaire ; pilote Orga ; amendement de la règle « sessions ouvertes » à valider par l'utilisateur ; favoris classés par OrguIA.
- 2026-12-11 (nuit) : jusqu'au 12/12 17h, semaine Claude non freinée, VibeObs gère seul les sessions (ralentir à 80 %, pause à 90 % du 5 h) ; rétablissement planifié à 17:05.
