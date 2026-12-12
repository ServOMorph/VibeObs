import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agents
import maintenance_continue as mc


def base_orguia(dossier: Path, lignes: list) -> Path:
    chemin = dossier / "orguia.db"
    c = sqlite3.connect(chemin)
    c.execute("CREATE TABLE projet (slug TEXT, nom TEXT, chemin TEXT, favori INT, priorite INT)")
    c.executemany("INSERT INTO projet VALUES (?,?,?,?,?)", lignes)
    c.commit()
    c.close()
    return chemin


def depot(dossier: Path) -> Path:
    dossier.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(dossier)], check=True)
    (dossier / "a.txt").write_text("x", encoding="utf-8")
    subprocess.run(["git", "-C", str(dossier), "add", "."], check=True)
    subprocess.run(["git", "-C", str(dossier), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "i"],
                   check=True)
    return dossier


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.patchs = [mock.patch.object(agents, "REGISTRE", self.tmp / "registre.json"),
                       mock.patch.object(mc, "STOP", self.tmp / "STOP_MAINTENANCE"),
                       mock.patch.object(mc, "QUOTAS", self.tmp / "quotas.json")]
        for p in self.patchs:
            p.start()
        self.quotas(10, 10)

    def tearDown(self):
        for p in self.patchs:
            p.stop()

    def quotas(self, h5, semaine, age_min=0):
        releve = (datetime.now().astimezone() - timedelta(minutes=age_min)).isoformat(timespec="seconds")
        donnees = {"releve": releve, "services": {"claude": {"mesures": {"5h": {"pourcent": h5},
                                                                          "semaine": {"pourcent": semaine}}}}}
        (self.tmp / "quotas.json").write_text(json.dumps(donnees), encoding="utf-8")

    def test_ordre_et_lecture_seule(self):
        base = base_orguia(self.tmp, [("b", "B", "/b", 1, 2), ("a", "A", "/a", 1, 1), ("c", "C", "/c", 0, 0)])
        self.assertEqual([p["slug"] for p in mc.projets(base)], ["a", "b"])

    def test_quotas(self):
        self.assertTrue(mc.quota_ok()[0])
        self.quotas(70, 10)
        self.assertIn("5h", mc.quota_ok()[1])
        self.quotas(10, 80)
        self.assertIn("semaine", mc.quota_ok()[1])
        self.quotas(10, 10, age_min=30)
        self.assertIn("périmé", mc.quota_ok()[1])
        (self.tmp / "quotas.json").unlink()
        self.assertFalse(mc.quota_ok()[0])

    def test_verrou(self):
        v = self.tmp / "m" / "orchestrateur.lock"
        self.assertTrue(mc.prendre_verrou(v))
        with mock.patch.object(mc, "pid_vivant", return_value=True), mock.patch("os.getpid", return_value=1):
            self.assertFalse(mc.prendre_verrou(v))
        with mock.patch.object(mc, "pid_vivant", return_value=False), mock.patch("os.getpid", return_value=1):
            self.assertTrue(mc.prendre_verrou(v))

    def test_controles_et_exclusion(self):
        d = depot(self.tmp / "p")
        (d / "data").mkdir()
        (d / "data" / "secret.txt").write_text("x", encoding="utf-8")
        self.assertEqual(mc.controles(d, ["data"]), ["aucune commande /maintenance dans le projet"])
        (d / "tests_manuels.md").write_text("test", encoding="utf-8")
        self.assertTrue(any("tests manuels" in c for c in mc.controles(d, ["data"])))

    def test_cycle_feu_vert_puis_tour_fini(self):
        d = depot(self.tmp / "p")
        base = base_orguia(self.tmp, [("vibeobs", "VibeObs", str(d), 1, 1), ("p", "P", str(d), 1, 2)])
        etat = self.tmp / "m"
        analyse = mock.Mock(return_value="analyse ok")
        self.assertEqual(mc.cycle(etat, base, analyse), 3)
        mc.marquer("p", "feu_vert", etat)
        self.assertEqual(mc.cycle(etat, base, analyse), 0)
        donnees = mc.charger_etat(etat / "etat.json")
        self.assertEqual(donnees["tour_fini"], mc.aujourdhui())
        self.assertTrue(Path(donnees["projets"]["p"]["rapport"]).exists())
        self.assertEqual(agents.trouver(agents.charger(), f"maint_p_{mc.aujourdhui()}")["statut"], "termine")
        self.assertFalse((etat / "orchestrateur.lock").exists())

    def test_sauter_et_stop(self):
        d = depot(self.tmp / "p")
        base = base_orguia(self.tmp, [("p", "P", str(d), 1, 1)])
        etat = self.tmp / "m"
        mc.marquer("p", "sauter", etat, note="session occupée")
        self.assertEqual(mc.cycle(etat, base, mock.Mock()), 0)
        self.assertEqual(mc.charger_etat(etat / "etat.json")["projets"]["p"]["statut"], "saute")
        (self.tmp / "STOP_MAINTENANCE").write_text("", encoding="utf-8")
        self.assertEqual(mc.cycle(etat, base, mock.Mock()), 0)

    def test_quota_suspend_sans_lancer(self):
        d = depot(self.tmp / "p")
        base = base_orguia(self.tmp, [("vibeobs", "V", str(d), 1, 1)])
        self.quotas(90, 10)
        analyse = mock.Mock()
        with mock.patch.object(mc, "attendre", return_value=False):
            self.assertEqual(mc.cycle(self.tmp / "m", base, analyse), 0)
        analyse.assert_not_called()


if __name__ == "__main__":
    unittest.main()
