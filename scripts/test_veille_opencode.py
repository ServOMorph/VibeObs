import json
import tempfile
import unittest
import urllib.error
from pathlib import Path

import veille_opencode as veille


def corps(rolling=10, weekly=20, monthly=30, statut="ok"):
    return {"usage": {
        nom: {"status": statut, "percent": valeur, "resetsAt": "2026-12-07T00:00:00Z"}
        for nom, valeur in (("rolling", rolling), ("weekly", weekly), ("monthly", monthly))}}


class VeilleOpenCodeTest(unittest.TestCase):
    def test_niveau_sous_les_seuils(self):
        self.assertEqual(veille.niveau(veille.analyser(corps(79, 49, 49))), 0)

    def test_niveau_seuil_par_fenetre(self):
        for valeurs in ((80, 0, 0), (0, 50, 0), (0, 0, 50)):
            self.assertEqual(veille.niveau(veille.analyser(corps(*valeurs))), 1)

    def test_niveau_bloque(self):
        self.assertEqual(veille.niveau(veille.analyser(corps(statut="rate-limited"))), 2)

    def test_resume(self):
        texte = veille.resume(veille.analyser(corps()))
        self.assertIn("5h 10%", texte)
        self.assertIn("mois 30%", texte)

    def test_cle_lue_dans_le_fichier(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "auth.json"
            chemin.write_text(json.dumps({"opencode-go": {"type": "api", "key": "fictive"}}), encoding="utf-8")
            self.assertEqual(veille.lire_cle(chemin), "fictive")

    def test_cause_sans_detail(self):
        erreur = urllib.error.HTTPError(veille.URL, 401, "secret fictif", {}, None)
        self.assertEqual(veille.cause(erreur), "HTTPError 401")
        self.assertEqual(veille.cause(ValueError("secret fictif")), "ValueError")

    def test_redirection_refusee(self):
        self.assertIsNone(veille.SansRedirection().redirect_request())


if __name__ == "__main__":
    unittest.main()
