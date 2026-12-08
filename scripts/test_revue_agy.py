import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

import revue_agy

JOUR = datetime(2026, 12, 20, 9, 0)


class Revue(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.etat = Path(dossier.name) / "etat.json"
        self.rapports = Path(dossier.name) / "rapports"
        self.remplacer("ETAT", self.etat)
        self.remplacer("RAPPORTS", self.rapports)
        self.remplacer("git", mock.Mock(return_value="abcdef1234\n"))
        self.quota = mock.Mock(return_value={"niveau": "NORMAL"})
        correctif = mock.patch.object(revue_agy.releve_quotas, "releve_agy", self.quota)
        correctif.start()
        self.addCleanup(correctif.stop)
        self.demander = mock.Mock(return_value="aucun")
        self.remplacer("demander", self.demander)
        self.remplacer("fichiers_modifies", mock.Mock(return_value=["run_ui.py"]))

    def remplacer(self, nom, valeur):
        correctif = mock.patch.object(revue_agy, nom, valeur)
        correctif.start()
        self.addCleanup(correctif.stop)

    def test_pas_due_sans_appel(self):
        self.etat.write_text(json.dumps({"date": "2026-12-15T09:00:00", "commit": "a"}), encoding="utf-8")
        self.assertIn("pas due (prochaine le 22/12)", revue_agy.revue(maintenant=JOUR))
        self.quota.assert_not_called()
        self.demander.assert_not_called()

    def test_quota_non_normal_reporte(self):
        self.quota.return_value = {"niveau": "BLOQUE"}
        self.assertIn("reportee", revue_agy.revue(maintenant=JOUR))
        self.demander.assert_not_called()
        self.assertFalse(self.etat.exists())

    def test_revue_ecrit_rapport_et_etat(self):
        self.assertIn("faite sur 1", revue_agy.revue(maintenant=JOUR))
        self.assertIn("aucun", (self.rapports / "2026-12-20.md").read_text(encoding="utf-8"))
        self.assertEqual(revue_agy.lire_etat()["commit"], "abcdef1234")

    def test_echec_ne_marque_pas_la_semaine(self):
        self.demander.side_effect = RuntimeError("quota")
        with self.assertRaises(RuntimeError):
            revue_agy.revue(maintenant=JOUR)
        self.assertFalse(self.etat.exists())

    def test_selection_des_fichiers(self):
        for chemin in ("scripts/a.py", "ui/index.html", "run_ui.py"):
            self.assertTrue(revue_agy.a_relire(chemin), chemin)
        for chemin in (".env", "_contexte/signals.md", "discord_com/config_bot_discord.json", "templates/x.py"):
            self.assertFalse(revue_agy.a_relire(chemin), chemin)


if __name__ == "__main__":
    unittest.main()
