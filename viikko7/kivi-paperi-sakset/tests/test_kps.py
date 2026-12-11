import io
import unittest

from contextlib import redirect_stdout
from unittest.mock import Mock, call, patch

from kivi_paperi_sakset import KiviPaperiSakset
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly
from pelitehdas import luo_peli
from tuomari import Tuomari


class TestKiviPaperiSakset(unittest.TestCase):
    def _pelin_tuloste(self, peli, syotteet):
        tuloste = io.StringIO()

        with patch("builtins.input", side_effect=syotteet):
            with redirect_stdout(tuloste):
                peli.pelaa()

        return tuloste.getvalue()

    def test_tehdas_luo_oikeat_pelit(self):
        self.assertIs(type(luo_peli("a")), KPSPelaajaVsPelaaja)
        self.assertIs(type(luo_peli("b")), KPSTekoaly)
        self.assertIs(type(luo_peli("c")), KPSParempiTekoaly)
        self.assertIsNone(luo_peli("x"))

    def test_yhteinen_pelaa_on_template_metodi(self):
        peliluokat = (
            KPSPelaajaVsPelaaja,
            KPSTekoaly,
            KPSParempiTekoaly,
        )

        for peliluokka in peliluokat:
            self.assertIs(
                peliluokka.pelaa,
                KiviPaperiSakset.pelaa
            )

    def test_kaksinpeli_laskee_pisteet(self):
        tuloste = self._pelin_tuloste(
            KPSPelaajaVsPelaaja(),
            ["k", "s", "p", "k", "x"]
        )

        self.assertIn("Pelitilanne: 2 - 0", tuloste)
        self.assertIn("Kiitos!", tuloste)

    def test_toinen_pelaaja_voi_lopettaa_pelin(self):
        tuloste = self._pelin_tuloste(
            KPSPelaajaVsPelaaja(),
            ["k", "x"]
        )

        self.assertIn("Pelitilanne: 0 - 0", tuloste)

    def test_konsolipeli_loppuu_viiteen_voittoon(self):
        tuloste = self._pelin_tuloste(
            KPSPelaajaVsPelaaja(),
            ["k", "s"] * 5
        )

        self.assertIn("Pelitilanne: 5 - 0", tuloste)
        self.assertIn("Pelaaja 1 voitti pelin!", tuloste)

    def test_helppo_tekoaly_pelaa_vuorotellen(self):
        tuloste = self._pelin_tuloste(
            KPSTekoaly(),
            ["s", "k", "p", "x"]
        )

        self.assertIn("Pelitilanne: 3 - 0", tuloste)
        self.assertEqual(
            tuloste.count("Tietokone valitsi:"),
            3
        )

    def test_parannettu_tekoaly_muistaa_siirrot(self):
        peli = KPSParempiTekoaly()

        tekoaly = Mock()
        tekoaly.anna_siirto.side_effect = ["s", "k"]
        peli._tekoaly = tekoaly

        self._pelin_tuloste(peli, ["k", "p", "x"])

        self.assertEqual(
            tekoaly.aseta_siirto.call_args_list,
            [call("k"), call("p")]
        )

    def test_virheellista_siirtoa_ei_anneta_tekoalylle(self):
        peli = KPSTekoaly()

        tekoaly = Mock()
        peli._tekoaly = tekoaly

        tuloste = self._pelin_tuloste(peli, ["x"])

        tekoaly.anna_siirto.assert_not_called()
        tekoaly.aseta_siirto.assert_not_called()

        self.assertIn("Pelitilanne: 0 - 0", tuloste)

    def test_tuomari_tasapeli_ja_voitot(self):
        tuomari = Tuomari()

        for ekan, tokan in (
            ("k", "s"),
            ("s", "p"),
            ("p", "k"),
        ):
            tuomari.kirjaa_siirto(ekan, tokan)

        for ekan, tokan in (
            ("s", "k"),
            ("p", "s"),
            ("k", "p"),
        ):
            tuomari.kirjaa_siirto(ekan, tokan)

        tuomari.kirjaa_siirto("k", "k")

        self.assertEqual(tuomari.ekan_pisteet, 3)
        self.assertEqual(tuomari.tokan_pisteet, 3)
        self.assertEqual(tuomari.tasapelit, 1)
        self.assertEqual(tuomari.kierroksia, 7)

    def test_tuomarin_kierroslaskuri_aloittaa_nollasta_ja_laskee_tasapelit(self):
        tuomari = Tuomari()
        self.assertEqual(tuomari.kierroksia, 0)

        tuomari.kirjaa_siirto("k", "s")
        tuomari.kirjaa_siirto("k", "k")

        self.assertEqual(tuomari.ekan_pisteet, 1)
        self.assertEqual(tuomari.tasapelit, 1)
        self.assertEqual(tuomari.kierroksia, 2)

    def test_viides_voitto_paataa_pelin(self):
        tuomari = Tuomari()

        for _ in range(4):
            tuomari.kirjaa_siirto("k", "s")

        self.assertFalse(tuomari.peli_paattynyt)
        self.assertIsNone(tuomari.voittaja)

        tuomari.kirjaa_siirto("k", "s")

        self.assertTrue(tuomari.peli_paattynyt)
        self.assertEqual(tuomari.voittaja, "eka")

        toinen_tuomari = Tuomari()
        for _ in range(5):
            toinen_tuomari.kirjaa_siirto("k", "p")

        self.assertTrue(toinen_tuomari.peli_paattynyt)
        self.assertEqual(toinen_tuomari.voittaja, "toka")

    def test_tasapelit_eivat_kasvata_voittoja_eivatka_paata_pelia(self):
        tuomari = Tuomari()

        for _ in range(5):
            tuomari.kirjaa_siirto("k", "k")

        self.assertEqual(tuomari.ekan_pisteet, 0)
        self.assertEqual(tuomari.tokan_pisteet, 0)
        self.assertEqual(tuomari.tasapelit, 5)
        self.assertFalse(tuomari.peli_paattynyt)

    def test_kierroksia_ei_voi_pelata_paattyneen_pelin_jalkeen(self):
        peli = KPSTekoaly()
        tekoaly = Mock()
        peli._tekoaly = tekoaly
        tuomari = Tuomari()
        for _ in range(5):
            tuomari.kirjaa_siirto("k", "s")

        with self.assertRaisesRegex(ValueError, "Peli on jo päättynyt"):
            peli.pelaa_kierros("k", tuomari=tuomari)

        tekoaly.anna_siirto.assert_not_called()
        self.assertEqual(tuomari.ekan_pisteet, 5)
        self.assertEqual(tuomari.tokan_pisteet, 0)


if __name__ == "__main__":
    unittest.main()
