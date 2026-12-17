---
description: Clôture la session d'une zone — synthèse, mise à jour du contexte, commit
argument-hint: <zone>
model: sonnet
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git add:*), Bash(git commit:*), Bash(git remote:*), Bash(git check-ignore:*), Bash(git ls-files:*), Bash(git rev-parse:*), Bash(git show:*), PowerShell(python *backup_file.py*)
---

# /close <zone>

## Zones valides et dossiers réels

Lire `.claude/zones.md` pour obtenir la table des alias → dossiers réels.


## Procédure

1. Lire l'argument fourni ($ARGUMENTS).
   - Si absent : utiliser le working directory courant comme dossier cible (zone implicite).
   - Si présent mais non reconnu dans la table ci-dessus :
     répondre "Erreur : zone inconnue. Zones valides : <liste des alias>"
     et s'arrêter.
   - Si présent et reconnu : résoudre le dossier via la table.

2. Résoudre le dossier réel via la table (ou utiliser le working directory si pas d'argument).

2-bis. **Hook de zone — Pré-synthèse.** Si `<dossier>/_contexte/on_close.md` existe : le charger et
   exécuter les instructions de sa section « Pré-synthèse » si elle est présente. Rien à faire sinon.
   Non bloquant : en cas d'échec d'une commande du hook, le signaler en une ligne et poursuivre la
   clôture. Contrat des sections : `on_close_TEMPLATE.md` du kit.

3. Lire d'abord `<dossier>/_contexte/journal_session.md` s'il existe : chaque ligne est un élément à
   intégrer (décision, livrable, action) et complète la mémoire de la conversation, que `/compact` a pu
   amputer ; signaler toute contradiction entre le journal et la conversation.
   Produire ensuite une synthèse de session (< 25 lignes) au format suivant :

```
# Session du AAAA-MM-JJ

## Décisions prises
- [décision actée, 1 ligne]

## Livrables produits ou modifiés
- [fichier] : [statut]

## Hypothèses validées / invalidées
- VALIDE : ...
- INVALIDE : ... -> pivot vers ...
- EN ATTENTE : ...

## Prochaine étape exacte
[1-3 lignes]

## Question bloquante pour la session suivante
[1 question, ou "Aucune"]
```

3-bis. **Attribution par zone.** Avant d'écrire le moindre signal, déterminer la zone propriétaire de
   chaque action, décision et point d'attention de la session. Critère : la zone dont le dossier
   (table de `.claude/zones.md`) contient les fichiers concernés ; en cas d'égalité, celle dont le
   `agent_role.md` couvre le sujet.
   - **Zone racine** : ne garde que les tâches de coordination réellement transversales (roadmap
     commune, arbitrage entre zones, décision valable pour plusieurs zones). Une action métier
     d'une zone n'est jamais recopiée à la racine, même « pour mémoire » ; une action transversale
     la mentionne au plus par un champ `réf:`.
   - **Zone fermée ≠ travail réalisé** : si l'essentiel du travail ou des éléments à reporter
     appartient à une autre zone que celle passée en argument, le dire en une ligne (« /close <A>
     lancé, travail constaté dans <B> ») et traiter explicitement la destination de chaque
     élément ; ne jamais les écrire dans la zone fermée par défaut.
   - **Droits d'écriture** : lire le `agent_role.md` de la zone fermée (s'il existe), sections
     « Peut écrire » et « Ne doit pas toucher ». Écriture dans le `_contexte/` d'une autre zone
     permise seulement si ces droits ou une autorisation explicite de l'utilisateur la couvrent
     (une zone sans `agent_role.md` n'a pas de restriction propre). Sinon : ne pas écrire chez
     l'autre zone, conserver l'élément dans le `signals.md` de la zone fermée sous la mention
     `[à transférer vers <alias>]`, et le lister dans le bilan de l'étape 15.
   - **Session touchant plusieurs zones** : la synthèse de l'étape 3 décrit la zone fermée. Pour
     chaque autre zone concernée, ne mettre à jour que ses actions et points d'attention
     (jamais sa section « Dernière session », jamais son `contexte.md` sans demande), et lister
     chaque fichier de signal touché pour l'étape 13.
   - **Constat sur une autre zone** : un constat, une obsolescence ou un point d'attention observé
     sur une autre zone (fichier de contexte périmé, incohérence) est écrit dans le `signals.md` de
     cette zone, en point d'attention ou en action selon le cas, ou marqué `[à transférer vers
     <alias>]` si les droits d'écriture de l'étape 3-bis l'interdisent. Il peut aussi figurer en
     une ligne dans la synthèse de la zone fermée, mais n'y reste jamais seul.
   - **Pas de doublon, pas de perte** : avant d'ajouter une action dans le `signals.md` d'une
     zone, le lire ; si une action de même objet existe (une même `réf:` ne suffit pas), la mettre
     à jour (`fait quand:`, `réf:`, priorité, état) au lieu d'en ajouter une. Un transfert se fait en
     deux temps : écrire à la destination, relire pour constater la présence, puis seulement
     retirer l'élément de la source. Si l'écriture à la destination échoue, l'élément reste à la
     source.

4. Mettre à jour `<dossier>/_contexte/signals.md` :
   - Lire le fichier existant. Reporter tout élément non résolu **appartenant à cette zone**
     (attribution de l'étape 3-bis) ; ne jamais supprimer un élément d'une autre zone sans
     l'avoir transféré selon 3-bis.
   - **Tri des éléments non résolus** (section des actions ouvertes, quel que soit son titre :
     « Actions ouvertes », « Questions ouvertes », etc.). Pour chaque élément reporté :
     - reste dans `signals.md` : ce qui appelle une action ou une décision dans les prochaines
       sessions (P1 ; P2 avec suite identifiée ; attente de réponse ; décision requise avant
       déploiement) ;
     - sinon (dette technique, finding de revue non corrigé, amélioration différée, piste
       « à juger acceptable ») : `<dossier>/_contexte/backlog.md`, au même format `fait quand:` /
       `réf:`, ajouté en fin de fichier. Chaque entrée commence par une catégorie entre crochets :
       `[dette]`, `[finding]`, `[amélioration]` ou `[piste]`. Son `réf:` cite un fichier ou un
       dossier précis dont l'existence est vérifiée par une commande (`ls` ou `test -e`) avant
       l'écriture ; si le `réf:` est `[à préciser]` ou désigne un chemin absent, ne pas écrire
       l'entrée dans le backlog : la laisser dans `signals.md` avec la mention « réf à préciser »,
       ou corriger le chemin d'abord. Créer le fichier à la première entrée (jamais de fichier
       vide) ; ne pas ajouter une entrée dont l'objet est identique à celui d'une entrée
       existante (une même `réf:` ne suffit pas : plusieurs entrées peuvent citer le même fichier).
   - **Backlog** : `backlog.md` n'est pas chargé par `/start`. Une entrée traitée ou écartée est
     supprimée du fichier lors du `/close` qui la constate ; le fichier devenu vide est supprimé.
     Une entrée que la session a rendue urgente est promue : écrire l'action dans `signals.md`,
     relire pour constater sa présence, puis seulement la retirer du backlog.
   - **Croisement et contrôle des `réf:`** : si `backlog.md` existe, (1) vérifier par une commande
     (`ls` ou `test -e`) que chaque chemin cité par un `réf:` existe ; une entrée dont le `réf:`
     est `[à préciser]` ou désigne un chemin absent est dite « sans `réf:` précis » ; (2) comparer
     les fichiers modifiés pendant la session (`git status --short`, limité au dossier de la zone)
     aux `réf:` précis : une entrée qui cite un fichier modifié, ou son dossier, est candidate à
     la promotion et listée dans le bilan de l'étape 15, sans être déplacée d'office ; (3) au-delà
     de 3 entrées sans `réf:` précis, proposer dans le bilan de les corriger.
   - **Ligne de renvoi** : tant que `backlog.md` existe, `signals.md` porte, en fin de section des
     actions ouvertes, une seule ligne « Backlog : N entrées (dette a, finding b, amélioration c,
     piste d, sans catégorie e ; dont s sans `réf:` précis) — `_contexte/backlog.md` » (les parties
     à zéro sont omises), recalculée à chaque `/close`. Ce n'est pas une action : ni priorité, ni `fait quand:`
     / `réf:`, et elle ne compte pas dans le plafond de 20. Fichier supprimé : supprimer la ligne.
   - **Contrôle de péremption** : pour chaque action reportée, vérifier que son `fait quand:` est
     encore atteignable et que son contexte est encore vrai. Une action obsolète est proposée au
     retrait dans le bilan de l'étape 15 ; ne jamais la supprimer silencieusement.
   - **Garde-fou de taille** : si la section des actions ouvertes dépasse 20 entrées (ligne de
     renvoi exclue), proposer dans le bilan de l'étape 15 un tri vers `backlog.md` (liste des
     entrées candidates), sans l'effectuer d'office.
   - **Rotation des sessions :** Si le nombre de blocs `# Session du` dépasse 1 (seuil) :
     - Déplacer toutes les sessions sauf la plus récente vers `<dossier>/_contexte/archive_sessions.md` (append only, préfixer par `---` si le fichier existe déjà).
     - Conserver uniquement la dernière session dans `signals.md`.
   - Écraser la section "Dernière session" avec la synthèse de l'étape 3 (date du jour dans le titre).
   - Mettre à jour les priorités [P1/P2] sur les actions ouvertes.
   - Supprimer les entrées "Contexte chaud" périmées. Ajouter les nouvelles informations volatiles.
   - Sections sans contenu : omettre entièrement le titre (le recréer seulement si elle redevient non vide).
   - **Invariant :** chaque action ouverte doit comporter :
     - `fait quand: <critère observable en 1 ligne>` — condition concrète permettant de clore l'action
     - `réf: <fichier(s) ou contexte clé>` — où trouver le contexte nécessaire
     Si le contexte est introuvable dans la session, écrire `réf: [à préciser]` plutôt qu'omettre le champ.

5. Mettre à jour `<dossier>/_contexte/contexte.md` :
   - Réécrire intégralement la section "État actuel" (5 lignes max).
   - Ajouter les décisions actées à "Décisions structurantes" (append only, 5 lignes max par entrée — le détail va dans `archive_decisions.md` ou le commit).
   - Si la liste dépasse 10 entrées : archiver les plus anciennes dans `_contexte/archive_decisions.md`.
   - Ne pas toucher à "Objectif" sauf décision explicite. Ne pas toucher à "Stack" sauf changement technique.
   - Si rien n'a changé : ne pas toucher au fichier.

6. Si une `roadmap*.md` existe dans `<dossier>` : vérifier qu'elle reflète fidèlement l'état après
   session (statuts des tâches et phases). Mettre à jour si périmée.
   Invariant : ce que lira le prochain `/start` doit être vrai.
   Si `roadmap_dynamique.md` existe : déplacer les tâches de « Terminé » vers
   `<dossier>/_docs/archives/roadmap_dynamique_fait.md` (dans la zone fermée, créé au besoin), une ligne
   `AAAA-MM-JJ · tâche · critère atteint · réf` par tâche ; retirer la tâche close de « En cours » ;
   ne pas réécrire les entrées non triées de la Boîte d'entrée ; vérifier que le fichier reste sous
   150 lignes.

6-bis. **Registre des artifacts.** Pour chaque artifact claude.ai créé ou modifié pendant la session et
   absent de `<dossier>/_contexte/artifacts.md` : demander à l'utilisateur s'il veut le conserver (une
   question, réponse en un clic ; la lister par nom et lien). Oui : l'inscrire dans ce fichier (créé à la
   première entrée), une ligne `nom | lien | rôle | source | MAJ AAAA-MM-JJ`, `source` = chemin,
   versionné dans le dépôt, du fichier ou du script qui produit la page (ou « aucune »). Non : ne rien
   écrire. Un artifact déjà inscrit est mis à jour sans question (même lien : pas de doublon). Une source
   située dans un dossier temporaire (scratchpad) est copiée dans le dépôt pour un artifact conservé,
   sinon signalée dans le bilan de l'étape 15. Le fichier est commité avec `_contexte/` à l'étape 13.

7. Base de connaissances (`DOCUMENTATION/`), si la zone fermée n'est pas `documentation` elle-même :
   - Si `<racine du projet>/DOCUMENTATION/INDEX.md` n'existe pas (pas de base de connaissances sur ce
     projet) : ignorer cette étape.
   - Sinon : évaluer si la session a produit une information utile aux autres zones du projet
     (décision transversale, référence externe stable, donnée métier durable) — pas une info propre
     à cette seule zone.
   - Si oui : préparer la proposition d'entrée à ajouter/mettre à jour dans `DOCUMENTATION/`
     (fichier concerné + ligne d'`INDEX.md`) pour l'étape 9-ter ; attendre confirmation avant
     d'écrire.
   - Le projet a une zone `documentation` (ligne `documentation` dans `.claude/zones.md`) : cette zone
     garde la main sur son dossier. Si les droits d'écriture de l'étape 3-bis le permettent (sinon :
     élément conservé dans le `signals.md` de la zone fermée sous la mention
     `[à transférer vers <alias>]`), ajouter une action de triage dans
     `DOCUMENTATION/_contexte/signals.md`, sans modifier les documents de connaissance. Format
     `[P2|ouvert|source=<alias>]`, avec `fait quand:` (décision documentaire prise) et `réf:`
     (fichier ou décision source). Ne pas créer de doublon si une action portant la même référence
     est déjà ouverte.
   - Aucune zone `documentation` : `/close` tient la documentation, à l'étape 9-ter et après la
     confirmation de l'utilisateur. Écrire ou mettre à jour un seul document de `DOCUMENTATION/` et sa
     ligne d'`INDEX.md` (frontmatter `type`, `description`, `tags`, `maj` ; 200 lignes au plus ; sources
     citées ; jamais de donnée sensible) ; aucune action de triage. Toute autre information durable de la
     session va au backlog (étape 4). Lancer ensuite `python scripts/check_docs.py` s'il existe : un écart
     bloque l'ajout tant que l'utilisateur ne l'a pas corrigé ou écarté.
   - Si un fichier de `DOCUMENTATION/` a été modifié : l'inclure au commit de l'étape 13.
   - Si non : ne rien faire, ne pas le mentionner dans le bilan.

8. Mettre à jour `README.md` à la racine du projet :
   - Refléter l'état actuel du projet (section "État actuel" de `contexte.md`).
   - Ne pas modifier les sections stables (objectif, stack, structure) sauf changement explicite.
   - Si le README n'existe pas encore : le créer avec les sections standard (objectif, stack, structure, état actuel).

9. Bumper la version dans `CHANGELOG.md` :
   - Lire la dernière entrée de `CHANGELOG.md` pour extraire la version actuelle (ex: `v2.2`).
   - Si `CHANGELOG.md` n'existe pas : le créer avec l'en-tête `# Changelog` et une première entrée
     `## v0.1 — AAAA-MM-JJ` (pas de calcul de bump), puis passer à l'étape 9-ter.
   - Si la session n'a modifié ni créé aucun fichier hors `_contexte/`, `README.md`,
     `CHANGELOG.md`, `tests_manuels.md` et `roadmap*.md` (fichiers de suivi ; hors fichiers
     régénérés par les commandes de l'étape 12) : ne pas bumper la version et n'ajouter aucune
     entrée.
   - Déterminer le type de bump à partir de la synthèse de l'étape 3 :
     - **major** si : structure de `_contexte/` modifiée, placeholder renommé ou supprimé, commande supprimée
     - **minor** dans tous les autres cas
   - Calculer la prochaine version : minor → incrémenter le chiffre après le point ; major → incrémenter le chiffre avant le point et remettre le minor à 0.
   - Ajouter en tête de `CHANGELOG.md` une nouvelle entrée :
     ```
     ## vX.Y — AAAA-MM-JJ

     ### [Ajouté / Modifié / Corrigé]
     - [reprendre les livrables produits ou décisions actées de l'étape 3]
     ```
   - Ne pas modifier les entrées existantes.

9-ter. **Améliorations proposées — avant le commit.** Rassembler les propositions issues des
   étapes 4 et 7 : actions obsolètes, promotions et tri du backlog, références à préciser et
   entrées documentaires. Ajouter celles prévues par les spécificités du projet, le cas échéant.
   S'il y a des propositions, les présenter puis poser une seule question : « Travailler maintenant
   sur les améliorations proposées ? » Attendre la réponse.
   - Non : conserver les propositions et leur inscription dans les signals ou le backlog selon les
     étapes précédentes ; les reprendre dans le bilan de l'étape 15.
   - Oui : demander à l'utilisateur lesquelles traiter, une question à la fois, puis traiter chaque
     choix successivement. Consigner chaque traitement et son résultat dans le journal de session.
     Une commande ne peut être créée ou modifiée qu'après accord explicite pour cette commande ;
     une entrée documentaire exige aussi la confirmation et les droits prévus à l'étape 7.
   - Ne jamais traiter ici une amélioration touchant `CLAUDE.md`, `AGENTS.md` ou `GEMINI.md` :
     elle reste proposée pour la procédure de validation applicable. Une amélioration refusée ou
     échouée reste à signaler et n'interrompt pas la clôture. Si le travail paraît long, proposer
     son report au backlog, dans le respect des règles de l'étape 4.
   - Une seule boucle par `/close` : ne pas relancer cette étape. Toute amélioration découverte
     pendant le traitement est inscrite au backlog selon l'étape 4, ou dans les signals si sa
     référence manque ; elle n'est pas traitée dans cette boucle.
   - Après les traitements, relire le journal, actualiser la synthèse et les signals, le backlog et
     le contexte concernés selon les étapes 3 à 5 ; revoir aussi les étapes 6 à 9 si leur contenu
     est affecté, notamment README et CHANGELOG. Adapter l'entrée de version déjà créée sans
     ajouter un second bump ; si aucun bump n'avait été nécessaire, appliquer la règle de l'étape 9.
     Reprendre ensuite la clôture à l'étape 9bis (kit : `/doc_sync` voit ainsi les modifications des
     améliorations), puis à l'étape 10, y compris les contrôles et l'étape 12. Le bilan de
     l'étape 15 distingue les propositions traitées de celles encore ouvertes.

10. Avant de committer, si `scripts/check_kit.py` existe à la racine du projet, exécuter le
   contrôle d'intégrité mécanique (sinon passer directement à l'étape 12) :
   ```bash
   python scripts/check_kit.py
   ```
   **Règle :** un écart signalé bloque le commit tant qu'il n'est pas traité ou explicitement écarté.

   Si le contrôle passe (exit code 0) : continuer à l'étape 12.
   Si le contrôle échoue (exit code 1) :
   - Lister les écarts détectés
   - Traiter chaque écart ou le consigner explicitement comme "écart connu à corriger en Phase X"
   - Ne pas committer tant que des écarts non consignés persistent

12. Relire les étapes 3 à 9 une par une et confirmer explicitement que chacune
   a été exécutée (pas seulement planifiée). Vérifier aussi que chaque ligne du journal de session est reportée
   dans la synthèse, `signals.md` ou `contexte.md`. Si une étape a une commande associée (script de build,
   régénération de vue, etc.) et qu'elle n'a pas encore été lancée dans cette session, l'exécuter
   maintenant, avant le commit — jamais après.

13. Effectuer un commit git :
    - Pour chaque fichier de signal ou `backlog.md` modifié pendant la session (zone fermée et
      autres zones de l'étape 3-bis), contrôler son statut Git avant toute annonce de commit :
      ```bash
      git check-ignore -v <fichier>             # exit 0 = ignoré
      git ls-files --error-unmatch <fichier>    # exit 1 = non suivi
      ```
      Fichier ignoré : il ne peut pas être commité ; ne pas le forcer (`git add -f`), le signaler
      dans le bilan. Fichier non suivi et non ignoré : l'ajouter. Si le fichier est dans un autre
      dépôt Git que le dossier de travail (`git rev-parse --show-toplevel`), committer dans ce
      dépôt-là ou le signaler. Ne jamais annoncer « commit réussi » pour un fichier absent de
      `git show --name-only HEAD` après le commit.
    ```bash
    git diff --name-only          # vérifier tous les fichiers modifiés pendant la session
    git status                    # confirmer l'état du repo
    git add <dossier>/_contexte/ CHANGELOG.md [autres fichiers modifiés identifiés ci-dessus]
    git commit -m "close(<alias>): session AAAA-MM-JJ — <résumé 1 ligne>"
    ```
    - Le résumé reprend la première décision actée, ou la prochaine étape si aucune décision.
    - En cas de doute sur ce qu'il faut stager : préférer un commit légèrement trop large
      plutôt qu'un commit partiel laissant le repo dans un état incohérent.
    - Ne pas inclure de fichiers sans lien avec la session.
    - Si une commande de génération a modifié des fichiers après le commit (cas non censé
      survenir avec l'étape 12, mais à vérifier via `git status` après coup) : les inclure dans
      ce même commit, jamais dans un commit séparé.
    - Journal de session : une fois le commit constaté dans `git show --name-only HEAD` (sans dépôt git :
      une fois l'étape 12 terminée), vider `<dossier>/_contexte/journal_session.md` de la zone fermée
      (fichier conservé, contenu vide). Jamais avant. En cas d'échec du commit, le journal reste intact.
      Le fichier est gitignoré : il n'est ni commité ni signalé comme fichier ignoré à l'étape 15.

14. Push conditionnel. Si une règle du bloc `SPECIFICITES PROJET` de ce fichier ou de
    `.claude/memory.md` interdit le push : ne pas exécuter `git push`, ne pas le proposer, ne pas
    le mentionner dans le bilan. Sinon, lister d'abord les remotes :
    ```bash
    git remote
    ```
    Sortie vide (aucun remote) : passer l'étape sans exécuter `git push` et sans la mentionner
    dans le bilan. Au moins un remote : demander à l'utilisateur « pousser les commits ? » en
    nommant le remote et la branche, et n'exécuter `git push` que sur un oui écrit de sa part dans
    cette session. Sinon, noter « push non fait » dans le bilan. Si le push échoue (pas de remote
    tracking, conflit, réseau, etc.) : afficher l'erreur telle quelle dans le bilan de l'étape 15,
    ne pas tenter de résolution automatique (pas de force push, pas de pull/rebase automatique).

14-ter. **Hook de zone — Fin.** Si `<dossier>/_contexte/on_close.md` existe et contient une section
    « Fin » : l'exécuter maintenant. Rien à faire sinon. Non bloquant. S'exécute après le commit
    de l'étape 13, que le push de l'étape 14 ait eu lieu, ait été sauté ou ait échoué.

15. Afficher un bilan des résidus non commités :
    ```bash
    git status --short
    ```
    S'il reste des fichiers non commités : ajouter à la synthèse finale une ligne
    "résidus non commités : N fichiers". Pas d'action automatique — uniquement rendre visible.
    Ajouter aussi, si présents : les fichiers de signal ou `backlog.md` ignorés par Git (non
    commités), les éléments marqués `[à transférer vers <alias>]`, tout écart de zone traité à
    l'étape 3-bis, les actions obsolètes proposées au retrait, les entrées du backlog croisant un
    fichier modifié (candidates à la promotion), les entrées du backlog sans `réf:` précis
    au-delà de 3 et, au-delà de 20 actions ouvertes, les entrées candidates au tri vers
    `backlog.md` (étape 4).

16. Afficher en fin de réponse en grand format : ✌️😎

<!-- SPECIFICITES PROJET : DEBUT (préservé par /update, ne pas toucher hors de ce bloc) -->
<!-- Convention : toute règle liée à une étape précise de la Procédure ci-dessus doit la
     référencer explicitement par son numéro (ex: "Étape 6 : ..."), plutôt que compter sur la
     position physique de cette zone (toujours en fin de fichier). -->

Étape 9bis (entre l'étape 9-ter et l'étape 10) : lancer la commande `/doc_sync` pour synchroniser la
documentation du kit avant le commit.

Étape 14bis (entre l'étape 14 et l'étape 15, kit uniquement) : Sauvegarde du fichier `DEPLOYMENTS.md` vers Google Drive :
    - Vérifier si ce `/close` concerne la zone racine du kit lui-même.
    - Comparer la date de dernière modification de `DEPLOYMENTS.md` (`(Get-Item DEPLOYMENTS.md).LastWriteTime`) à la date du commit précédant celui de l'étape 13 (`git log -1 --skip=1 --format=%cI`). Si elle est plus récente : le fichier a été modifié pendant la session. Sinon : passer cette étape silencieusement, sans la proposer.
    - Si oui (zone racine + fichier modifié) : proposer "Sauvegarder DEPLOYMENTS.md sur Google Drive ?" (confirmation utilisateur).
    - Si confirmation : exécuter :
      ```powershell
      python "scripts/backup_file.py" "DEPLOYMENTS.md"
      ```
    - Le fichier sera uploadé vers `vibeobs_drive:BackUps/VibeObs/` avec horodatage.
    - Si le kit n'est pas fermé, ou si rclone échoue : afficher l'erreur telle quelle, ne pas bloquer la clôture.

Étape 15bis (analyse à effectuer à l'étape 9-ter avant le choix ; résultat à reprendre au bilan de l'étape 15) : analyse des commandes à créer pour faciliter la prochaine session :
    - À partir de la session close (synthèse de l'étape 3 et conversation), repérer ce qui a été répété ou refait à la main : suites de commandes, scripts temporaires, procédures réexpliquées, consignes redonnées.
    - Lister les fichiers de `.claude/commands/` pour écarter ce qu'une commande existante couvre déjà ; préférer alors proposer son complément.
    - Proposer au plus 3 commandes, une ligne chacune : nom, effet, répétition constatée dans la session. Aucune candidate : le dire en une ligne.
    - Aucune création ni modification de commande sans accord explicite de l'utilisateur ; une commande acceptée peut être écrite à l'étape 9-ter et incluse au commit de l'étape 13.
<!-- SPECIFICITES PROJET : FIN -->
