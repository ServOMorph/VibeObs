# Roadmap — Nuit, chaîne de sessions et interface (demande du 2026-12-06)

Cadre : VibeObs arbitre, Atlas dirige VertIA_v3, VertIA exécute dans son dossier ; l'utilisateur lance la nuit
dans chaque session ; interface de VibeObs sur la passerelle (port 5000, `/vibeobs/`). Statuts confirmés au `/close` du 2026-12-08.

## Phase 1 — Charte, protocole N1 et ordres de nuit [FAIT]
- Close le 08/12 : charte et protocole N1 remplacés par le cas 9 (nuit réelle du 07/12) ; la suite est en phase 6.
- Charte à trois, protocole N1 (FIN, CTX, PRET, OUV, ORD, RPT, REF, DEC, STOP, CLOSE), ordres types O1 à O5.
- Essais du 06/12 : 0612 (10 min, 2 ordres), 0612b (1 h, 72 ordres), 0612c (3 h, A1 à A9) ; circuit de refus testé.
- Fait : OUV toujours aux deux sessions ; nuit réelle = 8 h par défaut, arrêt à 80 % de Claude 5 h (décision du 2026-12-06).
- Reste : définir l'ouverture des futures sessions.
- Demande du 2026-12-06 (nuit 0612d) : si VertIA a fini avant la fin de nuit, VibeObs avance cette roadmap (points des phases 2 à 4 sans décision de l'utilisateur).
- Demande du 2026-12-07 (refonte de `/nuit`) : Atlas, déjà ouvert, orchestre les sessions nommées par l'utilisateur et détient seul mission et livrables ; VibeObs ne suit plus la livraison, il contrôle la conformité des actions (limites, alignement) sans lire les données ; accès aux données le lendemain seulement, sur alerte critique et accord de l'utilisateur ; aucune session ne doit pouvoir prendre le contrôle de toutes. Écrit le 07/12 (commande, cas 9, garde) ; reste l'essai d'une nuit réelle. Demande du 07/12 : à chaque nuit, VibeObs peut avancer sa roadmap dans le temps libre ou les attentes (`/nuit` § 3-bis). Ajout du 07/12 : Roberto dans la nuit, en autonomie (hors Atlas), contrôlé aussi.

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
- Travail propre de la nuit 0712 : `audit_contexte.py --phases` (phases [FAIT] archivables, rien déplacé) et `tests/test_audit_contexte.py` (3 tests verts) ; l'alerte et les seuils existent déjà ; archivage à décider par l'utilisateur, vidage des journaux par `/close`.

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

## Phase 6 — Commandes `/nuit` par rôle [EN COURS]
- Demande du 2026-12-07 : un `/nuit` par session (contrôleur, orchestrateur, exécutant, autonome), validé par l'utilisateur dans chaque session, template dans le kit ; changer une responsabilité = modifier le bloc « Rôle ».
- Fait le 07/12 : `templates/nuit/`, `/nuit` contrôleur. Reste : validation dans Atlas, Orga, Roberto, VertIA_v3, puis essai d'une nuit.
- Décision du 07/12 : Orga crée sa commande après la nuit du 07 au 08/12 (son mode de nuit n'est pas changé en cours).
- Demandes du 07/12 : VertIA_v3 dans la nuit en autonomie, VRAM en pause jusqu'à consigne de l'utilisateur ; route `/orga/` ouverte par Roberto après sa relecture.
- Décision du 07/12 : Roberto crée sa commande `/nuit` à la fin de la nuit.
- Décision du 07/12 : pas de commit de nuit sauf demande dans la mission (modèle à jour) ; reporter la ligne dans la commande de VertIA_v3 après la nuit (validée le 07/12 sans elle) ; Atlas à confirmer.
- À trancher après la nuit : chez Atlas (commande validée le 07/12), le départ reste « lance la nuit » écrit par l'utilisateur, alors que le modèle prévoit `NUIT DEPART` de VibeObs.
- Enseignement de la nuit 0712 (transmis par l'utilisateur) : une exception aux limites d'une session ne vaut que si l'utilisateur l'écrit dans cette session, pas par relais ; à préciser dans le modèle `/nuit` après la nuit (avec la délégation Codex).
- Après la nuit : `/close` à faire revoir la phase 1 (charte et protocole N1 remplacés par le cas 9).

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.

## Phase 7 — Délégation à Antigravity [FAIT]
- Demande du 2026-12-08 : déléguer des tâches au CLI `agy` avec veille du quota, comme Codex et OpenCode. Validé : installer et essayer avant tout branchement.
- Essai sans donnée sensible : `agy -p`, puis `agy usage --output-format json` ; ensuite ajout à `releve_quotas.py` avec tests.
- À contrôler : quota épuisé pouvant sortir en code 0 (ticket 1018 du dépôt antigravity-cli) ; collecte des données par Google à couper dans `/config`.
- Décision du 08/12 : usage limité à une revue hebdomadaire au `/start` (`scripts/revue_agy.py`), pas de délégation. Fait le 08/12 ; premier appel réel de la revue suivi dans `signals.md`.

**⏸ Checkpoint** — Demander à l'utilisateur de faire `/compact` avant de continuer.
Attendre sa réponse écrite. Ne pas commencer la phase suivante sans confirmation.
