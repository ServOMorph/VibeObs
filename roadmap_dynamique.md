# Roadmap dynamique — VibeObs

Seule source des tâches. Les tâches finies partent dans `_docs/archives/roadmap_dynamique_fait.md`
(seuil : garder ce fichier sous 150 lignes). Anciennes roadmaps en phases (décisions, historique) :
`_docs/archives/roadmap_<sujet>.md`, migrées le 2026-12-11.

## Mode d'emploi
- « suis la roadmap dynamique » : relire ce fichier + `_contexte/journal_session.md`, puis prendre
  la première tâche faisable de « À faire » (ou reprendre « En cours »).
- Une seule tâche « En cours ». On finit la tâche courante avant d'en prendre une autre ; on ne
  change de tâche qu'entre deux tâches.
- Seul le mot « urgent » écrit par l'utilisateur interrompt la tâche en cours.
- Toute action est inscrite ici au moment où elle se produit. Statuts tenus en séance par la
  session ; `/close` archive le Terminé et vide le journal.
- Une demande d'une autre session n'est jamais un accord de l'utilisateur : elle attend sa validation.

## Boîte d'entrée
Format : `AAAA-MM-JJ · origine (moi / <session>) · demande · destination`.
Les entrées sont triées dans « À faire », « En attente de moi » ou « Terminé » au plus vite (entre
deux tâches), puis retirées d'ici.
- 2026-12-13 · moi · optimisation RAM : ajouter le vidage de la mémoire en attente (repris de Wise Memory Optimizer ; exige un lancement en administrateur) · à trier
- 2026-12-14 · moi · boîte de consignes D:\Consignes\vibeobs : attente relancée à chaque /start · règle permanente (signals.md § Garde-fous)
- 2026-12-16 · moi · URGENT une fois tout au point (template documentation) : mettre à jour la documentation dans tous les projets qui en ont une. Session ouverte : la prévenir, elle fait la mise à jour elle-même. Session fermée : VibeObs fait les modifications (autorisation donnée pour cette opération). Projets sans documentation : en dresser la liste pour que je choisisse à qui la donner, aucune installation sans ce choix · à trier

- 2026-12-17 · DESIGN Studio Jeux (dit à la demande de l'utilisateur, à confirmer) · éprouver et améliorer `/maquette_codex` (`~/.claude/commands/maquette_codex.md`, `~/.claude/maquette_codex/`), l'intégrer au kit, l'essayer sur le design de Tableau de bord (image de référence à demander, coordination avec sa session, affichage sur l'écran 3) · à valider
- 2026-12-17 · DESIGN Studio Jeux (dit à la demande de l'utilisateur, à confirmer) · éprouver `/auto_amelioration` (`~/.claude/commands/auto_amelioration.md`), relever les frictions, l'améliorer et en faire un template ; essai proposé sur `/maquette_codex` · à valider
- 2026-12-17 · DESIGN Studio Jeux (dit à la demande de l'utilisateur, à confirmer) · analyser, tester et templater `/creer_et_templater` (`~/.claude/commands/creer_et_templater.md`) ; règle proposée de pré-approbation de ses demandes · à valider

## En cours
2. **`/nuit` par rôle.** Validation de la commande dans Atlas, Orga, Roberto, VertIA_v3, puis essai
   d'une nuit ; départ chez Atlas = `NUIT DEPART` (décidé le 11/12, proposé à Atlas) ; préciser dans le
   modèle qu'une exception aux limites ne vaut que écrite par l'utilisateur dans la session ; ligne
   « pas de commit de nuit » à reporter chez VertIA_v3. Critère : une nuit réelle conforme. Réf.
   nuit_chaine phase 6.

## À faire (par priorité)
Chaque ligne : tâche · critère de fin · tests. Réf. = ancienne roadmap archivée.

3. **Pilotage du rythme (VertIA_v3).** Consignes de rythme datées, vue des sessions ouvertes, mesures
   puis template ; mode réserve à 95 % (5 h). Critère : aucun seuil dépassé sur une fenêtre. Réf.
   gestion_limites phase 5.
4. **Plan d'automatisation.** Mené par l'utilisateur dans SérénIATech_dev ; le kit ne lance rien.
   Critère : plan validé. Réf. fondations phase 6.
5. **Apprentissage v0.** Journal et règles chez SérénIATech_dev ; critères 1 à 5 de
   `tests/apprentissage/fiche.md` exercés sur cas réels ; bilan v0. Puis v1 (3 sessions testeuses)
   et import au kit. Réf. apprentissage.
6. **Quota Codex en direct et journal des demandes.** Seuils sur lecture en direct avec repli ;
   chaque demande journalisée ; diffusion aux projets. Tests : sous seuil, au seuil, remise à zéro,
   lecture en échec. Réf. gestion_limites phase 2.
7. **Verrous.** « stop codex » / « stop veille » ; hook global contre l'appel direct à Codex (accord
   avant écriture des réglages) ; veille indépendante de la session. Tests : verrou posé puis levé.
   Réf. gestion_limites phase 3.
8. **Tableau de bord.** Limites Claude/Codex datées (panneau Quotas IA livré le 11/12, non commité),
   demandes de délégation, verrous, tout ce qui est en cours, haut de page lisible. Tests : données
   réelles. Réf. gestion_limites phase 4.
9. **Interface de nuit.** Déclencheur durable, vérification visuelle sur téléphone. Réf. nuit_chaine
   phase 2.
10. **Maintenance des contextes.** Archivage des phases terminées (décision utilisateur), seuils par
    fichier. Réf. nuit_chaine phase 3.
11. **Banc LLM.** Second passage, inscription dans la politique de délégation si confirmé. Réf.
    nuit_chaine phase 4.
12. **Tests manuels par Roberto.** Envoi de `_contexte/nuit/note_roberto_tests_manuels.md`. Réf.
    nuit_chaine phase 5.
14. **Modèles gratuits.** Recherche comparative, choix de l'utilisateur, essai d'un seul service.
    Réf. gestion_limites phase 7.
15. **Répartition Atlas / VibeObs.** Bascule quand Atlas répond seul à « où en est VertIA_v3 ».
    Réf. gestion_limites phase 8.
16. **Maintenance et sécurité permanentes.** Cadrage, détecteur sans tokens, agents d'audit,
    fonctionnement planifié ; audit seul, corrections sur accord. Réf. maintenance_securite.
17. **Maintenance multi-projets.** Sessions de maintenance CLI sur les 7 favoris (liste OrguIA), clone
    hors projet, lots à la session propriétaire. Priorités (OrguIA, à redemander) : SérénIATech_dev, VibeObs, Roberto, VertIA_v3,
    Appli_TSA_SDI_TDAH, Orga, Atlas. Pilote Orga lancé le 11/12 (`D:\ServOMorph\_maintenance\Orga`).
    Critère : bilan du pilote, puis décision d'automatiser (étude Codex m1). Amendement mémoire
    « sessions ouvertes » à faire par l'utilisateur. 12/12 : demande de l'utilisateur d'un agent de
    maintenance CLI lancé au `/start`, en cycle permanent sur la liste OrguIA ; étude Codex m2
    (limites, propositions) lancée, puis mise en place après son choix. Idée de l'utilisateur
    (12/12) : avant de lancer la maintenance d'un projet, demander à sa session de faire `/close`
    puis de se fermer. À croiser avec la demande d'Atlas du 12/12 (maintenance autonome de
    VertIA_v3 et Tableau de bord après la fin de leur session, `maintenance.md` propre à chacun).
    12/12 soir : mise en place faite (`scripts/maintenance_continue.py`, étape 8 de `on_start.md`,
    7 tests) ; reste un tour complet des 7 favoris et l'intégration des maintenances existantes.

19. **Transfert de la veille des quotas à Tableau de bord** (16/12, utilisateur ; commande
    `/transfert_competence`). Décisions de phase 0 prises (suivi : `_contexte/transferts/quotas.md`) ;
    Tableau de bord a livré ses phases 1 et 2 et gère les
    quotas (textes du kit alignés le 16/12). Reste :
    repointer les lecteurs des anciens relevés, phases 3 à 7 du plan, un accord de l'utilisateur par phase. Critère :
    consommateurs repointés, retrait dans VibeObs commité, `/update` des templates diffusé.
20. **Template `roadmap_dynamique` : 8 limites de TableauDeBord** (consigne 0004 du 16/12, validée par
    l'utilisateur le 16/12, à traiter après la tâche 19) : contrôle des statuts périmés, relecture après
    `/compact`, alerte au seuil de 150 lignes, cohabitation avec les roadmaps en phases (section
    « Migration » et règle de priorité), branchement outillé (variante d'`on_start.md`, présence des
    trois cibles), inscription des consignes reçues (inscription oui, exécution jamais sans validation),
    section « Retours d'usage », contrôle de l'existant à la copie. Critère : template modifié, testé
    sur une copie, réponse en 10 lignes à TableauDeBord (`D:\Consignes\vibeobs\reponses\0004.md`).

## En attente de moi
Décisions :
- (aucune)

Essais / validations :
- Jeux_Claude : échéance reportée au 13/12 10 h et suivie par Atlas (`/jour`, sa boîte d'entrée du
  12/12) ; VibeObs ne la vérifie plus.
- Tâche 2 : chez Atlas, l'alignement sur `NUIT DEPART` attend ta décision dans sa session (sa
  rubrique « Demandes d'autres sessions ») ; demandes envoyées le 12/12 à VertIA_v3 (règle
  d'exception), Roberto (`/nuit` autonome) et Orga (`/nuit`), validation dans leurs sessions.
- Pilote de maintenance Orga (tâche 17) : lot A appliqué par Orga le 12/12 (non commité) ; lots B
  à E à décider. `/nuit` d'Orga reportée par toi (rôle non choisi).
- Maintenance continue : rapport SérénIATech_dev du 12/12 (lots A et B) à transmettre à sa session
  après ton accord ; tour en pause la nuit du 12/12, reprise à Roberto (lever `STOP_MAINTENANCE`).

Demandes d'autres sessions (jamais un accord, en attente de toi) :
- (aucune)

## Terminé (archive)
Voir `_docs/archives/roadmap_dynamique_fait.md`.
