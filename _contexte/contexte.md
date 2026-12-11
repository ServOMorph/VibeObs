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
- 2026-12-11 : kit v8.10 ; quotas Claude, Codex, OpenCode et Antigravity suivis.
- VibeObs contrôle la nuit sans lire les données et surveille l'agent `automatisation` de `SérénIATech_dev` (garde à relancer).
- Roadmap : `roadmap_dynamique.md` seule liste des tâches (en cours : diffusion de la règle à VertIA_v3 et Atlas ; puis `/nuit` par rôle).
- Agent `compta` créé dans `SérénIATech_dev` (suivi comptable, URSSAF), à démarrer par `/start compta`.
- En attente : validation des `/nuit` par session, première revue Antigravity, travaux 2 à 4, `/update` des projets restants.

## Décisions structurantes
_Décisions antérieures au 2026-10-10 archivées dans `_contexte/archive_decisions.md`._

- 2026-11-24 : `/update` v8.1 reconnu par VertIA_v3 (section ajoutée à son `CLAUDE.md` par elle-même) ; `/update` complet à reproposer après son `/close`, sans écriture dans VertIA.
- 2026-11-25 : chantier Roberto « commande du PC » mené depuis VibeObs (cas 5) puis intégré et remis à la session Roberto (cas 6 : intégration autonome) ; module, `/manette`, hook de lecture vocale et suivi vivent chez Roberto ; VibeObs ne garde que le registre et la roadmap.
- 2026-11-29 : VibeObs ne relaie plus les demandes des sessions ; il gère leurs arrêts, reprises et rythme selon l'abonnement, avec des seuils validés (5 h et semaine) ; les règles ne changent que sur ordre de l'utilisateur ; OpenCode bloqué.
- 2026-11-30 : Atlas gère organisation et timing des sessions, VibeObs leur architecture et les quotas ; « le quota prime » sur tout planning ; cible : Atlas seul interlocuteur, après réponse juste à « où en est VertIA_v3 » (phase 8 non appliquée).
- 2026-11-30 (soir) : la limite hebdomadaire Claude ne freine ni n'arrête plus les sessions (limite atteinte : abonnement supérieur) ; la fenêtre 5 h reste tenue à 80 / 90 / 95 %.
- 2026-12-01 : abonnement OpenCode Go réservé à l'usage manuel de l'utilisateur, aucune session ne l'appelle ; VibeObs en suit le quota comme celui de Codex.
- 2026-12-06 : chaîne de nuit VibeObs → Atlas → VertIA_v3 (ordres valables comme consignes, garde-fous maintenus, seule VertIA_v3 libère la VRAM) ; interface locale derrière la passerelle à la place de l'artifact ; agent AUTOMATISATION surveillé, tout envoi externe en brouillon puis accord.
- 2026-12-07 : nuit refondue : Atlas orchestre et détient mission et données ; VibeObs contrôle la conformité sans les lire ; une commande `/nuit` par rôle ; aucune session ne doit pouvoir prendre le contrôle de toutes.
- 2026-12-08 : Antigravity limité à une revue de code hebdomadaire (quota hebdomadaire épuisé en 43 petites tâches), sans délégation ; alertes à 50 % (Antigravity) et 80 / 50 / 50 % (OpenCode).
- 2026-12-09 : agent `compta` créé dans `SérénIATech_dev` (écrit `COMPTA/`, lit `Administratif/Comptabilité` et `Impots`) ; il prépare les déclarations URSSAF, l'utilisateur les soumet.
- 2026-12-11 : roadmap dynamique du kit (règle de `CLAUDE.md`, statuts tenus en séance, archive par `/close`) ; VibeObs migre ses 6 roadmaps ; diffusion à VertIA_v3 et Atlas via leurs sessions ; panneau Quotas IA au tableau de bord, arrêt de VertIA_v3 seule à 95 % de la semaine Claude.
