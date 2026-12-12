"""Registre des agents lancés par VibeObs (commande /delegue_agents).

Usage :
  python scripts/agents.py lancer --id ID --nom NOM --type TYPE [--parent ID] --objectif TEXTE --critere TEXTE [--dossier CHEMIN] [--relance-h H]
  python scripts/agents.py etat --id ID --statut STATUT [--note TEXTE] [--bilan TEXTE]
  python scripts/agents.py relance --id ID [--note TEXTE]
  python scripts/agents.py liste [--tous]
  python scripts/agents.py a_suivre

Le registre est _contexte/agents/registre.json. Racine implicite : VibeObs (parent absent).
"""

import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
REGISTRE = RACINE / "_contexte" / "agents" / "registre.json"
TYPES = ("session", "sous-agent", "codex", "opencode", "ollama")
STATUTS = ("en_cours", "relance", "bloque", "attente_utilisateur", "termine", "abandonne")
ACTIFS = ("en_cours", "relance", "bloque", "attente_utilisateur")
RELANCES_MAX = 2


def maintenant() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def charger(chemin: Path = None) -> dict:
    chemin = chemin or REGISTRE
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"agents": []}


def sauver(registre: dict, chemin: Path = None) -> None:
    chemin = chemin or REGISTRE
    chemin.parent.mkdir(parents=True, exist_ok=True)
    temporaire = chemin.with_suffix(".tmp")
    temporaire.write_text(json.dumps(registre, ensure_ascii=False, indent=1), encoding="utf-8")
    temporaire.replace(chemin)


def trouver(registre: dict, ident: str) -> dict:
    for agent in registre["agents"]:
        if agent["id"] == ident:
            return agent
    raise KeyError(f"agent inconnu : {ident}")


def lancer(registre: dict, ident: str, nom: str, type_: str, parent: str, objectif: str, critere: str,
           dossier: str = "", relance_h: float = 1.0) -> dict:
    if type_ not in TYPES:
        raise ValueError(f"type invalide : {type_}")
    if any(a["id"] == ident for a in registre["agents"]):
        raise ValueError(f"identifiant déjà pris : {ident}")
    if parent:
        trouver(registre, parent)
    agent = {"id": ident, "nom": nom, "type": type_, "parent": parent or None, "objectif": objectif,
             "critere": critere, "dossier": dossier, "statut": "en_cours", "lance": maintenant(),
             "maj": maintenant(), "relance_h": relance_h, "relances": 0, "derniere_relance": None,
             "bilan": "", "note": ""}
    registre["agents"].append(agent)
    return agent


def changer_etat(registre: dict, ident: str, statut: str, note: str = "", bilan: str = "") -> dict:
    if statut not in STATUTS:
        raise ValueError(f"statut invalide : {statut}")
    agent = trouver(registre, ident)
    agent["statut"] = statut
    agent["maj"] = maintenant()
    if note:
        agent["note"] = note
    if bilan:
        agent["bilan"] = bilan
    if statut == "en_cours":
        agent["relances"] = 0
    return agent


def noter_relance(registre: dict, ident: str, note: str = "") -> dict:
    agent = trouver(registre, ident)
    agent["relances"] += 1
    agent["derniere_relance"] = maintenant()
    agent["maj"] = agent["derniere_relance"]
    agent["statut"] = "relance"
    if note:
        agent["note"] = note
    return agent


def a_suivre(registre: dict, instant: datetime = None) -> list:
    instant = instant or datetime.now().astimezone()
    sortie = []
    for agent in registre["agents"]:
        if agent["statut"] not in ACTIFS:
            continue
        depuis = datetime.fromisoformat(agent["maj"])
        echeance = depuis + timedelta(hours=agent.get("relance_h", 1.0))
        if agent["statut"] in ("bloque", "attente_utilisateur"):
            action = "signaler"
        elif instant < echeance:
            continue
        elif agent["relances"] >= RELANCES_MAX:
            action = "signaler"
        else:
            action = "verifier"
        sortie.append({"id": agent["id"], "nom": agent["nom"], "statut": agent["statut"],
                       "relances": agent["relances"], "action": action})
    return sortie


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    sous = parser.add_subparsers(dest="commande", required=True)
    p = sous.add_parser("lancer")
    p.add_argument("--id", required=True)
    p.add_argument("--nom", required=True)
    p.add_argument("--type", required=True, choices=TYPES)
    p.add_argument("--parent", default="")
    p.add_argument("--objectif", required=True)
    p.add_argument("--critere", required=True)
    p.add_argument("--dossier", default="")
    p.add_argument("--relance-h", type=float, default=1.0)
    p = sous.add_parser("etat")
    p.add_argument("--id", required=True)
    p.add_argument("--statut", required=True, choices=STATUTS)
    p.add_argument("--note", default="")
    p.add_argument("--bilan", default="")
    p = sous.add_parser("relance")
    p.add_argument("--id", required=True)
    p.add_argument("--note", default="")
    p = sous.add_parser("liste")
    p.add_argument("--tous", action="store_true")
    sous.add_parser("a_suivre")
    args = parser.parse_args()

    registre = charger()
    if args.commande == "lancer":
        agent = lancer(registre, args.id, args.nom, args.type, args.parent, args.objectif, args.critere,
                       args.dossier, args.relance_h)
        sauver(registre)
        print(f"LANCE {agent['id']} ({agent['type']}) parent={agent['parent'] or 'VibeObs'}")
    elif args.commande == "etat":
        agent = changer_etat(registre, args.id, args.statut, args.note, args.bilan)
        sauver(registre)
        print(f"ETAT {agent['id']} -> {agent['statut']}")
    elif args.commande == "relance":
        agent = noter_relance(registre, args.id, args.note)
        sauver(registre)
        print(f"RELANCE {agent['id']} n°{agent['relances']}")
    elif args.commande == "liste":
        for a in registre["agents"]:
            if args.tous or a["statut"] in ACTIFS:
                print(f"{a['id']} | {a['type']} | {a['statut']} | parent={a['parent'] or 'VibeObs'} | maj {a['maj']} | {a['objectif']}")
    elif args.commande == "a_suivre":
        lignes = a_suivre(registre)
        for l in lignes:
            print(f"{l['action'].upper()} {l['id']} ({l['nom']}) statut={l['statut']} relances={l['relances']}")
        if not lignes:
            print("RIEN A SUIVRE")


if __name__ == "__main__":
    main()
