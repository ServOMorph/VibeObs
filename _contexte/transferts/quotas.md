# Transfert de compétence : veille des quotas et rythme des sessions
Source : VibeObs. Cible : Tableau de bord. Phase atteinte : plan (phase 0, décisions).

## Décisions (ajout seul)
- 2026-12-16 : `~/.codex/politique_delegation.json` (seuils) passe sous la propriété de Tableau de bord. VibeObs ne le modifie plus ; Tableau de bord le modifie seulement sur ordre écrit de l'utilisateur ; `run_codex.ps1` le lit en lecture seule. Décision de l'utilisateur.
- 2026-12-16 : diffusion du rythme par fichier d'état `etat_rythme.json` (niveau par moteur, horodaté, valable 20 min) écrit par Tableau de bord ; les sessions Claude, OpenCode et Codex s'abonnent par une commande du kit qui attend un changement du fichier. Hook bloquant écarté pour l'instant, à rouvrir si une session doit être arrêtée de force. Décision de l'utilisateur.
- 2026-12-16 : niveau ACCELERER défini par le repère de rythme de Tableau de bord (part de la semaine écoulée x 100 / 7, `quotas-rythme.js`) : consommation de la semaine inférieure de 15 points au repère et fenêtre 5 h sous 50 %. Les 15 points sont une hypothèse à régler à l'usage, dans le fichier de politique. Décision de l'utilisateur.
- 2026-12-16 : `D:\DcNo\quotas` lira l'état de Tableau de bord au lieu de relever lui-même ; il garde sa règle propre (pause à 98 % de la semaine Claude). La modification passe par la session DcNo, qui valide ou refuse. Décision de l'utilisateur.
- 2026-12-16 : un seul module de Tableau de bord écrit `etat.json` (page Pilotage, barre Fable, consigne 0004) et `etat_rythme.json`, depuis les mêmes relevés ; fichiers de sortie distincts. Plan de phase 2 de Tableau de bord retenu (copie des scripts sans lancement réel, module de rythme, veille lancée par le serveur, essai réel outil par outil sur accord). Copie de référence de Tableau de bord : D:. Décision de l'utilisateur ; consigne 0006 envoyée.

## Décisions restantes
Aucune. Phase suivante : 1 (pré-requis chez Tableau de bord), sur accord de l'utilisateur.
