import json
import tempfile
import unittest
from pathlib import Path

import environnement_fenetres as env


def f(exe, titre, rect=(0, 0, 100, 100), relance=None):
    return {"exe": exe, "titre": titre, "etat": 1, "rect": list(rect), "max": [-1, -1], "relance": relance}


class Filtres(unittest.TestCase):
    def test_retenue(self):
        self.assertTrue(env.retenue(r"C:\a\code.exe", "projet"))
        self.assertFalse(env.retenue(r"C:\a\code.exe", ""))
        self.assertFalse(env.retenue(r"C:\Windows\explorer.exe", "Program Manager"))
        self.assertFalse(env.retenue(r"C:\x\TextInputHost.exe", "saisie"))
        self.assertFalse(env.retenue(r"C:\x\outil.exe", "VeilleQuotasPerso"))
        self.assertFalse(env.retenue(r"C:\VeilleQuotasPerso\outil.exe", "fenetre"))

    def test_relancable(self):
        self.assertTrue(env.relancable(r"C:\a\code.exe", '"C:\\a\\code.exe"'))
        self.assertFalse(env.relancable(r"C:\a\powershell.exe", "powershell"))
        self.assertFalse(env.relancable(r"C:\a\outil.exe", "outil.exe --token-file x"))
        self.assertFalse(env.relancable(r"C:\a\outil.exe", "outil.exe --api-key=abc"))


class FauxBureaux:
    def __init__(self, nombre=2, actuel=0):
        self.nombre, self.actuel, self.appels = nombre, actuel, []

    def GetDesktopCount(self):
        return self.nombre

    def CreateDesktop(self):
        self.nombre += 1
        return self.nombre - 1

    def GetWindowDesktopNumber(self, h):
        return self.actuel

    def PinWindow(self, h):
        self.appels.append(("pin", h))

    def MoveWindowToDesktopNumber(self, h, n):
        self.appels.append(("move", h, n))


class Bureaux(unittest.TestCase):
    def test_visible_ailleurs(self):
        self.assertTrue(env.visible_ailleurs(0, -1))
        self.assertTrue(env.visible_ailleurs(2, 3))
        self.assertFalse(env.visible_ailleurs(2, -1))
        self.assertFalse(env.visible_ailleurs(1, 0))

    def test_ranger(self):
        v = FauxBureaux(actuel=0)
        env.ranger_bureau(7, dict(f("a", "b"), bureau=2, epingle=False), v)
        env.ranger_bureau(8, dict(f("a", "b"), bureau=0, epingle=False), v)
        env.ranger_bureau(9, dict(f("a", "b"), bureau=-1, epingle=True), v)
        env.ranger_bureau(10, dict(f("a", "b"), bureau=2), None)
        self.assertEqual(v.appels, [("move", 7, 2), ("pin", 9)])

    def test_completer(self):
        v = FauxBureaux(nombre=2)
        env.completer_bureaux([dict(f("a", "b"), bureau=4), f("a", "c")], v)
        self.assertEqual(v.nombre, 5)


class EnPlace(unittest.TestCase):
    def test_deja_en_place(self):
        s = dict(f("a", "b"), ecran=[0, 0, 960, 1040], bureau=1)
        self.assertTrue(env.deja_en_place(s, dict(s, rect=[10, 10, 50, 50])))
        self.assertFalse(env.deja_en_place(s, dict(s, ecran=[100, 100, 900, 900])))
        self.assertFalse(env.deja_en_place(s, dict(s, bureau=2)))
        m = dict(f("a", "b"), etat=3, bureau=0)
        self.assertTrue(env.deja_en_place(m, dict(m, rect=[1, 2, 3, 4])))
        self.assertFalse(env.deja_en_place(m, dict(m, etat=1)))


class Appariement(unittest.TestCase):
    def test_titre_puis_ordre(self):
        sauves = list(enumerate([f("C:/a/chrome.exe", "B"), f("C:/a/chrome.exe", "A"), f("C:/a/code.exe", "X")]))
        actuelles = [dict(f("c:/A/CHROME.exe", "A"), hwnd=1), dict(f("C:/a/chrome.exe", "Z"), hwnd=2),
                     dict(f("C:/a/code.exe", "Y"), hwnd=3)]
        res = {i: c["hwnd"] for i, _, c in env.apparier(sauves, actuelles)}
        self.assertEqual(res, {1: 1, 0: 2, 2: 3})

    def test_doublons_identiques(self):
        sauves = list(enumerate([f("C:/a/n.exe", "T"), f("C:/a/n.exe", "T")]))
        actuelles = [dict(f("C:/a/n.exe", "T"), hwnd=1), dict(f("C:/a/n.exe", "T"), hwnd=2)]
        self.assertEqual(sorted(i for i, _, _ in env.apparier(sauves, actuelles)), [0, 1])

    def test_exe_absent(self):
        sauves = list(enumerate([f("C:/a/n.exe", "T")]))
        self.assertEqual(env.apparier(sauves, [dict(f("C:/a/m.exe", "T"), hwnd=1)]), [])


class Lancement(unittest.TestCase):
    def test_a_lancer(self):
        sauves = [f("C:/a/chrome.exe", "1", relance='"C:/a/chrome.exe"'),
                  f("C:/a/chrome.exe", "2", relance='"C:/a/chrome.exe"'),
                  f("C:/a/code.exe", "x", relance='"C:/a/code.exe"'),
                  f("C:/a/term.exe", "y", relance=None)]
        self.assertEqual(env.a_lancer(sauves, {"c:/a/code.exe"}), [("chrome.exe", '"C:/a/chrome.exe"')])


class Stockage(unittest.TestCase):
    def test_rotation_et_dernier(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            self.assertIsNone(env.dernier(d))
            self.assertIsNone(env.enregistrer(d, {"date": "x", "fenetres": []}))
            for i in range(env.HISTORIQUE + 3):
                (d / f"fenetres_2026010{i:02d}.json").write_text(json.dumps({"date": str(i), "fenetres": []}))
            env.enregistrer(d, {"date": "neuf", "fenetres": [f("C:/a/n.exe", "T")]})
            self.assertEqual(len(list(d.glob("fenetres_*.json"))), env.HISTORIQUE)
            self.assertEqual(env.dernier(d)["date"], "neuf")


if __name__ == "__main__":
    unittest.main()
