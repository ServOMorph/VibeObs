---
description: Transfère une compétence (scripts, commandes, hooks, docs) de VibeObs vers un autre projet, sans coupure de service
argument-hint: "<compétence> <projet_cible> [inventaire|plan|bascule|retrait|etat]"
---

# /transfert_competence <compétence> <projet_cible> [phase]

Depuis le kit uniquement. Une compétence = tout ce qui la produit, la diffuse ou la consomme (scripts, tests, commandes, hooks `on_start`, documents, consignes aux sessions, données partagées). Le projet cible en devient seul propriétaire ; VibeObs ne garde que ce qu'il consomme. Dossier de suivi : `_contexte/transferts/<competence>.md` (créé à la première phase, ajout seul).

## Règles
- Aucune coupure : la source ne retire rien avant que la cible ait prouvé le service par une recette, puis un fonctionnement en double constaté.
- VibeObs n'écrit pas dans le projet cible. Avant toute action, lire `DOCUMENTATION/30_decisions/prises_de_controle.md` : la cible reçoit une demande par message ou par `D:\Consignes\<projet>` ; sa session valide ou refuse, jamais de passage en force. Aucune écriture dans `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` sans les trois validations.
- Aucune phase ne démarre sans accord écrit de l'utilisateur sur la précédente. Une décision à prendre se pose seule, une question à la fois.
- Un transfert qui modifie une répartition de responsabilités déjà validée (ex. `DOCUMENTATION/30_decisions/responsabilites_atlas_vibeobs.md`) se consigne comme nouvelle décision datée avant la bascule.
- Secrets, `Atlas\data`, push, suppression de données : hors périmètre du transfert, jamais déplacés ni lus.

## Phases
1. `inventaire` : rechercher la compétence dans tout VibeObs (`Grep` sur ses noms de scripts, fichiers d'état, flags, commandes) et dans les projets déployés (`DEPLOYMENTS.md`, copies de templates). Classer chaque élément :
   - producteurs (scripts, tâches de fond, fichiers d'état écrits) ;
   - tests ;
   - diffusion (commandes, hooks, messages aux sessions) ;
   - consommateurs (autres scripts, commandes, templates déployés, UI, projets externes) ;
   - données partagées (hors dépôt, ex. `~/.codex/`) et leur propriétaire ;
   - documents et signals à mettre à jour ;
   - doublons existants dans la cible ou ailleurs.
   Lire chaque fichier cité avant de l'affirmer. Écrire le résultat dans le dossier de suivi.
2. `plan` : proposer, avec les points durs et les décisions à prendre (propriétaire des données partagées, mécanisme de diffusion, vocabulaire de niveaux, pré-requis de la cible) : contrat d'interface (format de fichier ou API, validité, niveaux), ordre des étapes, ce qui reste dans VibeObs, critères de recette, retour arrière. Attendre l'accord.
3. `bascule` : envoyer à la cible sa demande (périmètre, contrat, recette) ; la cible déplace ou réécrit, teste, valide dans sa session. Faire tourner source et cible en double une période fixée au plan, comparer les sorties. Repointer les consommateurs de VibeObs et des templates déployés vers la cible, un par un, avec test.
4. `retrait` : seulement sur confirmation écrite de la cible (recette passée) et accord de l'utilisateur. Retirer de VibeObs producteurs, tests, commandes, étapes de hook, documents, lignes de `signals.md` et de `pilotage.md` ; mettre à jour `README.md`, `CHANGELOG.md`, `DEPLOYMENTS.md` ; prévoir la diffusion par `/update` des templates modifiés. Le retrait se fait par un commit distinct, sans push.
5. `etat` : afficher la phase atteinte, les consommateurs encore non repointés et ce qui bloque, depuis le dossier de suivi.

## Clôture
Le dossier de suivi reçoit : date de fin, version du kit, commit de retrait, conditions de retour arrière. Une ligne dans `_contexte/journal_session.md` à chaque phase ; `/close` intègre ensuite le transfert dans `_contexte/signals.md` (seul écrivain de ce fichier).
