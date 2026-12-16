# Hooks /start — zone kit

## Post-synthèse

Quotas : gérés par Tableau de bord (décision du 2026-12-16). VibeObs ne relève plus les quotas et ne lance plus
de veille (`releve_quotas.py`, `veille_limite.py`, `veille_opencode.py` : retrait prévu par
`/transfert_competence`). Non bloquant : en cas d'échec d'une étape, le dire en une ligne et poursuivre.

1. Lire `~/.codex/etat_rythme.json` et afficher en une ligne l'heure du relevé et les niveaux.
2. Relevé plus vieux que `valide_s` : le dire (niveau `RESERVE`) et proposer d'activer la veille dans Tableau de
   bord (confirmation à l'écran). Ne rien lancer côté kit.

4. Interface de suivi sur le port 5101 (la passerelle tient le 5000 ; plus d'artefact depuis le 05/12) : si rien
   n'écoute sur 5101, la lancer (`python run_ui.py --port 5101`, fenêtre cachée). Elle lit `~/.codex/quotas_etat.json`
   que la veille du kit n'écrit plus : elle affichera « périmé » tant qu'elle n'est pas repointée sur Tableau de bord. Ne jamais arrêter un autre
   programme sur ce port sans ordre de l'utilisateur.

Seuils : `~/.codex/politique_delegation.json` (Claude 5 h 80 / 90 / 95 %, semaine ignorée ; Codex 5 h 50 %,
semaine 60 % ; OpenCode 80 / 50 / 50 % (5 h, semaine, mois ; décision du 08/12) ; Antigravity 50 %. Règles de pilotage : `roadmap_gestion_limites.md` phases 1 et 5,
« le quota prime ». Avant toute consigne à une autre session, lire
`DOCUMENTATION/30_decisions/prises_de_controle.md` ; la session ouverte valide ou refuse, jamais de
passage en force. Un relevé cité est daté ; toute autre valeur se relit par la commande.

5. Roadmap vivante (décision du 2026-12-06) : toute demande de l'utilisateur est rangée aussitôt dans la roadmap en cours (maintenant, phase en cours, phase ultérieure ou nouvelle phase) et annoncée en une ligne ; seul l'ajout d'une demande validée modifie une roadmap en séance, les statuts restent à `/close`. En début de séance, relire la phase `[EN COURS]` et le journal de session ; ne pas laisser un fichier lu à chaque `/start` dépasser son seuil (`python scripts/audit_contexte.py`).

6. Revue hebdomadaire Antigravity (décision du 08/12) : lancer `python scripts/revue_agy.py` et reporter sa
   ligne. S'il écrit un rapport, le lire, recouper chaque constat dans le code et ne rapporter que les défauts
   réels ; ne rien corriger sans accord.

7. Agents lancés : exécuter `/delegue_agents suivi` (registre `_contexte/agents/registre.json`) ; relancer
   tout agent inactif sans bilan, signaler les agents bloqués ou en attente de décision.

8. Maintenance continue (décision du 2026-12-12) : lancer en tâche de fond
   `python scripts/maintenance_continue.py cycle`. Un tour par jour des favoris d'OrguIA (base lue en
   lecture seule, ordre relu à chaque cycle) : contrôles par scripts, puis analyse en lecture seule par une
   session `claude -p` neuve (Sonnet, 30 min au plus) s'il y a des constats ; rapport dans
   `_contexte/maintenance/rapports/`. Pause si le quota Claude 5 h ou semaine atteint 70 % ou si le relevé
   manque ou est périmé. Arrêt : `/stop maintenance`. À chaque sortie, agir puis relancer la commande :

| Sortie | Action |
|--------|--------|
| `PROJET_PRET <slug> <dossier>` | `ListAgents` : aucune session ouverte du projet → `feu_vert <slug>` ; session ouverte → lui demander `/close` puis sa fermeture, avec l'accord de l'utilisateur dans cette session ; fermée → `feu_vert <slug>` ; refus ou travail en cours → `sauter <slug> --note "<raison>"` |
| `PROJET FAIT ...` | aucune (ligne intermédiaire) |
| `TOUR FINI ...` | résumer à l'utilisateur les constats par projet, en une ligne chacun ; la relance attend le tour suivant (6 h) |
| `DEJA EN COURS` | ne pas relancer |
| `ARRET` | ne pas relancer avant `/stop lever maintenance` |

9. Veille et optimisation RAM (décision du 2026-12-12) : lancer en tâche de fond
   `python scripts/veille_ram.py --sortir --optimiser --periode-optim 1800`. Optimisation au lancement,
   puis toutes les 30 min, et dès que la RAM disponible passe sous 20 % (pause de 5 min entre deux) ;
   ComfyUI et VertIA exclus (`scripts/optimiser_ram.py`). Sortie code 2 (alerte persistante après
   optimisation) : prévenir l'utilisateur avec les candidats à fermer, puis relancer la commande.

