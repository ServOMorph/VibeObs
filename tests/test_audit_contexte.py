import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import audit_contexte


class TestAuditContexte(unittest.TestCase):
    def test_seuil_par_nom(self):
        self.assertEqual(audit_contexte.seuil("CLAUDE.md"), 12000)
        self.assertEqual(audit_contexte.seuil("roadmap_x.md"), 10000)
        self.assertEqual(audit_contexte.seuil("autre.md"), 10000)

    def test_alerte_au_dessus_du_seuil_seulement(self):
        with tempfile.TemporaryDirectory() as dossier:
            racine = Path(dossier)
            (racine / "roadmap_a.md").write_bytes(b"x" * 10000)
            (racine / "roadmap_b.md").write_bytes(b"x" * 10001)
            alertes = {ligne["fichier"]: ligne["alerte"] for ligne in audit_contexte.auditer(racine)}
        self.assertEqual(alertes, {"roadmap_a.md": False, "roadmap_b.md": True})

    def test_phases_faites(self):
        texte = "# R\n\n## Phase 1 [FAIT]\n- a\n\n## Phase 2 [EN COURS]\n- b\n"
        faites = audit_contexte.phases_faites(texte)
        self.assertEqual([titre for titre, _ in faites], ["Phase 1"])
        self.assertGreater(faites[0][1], 0)


if __name__ == "__main__":
    unittest.main()
