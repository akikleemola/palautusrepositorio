import unittest

from src.tuomari import Tuomari


class TuomariVoittajaTest(unittest.TestCase):
    def aseta_tilanne(self, tuomari, voittajat):
        for voittaja in voittajat:
            siirrot = ("k", "s") if voittaja == 1 else ("s", "k")
            tuomari.kirjaa_siirto(*siirrot)

    def test_kesken_olevassa_tilanteessa_voittajaa_ei_ole(self):
        tuomari = Tuomari()
        self.aseta_tilanne(tuomari, [1, 2, 1, 2, 1])

        self.assertEqual((tuomari.ekan_pisteet, tuomari.tokan_pisteet), (3, 2))
        self.assertIsNone(tuomari.voittaja())

    def test_tilanteessa_3_5_voittaja_on_pelaaja_2(self):
        tuomari = Tuomari()
        self.aseta_tilanne(tuomari, [1, 2, 1, 2, 1, 2, 2, 2])

        self.assertEqual((tuomari.ekan_pisteet, tuomari.tokan_pisteet), (3, 5))
        self.assertEqual(tuomari.voittaja(), 2)

    def test_tilanteessa_5_3_voittaja_on_pelaaja_1(self):
        tuomari = Tuomari()
        self.aseta_tilanne(tuomari, [1, 2, 1, 2, 1, 2, 1, 1])

        self.assertEqual((tuomari.ekan_pisteet, tuomari.tokan_pisteet), (5, 3))
        self.assertEqual(tuomari.voittaja(), 1)


if __name__ == "__main__":
    unittest.main()
