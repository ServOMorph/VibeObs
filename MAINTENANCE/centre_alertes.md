# Centre d'alertes

Un registre unique des incidents, alimenté par les traces que les scripts du kit écrivent déjà. Le centre ne
modifie aucun script et n'en lance aucun : il lit des fichiers. État au 2026-12-14 : écrit et testé avec des
fichiers factices (5 tests) ; **jamais lancé sur les données réelles**.

## Sources lues

| Source | Fichier | Ce qui devient un incident |
|---|---|---|
| Quotas | `~/.codex/quotas_etat.json`, `quotas_historique.jsonl` | Un service hors du niveau normal |
| Maintenance | `_contexte/maintenance/etat.json` | État bloqué, en erreur, en échec ou suspendu |
| Sécurité | `_codex/runs/detecteur_securite.json` | Chaque détection |
| Agents | `_contexte/agents/registre.json` | Agent bloqué, en attente ou en retard |
| Drapeaux | `scripts/STOP_*`, `~/.codex/*.flag` | Drapeau présent |

Sources repérées mais pas encore lues : constante `SOURCES_A_FAIRE` en tête de `scripts/centre_alertes.py`
(notes et synthèses de nuit, rapports de maintenance, revues, journal de la garde, résultats de délégation).

## Commandes

```
python scripts/centre_alertes.py collecter            met à jour le registre ; code 2 si un incident critique ou une régression est ouvert
python scripts/centre_alertes.py lister --etat ouvert
python scripts/centre_alertes.py detail 3f9a12cd      les 8 premiers caractères de l'empreinte suffisent
python scripts/centre_alertes.py marquer 3f9a12cd corrige --note "seuil relevé"
python scripts/centre_alertes.py bilan --jours 30
python scripts/centre_alertes.py purger --jours 60 --simuler
```

## Règles

- **Doublons.** Un incident = une empreinte, calculée sur la source, le type et le message débarrassé de ce
  qui varie (dates, heures, PID, pourcentages, chemins temporaires).
- **Gravité.** `info`, `basse`, `moyenne`, `haute`, `critique` ; fixée par l'adaptateur de la source.
- **Récurrence.** Vu sur 3 jours distincts ou 10 faits distincts : la gravité monte d'un cran (plafond
  `haute`), une seule fois. Relancer la collecte sans fait nouveau ne compte pas.
- **Régression.** Un incident marqué `corrige` qui réapparaît repasse `ouvert`, marqué régression, gravité
  montée d'un cran. Un incident dont la cause est encore là au passage suivant est donc signalé aussitôt.
- **Secrets.** Les messages sont tronqués à 300 caractères ; ce qui ressemble à une clé, un jeton ou un mot de
  passe est remplacé par `[masqué]` avant écriture.

## Données et traçabilité

`_contexte/alertes/incidents.json` (registre, avec copie `.bak`), `journal.jsonl` (ajout seul : nouvel
incident, récurrence, régression, changement d'état), `archives/AAAA-MM.json` (incidents purgés, rien n'est
supprimé).

## Mise en service et retour arrière

Rien n'appelle le centre aujourd'hui. Pour l'activer, ajouter une ligne `python scripts/centre_alertes.py
collecter` à la routine de son choix (début de session, maintenance continue) : décision de l'utilisateur.
Retour arrière : supprimer `scripts/centre_alertes.py`, `scripts/test_centre_alertes.py`, ce fichier et le
dossier `_contexte/alertes/`.

## Limites

- Deux sources qui signalent le même fait gardent deux empreintes : la table de correspondance entre sources
  reste à écrire.
- Les sorties qui ne vont qu'à la console (veille de la mémoire, garde d'automatisation) ne laissent rien à
  lire : elles ne seront collectables que si ces scripts écrivent une ligne dans un fichier.
