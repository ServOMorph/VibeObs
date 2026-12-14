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
- 2026-12-14 : kit v9.2 ; `discord_com` retiré (v9.1) ; restauration des fenêtres au démarrage (`scripts/environnement_fenetres.py`), en attente de confirmation après le premier redémarrage réel.
- Pause quota Claude en cours depuis le 13/12 (reprise sur ordre écrit) ; seules les veilles Python tournent ; gestion des quotas retirée à VibeObs (consigne 0001).
- Boîte de consignes par fichiers `D:\Consignes\vibeobs`, attente relancée à chaque `/start`.
- Roadmap : `roadmap_dynamique.md` seule liste (en cours : `/nuit` par rôle) ; maintenance continue en pause.
- En attente : mise à jour Codex et réponse à Jeux_Claude (à la reprise) ; vidage de la mémoire en attente (boîte d'entrée).

## Décisions structurantes
_Décisions antérieures au 2026-10-10 archivées dans `_contexte/archive_decisions.md`._

- 2026-12-11 : roadmap dynamique du kit (règle de `CLAUDE.md`, statuts tenus en séance, archive par `/close`) ; VibeObs migre ses 6 roadmaps ; diffusion à VertIA_v3 et Atlas via leurs sessions ; panneau Quotas IA au tableau de bord, arrêt de VertIA_v3 seule à 95 % de la semaine Claude (retiré le même jour avec le passage à Claude Max).
- 2026-12-11 : sous-agents Codex et OpenCode en boucle (`scripts/boucle_delegation.py`, file `_codex/file/`, branches `auto/<nom>`), économie maximale de tokens Claude ; main fusionnée sur accord, jamais poussée.
- 2026-12-11 : tableau de bord gardé par VibeObs ; départ de nuit chez Atlas = `NUIT DEPART` ; une exception aux limites ne vaut que écrite par l'utilisateur dans la session.
- 2026-12-11 : Jeux_Claude (test de l'abonnement) : session dédiée, OpenCode en parallèle, Codex sérialisé par le verrou global, pause à 60 % du 5 h, livraison avant samedi 12/12 17h.
- 2026-12-11 : maintenance multi-projets : tourne session ouverte, par clone hors projet et lots transmis à la session propriétaire ; pilote Orga ; amendement de la règle « sessions ouvertes » à valider par l'utilisateur ; favoris classés par OrguIA.
- 2026-12-11 (nuit) : jusqu'au 12/12 17h, semaine Claude non freinée, VibeObs gère seul les sessions (ralentir à 80 %, pause à 90 % du 5 h) ; rétablissement planifié à 17:05.
- 2026-12-12 : agents lancés et suivis par `/delegue_agents` ; maintenance continue par scripts puis `claude -p` en lecture seule, un tour par jour des favoris OrguIA, `/close` et fermeture de la session du projet avant, pause à 70 % ; veille RAM à 20 %.
- 2026-12-12 (nuit) : roadmap dynamique triée par l'utilisateur (tâches 13, 18, 19 abandonnées) ; `/create_com_agents` et `/create_parallel_team` supprimés (v9.0) ; optimisation RAM au lancement et toutes les 30 min ; ComfyUI : arrêt-relance demandé à VertIA_v3, jamais par VibeObs.
- 2026-12-13 : restauration des fenêtres par script maison et VirtualDesktopAccessor (DLL non signée, `D:\Outils\VirtualDesktopAccessor`) ; position affichée (`GetWindowRect`) retenue, fenêtre déjà en place jamais touchée ; démarrage du PC nettoyé avec accord à chaque étape.
- 2026-12-13 / 14 : `discord_com` retiré (v9.1) ; pause quota Claude sur ordre écrit, reprise sur ordre écrit seulement ; boîte de consignes par fichiers (canal non authentifié, jamais d'accord pour push, suppression, réglages, secrets).
