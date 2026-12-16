# roadmap_dynamique

Liste de tâches vivante, tenue en séance, à la place d'une roadmap en phases figées. Modèle issu de VertIA_v3.

Différence avec `roadmap_TEMPLATE.md` : pas de phases ni de checkpoint `/compact`. Une boîte d'entrée reçoit
toute demande, une seule tâche est « En cours », seul « urgent » interrompt, la session tient les statuts.

Fichiers :
- `roadmap_dynamique.md` -> racine du projet : sections Boîte d'entrée, En cours, À faire, En attente de moi, Terminé. Seuil 150 lignes.
- `_docs/archives/roadmap_dynamique_fait.md` : archive des tâches finies, alimentée par `/close`.
- `_docs/regles_roadmap_dynamique.md` : trois textes à brancher (CLAUDE.md, on_start.md, close.md), sur validation.

Après insertion : brancher les trois textes (CLAUDE.md : trois validations), remplacer les lignes d'exemple, puis
reprendre les roadmaps en cours (ci-dessous). L'installation n'est pas terminée avant cette reprise.

Dépend du journal de session (`_contexte/journal_session.md`), déjà fourni par le kit.

## Reprise des roadmaps en cours

1. Lister les `roadmap*.md` de la zone (hors `roadmap_dynamique.md`, et hors sous-zones qui ont leur propre
   roadmap) et lire leurs statuts.
2. Reporter chaque action restante dans `roadmap_dynamique.md` : « À faire » (tâche · critère de fin · tests,
   avec renvoi à la phase d'origine), « En attente de moi » pour les décisions et les validations.
3. Proposer à l'utilisateur d'archiver les roadmaps reprises ou terminées ; jamais sans son accord explicite
   (règle Roadmap, section Clôture).

Aucune roadmap existante : étape sans objet.
