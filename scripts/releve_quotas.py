"""Releve unique des quotas Claude, Codex, OpenCode Go et Antigravity, sans appel de modele.

Usage :
  python releve_quotas.py [--json]      un releve, code de sortie 0 / 2 / 3
  python releve_quotas.py --veille      boucle, se termine au premier changement de niveau d'un service
Claude : veille_limite.lire (commande /usage). Codex : lecture en direct par `codex app-server`
(methode account/rateLimits/read). OpenCode : veille_opencode.lire. Antigravity : `agy usage`.
Ecrit ~/.codex/quotas_etat.json (releve date, niveau par service). Code de sortie : 0 tous sous les seuils,
2 au moins un seuil atteint ou bloque, 3 au moins une lecture en echec.
Veille : releve toutes les 10 min (3 min des 40 %), arret par fichier STOP_VEILLE, ou apres 3 echecs d'un service.
"""

import glob
import json
import os
import queue
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

if "--codex-json" in sys.argv:
    sys.dont_write_bytecode = True

sys.path.insert(0, str(Path(__file__).parent))
import veille_limite
import veille_opencode

SORTIE = Path.home() / ".codex" / "quotas_etat.json"
HISTORIQUE = Path.home() / ".codex" / "quotas_historique.jsonl"
REGLES = Path.home() / ".codex" / "politique_delegation.json"
DELAI_CODEX = 30
INTERVALLE = 600
INTERVALLE_PROCHE = 180
SEUIL_PROCHE = 40
SEUIL_AGY = 50
DELAI_AGY = 60
FENETRES_AGY = {"weekly": "semaine", "five_hour": "5h", "5h": "5h"}
VERROU = Path(__file__).with_name("STOP_VEILLE")


def binaire_codex() -> str:
    candidats = glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\OpenAI\Codex\bin\*\codex.exe"))
    if not candidats:
        raise FileNotFoundError("codex.exe introuvable")
    return max(candidats, key=os.path.getmtime)


def lire_codex() -> dict:
    messages = [
        {"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "releve-quotas", "version": "1"}}},
        {"method": "initialized"},
        {"id": 2, "method": "account/rateLimits/read"},
    ]
    processus = subprocess.Popen([binaire_codex(), "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                 stderr=subprocess.DEVNULL, text=True, encoding="utf-8")
    reponses = queue.Queue()

    def collecter() -> None:
        for ligne in processus.stdout:
            reponses.put(ligne)

    threading.Thread(target=collecter, daemon=True).start()
    try:
        for message in messages:
            processus.stdin.write(json.dumps(message) + "\n")
        processus.stdin.flush()
        fin = time.monotonic() + DELAI_CODEX
        while time.monotonic() < fin:
            try:
                reponse = json.loads(reponses.get(timeout=1))
            except (queue.Empty, ValueError):
                continue
            if reponse.get("id") == 2 and "result" in reponse:
                limites = reponse["result"]["rateLimits"]
                return {
                    "5h": (int(limites["primary"]["usedPercent"]), limites["primary"]["resetsAt"]),
                    "semaine": (int(limites["secondary"]["usedPercent"]), limites["secondary"]["resetsAt"]),
                }
        raise ValueError("aucune reponse account/rateLimits/read")
    finally:
        processus.kill()


def heure_unix(valeur: int) -> str:
    return datetime.fromtimestamp(valeur).strftime("%d/%m %H:%M")


def releve_claude() -> dict:
    seuils, _, _ = veille_limite.charger_regles()
    mesures = veille_limite.lire()
    return {
        "niveau": veille_limite.NIVEAUX[veille_limite.niveau(mesures, seuils)],
        "mesures": {f: {"pourcent": v, "remise_a_zero": r} for f, (v, r) in mesures.items()},
    }


def releve_codex() -> dict:
    regles = json.loads(REGLES.read_text(encoding="utf-8-sig"))
    mesures = lire_codex()
    seuils = {"5h": regles["seuil_5h"], "semaine": regles["seuil_7j"]}
    atteint = any(v >= seuils[f] for f, (v, _) in mesures.items())
    return {
        "niveau": "SEUIL" if atteint else "NORMAL",
        "mesures": {f: {"pourcent": v, "remise_a_zero": heure_unix(r)} for f, (v, r) in mesures.items()},
    }


def releve_opencode() -> dict:
    mesures = veille_opencode.lire()
    return {
        "niveau": veille_opencode.NIVEAUX[veille_opencode.niveau(mesures)],
        "mesures": {veille_opencode.NOMS[f]: {"pourcent": v, "remise_a_zero": veille_opencode.heure(r)}
                    for f, (v, _, r) in mesures.items()},
    }


def binaire_agy() -> str:
    chemin = Path(os.path.expandvars("%LOCALAPPDATA%/agy/bin/agy.exe"))
    if not chemin.is_file():
        raise FileNotFoundError("agy.exe introuvable")
    return str(chemin)


def mesures_agy(reponse: dict) -> dict:
    if reponse.get("status") != "SUCCESS":
        raise ValueError(f"agy usage : statut {reponse.get('status')}")
    groupes = reponse["command"]["data"]["groups"]
    mesures = {}
    for groupe in groupes:
        for seau in groupe["buckets"]:
            nom = FENETRES_AGY.get(seau["window"], seau["window"])
            if len(groupes) > 1:
                nom = f"{nom} {groupe['name']}"
            remise = datetime.fromisoformat(seau["reset_time"].replace("Z", "+00:00")).astimezone()
            mesures[nom] = (int((1 - seau["remaining_fraction"]) * 100 + 0.5), remise.strftime("%d/%m %H:%M"))
    if not mesures:
        raise ValueError("agy usage : aucune limite lue")
    return mesures


def lire_agy() -> dict:
    binaire = binaire_agy()
    resultat = subprocess.run([binaire, "usage", "--output-format", "json"], capture_output=True, text=True,
                              encoding="utf-8", timeout=DELAI_AGY, stdin=subprocess.DEVNULL,
                              cwd=str(Path(binaire).parent))
    if resultat.returncode != 0:
        raise RuntimeError(f"agy usage : code {resultat.returncode} {resultat.stderr.strip()[-200:]}")
    return mesures_agy(json.loads(resultat.stdout))


def releve_agy() -> dict:
    mesures = lire_agy()
    pire = max(v for v, _ in mesures.values())
    return {
        "niveau": "BLOQUE" if pire >= 100 else "SEUIL" if pire >= SEUIL_AGY else "NORMAL",
        "mesures": {f: {"pourcent": v, "remise_a_zero": r} for f, (v, r) in mesures.items()},
    }


def noter_changements(etat: dict) -> None:
    try:
        avant = json.loads(SORTIE.read_text(encoding="utf-8"))["services"]
    except (OSError, ValueError, KeyError):
        return
    lignes = []
    for nom, service in etat["services"].items():
        ancien = avant.get(nom, {}).get("niveau")
        if service["niveau"] != "ECHEC" and ancien not in (None, "ECHEC") and service["niveau"] != ancien:
            mesures = {f: m["pourcent"] for f, m in service.get("mesures", {}).items()}
            lignes.append(json.dumps({"date": etat["releve"], "service": nom, "de": ancien,
                                      "vers": service["niveau"], "pourcent": mesures}, ensure_ascii=False))
    if lignes:
        with open(HISTORIQUE, "a", encoding="utf-8") as fichier:
            fichier.write("\n".join(lignes) + "\n")


def releve() -> dict:
    services = {"claude": releve_claude, "codex": releve_codex, "opencode": releve_opencode,
                "agy": releve_agy}
    etat = {"releve": datetime.now().astimezone().isoformat(timespec="seconds"), "services": {}}
    for nom, lecture in services.items():
        try:
            etat["services"][nom] = lecture()
        except Exception as erreur:
            etat["services"][nom] = {"niveau": "ECHEC", "erreur": f"{type(erreur).__name__} {erreur}"}
    noter_changements(etat)
    SORTIE.write_text(json.dumps(etat, ensure_ascii=False, indent=2), encoding="utf-8")
    return etat


def ligne(nom: str, service: dict) -> str:
    if service["niveau"] == "ECHEC":
        return f"{nom} ECHEC : {service['erreur']}"
    detail = " | ".join(f"{f} {m['pourcent']}% (remise a zero {m['remise_a_zero']})"
                        for f, m in service["mesures"].items())
    return f"{nom} {service['niveau']} : {detail}"


def prochain_delai(etat: dict) -> int:
    proche = any(m["pourcent"] >= SEUIL_PROCHE for s in etat["services"].values() if s["niveau"] != "ECHEC"
                 for m in s["mesures"].values())
    return INTERVALLE_PROCHE if proche else INTERVALLE


def veille() -> None:
    base = None
    echecs = {}
    while not VERROU.exists():
        try:
            _, _, bloquee = veille_limite.charger_regles()
        except veille_limite.ReglesInvalides as erreur:
            print(f"ARRETER : regles illisibles ({erreur})", flush=True)
            return
        if bloquee:
            print("VEILLE ARRETEE : veille_bloquee dans les regles", flush=True)
            return
        etat = releve()
        niveaux = {n: s["niveau"] for n, s in etat["services"].items()}
        for nom, niveau in niveaux.items():
            echecs[nom] = echecs.get(nom, 0) + 1 if niveau == "ECHEC" else 0
        if base is None:
            base = {n: v for n, v in niveaux.items() if v != "ECHEC"}
            print("VEILLE DEMARREE : " + " | ".join(ligne(n, s) for n, s in etat["services"].items()), flush=True)
        else:
            for nom, niveau in niveaux.items():
                if niveau != "ECHEC" and niveau != base.get(nom):
                    print(f"CHANGEMENT {nom} {base.get(nom, 'inconnu')} -> {niveau} : "
                          f"{ligne(nom, etat['services'][nom])}", flush=True)
                    return
        perdus = [n for n, c in echecs.items() if c >= 3]
        if perdus:
            print("VEILLE EN ECHEC : " + " | ".join(ligne(n, etat["services"][n]) for n in perdus), flush=True)
            return
        time.sleep(prochain_delai(etat))
    print("VEILLE ARRETEE : fichier STOP_VEILLE present", flush=True)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    if "--veille" in sys.argv:
        veille()
        return
    etat = releve()
    if "--json" in sys.argv:
        print(json.dumps(etat, ensure_ascii=False, indent=2))
    else:
        print(f"Releve du {etat['releve']}")
        for nom, service in etat["services"].items():
            print(ligne(nom, service))
    niveaux = {s["niveau"] for s in etat["services"].values()}
    if "ECHEC" in niveaux:
        sys.exit(3)
    sys.exit(0 if niveaux <= {"NORMAL"} else 2)


if __name__ == "__main__":
    if "--codex-json" in sys.argv:
        try:
            mesures = lire_codex()
            print(json.dumps({"p5h": mesures["5h"][0], "p7j": mesures["semaine"][0], "source": "direct"}))
        except Exception:
            sys.exit(1)
        sys.exit(0)
    main()
