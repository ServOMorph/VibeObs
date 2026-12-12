import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import agents
import run_ui


class TestRegistre(unittest.TestCase):
    def setUp(self):
        self.registre = {"agents": []}

    def test_lancer_et_parent(self):
        agents.lancer(self.registre, "a", "A", "session", "", "obj", "fin")
        b = agents.lancer(self.registre, "b", "B", "codex", "a", "obj", "fin")
        self.assertEqual(b["parent"], "a")
        self.assertEqual(b["statut"], "en_cours")

    def test_refus_doublon_type_parent(self):
        agents.lancer(self.registre, "a", "A", "session", "", "obj", "fin")
        with self.assertRaises(ValueError):
            agents.lancer(self.registre, "a", "A", "session", "", "obj", "fin")
        with self.assertRaises(ValueError):
            agents.lancer(self.registre, "x", "X", "robot", "", "obj", "fin")
        with self.assertRaises(KeyError):
            agents.lancer(self.registre, "y", "Y", "session", "inconnu", "obj", "fin")

    def test_a_suivre_delai_relances(self):
        a = agents.lancer(self.registre, "a", "A", "session", "", "obj", "fin", relance_h=1)
        t0 = datetime.fromisoformat(a["maj"])
        self.assertEqual(agents.a_suivre(self.registre, t0 + timedelta(minutes=30)), [])
        self.assertEqual(agents.a_suivre(self.registre, t0 + timedelta(hours=2))[0]["action"], "verifier")
        agents.noter_relance(self.registre, "a")
        agents.noter_relance(self.registre, "a")
        t1 = datetime.fromisoformat(a["maj"])
        self.assertEqual(agents.a_suivre(self.registre, t1 + timedelta(hours=2))[0]["action"], "signaler")
        agents.changer_etat(self.registre, "a", "en_cours")
        self.assertEqual(a["relances"], 0)

    def test_bloque_signale_termine_ignore(self):
        agents.lancer(self.registre, "a", "A", "session", "", "obj", "fin")
        agents.lancer(self.registre, "b", "B", "session", "", "obj", "fin")
        agents.changer_etat(self.registre, "a", "attente_utilisateur")
        agents.changer_etat(self.registre, "b", "termine", bilan="ok")
        lignes = agents.a_suivre(self.registre)
        self.assertEqual([(l["id"], l["action"]) for l in lignes], [("a", "signaler")])

    def test_sauver_charger_et_api(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "_contexte" / "agents" / "registre.json"
            agents.lancer(self.registre, "a", "A", "sous-agent", "", "obj", "fin")
            agents.sauver(self.registre, chemin)
            self.assertEqual(agents.charger(chemin)["agents"][0]["id"], "a")
            ancien = run_ui.REGISTRE_AGENTS
            try:
                run_ui.REGISTRE_AGENTS = chemin
                donnees = run_ui.agents()
                self.assertEqual(donnees["agents"][0]["type"], "sous-agent")
                json.dumps(donnees)
                run_ui.REGISTRE_AGENTS = Path(dossier) / "absent.json"
                self.assertEqual(run_ui.agents(), {"agents": []})
            finally:
                run_ui.REGISTRE_AGENTS = ancien


if __name__ == "__main__":
    unittest.main()
