# Roadmap — Nuit, chaîne de sessions et interface (demande du 2026-12-06)

Cadre : VibeObs arbitre, Atlas dirige VertIA_v3, VertIA exécute dans son dossier ; l'utilisateur lance la nuit
dans chaque session ; interface de VibeObs sur la passerelle (port 5000, `/vibeobs/`). Statuts confirmés au `/close` du 2026-12-06.

## Phase 1 — Charte, protocole N1 et ordres de nuit [EN COURS]
- Charte à trois, protocole N1 (FIN, CTX, PRET, OUV, ORD, RPT, REF, DEC, STOP, CLOSE), ordres types O1 à O5.
- Essais du 06/12 : 0612 (10 min, 2 ordres), 0612b (1 h, 72 ordres), 0612c (3 h, A1 à A9) ; circuit de refus testé.
- Fait : OUV toujours aux deux sessions ; nuit réelle = 8 h par défaut, arrêt à 80 % de Claude 5 h (décision du 2026-12-06).
- Reste : définir l'ouverture des futures sessions.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 2 — Interface : synthèse, fil, boutons et déclencheur [TODO]
- Fait le 06/12 (à valider par essai à l'écran) : synthèse en 3 cartes, chronologie, fil de la nuit, cases A1-A9, bouton « Corriger ce bug », carte « Lancer une nuit », file `demandes_correction.jsonl`.
- Reste : déclencheur durable (la tâche de fond dépend de ma session), vérification visuelle sur téléphone.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 3 — Maintenance des contextes [TODO]
- `scripts/audit_contexte.py` fait (poids lu à chaque `/start` : VibeObs 30 000, VertIA 26 000, Atlas 10 000 tokens).
- Reste : alerte dans l'interface, archivage des phases terminées, vidage des journaux, seuils par fichier.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 4 — Choix du LLM et banc d'essai [TODO]
- Banc rejoué le 06/12 : 4 modèles à 21/21, terra le moins coûteux ; test t3 corrigé.
- Reste : second passage, inscription dans la politique de délégation si confirmé.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 5 — Tests manuels par Roberto [TODO]
- Note `_contexte/nuit/note_roberto_tests_manuels.md` rédigée ; envoi après la fin de nuit ; Roberto organise, VibeObs retire les sections validées.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.
