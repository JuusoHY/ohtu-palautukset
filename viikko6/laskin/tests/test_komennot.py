"""Laskimen komentojen testit."""

import unittest

from komennot import Summa, Erotus, Nollaus, Kumoa
from sovelluslogiikka import Sovelluslogiikka


class TestKomennot(unittest.TestCase):
    def setUp(self):
        self.logiikka = Sovelluslogiikka()
        self.kumoa = Kumoa()

    def test_summa(self):
        komento = Summa(self.logiikka, lambda: "10", self.kumoa)
        komento.suorita()
        self.assertEqual(self.logiikka.arvo(), 10)

    def test_erotus(self):
        komento = Erotus(self.logiikka, lambda: "4", self.kumoa)
        komento.suorita()
        self.assertEqual(self.logiikka.arvo(), -4)

    def test_nollaus(self):
        self.logiikka.aseta_arvo(15)
        komento = Nollaus(self.logiikka, lambda: "", self.kumoa)
        komento.suorita()
        self.assertEqual(self.logiikka.arvo(), 0)

    def test_summan_kumoaminen(self):
        komento = Summa(self.logiikka, lambda: "8", self.kumoa)
        komento.suorita()
        self.kumoa.suorita()
        self.assertEqual(self.logiikka.arvo(), 0)

    def test_erotuksen_kumoaminen(self):
        self.logiikka.aseta_arvo(10)
        komento = Erotus(self.logiikka, lambda: "3", self.kumoa)
        komento.suorita()
        self.kumoa.suorita()
        self.assertEqual(self.logiikka.arvo(), 10)

    def test_nollauksen_kumoaminen(self):
        self.logiikka.aseta_arvo(25)
        komento = Nollaus(self.logiikka, lambda: "", self.kumoa)
        komento.suorita()
        self.kumoa.suorita()
        self.assertEqual(self.logiikka.arvo(), 25)

    def test_kumoa_palauttaa_vain_edellisen_tilanteen(self):
        summa = Summa(self.logiikka, lambda: "10", self.kumoa)
        erotus = Erotus(self.logiikka, lambda: "3", self.kumoa)

        summa.suorita()
        erotus.suorita()
        self.assertEqual(self.logiikka.arvo(), 7)

        self.kumoa.suorita()
        self.assertEqual(self.logiikka.arvo(), 10)

        self.kumoa.suorita()
        self.assertEqual(self.logiikka.arvo(), 10)
        self.assertFalse(self.kumoa.voi_kumota())

    def test_uusi_komento_kumoamisen_jalkeen(self):
        summa = Summa(self.logiikka, lambda: "5", self.kumoa)
        erotus = Erotus(self.logiikka, lambda: "2", self.kumoa)

        summa.suorita()
        erotus.suorita()
        self.kumoa.suorita()

        summa.suorita()
        self.assertEqual(self.logiikka.arvo(), 10)

        self.kumoa.suorita()
        self.assertEqual(self.logiikka.arvo(), 5)

    def test_virheellinen_syote_tulkitaan_nollaksi(self):
        komento = Summa(self.logiikka, lambda: "abc", self.kumoa)
        komento.suorita()
        self.assertEqual(self.logiikka.arvo(), 0)

    def test_kumoa_on_aluksi_pois_kaytosta(self):
        self.assertFalse(self.kumoa.voi_kumota())
        self.kumoa.suorita()
        self.assertEqual(self.logiikka.arvo(), 0)


if __name__ == "__main__":
    unittest.main()