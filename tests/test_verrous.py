from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verrous.py"


def appel(monkeypatch, tmp_path, *args):
    monkeypatch.setenv("VERROUS_HOME", str(tmp_path))
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=True).stdout


@pytest.mark.parametrize("cible,chemin", [("codex", ".codex/delegation_bloquee.flag"), ("veille", "scripts/STOP_VEILLE")])
def test_verrous(monkeypatch, tmp_path, cible, chemin):
    flag = tmp_path / chemin
    assert f"{cible} : leve" in appel(monkeypatch, tmp_path, "etat")
    appel(monkeypatch, tmp_path, "poser", cible)
    contenu = flag.read_text(encoding="utf-8")
    assert "pose par verrous.py" in contenu
    appel(monkeypatch, tmp_path, "poser", cible)
    assert flag.read_text(encoding="utf-8") == contenu
    assert f"{cible} : pose" in appel(monkeypatch, tmp_path, "etat")
    appel(monkeypatch, tmp_path, "lever", cible)
    appel(monkeypatch, tmp_path, "lever", cible)
    assert not flag.exists()
    assert f"{cible} : leve" in appel(monkeypatch, tmp_path, "etat")
