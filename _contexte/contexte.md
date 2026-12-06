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
- 2026-12-06 : kit v8.7 ; `/nuit` essayé trois fois, passerelle et interface en service (contrôles téléphone partiels), veille des quotas ; commit non poussé (dépôt public).
- VibeObs gardien d'Atlas et surveille l'agent `automatisation` de `SérénIATech_dev` (garde liée à la session) ; relais téléphone actif.
- Roadmap en cours : `roadmap_nuit_chaine.md` phase 1 (reste : ouverture des futures sessions).
- En attente : B1, A6, C1 à C3, travaux 2 à 4, `/update` des projets restants, IA gratuites, maintenance, apprentissage v0.

## Décisions structurantes
_Décisions antérieures au 2026-10-10 archivées dans `_contexte/archive_decisions.md`._

- 2026-11-21 : tri des actions et du backlog selon le périmètre : travaux de projets suivis écartés ou transférés à leur propriétaire ; action de la Maintenance (`_docs`, `control_PC`) en attente de la décision de l'utilisateur ; règle d'IA locale de VertIA_v3 à instruire pour le `CLAUDE.md` du kit (trois validations).
- 2026-11-22 : skill `chatgpt-orchestrateur` abandonné (quarantaine, purge validée à part après 30 jours) ; hook PreCompact validé en manuel ; backlog réduit à 6 entrées.
- 2026-11-23 : règle d'IA locale de VertIA_v3 ajoutée aux `CLAUDE.md` du kit et du template (section `## IA locale et GPU`, trois validations) : portail `vertia_gen.py` pour image, musique, voix, vidéo et texte sous 20 appels ; un seul jeton GPU pour un lot de texte de 20 appels ou plus, jamais un jeton par appel ; diffusion par `/update` en attente.
- 2026-11-24 : `/update` v8.1 reconnu par VertIA_v3 (section ajoutée à son `CLAUDE.md` par elle-même) ; `/update` complet à reproposer après son `/close`, sans écriture dans VertIA.
- 2026-11-25 : chantier Roberto « commande du PC » mené depuis VibeObs (cas 5) puis intégré et remis à la session Roberto (cas 6 : intégration autonome) ; module, `/manette`, hook de lecture vocale et suivi vivent chez Roberto ; VibeObs ne garde que le registre et la roadmap.
- 2026-11-29 : VibeObs ne relaie plus les demandes des sessions ; il gère leurs arrêts, reprises et rythme selon l'abonnement, avec des seuils validés (5 h et semaine) ; les règles ne changent que sur ordre de l'utilisateur ; OpenCode bloqué.
- 2026-11-30 : Atlas gère organisation et timing des sessions, VibeObs leur architecture et les quotas ; « le quota prime » sur tout planning ; cible : Atlas seul interlocuteur, après réponse juste à « où en est VertIA_v3 » (phase 8 non appliquée).
- 2026-11-30 (soir) : la limite hebdomadaire Claude ne freine ni n'arrête plus les sessions (limite atteinte : abonnement supérieur) ; la fenêtre 5 h reste tenue à 80 / 90 / 95 %.
- 2026-12-01 : abonnement OpenCode Go réservé à l'usage manuel de l'utilisateur, aucune session ne l'appelle ; VibeObs en suit le quota comme celui de Codex.
- 2026-12-06 : chaîne de nuit VibeObs → Atlas → VertIA_v3 (ordres valables comme consignes, garde-fous maintenus, seule VertIA_v3 libère la VRAM) ; interface locale derrière la passerelle à la place de l'artifact ; agent AUTOMATISATION surveillé, tout envoi externe en brouillon puis accord.
