import argparse
import json
import os
import sqlite3
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agents

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "_contexte" / "maintenance"
STOP = RACINE / "scripts" / "STOP_MAINTENANCE"
BASE_ORGUIA = Path(r"D:\ServOMorph\OrguIA\data\orguia.db")
QUOTAS = Path.home() / ".codex" / "quotas_etat.json"
SEUIL_QUOTA = 70
PERIME_MIN = 20
BUDGET_S = 1800
HEURE_TOUR = 6
PROPRE = "vibeobs"
EXCLUS = {"atlas": ["data"]}
ID_ORCHESTRATEUR = "maintenance"


def chemins(dossier: Path = None) -> dict:
    d = dossier or DOSSIER
    return {"etat": d / "etat.json", "verrou": d / "orchestrateur.lock", "rapports": d / "rapports"}


def aujourdhui() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def projets(base: Path = None) -> list:
    uri = f"file:{(base or BASE_ORGUIA).as_posix()}?mode=ro"
    c = sqlite3.connect(uri, uri=True)
    try:
        lignes = c.execute("SELECT slug, nom, chemin FROM projet WHERE favori = 1 ORDER BY priorite").fetchall()
    finally:
        c.close()
    return [{"slug": s, "nom": n, "chemin": ch} for s, n, ch in lignes]


def charger_etat(chemin: Path) -> dict:
    if chemin.exists():
        return json.loads(chemin.read_text(encoding="utf-8"))
    return {"projets": {}, "tour_fini": None}


def sauver_etat(etat: dict, chemin: Path) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    tmp = chemin.with_suffix(".tmp")
    tmp.write_text(json.dumps(etat, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, chemin)


def pid_vivant(pid: int) -> bool:
    sortie = subprocess.run(["tasklist", "/fi", f"PID eq {pid}", "/fo", "csv", "/nh"],
                            capture_output=True, text=True, errors="replace").stdout
    return f'"{pid}"' in sortie


def prendre_verrou(chemin: Path) -> bool:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(2):
        try:
            fd = os.open(chemin, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            return True
        except FileExistsError:
            try:
                pid = int(chemin.read_text().strip() or 0)
            except (OSError, ValueError):
                pid = 0
            if pid and pid != os.getpid() and pid_vivant(pid):
                return False
            chemin.unlink(missing_ok=True)
    return False


def quota_ok(chemin: Path = None, instant: datetime = None) -> tuple:
    chemin = chemin or QUOTAS
    if not chemin.exists():
        return False, "relevé des quotas absent"
    donnees = json.loads(chemin.read_text(encoding="utf-8"))
    releve = datetime.fromisoformat(donnees["releve"])
    instant = instant or datetime.now().astimezone()
    if instant - releve > timedelta(minutes=PERIME_MIN):
        return False, f"relevé périmé ({donnees['releve']})"
    mesures = donnees["services"]["claude"]["mesures"]
    for cle in ("5h", "semaine"):
        pourcent = mesures.get(cle, {}).get("pourcent")
        if pourcent is None:
            return False, f"mesure Claude {cle} absente"
        if pourcent >= SEUIL_QUOTA:
            return False, f"quota Claude {cle} à {pourcent} %"
    return True, ""


def git(dossier: Path, *args) -> str:
    r = subprocess.run(["git", "-C", str(dossier), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.stdout.strip() if r.returncode == 0 else ""


def lignes(chemin: Path) -> int:
    return len(chemin.read_text(encoding="utf-8", errors="replace").splitlines()) if chemin.exists() else 0


def controles(dossier: Path, exclus: list = ()) -> list:
    constats = []
    if not (dossier / ".git").exists():
        return ["pas de dépôt git"]
    pathspec = ["--", "."] + [f":!{e}" for e in exclus]
    modifies = [l for l in git(dossier, "status", "--porcelain", *pathspec).splitlines() if l.strip()]
    if modifies:
        constats.append(f"{len(modifies)} fichier(s) non commité(s) malgré le /close")
    date = git(dossier, "log", "-1", "--format=%ct")
    if date and (time.time() - int(date)) > 30 * 86400:
        constats.append("aucun commit depuis plus de 30 jours")
    if lignes(dossier / "_contexte" / "journal_session.md"):
        constats.append("journal de session non intégré (/close incomplet)")
    if lignes(dossier / "tests_manuels.md"):
        constats.append("tests manuels en attente dans tests_manuels.md")
    if lignes(dossier / "roadmap_dynamique.md") > 150:
        constats.append("roadmap_dynamique.md dépasse 150 lignes")
    if lignes(dossier / "_contexte" / "signals.md") > 200:
        constats.append("signals.md dépasse 200 lignes")
    if not (dossier / ".claude" / "commands" / "maintenance.md").exists():
        constats.append("aucune commande /maintenance dans le projet")
    return constats


def consigne(projet: dict, constats: list, exclus: list) -> str:
    interdits = ", ".join(exclus) if exclus else "aucun"
    liste = "\n".join(f"- {c}" for c in constats)
    return (f"Session de maintenance en lecture seule sur le projet {projet['nom']}. "
            "N'écris, ne modifie et ne lance rien. Ne lis aucun .env ni secret. "
            f"Dossiers interdits (ne pas lire ni lister) : {interdits}.\n"
            f"Constats des contrôles automatiques :\n{liste}\n"
            "Vérifie chaque constat dans les fichiers, puis classe-le : à corriger (lot proposé), "
            "décision de l'utilisateur, ou sans suite. Réponds en français, 40 lignes au plus.")


def analyser(projet: dict, constats: list, exclus: list, budget: int = BUDGET_S) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
    commande = ["claude", "-p", consigne(projet, constats, exclus), "--model", "sonnet",
                "--allowedTools", "Read,Grep,Glob", "--disallowedTools", "Bash,Edit,Write,NotebookEdit"]
    try:
        r = subprocess.run(commande, cwd=projet["chemin"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=budget, env=env)
    except subprocess.TimeoutExpired:
        return f"ANALYSE INTERROMPUE : budget de {budget // 60} min dépassé"
    except OSError as e:
        return f"ANALYSE IMPOSSIBLE : {e}"
    return r.stdout.strip() or f"ANALYSE VIDE (code {r.returncode}) {r.stderr.strip()[:300]}"


def inscrire(ident: str, nom: str, parent: str, objectif: str, critere: str, dossier: str) -> None:
    registre = agents.charger()
    try:
        agents.trouver(registre, ident)
        agents.changer_etat(registre, ident, "en_cours")
    except KeyError:
        agents.lancer(registre, ident, nom, "session" if parent else "sous-agent", parent, objectif,
                      critere, dossier, relance_h=24 if not parent else 1)
    agents.sauver(registre)


def clore(ident: str, statut: str, bilan: str, note: str = "") -> None:
    registre = agents.charger()
    try:
        agents.changer_etat(registre, ident, statut, note=note, bilan=bilan)
        agents.sauver(registre)
    except KeyError:
        pass


def passer(projet: dict, rapports: Path, analyse=analyser) -> dict:
    exclus = EXCLUS.get(projet["slug"], [])
    dossier = Path(projet["chemin"])
    if not dossier.exists():
        constats, texte = ["dossier introuvable"], ""
    else:
        constats = controles(dossier, exclus)
        texte = ""
        if constats and constats != ["pas de dépôt git"]:
            ident = f"maint_{projet['slug']}_{aujourdhui()}"
            inscrire(ident, f"Maintenance {projet['nom']}", ID_ORCHESTRATEUR,
                     "analyser les constats des contrôles", "rapport écrit", str(dossier))
            texte = analyse(projet, constats, exclus)
    rapports.mkdir(parents=True, exist_ok=True)
    rapport = rapports / f"{aujourdhui()}_{projet['slug']}.md"
    corps = [f"# Maintenance {projet['nom']} — {datetime.now():%Y-%m-%d %H:%M}", "", "## Constats"]
    corps += [f"- {c}" for c in constats] or ["- aucun"]
    if texte:
        corps += ["", "## Analyse", texte]
    rapport.write_text("\n".join(corps) + "\n", encoding="utf-8")
    if texte:
        clore(f"maint_{projet['slug']}_{aujourdhui()}", "termine", str(rapport))
    return {"date": aujourdhui(), "statut": "fait", "constats": len(constats), "rapport": str(rapport)}


def attendre(secondes: int) -> bool:
    fin = time.time() + secondes
    while time.time() < fin:
        if STOP.exists():
            return False
        time.sleep(min(60, max(1, fin - time.time())))
    return True


def prochain_tour(instant: datetime = None) -> int:
    instant = instant or datetime.now()
    cible = (instant + timedelta(days=1)).replace(hour=HEURE_TOUR, minute=0, second=0, microsecond=0)
    return int((cible - instant).total_seconds())


def cycle(dossier: Path = None, base: Path = None, analyse=analyser) -> int:
    c = chemins(dossier)
    if STOP.exists():
        print("ARRET : STOP_MAINTENANCE posé", flush=True)
        return 0
    if not prendre_verrou(c["verrou"]):
        print("DEJA EN COURS : un orchestrateur tient le verrou", flush=True)
        return 1
    try:
        inscrire(ID_ORCHESTRATEUR, "Orchestrateur de maintenance", "", "un tour par jour des favoris OrguIA",
                 "rapport par projet", str(RACINE))
        etat = charger_etat(c["etat"])
        if etat.get("tour_fini") == aujourdhui():
            print(f"SOMMEIL jusqu'au prochain tour ({HEURE_TOUR} h)", flush=True)
            if not attendre(prochain_tour()):
                print("ARRET : STOP_MAINTENANCE posé", flush=True)
                return 0
        for projet in projets(base):
            suivi = etat["projets"].get(projet["slug"], {})
            if suivi.get("date") == aujourdhui() and suivi.get("statut") in ("fait", "saute"):
                continue
            if projet["slug"] != PROPRE and suivi.get("feu_vert") != aujourdhui():
                print(f"PROJET_PRET {projet['slug']} {projet['chemin']}", flush=True)
                return 3
            while True:
                ok, raison = quota_ok()
                if ok:
                    break
                print(f"QUOTA SUSPENDU : {raison}", flush=True)
                if not attendre(600):
                    print("ARRET : STOP_MAINTENANCE posé", flush=True)
                    return 0
            if STOP.exists():
                print("ARRET : STOP_MAINTENANCE posé", flush=True)
                return 0
            etat["projets"][projet["slug"]] = {**suivi, **passer(projet, c["rapports"], analyse)}
            sauver_etat(etat, c["etat"])
            print(f"PROJET FAIT {projet['slug']} : {etat['projets'][projet['slug']]['rapport']}", flush=True)
        etat["tour_fini"] = aujourdhui()
        sauver_etat(etat, c["etat"])
        faits = [f"{s} ({v['statut']}, {v.get('constats', 0)} constat(s))" for s, v in etat["projets"].items()
                 if v.get("date") == aujourdhui()]
        print("TOUR FINI " + aujourdhui() + " : " + " ; ".join(faits), flush=True)
        return 0
    finally:
        c["verrou"].unlink(missing_ok=True)


def marquer(slug: str, cle: str, dossier: Path = None, note: str = "") -> None:
    c = chemins(dossier)
    etat = charger_etat(c["etat"])
    suivi = etat["projets"].setdefault(slug, {})
    if cle == "feu_vert":
        suivi["feu_vert"] = aujourdhui()
    else:
        suivi.update({"date": aujourdhui(), "statut": "saute", "note": note})
    sauver_etat(etat, c["etat"])


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    sous = p.add_subparsers(dest="action")
    sous.add_parser("cycle")
    sous.add_parser("etat")
    fv = sous.add_parser("feu_vert")
    fv.add_argument("slug")
    st = sous.add_parser("sauter")
    st.add_argument("slug")
    st.add_argument("--note", default="")
    a = p.parse_args()
    if a.action == "feu_vert":
        marquer(a.slug, "feu_vert")
    elif a.action == "sauter":
        marquer(a.slug, "sauter", note=a.note)
    elif a.action == "etat":
        print(json.dumps(charger_etat(chemins()["etat"]), ensure_ascii=False, indent=2))
    else:
        sys.exit(cycle())


if __name__ == "__main__":
    main()
