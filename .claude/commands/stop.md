---
description: Affiche, pose ou lève les verrous Codex, veille et maintenance
argument-hint: "[codex|veille|maintenance|lever codex|lever veille|lever maintenance]"
---

# /stop [codex|veille|maintenance|lever codex|lever veille|lever maintenance]

Depuis le kit uniquement, exécuter la commande correspondant aux arguments et recopier sa sortie, sans rien ajouter :

- `/stop` : `python scripts/verrous.py etat`
- `/stop codex` : `python scripts/verrous.py poser codex`
- `/stop veille` : `python scripts/verrous.py poser veille`
- `/stop maintenance` : `python scripts/verrous.py poser maintenance`
- `/stop lever codex` : `python scripts/verrous.py lever codex`
- `/stop lever veille` : `python scripts/verrous.py lever veille`
- `/stop lever maintenance` : `python scripts/verrous.py lever maintenance`

Ne lever un verrou que sur demande écrite de l'utilisateur dans la session.
