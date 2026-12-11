---
description: Affiche, pose ou lève les verrous Codex et veille
argument-hint: "[codex|veille|lever codex|lever veille]"
---

# /stop [codex|veille|lever codex|lever veille]

Depuis le kit uniquement, exécuter la commande correspondant aux arguments et recopier sa sortie, sans rien ajouter :

- `/stop` : `python scripts/verrous.py etat`
- `/stop codex` : `python scripts/verrous.py poser codex`
- `/stop veille` : `python scripts/verrous.py poser veille`
- `/stop lever codex` : `python scripts/verrous.py lever codex`
- `/stop lever veille` : `python scripts/verrous.py lever veille`

Ne lever un verrou que sur demande écrite de l'utilisateur dans la session.
