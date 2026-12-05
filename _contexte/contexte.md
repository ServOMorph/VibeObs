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
- 2026-12-05 : kit v8.6 inchangé. Quota OpenCode Go lu et surveillé (`scripts/veille_opencode.py`) ; sessions interdites d'appel, usage manuel par l'utilisateur.
- VertIA_v3 accompagnée la nuit puis en autonomie le 01/12, arrêtée à 17:57 ; répartition avec Atlas à confirmer (phase 8 non appliquée) ; port de la galerie VertIA laissé sur 5000 jusqu'à ordre de l'utilisateur.
- Semaine Claude ignorée par la veille, paliers 5 h conservés ; surveillance durable des quotas à choisir.
- En attente : travaux 2 à 4, tableau de bord, `/update` des projets à session ouverte, `.gitattributes` de `creation_llm`, règle « Lots Roberto » ; IA gratuites non testées, maintenance non démarrée.
- Non poussés (relevé du 2026-11-24/25) : Rayonne_Toi, challenge_magic, Shorts, Moulin du Sud, Nettoyage_PC ; apprentissage v0 en cours.

## Décisions structurantes
_Décisions antérieures au 2026-10-10 archivées dans `_contexte/archive_decisions.md`._

- 2026-11-21 : maintenance = fichiers et Git, documentation et contexte, code et tests, sécurité, suppression des obsolètes, analyse pour refacto, nettoyage de la racine ; limite avec l'évolution fixée par projet. Suppression par quarantaine puis purge validée (30 jours) ; refacto en analyse seule ; retours des projets collectés par le kit (`maintenance_retours.md`) puis diffusés par `/update` ; journal court versionné `maintenance_historique.md`.
- 2026-11-21 : `/create_team` supprimé du kit (commande, guide, template d'équipe en quarantaine), kit v8.0 ; `init_projet` ne propose plus que `/create_agent` ; `INTERCOM_AGENT.md` supprimé, messagerie `intercom/` conservée.
- 2026-11-21 : tri des actions et du backlog selon le périmètre : travaux de projets suivis écartés ou transférés à leur propriétaire ; action de la Maintenance (`_docs`, `control_PC`) en attente de la décision de l'utilisateur ; règle d'IA locale de VertIA_v3 à instruire pour le `CLAUDE.md` du kit (trois validations).
- 2026-11-22 : skill `chatgpt-orchestrateur` abandonné (quarantaine, purge validée à part après 30 jours) ; hook PreCompact validé en manuel ; backlog réduit à 6 entrées.
- 2026-11-23 : règle d'IA locale de VertIA_v3 ajoutée aux `CLAUDE.md` du kit et du template (section `## IA locale et GPU`, trois validations) : portail `vertia_gen.py` pour image, musique, voix, vidéo et texte sous 20 appels ; un seul jeton GPU pour un lot de texte de 20 appels ou plus, jamais un jeton par appel ; diffusion par `/update` en attente.
- 2026-11-24 : `/update` v8.1 reconnu par VertIA_v3 (section ajoutée à son `CLAUDE.md` par elle-même) ; `/update` complet à reproposer après son `/close`, sans écriture dans VertIA.
- 2026-11-25 : chantier Roberto « commande du PC » mené depuis VibeObs (cas 5) puis intégré et remis à la session Roberto (cas 6 : intégration autonome) ; module, `/manette`, hook de lecture vocale et suivi vivent chez Roberto ; VibeObs ne garde que le registre et la roadmap.
- 2026-11-29 : VibeObs ne relaie plus les demandes des sessions ; il gère leurs arrêts, reprises et rythme selon l'abonnement, avec des seuils validés (5 h et semaine) ; les règles ne changent que sur ordre de l'utilisateur ; OpenCode bloqué.
- 2026-11-30 : Atlas gère organisation et timing des sessions, VibeObs leur architecture et les quotas ; « le quota prime » sur tout planning ; cible : Atlas seul interlocuteur, après réponse juste à « où en est VertIA_v3 » (phase 8 non appliquée).
- 2026-11-30 (soir) : la limite hebdomadaire Claude ne freine ni n'arrête plus les sessions (limite atteinte : abonnement supérieur) ; la fenêtre 5 h reste tenue à 80 / 90 / 95 %.
- 2026-12-01 : abonnement OpenCode Go réservé à l'usage manuel de l'utilisateur, aucune session ne l'appelle ; VibeObs en suit le quota comme celui de Codex.
