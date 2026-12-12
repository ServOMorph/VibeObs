"""Interface VibeObs, port 5000 : suivi des quotas Claude, Codex, OpenCode et Antigravity.

Usage : python run_ui.py [--port 5000]
Lecture seule : GET /, /api/quotas, /api/ram, /api/maintenance et les autres suivis. Ecoute 127.0.0.1 uniquement (le tunnel Cloudflare reste devant).
Les donnees viennent de ~/.codex/quotas_etat.json, ecrit par scripts/releve_quotas.py (veille de VibeObs).
"""

import argparse
import json
import re
import sys
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

RACINE = Path(__file__).resolve().parent
sys.path.insert(0, str(RACINE / "scripts"))
import audit_contexte
import maintenance_continue
import releve_quotas
import veille_opencode
import veille_ram

ETAT = Path.home() / ".codex" / "quotas_etat.json"
HISTORIQUE = Path.home() / ".codex" / "quotas_historique.jsonl"
BLOCAGE_OPENCODE = Path.home() / ".codex" / "opencode_bloque.flag"
REGLES = Path.home() / ".codex" / "politique_delegation.json"
VALIDITE_S = 1200
PAGE = RACINE / "ui" / "index.html"
NOMS_FENETRES = {"5h": "5 heures", "semaine": "Semaine", "mois": "Mois"}


def seuils_par_service() -> dict:
    regles = json.loads(REGLES.read_text(encoding="utf-8-sig"))
    c = regles["claude"]
    claude = {"5h": [c["seuil_5h_ralentir"], c["seuil_5h_arreter"], c["seuil_5h_reserve"]]}
    if not c.get("semaine_ignoree", False):
        claude["semaine"] = [c["seuil_7j_ralentir"], c["seuil_7j_arreter"], c["seuil_7j_reserve"]]
    return {
        "claude": claude,
        "codex": {"5h": [regles["seuil_5h"]], "semaine": [regles["seuil_7j"]]},
        "opencode": {veille_opencode.NOMS[f]: [s] for f, s in veille_opencode.SEUILS.items()},
        "agy": {f: [releve_quotas.SEUIL_AGY] for f in releve_quotas.FENETRES_AGY.values()},
    }


RYTHMES = {
    "claude": {"NORMAL": "Rythme normal", "RALENTIR": "Sessions ralenties", "ARRETER": "Arrêt demandé après le travail en cours",
               "RESERVE": "Tout arrêté, VibeObs seule", "ARRET_TOTAL": "Arrêt total"},
    "codex": {"NORMAL": "Délégation autorisée", "SEUIL": "Délégation refusée"},
    "opencode": {"NORMAL": "Délégation autorisée", "SEUIL": "Délégation arrêtée", "BLOQUE": "Délégation arrêtée"},
    "agy": {"NORMAL": "Délégation autorisée", "SEUIL": "Délégation arrêtée", "BLOQUE": "Quota épuisé"},
}


def rythme(nom: str, niveau: str) -> str:
    if nom == "opencode" and BLOCAGE_OPENCODE.exists():
        return "Délégation suspendue (blocage manuel)"
    return RYTHMES.get(nom, {}).get(niveau, "Inconnu" if niveau != "ECHEC" else "Lecture en échec")


def historique(limite: int = 15) -> list:
    try:
        lignes = HISTORIQUE.read_text(encoding="utf-8").splitlines()[-limite:]
    except OSError:
        return []
    return [json.loads(l) for l in reversed(lignes) if l.strip()]


def donnees() -> dict:
    etat = json.loads(ETAT.read_text(encoding="utf-8"))
    age = max(0, int(time.time() - datetime.fromisoformat(etat["releve"]).timestamp()))
    seuils = seuils_par_service()
    services = []
    for nom, service in etat["services"].items():
        fenetres = []
        for fenetre, mesure in service.get("mesures", {}).items():
            actifs = seuils[nom].get(fenetre)
            fenetres.append({"nom": NOMS_FENETRES.get(fenetre, fenetre), "pourcent": mesure["pourcent"],
                             "remise_a_zero": mesure["remise_a_zero"], "seuils": actifs or [], "ignoree": actifs is None})
        services.append({"nom": nom, "niveau": service["niveau"], "rythme": rythme(nom, service["niveau"]),
                         "erreur": service.get("erreur"), "fenetres": fenetres})
    return {"releve": etat["releve"], "age_s": age, "perime": age > VALIDITE_S, "validite_s": VALIDITE_S,
            "services": services, "historique": historique()}


NUIT_ETAT = Path.home() / ".codex" / "nuit_etat.json"
NUIT_NOTES = RACINE / "_contexte" / "nuit" / "notes.jsonl"
JOURNAL_ACCELERATION = Path.home() / ".codex" / "acceleration_journal.jsonl"
GARDE_JOURNAL = Path.home() / "AppData" / "Local" / "VibeObs_prive" / "garde.log"
PAGE_NUIT = RACINE / "ui" / "nuit.html"
PAGE_CHRONO = RACINE / "ui" / "chronologie.html"
JOURNAL_SESSION = RACINE / "_contexte" / "journal_session.md"
LANCEMENT = RACINE / "_contexte" / "nuit" / "lancement.json"
DEMANDES_CORRECTION = RACINE / "_contexte" / "nuit" / "demandes_correction.jsonl"


def lire_jsonl(chemin: Path) -> list:
    try:
        return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]
    except (OSError, ValueError):
        return []


def instant(texte: str, defaut_utc: bool = False) -> datetime:
    t = datetime.fromisoformat(texte)
    if t.tzinfo is None:
        t = t.replace(tzinfo=timezone.utc) if defaut_utc else t.astimezone()
    return t


def lignes_garde(debut: datetime) -> list:
    try:
        brutes = GARDE_JOURNAL.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []
    sortie = []
    for ligne in brutes:
        morceaux = ligne.split(" | ", 3)
        if len(morceaux) < 4:
            continue
        try:
            quand = instant(morceaux[0], defaut_utc=True)
        except ValueError:
            continue
        if quand >= debut:
            sortie.append({"date": quand.astimezone().isoformat(timespec="seconds"), "niveau": morceaux[1].strip(),
                           "categorie": morceaux[2].strip(), "texte": morceaux[3].strip()[:160]})
    return sortie


def alertes_contexte() -> list:
    return [{"projet": nom, "fichier": ligne["fichier"], "octets": ligne["octets"], "seuil": audit_contexte.seuil(Path(ligne["fichier"]).name)}
            for nom, dossier in audit_contexte.PROJETS.items() if dossier.is_dir()
            for ligne in audit_contexte.auditer(dossier) if ligne["alerte"]]


def nuit() -> dict:
    try:
        etat = json.loads(NUIT_ETAT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"actif": False}
    debut = instant(etat["debut"])
    releves = [r for r in lire_jsonl(JOURNAL_ACCELERATION) if r.get("type") == "releve" and instant(r["date"]) >= debut]
    quotas = {}
    for cle in ("claude_5h", "codex_5h", "opencode_5h"):
        valeurs = [r[cle] for r in releves if r.get(cle) is not None]
        quotas[cle.split("_")[0]] = ({"debut": valeurs[0], "fin": valeurs[-1], "pic": max(valeurs)} if valeurs else None)
    garde = lignes_garde(debut)
    demandes = lire_jsonl(LANCEMENT.parent / "demandes_correction.jsonl")
    traitees = {d.get("alerte_date") for d in demandes if d.get("categorie") not in ("amelioration", "nuit") and d.get("statut") != "en_attente"}
    en_attente = {d.get("alerte_date") for d in demandes if d.get("categorie") not in ("amelioration", "nuit") and d.get("statut") == "en_attente"}
    for g in garde:
        if g["date"] in en_attente:
            g["demande"] = "en_attente"
    garde = [g for g in garde if g["date"] not in traitees]
    notes = [n for n in lire_jsonl(NUIT_NOTES) if instant(n["date"]) >= debut]
    try:
        synthese = json.loads((LANCEMENT.parent / "synthese.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        synthese = None
    try:
        lancement = json.loads(LANCEMENT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        lancement = None
    return {"actif": True, "contextes": alertes_contexte(), "lancement": lancement, "synthese": synthese, "debut": etat["debut"], "maintenant": datetime.now().astimezone().isoformat(timespec="seconds"),
            "titre": etat.get("titre", ""), "quotas": quotas, "nb_releves": len(releves),
            "changements": [h for h in lire_jsonl(HISTORIQUE) if instant(h["date"]) >= debut][::-1],
            "retenir": [n for n in notes if n.get("type") == "retenir"], "decider": [n for n in notes if n.get("type") == "decider"],
            "faits": [n for n in notes if n.get("type") == "fait"],
            "garde": {"critiques": [g for g in garde if g["niveau"] == "CRITIQUE"],
                      "nb_infos": len([g for g in garde if g["niveau"] != "CRITIQUE"]),
                      "echanges": [g for g in garde if g["categorie"] == "message envoye"][-30:]}}


def chronologie() -> dict:
    try:
        etat = json.loads(NUIT_ETAT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"actif": False}
    debut = instant(etat["debut"])
    evenements = []
    try:
        lignes = JOURNAL_SESSION.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        lignes = []
    for ligne in lignes:
        morceaux = ligne.split(" | ", 2)
        if len(morceaux) < 3:
            continue
        try:
            quand = instant(morceaux[0].strip().replace(" ", "T"))
        except ValueError:
            continue
        if quand >= debut:
            evenements.append({"date": quand.isoformat(timespec="seconds"), "source": "VibeObs", "genre": morceaux[1].strip(), "texte": morceaux[2].strip()})
    for n in lire_jsonl(NUIT_NOTES):
        if instant(n["date"]) >= debut:
            evenements.append({"date": instant(n["date"]).isoformat(timespec="seconds"), "source": "Note", "genre": n.get("type", ""), "texte": n["texte"]})
    for h in lire_jsonl(HISTORIQUE):
        if instant(h["date"]) >= debut:
            evenements.append({"date": instant(h["date"]).isoformat(timespec="seconds"), "source": "Quota", "genre": h["service"], "texte": f"{h['service']} : {h['de']} -> {h['vers']}"})
    for g in lignes_garde(debut):
        evenements.append({"date": g["date"], "source": "Garde", "genre": g["niveau"], "texte": f"{g['categorie']} : {g['texte']}"})
    evenements.sort(key=lambda e: e["date"])
    return {"actif": True, "debut": etat["debut"], "evenements": evenements}



ROADMAP = RACINE / "roadmap_dynamique.md"
FILE_DELEGATIONS = RACINE / "_codex" / "file"
JOURNAL_DEMANDES = Path.home() / ".codex" / "journal_demandes.jsonl"
BLOCAGE_DELEGATION = Path.home() / ".codex" / "delegation_bloquee.flag"
STOP_VEILLE = RACINE / "scripts" / "STOP_VEILLE"
DETECTEUR = RACINE / "_codex" / "runs" / "detecteur_securite.json"
REGISTRE_AGENTS = RACINE / "_contexte" / "agents" / "registre.json"
DOSSIER_MAINTENANCE = RACINE / "_contexte" / "maintenance"
SEUIL_RAM_PCT = 20


def ram() -> dict:
    total, dispo = veille_ram.memoire()
    seuil = int(total * SEUIL_RAM_PCT / 100)
    return {"total_mo": total, "disponible_mo": dispo,
            "pourcent_utilise": round((total - dispo) * 100 / total, 1) if total else None,
            "seuil_mo": seuil, "etat": "alerte" if dispo < seuil else "normal",
            "programmes": [{"nom": n, "instances": c, "mo": mo} for n, c, mo in veille_ram.processus()[:10]]}


def maintenance() -> dict:
    etat = maintenance_continue.charger_etat(maintenance_continue.chemins(DOSSIER_MAINTENANCE)["etat"])
    return {"tour_fini": etat.get("tour_fini"),
            "projets": [{"projet": slug, "date": v.get("date"), "statut": v.get("statut"), "constats": v.get("constats"),
                         "rapport": v.get("rapport")} for slug, v in etat.get("projets", {}).items()]}


def agents() -> dict:
    try:
        registre = json.loads(REGISTRE_AGENTS.read_text(encoding="utf-8"))
    except FileNotFoundError:
        registre = {"agents": []}
    champs = ("id", "nom", "type", "parent", "objectif", "critere", "statut", "lance", "maj", "relances", "bilan", "note")
    return {"agents": [{c: a.get(c) for c in champs} for a in registre.get("agents", [])]}


def roadmap() -> dict:
    sections = {nom: [] for nom in ("Boîte d'entrée", "En cours", "À faire", "En attente de moi", "Terminé")}
    courant = None
    for ligne in ROADMAP.read_text(encoding="utf-8-sig").splitlines():
        if ligne.startswith("## "):
            titre = ligne[3:].strip()
            courant = next((nom for nom in sections if titre == nom or titre.startswith(nom + " (")), None)
            continue
        if courant is None:
            continue
        item = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", ligne)
        if item:
            brut = item.group(1).strip()
            if brut.startswith("("):
                continue
            gras = re.search(r"\*\*(.+?)\*\*", brut)
            sections[courant].append({"titre": gras.group(1) if gras else brut, "texte": (brut[:gras.start()] + brut[gras.end():]).strip() if gras else "", "brut": ligne})
        elif ligne.startswith("  ") and sections[courant] and ligne.strip():
            sections[courant][-1]["texte"] += " " + ligne.strip()
            sections[courant][-1]["brut"] += "\n" + ligne
    return sections


def delegations() -> dict:
    en_file = [{"nom": p.name} for p in sorted(FILE_DELEGATIONS.glob("*.md"))]
    en_cours = [{"nom": p.name} for p in sorted(FILE_DELEGATIONS.glob("*.lance")) if not p.with_suffix(".resultat").exists()]
    fichiers = list(FILE_DELEGATIONS.glob("*.resultat")) + list((FILE_DELEGATIONS / "archives").glob("*.resultat"))
    resultats = []
    for p in sorted(fichiers, key=lambda x: x.stat().st_mtime, reverse=True)[:10]:
        brut = p.read_text(encoding="utf-8-sig")
        try:
            data = json.loads(brut)
            if not isinstance(data, dict):
                data = {}
        except ValueError:
            data = dict(re.findall(r"(?m)^\s*([\w_]+)\s*[:=]\s*(.*?)\s*$", brut))
        resultats.append({"nom": p.name, "executant": data.get("executant", data.get("exécutant")), "code": data.get("code", data.get("code_retour")), "duree": data.get("duree", data.get("durée")), "brut": brut})
    try:
        journal = JOURNAL_DEMANDES.read_text(encoding="utf-8").splitlines()[-20:]
    except FileNotFoundError:
        journal = []
    return {"en_file": en_file, "en_cours": en_cours, "resultats": resultats, "journal": journal}


def verrous() -> dict:
    return {"delegation": BLOCAGE_DELEGATION.exists(), "opencode": BLOCAGE_OPENCODE.exists(), "veille": STOP_VEILLE.exists()}


def securite() -> dict:
    try:
        contenu = json.loads(DETECTEUR.read_text(encoding="utf-8-sig"))
        date = datetime.fromtimestamp(DETECTEUR.stat().st_mtime).astimezone().isoformat(timespec="seconds")
    except FileNotFoundError:
        return {"contenu": None, "date": None}
    return {"contenu": contenu, "date": date}


class Gestionnaire(BaseHTTPRequestHandler):
    def repondre(self, code: int, type_contenu: str, corps: bytes) -> None:
        self.send_response(code)
        self.send_header("Content-Type", type_contenu)
        self.send_header("Content-Length", str(len(corps)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corps)

    def hote_local(self) -> bool:
        return urlsplit("//" + self.headers.get("Host", "")).hostname in ("127.0.0.1", "localhost")

    def origine_admise(self) -> bool:
        origine = self.headers.get("Origin")
        if origine is None:
            return True
        return urlsplit(origine).netloc in (self.headers.get("Host"), self.headers.get("X-Forwarded-Host"))

    def do_GET(self) -> None:
        if not self.hote_local():
            self.repondre(403, "text/plain; charset=utf-8", b"refuse")
            return
        chemin = self.path.split("?", 1)[0]
        if chemin == "/":
            self.repondre(200, "text/html; charset=utf-8", PAGE.read_bytes())
        elif chemin in ("/nuit", "/nuit/"):
            self.repondre(200, "text/html; charset=utf-8", PAGE_NUIT.read_bytes())
        elif chemin in ("/chronologie", "/chronologie/"):
            self.repondre(200, "text/html; charset=utf-8", PAGE_CHRONO.read_bytes())
        elif chemin in ("/api/roadmap", "/api/delegations", "/api/verrous", "/api/securite", "/api/agents", "/api/ram", "/api/maintenance"):
            try:
                fonctions = {"/api/roadmap": roadmap, "/api/delegations": delegations, "/api/verrous": verrous, "/api/securite": securite,
                             "/api/agents": agents, "/api/ram": ram, "/api/maintenance": maintenance}
                corps = json.dumps(fonctions[chemin](), ensure_ascii=False).encode("utf-8")
                self.repondre(200, "application/json; charset=utf-8", corps)
            except Exception as erreur:
                self.repondre(503, "application/json; charset=utf-8", json.dumps({"erreur": type(erreur).__name__}).encode("utf-8"))
        elif chemin == "/api/chronologie":
            try:
                self.repondre(200, "application/json; charset=utf-8", json.dumps(chronologie(), ensure_ascii=False).encode("utf-8"))
            except Exception as erreur:
                corps = json.dumps({"erreur": type(erreur).__name__}).encode("utf-8")
                self.repondre(503, "application/json; charset=utf-8", corps)
        elif chemin == "/api/nuit":
            try:
                self.repondre(200, "application/json; charset=utf-8", json.dumps(nuit(), ensure_ascii=False).encode("utf-8"))
            except Exception as erreur:
                corps = json.dumps({"erreur": type(erreur).__name__}).encode("utf-8")
                self.repondre(503, "application/json; charset=utf-8", corps)
        elif chemin == "/api/quotas":
            try:
                corps = json.dumps(donnees(), ensure_ascii=False).encode("utf-8")
                self.repondre(200, "application/json; charset=utf-8", corps)
            except Exception as erreur:
                corps = json.dumps({"erreur": type(erreur).__name__}).encode("utf-8")
                self.repondre(503, "application/json; charset=utf-8", corps)
        else:
            self.repondre(404, "text/plain; charset=utf-8", b"introuvable")

    def do_POST(self) -> None:
        if not (self.hote_local() and self.origine_admise()):
            self.repondre(403, "text/plain; charset=utf-8", b"refuse")
            return
        chemin = self.path.split("?", 1)[0]
        if chemin != "/api/correction":
            self.repondre(404, "text/plain; charset=utf-8", b"introuvable")
            return
        try:
            taille = int(self.headers.get("Content-Length", "0"))
            if not 0 < taille <= 2000:
                raise ValueError("taille")
            donnees_recues = json.loads(self.rfile.read(taille).decode("utf-8"))
            ligne = {"date": datetime.now().astimezone().isoformat(timespec="seconds"), "statut": "en_attente",
                     "alerte_date": str(donnees_recues.get("date", ""))[:40], "categorie": str(donnees_recues.get("categorie", ""))[:60],
                     "texte": str(donnees_recues.get("texte", ""))[:160]}
            DEMANDES_CORRECTION.parent.mkdir(parents=True, exist_ok=True)
            with open(DEMANDES_CORRECTION, "a", encoding="utf-8") as f:
                f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
            self.repondre(200, "application/json; charset=utf-8", b'{"ok": true}')
        except Exception as erreur:
            self.repondre(400, "application/json; charset=utf-8", json.dumps({"erreur": type(erreur).__name__}).encode("utf-8"))

    def log_message(self, *args) -> None:
        pass


def configurer_racine(racine: Path) -> None:
    global ROADMAP, FILE_DELEGATIONS, DETECTEUR, STOP_VEILLE
    global NUIT_NOTES, JOURNAL_SESSION, LANCEMENT, REGISTRE_AGENTS, DOSSIER_MAINTENANCE
    racine = racine.resolve()
    DOSSIER_MAINTENANCE = racine / "_contexte" / "maintenance"
    REGISTRE_AGENTS = racine / "_contexte" / "agents" / "registre.json"
    ROADMAP = racine / "roadmap_dynamique.md"
    FILE_DELEGATIONS = racine / "_codex" / "file"
    DETECTEUR = racine / "_codex" / "runs" / "detecteur_securite.json"
    STOP_VEILLE = racine / "scripts" / "STOP_VEILLE"
    NUIT_NOTES = racine / "_contexte" / "nuit" / "notes.jsonl"
    JOURNAL_SESSION = racine / "_contexte" / "journal_session.md"
    LANCEMENT = racine / "_contexte" / "nuit" / "lancement.json"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument("--racine", type=Path, default=RACINE)
    args = parser.parse_args()
    configurer_racine(args.racine)
    ThreadingHTTPServer(("127.0.0.1", args.port), Gestionnaire).serve_forever()


if __name__ == "__main__":
    main()
