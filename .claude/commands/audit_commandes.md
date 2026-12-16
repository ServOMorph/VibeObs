---
description: Audit en lecture seule des commandes du kit (obsolètes à supprimer, points d'amélioration), par lots délégués à Codex, constats recoupés avant présentation
argument-hint: "[lot | tout | recoupe]"
---

# /audit_commandes [tout | recoupe]

Depuis le kit uniquement. Audit en lecture seule : aucune suppression ni correction sans accord de l'utilisateur, une correction à la fois.

## 1. Périmètre
- Lister `.claude/commands/*.md` (Glob) et compter. Rappeler que `templates/.claude/commands/` contient les copies diffusées : une divergence kit/template sans raison est un constat.
- Sans argument ou `tout` : toutes les commandes. Un nom de commande en argument : ce seul fichier.

## 2. Lots
- Lots de 5 à 7 fichiers, jamais plus : au-delà, la lecture est tronquée et l'audit devient inutilisable.
- Un lot = un brief `_codex/file/audit_cmd_<n>.md`, en-tête `executant: codex` puis `ecrit: non`. Lancer via `/delegue_agents` (registre, verrou Codex global : les lots passent l'un après l'autre).
- Aucun agent Claude tant que la pause quota Claude de l'utilisateur est en vigueur.

## 3. Contenu du brief
- Lecture seule : ne crée, ne modifie ni ne supprime aucun fichier ; ne lance aucun script. Le rapport est la réponse finale, jamais un fichier (un brief en lecture seule qui exige un fichier est inexécutable).
- Fichiers du lot lus en entier, UN PAR UN, jamais en lecture groupée ; lecture tronquée : relire par tranches de lignes.
- Pour chaque commande, statut OBSOLETE, A_FUSIONNER (avec laquelle) ou A_GARDER.
  - OBSOLETE ou A_FUSIONNER : preuve `fichier:ligne` dans le dépôt : renvoi vers un script, fichier, commande ou fonction inexistant (Glob/Grep) ; fonction retirée au CHANGELOG.md ou README.md ; doublon ; jamais citée (Grep de son nom dans README.md, CHANGELOG.md, DEPLOYMENTS.md, `_contexte/on_start.md`, `scripts/`, autres commandes) ; copie kit et template divergentes.
  - A_GARDER : au plus 3 points d'amélioration, chacun avec `fichier:ligne` et la correction en une phrase (contradiction avec `.claude/CLAUDE.md`, renvoi à une étape au numéro faux, consigne ambiguë, procédure trop longue pour son effet, chemin ou outil périmé, étape non exécutable). « Aucun constat » valable seulement après lecture complète.
  - Date du dernier commit (`git log -1 --format=%cs -- <fichier>`). Commande listée dans DEPLOYMENTS.md ou copiée dans des projets : « diffusée ».
- Un constat non prouvé n'est pas rapporté. Pas de jugement métier.
- Forme : tableau `commande | statut | preuve ou amélioration | dernier commit`, suppressions proposées avec leurs conséquences, « Fichiers lus : N sur M », `STATUT: FAIT` seulement si tout le lot est lu en entier.

## 4. Contrôle des rapports
- Un lot dont « Fichiers lus » est inférieur au nombre du lot, ou sans `STATUT: FAIT`, est rejeté et relancé en lots plus petits.
- Un rapport qui classe OBSOLETE une commande dont la fonction existe encore (ex. retrait d'un module cité hors de sa commande) est suspect : relire la preuve avant de la retenir.

## 5. Recoupement (obligatoire avant de présenter)
Pour chaque constat, lire soi-même le passage cité (`fichier:ligne`) et marquer :
- confirmé : le texte cité existe et le défaut est lisible ;
- infirmé : le texte diffère ou le défaut n'existe pas, écarté et signalé en une ligne ;
- non recoupé : non relu, présenté comme tel, jamais comme un fait.
Les mots « confirmé » et « vérifié » ne s'emploient que pour un passage effectivement relu dans la séance.

## 6. Présentation et suite
Présenter : suppressions proposées (avec conséquences), constats confirmés, constats non recoupés. L'utilisateur choisit. Corrections et suppressions : une à la fois, accord explicite, copie kit et template alignées, un commit par lot cohérent ; aucun push. Toute modification de `CLAUDE.md`, `AGENTS.md` ou `GEMINI.md` suit la règle des trois validations. Une ligne au journal de session par lot lancé, par rapport reçu et par correction.
