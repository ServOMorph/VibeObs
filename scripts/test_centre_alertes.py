import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from scripts import centre_alertes as ca


class CentreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.root = Path(self.tmp.name)
        self.codex = self.root / 'codex'
        self.codex.mkdir()
        (self.root / 'scripts').mkdir()
        self.ecrire(self.codex / 'quotas_etat.json', {'services': {'claude': {'niveau': 'BLOQUE'}}})
        self.ecrire(self.codex / 'quotas_historique.jsonl', {'date': '2026-01-01', 'service': 'claude', 'vers': 'BLOQUE'})
        self.ecrire(self.root / '_contexte/maintenance/etat.json', {})
        self.ecrire(self.root / '_contexte/agents/registre.json', {'agents': []})
        self.ecrire(self.root / '_codex/runs/detecteur_securite.json', [])
        self.centre = ca.Centre(self.root, self.codex)

    def tearDown(self):
        self.tmp.cleanup()

    def ecrire(self, chemin, objet):
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(json.dumps(objet), encoding='utf-8')

    def test_doublon_et_recurrence(self):
        for jour in range(1, 4):
            self.centre.collecter(f'2026-01-0{jour}T12:00:00+00:00')
        self.assertEqual(len(self.centre.incidents), 1)
        incident = self.centre.incidents[0]
        self.assertEqual(incident['occurrences'], 3)
        self.assertEqual(len(incident['jours_distincts']), 3)
        self.assertTrue(incident['recurrence_signalee'])
        journal = self.centre.journal.read_text(encoding='utf-8')
        self.assertEqual(journal.count('recurrence'), 1)

    def test_regression_et_code_sortie(self):
        self.centre.collecter('2026-01-01T12:00:00+00:00')
        i = self.centre.incidents[0]
        self.centre.marquer(i['empreinte'][:8], 'corrige', date='2026-01-02T12:00:00+00:00')
        resultat = self.centre.collecter('2026-01-03T12:00:00+00:00')
        self.assertEqual(resultat['regressions'], 1)
        self.assertEqual(i['etat'], 'ouvert')
        self.assertTrue(i['regression'])
        with redirect_stdout(StringIO()):
            code = ca.main(['--racine', str(self.root), '--dossier-codex', str(self.codex), 'collecter'])
        self.assertEqual(code, 2)

    def test_source_illisible_et_secret(self):
        (self.codex / 'quotas_historique.jsonl').write_text('{', encoding='utf-8')
        self.ecrire(self.root / '_codex/runs/detecteur_securite.json', [{'texte': 'token=valeur_factice_confidentielle'}])
        resultat = self.centre.collecter()
        self.assertTrue(resultat['sources_illisibles'])
        registre = self.centre.registre.read_text(encoding='utf-8')
        self.assertNotIn('valeur_factice_confidentielle', registre)
        self.assertIn('[masqué]', registre)

    def test_purge_simulee_et_reelle(self):
        self.centre.collecter('2026-01-01T12:00:00+00:00')
        i = self.centre.incidents[0]
        self.centre.marquer(i['empreinte'], 'corrige', date='2026-01-02T12:00:00+00:00')
        self.assertEqual(len(self.centre.purger(10, True, '2026-02-01T12:00:00+00:00')), 1)
        self.assertEqual(len(self.centre.incidents), 1)
        self.assertEqual(len(self.centre.purger(10, False, '2026-02-01T12:00:00+00:00')), 1)
        self.assertFalse(self.centre.incidents)
        self.assertTrue((self.centre.dossier / 'archives/2026-02.json').exists())

    def test_recuperation_sauvegarde(self):
        self.centre.collecter()
        self.centre.enregistrer()
        self.centre.registre.write_text('{', encoding='utf-8')
        centre = ca.Centre(self.root, self.codex)
        self.assertEqual(len(centre.incidents), 1)
        centre.enregistrer()
        self.assertEqual(len(json.loads(centre.registre.read_text(encoding='utf-8'))), 1)
        self.assertEqual(len(json.loads(centre.registre.with_suffix('.json.bak').read_text(encoding='utf-8'))), 1)


if __name__ == '__main__':
    unittest.main()
