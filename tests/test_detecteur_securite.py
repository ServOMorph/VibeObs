import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import detecteur_securite

CLE_FACTICE = "AKIAABCDEFGHIJKLMNOP"


def run(root, *extra):
    return detecteur_securite.main(["--root", str(root), *extra])


def track(root, rel, content):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    subprocess.run(["git", "-C", str(root), "add", "--", rel], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path, monkeypatch):
    empty = tmp_path / "gitconfig"
    empty.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    subprocess.run(["git", "init", str(tmp_path)], check=True, capture_output=True)
    return tmp_path


def test_depot_sain(repo, capsys):
    track(repo, "README.md", "contenu anodin\n")
    assert run(repo) == 0
    assert "README.md" not in capsys.readouterr().out


def test_env_local_suivi(repo, capsys):
    track(repo, ".env.local", "CLE=valeur\n")
    assert run(repo) == 1
    assert "NOM_SENSIBLE" in capsys.readouterr().out


def test_env_non_ignore(repo, capsys):
    (repo / ".env").write_text("CLE=valeur\n", encoding="utf-8")
    assert run(repo) == 1
    assert "NOM_SENSIBLE" in capsys.readouterr().out


def test_cle_akia_suivie_sans_fuite(repo, capsys):
    track(repo, "config.txt", f"token={CLE_FACTICE}\n")
    assert run(repo) == 1
    sortie = capsys.readouterr().out
    assert "CONTENU" in sortie
    assert CLE_FACTICE not in sortie


def test_hors_depot(tmp_path):
    dossier = tmp_path / "pasdepot"
    dossier.mkdir()
    assert run(dossier) == 2
