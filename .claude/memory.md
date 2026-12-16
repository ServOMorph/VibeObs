# Mémoire projet
<!-- Fichier géré via /create_memory. Ne pas modifier manuellement sauf pour supprimer des entrées. -->

## 2026-09-25 — Skill cohérence CLAUDE/AGENTS/GEMINI

Idée à expérimenter, née pendant la création du projet PromptGuard : un skill déclenché automatiquement à chaque modification de `CLAUDE.md`, `AGENTS.md` ou `GEMINI.md`, qui réharmonise les trois fichiers (le kit ne fait aujourd'hui qu'un contrôle manuel par hash SHA-256 lors de `/init_projet`/`/update`). Le skill maintiendrait aussi une liste extensible des fichiers `.md` requis quand un nouvel LLM/agent est rencontré. Décision : l'expérimenter d'abord en local dans PromptGuard, pas de généralisation au kit VibeObs pour l'instant.

## 2026-09-25 — Skill cohérence : divergences par fichier

Complément à l'idée ci-dessus : chaque fichier (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`) doit pouvoir porter une section qui lui est propre, pour couvrir les cas où un comportement doit diverger d'un LLM à l'autre. Garder une trace séparée du contenu de base (canonique, sans les divergences) pour permettre la comparaison et la réharmonisation du tronc commun.

## 2026-11-05 — Questions posées une par une

Dans le projet VibeObs, toujours poser les questions à l'utilisateur une par une et attendre sa réponse avant de poser la suivante. Ne jamais regrouper plusieurs questions dans un même message.

## 2026-11-05 — Sessions ouvertes avant modification

Avant de modifier un dossier depuis VibeObs, vérifier si une session ChatGPT Codex ou Claude Code (VS Code) y est ouverte.
- Aucune session : procéder.
- Session ouverte : ne rien modifier ; envoyer la demande à l'agent de cette session. Il la traite après sa tâche en cours, l'analyse et renvoie sa reformulation. La contrôler et la lui renvoyer validée ou corrigée. L'agent demande alors à l'utilisateur s'il l'applique : la validation se fait toujours dans la session de l'agent, jamais dans VibeObs.
- Périmètre : modifications seulement, la lecture reste libre.
- Sans réponse de l'agent (session fermée) : le signaler à l'utilisateur, ne pas modifier.
- Tracer chaque échange (demande, reformulation, décision) dans le `signals.md` du dossier concerné.
- Détection : `ListAgents`/`SendMessage` pour Claude Code (non testés) ; aucun moyen fiable connu pour Codex (Intercom du kit à envisager).

## 2026-11-06 — Traçage des échanges entre sessions

Précise la règle « Sessions ouvertes avant modification » (point « Tracer chaque échange »). VibeObs n'écrit jamais dans le dossier d'une session ouverte, pas même dans son `signals.md`. C'est l'agent de cette session qui trace l'échange (demande, reformulation, décision) dans son propre `signals.md`, au `/close`. VibeObs n'en garde pas de copie.

## 2026-11-15 — Validation par la session ouverte

Précise « Sessions ouvertes avant modification » : avant de modifier un projet qui a une session ouverte (update, règle, fichier du protocole), demander à cette session de valider ou de refuser la modification, puis attendre sa réponse. Refus (travail en cours, écriture de CLAUDE.md sans les trois validations dans cette session) : ne rien toucher, la recontacter après la clôture de son travail en cours ; ne jamais passer outre. Constaté le 2026-11-15 : VertIA_v3 et Moulin du Sud ont refusé un /update pour ces raisons.

## 2026-11-25 — Lots Roberto : demander avant envoi
Chantier Roberto (commande PC, `lot_dictee/`) : ne jamais envoyer un lot à la session Roberto sans avoir demandé à l'utilisateur avant, y compris l'annonce d'un lot prêt ou d'un résultat d'essai. Décision de l'utilisateur du 2026-11-25.

## 2026-12-05 — Tunnel Cloudflare : jamais par session
Interdiction de lancer, relancer ou ouvrir le tunnel Cloudflare depuis une session. L'utilisateur le lance lui-même, à la main, sur son PC ; aucune session ne le démarre à sa place.

## 2026-12-05 — Atlas : VibeObs gardien
VibeObs est le gardien d'Atlas (mission principale, décision de l'utilisateur) : aucune prise de contrôle par Atlas sans validation de VibeObs ; l'autonomie d'Atlas reste alignée sur les demandes de l'utilisateur. Le détail des moyens de contrôle n'est écrit dans aucun fichier lisible par Atlas (décision de l'utilisateur).

## 2026-12-05 — VRAM : seule VertIA la libère
Seule la session VertIA_v3 peut libérer la VRAM (verrou GPU) : ni VibeObs ni Atlas ne la libèrent, ne forcent ni ne suppriment un jeton. VertIA_v3 est la gardienne de l'usage de la VRAM. Décision de l'utilisateur du 2026-12-05.

## 2026-12-05 — Port 5000 : bascule des UI
Sur ordre de l'utilisateur, VibeObs ouvre et ferme les UI pour libérer le port 5000 à celle qu'il demande (ex. Roberto, pilotage d'Atlas par téléphone). Procédure : demander l'autorisation à la session propriétaire de l'UI (elle valide ou refuse), lui demander d'ouvrir la sienne sur 5000, et déplacer l'UI de VibeObs (`python run_ui.py --port <port>`) sur un autre port choisi par VibeObs. Jamais d'arrêt d'un programme sur 5000 sans ordre de l'utilisateur ni autorisation de la session ; le tunnel reste lancé par l'utilisateur seul.

## 2026-12-05 — Choix du LLM et délégation
VibeObs choisit le LLM le plus pertinent et le moins coûteux en tokens (Claude, Codex, OpenCode, Ollama) pour chaque tâche déléguée, envoie lui-même la délégation demandée par une session et surveille les quotas. OpenCode : arrêt de toute délégation à 30 % utilisés (70 % conservés) sur 5 h, semaine et mois, anticipé avant chaque envoi (ne jamais lancer une demande qui risque de franchir ce seuil) ; préférer garder du quota. Le blocage manuel `opencode_bloque.flag` reste en place tant que l'utilisateur ne le lève pas. Décision du 2026-12-05, seuil confirmé par l'utilisateur.

## 2026-12-06 — Autonomie de la chaîne d'ordres
Décision de l'utilisateur : les ordres de VibeObs vers Atlas et d'Atlas vers VertIA_v3 valent consigne de l'utilisateur, sans validation à demander (cas 8 de `DOCUMENTATION/30_decisions/prises_de_controle.md`). Garde-fous maintenus : VRAM réservée à VertIA_v3, tunnel jamais lancé par une session, aucune écriture dans CLAUDE.md/AGENTS.md/GEMINI.md, pas de secret ni d'action irréversible, quotas (arrêt sur message de VibeObs), refus possible de chaque session. Motif : la nuit du 05 au 06/12, VertIA a refusé l'ordre d'Atlas car il venait d'une session.

## 2026-12-16 — Quotas gérés par Tableau de bord
Décision de l'utilisateur : Tableau de bord gère les quotas. VibeObs ne relève plus les quotas et ne lance plus de veille (`releve_quotas.py`, `veille_limite.py`, `veille_opencode.py`, `claude /usage`). Niveaux par service dans `~/.codex/etat_rythme.json` (écrit par Tableau de bord, périmé après 20 min = `RESERVE`) ; suivi Fable par le serveur Tableau de bord (port 4000, `/api/pilotage`).
