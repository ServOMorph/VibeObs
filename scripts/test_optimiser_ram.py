import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import optimiser_ram as o


class TestOptimiserRam(unittest.TestCase):
    def test_exclusion_par_ligne_de_commande(self):
        texte = r"C:\Python313\python.exe D:\ServOMorph\ComfyUI-Qwen\.venv\Scripts\python.exe main.py"
        self.assertTrue(o.exclu("python.exe", texte, o.EXCLUS_CHEMIN))

    def test_exclusion_vertia(self):
        self.assertTrue(o.exclu("python.exe", r"D:\ServOMorph\VertIA_v3\run.py", o.EXCLUS_CHEMIN))

    def test_processus_protege(self):
        self.assertTrue(o.exclu("explorer.exe", "", o.EXCLUS_CHEMIN))

    def test_processus_ordinaire(self):
        self.assertFalse(o.exclu("Code.exe", r"C:\Code\Code.exe", o.EXCLUS_CHEMIN))

    def test_resume_annule(self):
        self.assertIn("ANNULEE", o.resume({"erreur": "x"}))

    def test_resume(self):
        r = {"avant_mo": 100, "apres_mo": 300, "gain_mo": 200, "vides": 2, "echecs": 0,
             "exclus": ["python.exe (90 Mo)"], "details": [("a.exe", 1, 500, 10)], "simulation": False}
        s = o.resume(r)
        self.assertIn("gain +200 Mo", s)
        self.assertIn("a.exe [1] : 500 -> 10 Mo", s)
        self.assertIn("Exclus", s)

    def test_simulation_ne_vide_rien(self):
        r = o.optimiser(min_mo=100000, simulation=True)
        self.assertEqual(r["vides"], 0)


if __name__ == "__main__":
    unittest.main()
