# Tests manuels en attente

## /insert_template — destination par défaut ROBERTO/

Vérifier sur un projet cible réel (ex: `/insert_template <projet> overlay`
sans dossier de destination) que :
- le dossier `<projet_cible>/ROBERTO/` est bien créé s'il n'existait pas ;
- les fichiers du template atterrissent dedans et pas à la racine du projet ;
- un projet où `ROBERTO/` existe déjà et contient déjà un template ne casse
  rien (fusion correcte, pas d'écrasement).

À valider avant de considérer la convention déployée pour tous les templates
existants (`control_PC`, `discord_com`, `overlay`).

## rclone multicompte — backup SérénIATech_dev vers sereniatech_drive

`ClaudeCode/backup_drive.py` de `SérénIATech_dev` a été repointé de `googledrive:`
vers `sereniatech_drive` (compte sereniatech33@gmail.com). À exécuter dans une
session de ce projet :
- lancer `python ClaudeCode/backup_drive.py` (ou son `/close`) ;
- vérifier que les archives, le miroir et la DB atterrissent bien dans
  `sereniatech_drive:BackUps/BACKUPS-SerenIATech_dev/` ;
- vérifier que le contrôle quota lit `sereniatech_drive:` sans erreur ;
- confirmer qu'aucun nouvel objet n'apparaît côté compte rayonnetoi@gmail.com.

## rclone multicompte — vérifier les /close des projets partagés

Pour `Rayonne_Toi` et `Appli_TSA_SDI_TDAH` (partage assumé de `rayonne_toi_drive`) :
au prochain `/close` de chacun, vérifier via `rclone lsf rayonne_toi_drive:BackUps`
que le backup atterrit dans le bon sous-dossier de projet.

## /start et /close — attribution par zone (SérénIATech_dev)

Commandes déployées par `/update` le 2026-10-14 (étapes `/close` 3-bis, 4, 13, 15 ; `/start` 4c).
À rejouer dans une nouvelle session ouverte sur `SérénIATech_dev`, un scénario à la fois (scénarios 1 `/start` racine et 2 `/start shorts` validés le 2026-10-27 en v5.23 : ligne de comptage des éléments déjà marqués, aucun faux « non vérifiable » ; charte puis signaux de SHORTS affichés, aucun candidat 4c) :
- `/close` racine après un travail dans SHORTS : écart zone/travail signalé, éléments dans le signal de SHORTS (ou `[à transférer vers shorts]` si `agent_role.md` l'interdit), rien recopié à la racine ;
- session touchant plusieurs zones : seules les actions et points d'attention des autres zones sont modifiés, jamais leur « Dernière session » ;
- action déjà présente dans sa zone : mise à jour, aucun doublon ;
- signal ignoré par Git : non annoncé comme commité, signalé au bilan.
Observations du 2026-10-27 (`/close` racine sans travail dans SHORTS, v5.22/v5.23, commit `ca0b2c0`) : scénario 3 non couvert (aucun travail réalisé dans SHORTS) ; signals suivis par Git contrôlés (cas « ignoré » non testé) ; session précédente archivée ; 3 actions reportées, backlog non exercé. Divergences à trancher : (a) le constat « `contexte.md` de SHORTS obsolète » est écrit dans la synthèse de la racine mais pas dans le `signals.md` de SHORTS (zone propriétaire, écriture permise par sa charte) ; (b) étape 9 : bump de `CHANGELOG.md` (v1.111) pour une session sans modification de travail.
Transmettre chaque divergence au kit (scénario, étape, attendu, observé).

## /close v5.22 — points non exercés

Le jeu d'essai sur projet jetable (2026-10-27) a validé le tri, le plafond, la péremption, la promotion, le retrait, la ligne de renvoi, le non-chargement par `/start` et le cas `backlog.md` ignoré par Git. Restent à exercer dans un projet réel :
- `backlog.md` créé à la première entrée (aucun fichier vide au préalable) ;
- backlog vidé : fichier et ligne de renvoi supprimés ;
- `check_kit.py` présent et passant avant le commit d'un `/close` qui a écrit dans le backlog.
Transmettre chaque divergence au kit (scénario, étape, attendu, observé).

## /telephone par défaut — init et update

Jamais exercé en réel :
- `/init_projet <projet jetable>` : `.claude/commands/telephone.md` est présent dans la cible et commité avec `.claude/` ;
- `/update <projet existant sans telephone.md>` : le fichier est copié, listé dans le message final, et le contrôle d'identité de l'étape 10 passe ;
- `/update` d'un projet où `telephone.md` a été personnalisé : l'écart est signalé, pas silencieux.

## /close — push conditionnel (étape 14)

Jamais exercé en réel :
- projet sans remote (`git remote` vide) : aucun `git push` exécuté, rien mentionné au bilan ;
- projet dont le bloc `SPECIFICITES PROJET` de `close.md` ou `.claude/memory.md` interdit le push (ex. `SérénIATech_dev`) : aucun `git push`, rien proposé ni mentionné ;
- projet avec remote : `git push` exécuté ; en cas d'échec, erreur affichée telle quelle au bilan ;
- dans les trois cas : le hook « Fin » (14-ter) s'exécute après le commit.
Transmettre chaque divergence au kit (scénario, étape, attendu, observé).

## Journal de session (v5.44) — cycle réel dans un projet suivi

Dans un projet ayant le journal (ex: `creation_3d`, `XMage`) :
- vérifier que `_contexte/journal_session.md` reçoit des lignes au format `AAAA-MM-JJ HH:MM | décision|fichier|action | texte` pendant la session et après un `/compact` ;
- lancer `/close` : chaque ligne est reportée dans la synthèse, `signals.md` ou `contexte.md`, puis le journal est vidé après le commit ;
- `git status` ne montre ni le journal ni de résidu lié à son vidage ;
- rouvrir avec `/start` après un `/close` sauté : le journal non vide s'affiche sous « Journal non intégré ».

## /create_projet et /init_projet v6.0 — alias par défaut, plus de question stack

Au prochain `/create_projet <nom>` réel :
- l'alias de zone est proposé avec `<nom>` comme valeur par défaut ; une réponse vide ou confirmant retient `<nom>` ;
- aucune question sur la stack technique n'est posée ;
- `_contexte/contexte.md` du projet créé contient « Non définie à la création : à compléter au fil du projet. » dans la section Stack, sans `{{` résiduel.
Transmettre toute divergence au kit.

## Garde VRAM, alerte compact, console distante (v6.4)

Vérifier dans une session réelle du kit que :
- une commande GPU (ex. appel Ollama) est bloquée sans jeton, puis passe après `vram_lock.py acquire vibeobs --wait` ;
- l'alerte `/compact` s'affiche en début de réponse au-delà de 600 000 tokens de contexte ;
- `python scripts/console_distante.py lire <pid>` restitue l'écran d'une session `claude` et `touche <pid> ENTREE` répond à une validation, PC verrouillé.

## Hook PreCompact (`scripts/hook_precompact.py`)

Cas manuel validé le 2026-11-21 (ligne `compactage manual` au journal, résumé conforme). Reste à observer :
- un compactage automatique écrit la ligne avec `auto` ;
- le compactage n'échoue jamais à cause du hook.

## /maintenance v7.7 — étape 11 avec réponse « non »

Au prochain `/maintenance` (essai du 2026-11-21 : étapes 0, 9, 10 et 11 avec « oui » observées) : répondre « non » à l'étape 11 et vérifier que la maintenance se termine sans rien écrire dans `maintenance_retours.md` ni `journal_session.md`.


## /create_projet — numérotation de la liste des templates

Au prochain `/create_projet` réel (exécuté le 2026-10-12 : 8 templates listés, rendu côté utilisateur non confirmé) : vérifier que la liste s'affiche `0. Aucun template` suivi de `1.` à `8.`, sans décalage de numérotation. Réf : `.claude/commands/create_projet.md` étape [TEMPLATES] 17. Transmettre toute divergence au kit.

## Veille des quotas (`scripts/releve_quotas.py --veille`, 2026-12-05)

Démarrage vu le 05/12 (trois services NORMAL) ; aucun changement de niveau observé en réel. À contrôler :
- un changement de niveau (Claude 5 h au-delà d'un seuil, ou Codex au-delà de 50 % en 5 h) fait sortir la veille avec une ligne `CHANGEMENT <service> <ancien> -> <nouveau>` et réveille la session ;
- après relance, la veille repart avec le nouveau niveau comme base, sans ligne en double ;
- `scripts/STOP_VEILLE` présent : sortie `VEILLE ARRETEE` ; trois échecs d'un service : `VEILLE EN ECHEC` ;
- le `/start` de VibeObs lance la veille par `_contexte/on_start.md` (section Post-synthèse) sans bloquer l'affichage ;
- `~/.codex/quotas_etat.json` est réécrit à chaque relevé avec une date récente.

## Passerelle VibeObs — port 5000 (2026-12-05)
- Validé par l'utilisateur sur téléphone (05/12) : accès par `/home?acces=<jeton>` puis ancien lien de Roberto (`/?token=…`).
- Validé sur iPhone (06/12, relayé par Roberto) : WebSocket de Roberto (texte et vocal, passerelle de Roberto\PASSERELLE\).
- Reste à contrôler sur téléphone : bouton « Interfaces » sur chaque UI, `/vibeobs/` (quotas, lignes Rythme), connexion et galerie de `/vertia/`.
- Interface (`/vibeobs/`) : relevé rafraîchi seul toutes les 30 s, ligne « PÉRIMÉ » si la veille est arrêtée plus de 20 min ; cartes de nuit, cases d'actions, boutons « Corriger ce bug » et « Lancer une nuit » ; mode sombre.

## Garde de l'agent AUTOMATISATION (2026-12-06)

Observé : relevé de départ et signalement d'un nouveau fichier dans le périmètre. À provoquer : fichier `STOP`, nouvelle ligne de `journal_actions.md`, fichier modifié hors périmètre (alerte), changement du mode test des e-mails (alerte) ; vérifier que l'agent s'arrête réellement en présence de `STOP`.

## Interface — alerte de poids des contextes (nuit 0612d)
- Après relance de l'interface (port 5101), ouvrir `/vibeobs/` sur le téléphone : la carte « Contextes trop lourds » liste les fichiers au-dessus du seuil et reste lisible.

## Nuit — nouvelle commande `/nuit` (2026-12-07)
- Taper le texte d'autorisation dans Atlas et dans une session contrôlée : les deux l'acceptent (VertIA attendait jusqu'ici l'ouverture de VibeObs).
- Nuit courte : une écriture voulue hors dossier déclenche une notification sur le téléphone.
- Le matin : le rapport et l'onglet Nuit ne contiennent ni mission, ni message, ni commande.

## Antigravity dans l’interface des quotas (2026-12-08)

- Ouvrir l’interface VibeObs : une carte « Antigravity » affiche la ligne Semaine, son pourcentage et le seuil à 50 %.

## Boutons de l’interface après sécurisation (2026-12-08)

- Depuis le téléphone (par la passerelle) puis depuis le PC : un bouton d’envoi de l’onglet Nuit (par exemple « Lancer une nuit », à signaler comme essai) répond « Demande envoyée » ou « VibeObs activé », sans « Échec : 403 ».

## Interface VibeObs refondue (2026-12-11)
Sur le téléphone, ouvrir la passerelle Roberto puis `/vibeobs/`. Attendu :
- tuiles lisibles sans défilement horizontal ;
- chaque tuile s'ouvre au toucher et montre le détail, avec une seule « Donnée brute » ;
- la tuile Roadmap affiche la tâche en cours.

## Restauration des fenêtres après redémarrage

Fermer la session Windows ou redémarrer le PC, puis attendre 3 minutes après l'ouverture de session :
- Chrome et VS Code se rouvrent ;
- chaque fenêtre retrouve son écran, sa taille, son état (agrandie ou non) et son bureau virtuel ;
- Chrome reste affiché sur tous les bureaux ;
- le fichier `_contexte/fenetres/demarrage.log` indique « fenêtres replacées : N sur M ».
Les consoles (Terminal, PowerShell, sessions Claude) et les dossiers de l'Explorateur ne sont pas relancés : s'ils sont ouverts, ils sont seulement replacés.
