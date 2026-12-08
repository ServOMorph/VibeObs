import json
import unittest
from unittest import mock

import releve_quotas


def reponse(reste, statut="SUCCESS", fenetre="weekly"):
    seau = {"window": fenetre, "remaining_fraction": reste, "reset_time": "2026-12-15T17:46:34Z"}
    return {"status": statut, "command": {"data": {"groups": [{"name": "Gemini Models", "buckets": [seau]}]}}}


class Antigravity(unittest.TestCase):
    def test_pourcentage_utilise(self):
        self.assertEqual(releve_quotas.mesures_agy(reponse(0.9825))["semaine"][0], 2)

    def test_echec_et_vide_refuses(self):
        for entree in (reponse(1, statut="ERROR"), {"status": "SUCCESS", "command": {"data": {"groups": []}}}):
            with self.assertRaises(ValueError):
                releve_quotas.mesures_agy(entree)

    def test_niveaux(self):
        for utilise, niveau in ((49, "NORMAL"), (50, "SEUIL"), (100, "BLOQUE")):
            mesures = {"semaine": (utilise, "15/12 18:46")}
            with mock.patch.object(releve_quotas, "lire_agy", return_value=mesures):
                self.assertEqual(releve_quotas.releve_agy()["niveau"], niveau)

    def test_plusieurs_groupes_et_fenetres(self):
        entree = reponse(0.4, fenetre="five_hour")
        entree["command"]["data"]["groups"] += reponse(0.75)["command"]["data"]["groups"]
        entree["command"]["data"]["groups"][1]["name"] = "Autre"
        mesures = releve_quotas.mesures_agy(entree)
        self.assertEqual(mesures["5h Gemini Models"][0], 60)
        self.assertEqual(mesures["semaine Autre"][0], 25)

    def lire(self, **sortie):
        with mock.patch.object(releve_quotas, "binaire_agy", return_value="C:/fake/agy.exe"),              mock.patch.object(releve_quotas.subprocess, "run", return_value=mock.Mock(**sortie)):
            return releve_quotas.lire_agy()

    def test_lecture_et_code_de_retour(self):
        self.assertEqual(self.lire(returncode=0, stdout=json.dumps(reponse(0.5)))["semaine"][0], 50)
        with self.assertRaisesRegex(RuntimeError, "code 1 hors ligne"):
            self.lire(returncode=1, stdout="", stderr="hors ligne")

    def test_binaire_introuvable(self):
        with mock.patch.object(releve_quotas.Path, "is_file", return_value=False):
            with self.assertRaises(FileNotFoundError):
                releve_quotas.binaire_agy()


if __name__ == "__main__":
    unittest.main()
