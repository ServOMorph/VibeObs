# Passerelle VibeObs (port 5000)

Une adresse pour toutes les UI locales : un seul tunnel Cloudflare vers `127.0.0.1:5000`.
Propriétaire : VibeObs. Lancement et arrêt : l'utilisateur, à la main (`lancer_passerelle.bat`, Ctrl+C pour arrêter). Aucune session ne lance la passerelle ni le tunnel.

- Routes : `routes.json` (nom, préfixe public, port interne). `/home` liste les UI et leur état.
- Accès : jeton unique stocké hors dépôt (`%LOCALAPPDATA%\VibeObs_prive\passerelle_jeton.txt`). Première visite : `/home?acces=<jeton>` (`python passerelle.py --jeton` affiche l'adresse), puis cookie 30 jours. 10 échecs en 5 min depuis une même IP : blocage temporaire.
- Chaque UI reste sur 127.0.0.1 avec son port interne et garde son propre contrôle. Une UI sous un préfixe doit utiliser des chemins relatifs (`api/x`, pas `/api/x`) ; elle reçoit l'en-tête `X-Forwarded-Prefix`.
- Ports internes : Roberto 5100 (racine), VibeObs 5101, VertIA galerie 5102 sous /vertia (chemins relatifs, X-Forwarded-Prefix lu par VertIA). Refus d'accès journalisés (sans jeton) dans %LOCALAPPDATA%VibeObs_privepasserelle_refus.log.
- Test local sans toucher à 5000 : `python passerelle.py --port 5200`.
- Menu : chaque page HTML relayée (sauf l'accueil) reçoit un bouton « Interfaces » en haut à droite : Accueil et liste des UI disponibles. Il est sans JavaScript, sa feuille de style est servie par la passerelle (`/_passerelle/menu.css`) pour passer les politiques de sécurité des UI (VertIA : default-src 'self').
