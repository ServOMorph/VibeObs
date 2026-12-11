import contextlib
import io
import json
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

    def test_seuils_exacts_signals_contexte_journal(self):
        self.assertEqual(audit_contexte.seuil("signals.md"), 10000)
        self.assertEqual(audit_contexte.seuil("contexte.md"), 10000)
        self.assertEqual(audit_contexte.seuil("journal_session.md"), 6000)
        self.assertEqual(audit_contexte.seuil("journal_session_archive.md"), 10000)

    def test_repli_roadmap(self):
        self.assertEqual(audit_contexte.seuil("roadmap_autre.md"), 10000)
        self.assertEqual(audit_contexte.seuil("roadmap_dynamique.md"), 10000)

    def test_roadmap_dynamique_alerte_lignes(self):
        for nb, attendu in ((149, False), (151, True)):
            with tempfile.TemporaryDirectory() as dossier:
                racine = Path(dossier)
                (racine / "roadmap_dynamique.md").write_text("\n".join(["ligne"] * nb), encoding="utf-8")
                ligne = audit_contexte.auditer(racine)[0]
            self.assertEqual(ligne["lignes"], nb)
            self.assertEqual(ligne["alerte_lignes"], attendu)

    def test_sortie_json_expose_les_deux_alertes(self):
        class Sortie(io.StringIO):
            def reconfigure(self, **kwargs):
                pass

        with tempfile.TemporaryDirectory() as dossier:
            racine = Path(dossier)
            (racine / "roadmap_dynamique.md").write_text("\n".join(["ligne"] * 151), encoding="utf-8")
            sortie = Sortie()
            projets = audit_contexte.PROJETS
            args = sys.argv
            audit_contexte.PROJETS = {"Projet": racine}
            sys.argv = ["audit_contexte.py", "--json"]
            try:
                with contextlib.redirect_stdout(sortie):
                    audit_contexte.main()
            finally:
                audit_contexte.PROJETS = projets
                sys.argv = args
        donnees = json.loads(sortie.getvalue())
        ligne = donnees["Projet"][0]
        self.assertEqual(ligne["fichier"], "roadmap_dynamique.md")
        self.assertIn("alerte", ligne)
        self.assertEqual(ligne["lignes"], 151)
        self.assertTrue(ligne["alerte_lignes"])

    def test_alerte_au_dessus_du_seuil_seulement(self):
        with tempfile.TemporaryDirectory() as dossier:
            racine = Path(dossier)
            (racine / "roadmap_a.md").write_bytes(b"x" * 10000)
            (racine / "roadmap_b.md").write_bytes(b"x" * 10001)
            resultats = audit_contexte.auditer(racine)
        alertes = {ligne["fichier"]: ligne["alerte"] for ligne in resultats}
        self.assertEqual(alertes, {"roadmap_a.md": False, "roadmap_b.md": True})
        for ligne in resultats:
            self.assertIn("lignes", ligne)
            self.assertFalse(ligne["alerte_lignes"])

    def test_phases_faites(self):
        texte = "# R\n\n## Phase 1 [FAIT]\n- a\n\n## Phase 2 [EN COURS]\n- b\n"
        faites = audit_contexte.phases_faites(texte)
        self.assertEqual([titre for titre, _ in faites], ["Phase 1"])
        self.assertGreater(faites[0][1], 0)


if __name__ == "__main__":
    unittest.main()
