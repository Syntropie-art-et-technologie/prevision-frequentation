"""Tests de la phase 1 DS09 : chronologie, gain contre les témoins, horizon."""
import os
import sys
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "src"))

from prevision import modeles  # noqa: E402


class TestPrevision(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.serie = modeles.charger_serie(os.path.join(RACINE, "data", "frequentation.csv"))

    def test_serie_complete_et_triee(self):
        self.assertEqual(len(self.serie), 730)
        dates = [l["date"] for l in self.serie]
        self.assertEqual(dates, sorted(dates))

    def test_decoupage_chronologique(self):
        train, test = modeles.decouper_chronologique(self.serie, 56)
        self.assertLess(train[-1]["date"], test[0]["date"])
        self.assertEqual(len(train) + len(test), len(self.serie))

    def test_reference_bat_les_temoins(self):
        ref = modeles.evaluer(self.serie, 56, modeles.prevoir_reference)
        moy = modeles.evaluer(self.serie, 56, modeles.prevoir_moyenne)
        naif = modeles.evaluer(self.serie, 56, modeles.prevoir_naif)
        self.assertLess(ref["mae"], moy["mae"])
        self.assertLess(ref["mae"], naif["mae"])

    def test_fermeture_du_lundi(self):
        from datetime import date, timedelta
        lundi = next(l for l in self.serie if l["date"].weekday() == 0)
        historique = [l for l in self.serie if l["date"] < lundi["date"]]
        self.assertEqual(modeles.prevoir_reference(historique, lundi["date"]), 0.0)

    def test_horizon_et_intervalles(self):
        previsions = modeles.prevoir_horizon(self.serie, 28, 56)
        self.assertEqual(len(previsions), 28)
        for p in previsions:
            self.assertLessEqual(p["borne_basse"], p["prevision"])
            self.assertLessEqual(p["prevision"], p["borne_haute"])


if __name__ == "__main__":
    unittest.main()
