import json
import tempfile
import unittest
from unittest import mock
from pathlib import Path

import veille_limite as veille

VALIDES = {"seuil_5h_ralentir": 80, "seuil_5h_arreter": 90, "seuil_5h_reserve": 95,
           "seuil_7j_ralentir": 80, "seuil_7j_arreter": 88, "seuil_7j_reserve": 92,
           "seuil_7j_arret_total": 98, "seuil_7j_budget_jour": 9, "veille_bloquee": False}
SEUILS = {"5h": (80, 90, 95), "semaine": (80, 88, 92, 98)}


class Regles(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.chemin = Path(self.dossier.name) / "regles.json"

    def ecrire(self, claude, encodage="utf-8"):
        self.chemin.write_text(json.dumps({"seuil_5h": 50, "claude": claude}), encoding=encodage)

    def test_lecture(self):
        for encodage in ("utf-8", "utf-8-sig"):
            self.ecrire(VALIDES, encodage)
            self.assertEqual(veille.charger_regles(self.chemin), (SEUILS, 9, False))

    def test_fichier_absent(self):
        with self.assertRaises(veille.ReglesInvalides):
            veille.charger_regles(self.chemin)

    def test_fichier_illisible(self):
        for texte in ("{", "[]", "{}", '{"claude": null}'):
            self.chemin.write_text(texte, encoding="utf-8")
            with self.assertRaises(veille.ReglesInvalides, msg=texte):
                veille.charger_regles(self.chemin)

    def test_valeur_absente(self):
        for cle in VALIDES:
            self.ecrire({k: v for k, v in VALIDES.items() if k != cle})
            with self.assertRaises(veille.ReglesInvalides, msg=cle):
                veille.charger_regles(self.chemin)

    def test_valeur_invalide(self):
        for cle, valeur in (("seuil_5h_ralentir", "80"), ("seuil_5h_ralentir", 95), ("seuil_7j_arret_total", 101),
                            ("seuil_7j_budget_jour", 0), ("seuil_5h_reserve", 90),
                            ("seuil_7j_ralentir", 0), ("veille_bloquee", "non")):
            self.ecrire({**VALIDES, cle: valeur})
            with self.assertRaises(veille.ReglesInvalides, msg=f"{cle}={valeur}"):
                veille.charger_regles(self.chemin)

    def test_niveaux(self):
        for a, b, attendu in ((79, 79, 0), (80, 0, 1), (90, 0, 2), (95, 0, 3), (100, 0, 3),
                              (0, 80, 1), (0, 88, 2), (0, 92, 3), (0, 98, 4)):
            self.assertEqual(veille.niveau({"5h": (a, ""), "semaine": (b, "")}, SEUILS), attendu, (a, b))

    def test_budget_du_jour(self):
        mesures = {"5h": (0, ""), "semaine": (40, "")}
        self.assertEqual(veille.niveau(mesures, SEUILS, 9, 9), 0)
        self.assertEqual(veille.niveau(mesures, SEUILS, 9, 10), 1)

    def test_consommation_du_jour(self):
        etat = Path(self.dossier.name) / "etat.json"
        cas = ((21, "j1", 0), (36, "j1", 15), (37, "j2", 0), (3, "j2", 0), (8, "j2", 5))
        for valeur, jour, attendu in cas:
            self.assertEqual(veille.consommation_du_jour(valeur, jour, etat), attendu, (valeur, jour))
        etat.write_text("{", encoding="utf-8")
        self.assertEqual(veille.consommation_du_jour(50, "j2", etat), 0)

    def test_semaine_ignoree(self):
        self.ecrire({**VALIDES, "semaine_ignoree": True})
        seuils, budget, _ = veille.charger_regles(self.chemin)
        self.assertEqual((seuils, budget), ({"5h": (80, 90, 95)}, 100))
        for a, attendu in ((79, 0), (80, 1), (90, 2), (95, 3)):
            mesures = {"5h": (a, ""), "semaine": (100, "")}
            self.assertEqual(veille.niveau(mesures, seuils, budget, 60), attendu, a)
        self.assertEqual(veille.intervalle({"5h": (0, ""), "semaine": (99, "")}, seuils), veille.INTERVALLE)
        self.ecrire({**VALIDES, "semaine_ignoree": "oui"})
        with self.assertRaises(veille.ReglesInvalides):
            veille.charger_regles(self.chemin)

    def test_lecture_fable_et_remise_a_zero(self):
        texte = ("Current session: 21% used \u00b7 2h 26m of 5h \u00b7 resets Dec 13, 1:40pm\n"
                 "Current week (all models): 15% used \u00b7 day 1 of 7 \u00b7 resets Dec 19, 5pm\n"
                 "Current week (Fable): 4% used \u00b7 resets Dec 19, 5pm\n")
        sortie = mock.Mock(stdout=json.dumps({"result": texte}))
        with mock.patch.object(veille.subprocess, "run", return_value=sortie):
            self.assertEqual(veille.lire(), {"5h": (21, "Dec 13, 1:40pm"), "semaine": (15, "Dec 19, 5pm"),
                                             "fable": (4, "Dec 19, 5pm")})

    def test_intervalle(self):
        for a, attendu in ((69, veille.INTERVALLE), (70, veille.INTERVALLE_PROCHE)):
            self.assertEqual(veille.intervalle({"5h": (a, "")}, SEUILS), attendu)


if __name__ == "__main__":
    unittest.main()
