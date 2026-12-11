import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import releve_quotas


def test_arret_veille(monkeypatch, tmp_path, capsys):
    verrou = tmp_path / "STOP_VEILLE"
    monkeypatch.setattr(releve_quotas, "VERROU", verrou)
    monkeypatch.setattr(releve_quotas.veille_limite, "charger_regles", lambda: ({}, 100, False))
    appels = []
    monkeypatch.setattr(releve_quotas, "releve", lambda: appels.append(1) or {"services": {}})
    monkeypatch.setattr(releve_quotas.time, "sleep", lambda _: verrou.touch())
    releve_quotas.veille()
    assert appels == [1]
    assert "STOP_VEILLE" in capsys.readouterr().out


def test_arret_politique(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(releve_quotas, "VERROU", tmp_path / "STOP_VEILLE")
    etats = iter([False, True])
    monkeypatch.setattr(releve_quotas.veille_limite, "charger_regles", lambda: ({}, 100, next(etats)))
    appels = []
    monkeypatch.setattr(releve_quotas, "releve", lambda: appels.append(1) or {"services": {}})
    monkeypatch.setattr(releve_quotas.time, "sleep", lambda _: None)
    releve_quotas.veille()
    assert appels == [1]
    assert "veille_bloquee" in capsys.readouterr().out
