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
from index import main


class TestKiviPaperiSakset(unittest.TestCase):
    def _pelin_tuloste(self, peli, syotteet):
        tuloste = io.StringIO()

        with patch("builtins.input", side_effect=syotteet):
            with redirect_stdout(tuloste):
                peli.pelaa()

        return tuloste.getvalue()

    def _tuomari_tuloksella(self, ekan_pisteet, tokan_pisteet):
        tuomari = Tuomari()
        tasaiset_voittokierrokset = min(ekan_pisteet, tokan_pisteet)

        for _ in range(tasaiset_voittokierrokset):
            tuomari.kirjaa_siirto("k", "s")
            tuomari.kirjaa_siirto("k", "p")

        for _ in range(ekan_pisteet - tasaiset_voittokierrokset):
            tuomari.kirjaa_siirto("k", "s")

        for _ in range(tokan_pisteet - tasaiset_voittokierrokset):
            tuomari.kirjaa_siirto("k", "p")

        return tuomari

    def test_tehdas_luo_oikeat_pelit(self):
        self.assertIs(type(luo_peli("a")), KPSPelaajaVsPelaaja)
        self.assertIs(type(luo_peli("b")), KPSTekoaly)
        self.assertIs(type(luo_peli("c")), KPSParempiTekoaly)
        self.assertIsNone(luo_peli("x"))

    def test_konsolin_ohjeteksti_kuvaa_lopetussaannot(self):
        tuloste = io.StringIO()
        peli = Mock()

        with patch("index.luo_peli", side_effect=lambda tyyppi: peli if tyyppi == "a" else None):
            with patch("builtins.input", side_effect=["a", "x"]):
                with redirect_stdout(tuloste):
                    main()

        teksti = tuloste.getvalue()
        self.assertIn("vähintään kolme voittoa", teksti)
        self.assertIn("vähintään kahden voiton johto", teksti)
        self.assertIn("Virheellinen siirto eli jokin muu kuin k, p tai s", teksti)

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

    def test_konsolipeli_loppuu_kolmen_voiton_johdolla(self):
        tuloste = self._pelin_tuloste(
            KPSPelaajaVsPelaaja(),
            ["k", "s"] * 3
        )

        self.assertIn("Pelitilanne: 3 - 0", tuloste)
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

    def test_lopetusehto_eri_pistelukemilla(self):
        tilanteet = (
            ((2, 0), False),
            ((3, 0), True),
            ((3, 1), True),
            ((3, 2), False),
            ((4, 3), False),
            ((5, 4), False),
            ((5, 3), True),
            ((7, 5), True),
            ((0, 2), False),
            ((0, 3), True),
            ((1, 3), True),
            ((2, 3), False),
            ((3, 4), False),
            ((4, 5), False),
            ((3, 5), True),
            ((5, 7), True),
        )

        for (ekan_pisteet, tokan_pisteet), paattynyt in tilanteet:
            with self.subTest(pisteet=(ekan_pisteet, tokan_pisteet)):
                tuomari = self._tuomari_tuloksella(ekan_pisteet, tokan_pisteet)
                self.assertEqual(tuomari.peli_paattynyt, paattynyt)

                if paattynyt:
                    voittaja = "eka" if ekan_pisteet > tokan_pisteet else "toka"
                    self.assertEqual(tuomari.voittaja, voittaja)
                else:
                    self.assertIsNone(tuomari.voittaja)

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
        tuomari = self._tuomari_tuloksella(3, 0)

        with self.assertRaisesRegex(ValueError, "Peli on jo päättynyt"):
            peli.pelaa_kierros("k", tuomari=tuomari)

        tekoaly.anna_siirto.assert_not_called()
        self.assertEqual(tuomari.ekan_pisteet, 3)
        self.assertEqual(tuomari.tokan_pisteet, 0)
        self.assertEqual(tuomari.kierroksia, 3)


if __name__ == "__main__":
    unittest.main()
