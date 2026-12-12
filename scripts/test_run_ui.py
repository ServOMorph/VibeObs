import http.client
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import run_ui


class Controles(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.demandes = Path(dossier.name) / "demandes.jsonl"
        correctif = mock.patch.object(run_ui, "DEMANDES_CORRECTION", self.demandes)
        correctif.start()
        self.addCleanup(correctif.stop)
        self.serveur = ThreadingHTTPServer(("127.0.0.1", 0), run_ui.Gestionnaire)
        threading.Thread(target=self.serveur.serve_forever, daemon=True).start()
        self.addCleanup(self.serveur.server_close)
        self.addCleanup(self.serveur.shutdown)
        self.hote = f"127.0.0.1:{self.serveur.server_port}"

    def statut(self, methode="POST", chemin="/api/correction", corps='{"texte": "A1"}', **entetes):
        connexion = http.client.HTTPConnection("127.0.0.1", self.serveur.server_port, timeout=5)
        self.addCleanup(connexion.close)
        connexion.request(methode, chemin, body=corps if methode == "POST" else None,
                          headers={n.replace("_", "-"): v for n, v in entetes.items()})
        return connexion.getresponse().status

    def test_demandes_legitimes(self):
        self.assertEqual(self.statut(Origin=f"http://{self.hote}"), 200)
        self.assertEqual(self.statut(Origin="https://tunnel.example", X_Forwarded_Host="tunnel.example"), 200)
        self.assertEqual(len(self.demandes.read_text(encoding="utf-8").splitlines()), 2)

    def test_autre_site_et_autre_hote_refuses(self):
        for entetes in ({"Origin": "https://autre.example"}, {"Origin": "null"},
                        {"Host": "autre.example", "Origin": "http://autre.example"}):
            self.assertEqual(self.statut(**entetes), 403)
        self.assertEqual(self.statut("GET", "/api/quotas", Host="autre.example"), 403)
        self.assertFalse(self.demandes.exists())

    def test_taille_refusee(self):
        for taille in ("-1", "0", "2001"):
            self.assertEqual(self.statut(Content_Length=taille), 400)
        self.assertFalse(self.demandes.exists())


class Suivis(unittest.TestCase):
    def test_ram_normale(self):
        with mock.patch.object(run_ui.veille_ram, "memoire", return_value=(10000, 2000)), \
                mock.patch.object(run_ui.veille_ram, "processus", return_value=[("a.exe", 2, 500)]):
            data = run_ui.ram()
        self.assertEqual((data["seuil_mo"], data["etat"], data["pourcent_utilise"]), (2000, "normal", 80.0))
        self.assertEqual(data["programmes"], [{"nom": "a.exe", "instances": 2, "mo": 500}])

    def test_ram_alerte(self):
        with mock.patch.object(run_ui.veille_ram, "memoire", return_value=(10000, 1999)), \
                mock.patch.object(run_ui.veille_ram, "processus", return_value=[]):
            self.assertEqual(run_ui.ram()["etat"], "alerte")

    def test_maintenance_sans_fichier(self):
        with tempfile.TemporaryDirectory() as dossier, \
                mock.patch.object(run_ui, "DOSSIER_MAINTENANCE", Path(dossier)):
            self.assertEqual(run_ui.maintenance(), {"tour_fini": None, "projets": []})


if __name__ == "__main__":
    unittest.main()
