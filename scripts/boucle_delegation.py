import argparse
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
CODEX = KIT / "_codex"
FILE = CODEX / "file"
WT = CODEX / "wt"
RUNS = CODEX / "runs"
LANCEURS = {"codex": CODEX / "run_codex.ps1", "opencode": CODEX / "run_opencode.ps1"}
CODES = {0: "OK", 3: "BLOQUE (flag)", 4: "VERROU", 5: "QUOTA"}
FLAGS = {"codex": Path.home() / ".codex" / "delegation_bloquee.flag",
         "opencode": Path.home() / ".codex" / "opencode_bloque.flag"}


def entete(texte):
    meta = {}
    for ligne in texte.splitlines()[:6]:
        m = re.match(r"^(executant|ecrit|sandbox)\s*:\s*(\S+)", ligne.strip(), re.I)
        if m:
            meta[m.group(1).lower()] = m.group(2).lower()
    return meta


def git(*args, cwd=KIT):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def preparer_racine(nom, ecrit):
    if not ecrit:
        return KIT
    dossier = WT / nom
    if not dossier.exists():
        base = "roadmap-auto" if git("rev-parse", "--verify", "-q", "roadmap-auto").returncode == 0 else "HEAD"
        r = git("worktree", "add", str(dossier), "-b", f"auto/{nom}", base)
        if r.returncode != 0:
            raise RuntimeError(r.stderr.strip()[:300])
    return dossier


def dernier_rapport(nom, depuis, racine=KIT):
    candidats = [d for base in {RUNS, Path(racine) / "_codex" / "runs"} for d in base.glob(f"*_{nom}_*") if d.is_dir() and d.stat().st_mtime >= depuis]
    if not candidats:
        return None
    rapport = max(candidats, key=lambda d: d.stat().st_mtime) / "rapport.md"
    return rapport if rapport.exists() else None


def traiter(brief):
    nom = brief.stem
    meta = entete(brief.read_text(encoding="utf-8"))
    executant = meta.get("executant", "opencode")
    ecrit = meta.get("ecrit", "non") == "oui"
    if FLAGS[executant].exists():
        return f"# {nom}\n{executant} bloque par {FLAGS[executant].name} : brief laisse en file"
    debut = time.time()
    lignes = [f"# {nom}", f"executant={executant} ecrit={'oui' if ecrit else 'non'} debut={datetime.now():%H:%M}"]
    try:
        racine = preparer_racine(nom, ecrit)
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(LANCEURS[executant]),
               "-Brief", str(brief), "-Name", nom, "-Root", str(racine)]
        if executant == "codex":
            cmd += ["-Sandbox", meta.get("sandbox", "workspace-write" if ecrit else "read-only")]
        r = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3600)
        code = r.returncode
        lignes.append(f"code={code} {CODES.get(code, 'ECHEC')} duree={int(time.time() - debut)}s")
        rapport = dernier_rapport(nom, debut, racine)
        lignes.append(f"rapport={rapport}" if rapport else "rapport=absent ; fin de sortie : " + r.stdout.strip()[-400:])
        if ecrit:
            stat = git("status", "--porcelain", "-uall", cwd=racine).stdout
            fichiers = [l[3:].strip().strip('"') for l in stat.splitlines() if l[3:].strip() and ".pytest_cache" not in l]
            if fichiers:
                git("add", "--", *fichiers, cwd=racine)
                c = git("commit", "-q", "-m", f"auto({nom}): travail delegue ({executant}), a relire", cwd=racine)
                lignes.append(f"commit auto/{nom} : {'ok' if c.returncode == 0 else 'ECHEC ' + c.stderr.strip()[:200]}")
            lignes.append("fichiers modifies :\n" + ("\n".join(fichiers) or "(aucun)"))
    except Exception as e:
        lignes.append(f"code=-1 ERREUR {e}")
    brief.rename(brief.with_suffix(".lance"))
    (FILE / f"{nom}.resultat").write_text("\n".join(lignes) + "\n", encoding="utf-8")
    return "\n".join(lignes)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description="Distribue les briefs de _codex/file/ a Codex et OpenCode, sans tokens Claude.")
    p.add_argument("--paralleles", type=int, default=2)
    a = p.parse_args()
    FILE.mkdir(parents=True, exist_ok=True)
    briefs = sorted(FILE.glob("*.md"))
    if not briefs:
        print("file vide")
        return 0
    codex = [b for b in briefs if entete(b.read_text(encoding="utf-8")).get("executant") == "codex"]
    autres = [b for b in briefs if b not in codex]
    with ThreadPoolExecutor(max_workers=max(1, a.paralleles)) as pool:
        futurs = [pool.submit(lambda lot: [traiter(b) for b in lot], codex)] if codex else []
        futurs += [pool.submit(traiter, b) for b in autres]
        sorties = []
        for f in futurs:
            res = f.result()
            sorties.extend(res if isinstance(res, list) else [res])
    print("\n\n".join(sorties))
    return 0


if __name__ == "__main__":
    sys.exit(main())
