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
- (vide)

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
13. **Suivi et audit des agents.** Artefact commun avec VertIA_v3 : agents, délégations, état,
    accès au travail. Réf. gestion_limites phase 6.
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
    « sessions ouvertes » à faire par l'utilisateur.

## En attente de moi
Décisions :
- (aucune)

Essais / validations :
- Tâche 1, diffusion de la roadmap dynamique : VertIA_v3 et Atlas conformes (règle relue le 12/12) ;
  reste la conversion de la roadmap d'Atlas, proposée, à valider dans sa session.
- Jeux_Claude : livraison jouable attendue samedi 12/12 17h, à vérifier avec sa session.
- Pilote de maintenance Orga (tâche 17) : bilan de la session `maintenance-Orga` à lire.

Demandes d'autres sessions (jamais un accord, en attente de toi) :
- (aucune)

## Terminé (archive)
Voir `_docs/archives/roadmap_dynamique_fait.md`.
