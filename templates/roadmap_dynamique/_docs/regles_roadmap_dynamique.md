# Roadmap dynamique — règles à brancher dans {{NOM_PROJET}}

Ces textes ne sont appliqués nulle part automatiquement. Tout ajout dans `CLAUDE.md`, `AGENTS.md` ou
`GEMINI.md` exige les trois validations de l'utilisateur ; les autres fichiers se modifient sur son accord.

## 0. À l'installation : reprendre les roadmaps en cours
Si la zone a des `roadmap*.md` (hors `roadmap_dynamique.md` et hors sous-zones qui ont leur propre roadmap) :
lire leurs statuts, reporter chaque action restante en « À faire » (avec renvoi à la phase d'origine) ou en
« En attente de moi » (décisions, validations), puis proposer à l'utilisateur d'archiver les roadmaps reprises
ou terminées. Jamais d'archivage sans son accord explicite.

## 1. `.claude/CLAUDE.md`, section « Spécificités projet »
- Section Roadmap : `roadmap_dynamique.md` (seule liste des tâches) fait exception à « statuts mis à
  jour par `/close` seul » ; ses statuts (« En cours », « Terminé ») sont tenus en séance par la
  session. `/close` archive les tâches terminées dans `_docs/archives/roadmap_dynamique_fait.md` et
  vide le journal.

## 2. `_contexte/on_start.md`, section « Post-synthèse »
Roadmap dynamique : `roadmap_dynamique.md` est la seule liste des tâches. Après le journal de
session, relire « En cours » et « À faire », reprendre la première tâche faisable. Toute demande
(moi ou autre session) s'inscrit dans la Boîte d'entrée, datée avec son origine, puis est annoncée
en une ligne et triée entre deux tâches. Une seule tâche En cours ; seul « urgent » écrit par
l'utilisateur interrompt. Les demandes d'autres sessions attendent la validation de l'utilisateur.
Les statuts sont tenus en séance par la session ; `/close` archive le Terminé dans
`_docs/archives/roadmap_dynamique_fait.md` et vide le journal. Ne pas laisser un fichier lu à
chaque /start dépasser son seuil.

## 3. `.claude/commands/close.md`, bloc « SPÉCIFICITÉS PROJET » (étape 6, complément)
Si `roadmap_dynamique.md` existe, déplacer les tâches terminées (case cochée ou section « Terminé »)
vers `_docs/archives/roadmap_dynamique_fait.md`, une ligne datée par tâche ; retirer la tâche close de
« En cours » ; ne pas réécrire les entrées de la Boîte d'entrée non triées ; vérifier que le fichier
reste sous 150 lignes.
