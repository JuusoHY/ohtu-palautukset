import re
import unittest

from web import app


class TestWebPeli(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def aloita_peli(self, pelimuoto):
        return self.client.post("/aloita", data={"pelimuoto": pelimuoto})

    def test_pelimuodot_voi_aloittaa(self):
        for pelimuoto, nimi in (
            ("a", "Ihminen vastaan ihminen"),
            ("b", "Ihminen vastaan helppo tekoäly"),
            ("c", "Ihminen vastaan parannettu tekoäly"),
        ):
            with self.subTest(pelimuoto=pelimuoto):
                self.aloita_peli(pelimuoto)
                vastaus = self.client.get("/")
                self.assertIn(nimi, vastaus.get_data(as_text=True))

    def test_ihminen_vastaan_ihminen_nayttaa_tasapelin(self):
        self.aloita_peli("a")
        self.client.post(
            "/kierros",
            data={"ekan_siirto": "k", "tokan_siirto": "s"},
        )
        vastaus = self.client.post(
            "/kierros",
            data={"ekan_siirto": "k", "tokan_siirto": "k"},
        )

        self.assertEqual(vastaus.status_code, 302)
        sivu = self.client.get("/").get_data(as_text=True)
        self.assertIn("Pelitilanne: 1 - 0", sivu)
        self.assertIn("Tasapelit: 1", sivu)
        self.assertIn("Kierroksia pelattu: 2", sivu)
        self.assertIn("Tasapeli.", sivu)

    def test_tietokoneen_siirto_tulos_ja_pisteet_nakyvat(self):
        self.aloita_peli("b")
        self.client.post("/kierros", data={"ekan_siirto": "k"})
        sivu = self.client.get("/").get_data(as_text=True)

        self.assertIn("Tietokone valitsi: paperi", sivu)
        self.assertIn("Tietokone voitti kierroksen.", sivu)
        self.assertIn("Pelitilanne: 0 - 1", sivu)

    def test_parannettu_tekoaly_pelaa_ja_nayttaa_siirtonsa(self):
        self.aloita_peli("c")
        self.client.post("/kierros", data={"ekan_siirto": "p"})
        sivu = self.client.get("/").get_data(as_text=True)

        self.assertIn("Tietokone valitsi: kivi", sivu)
        self.assertIn("Sinä voitit kierroksen.", sivu)
        self.assertIn("Pelitilanne: 1 - 0", sivu)

    def test_virheelliset_syotteet_eivat_kirjaa_kierrosta(self):
        vastaus = self.client.post("/aloita", data={"pelimuoto": "x"})
        self.assertEqual(vastaus.status_code, 302)
        self.aloita_peli("a")

        self.client.post(
            "/kierros",
            data={"ekan_siirto": "x", "tokan_siirto": "k"},
        )
        sivu = self.client.get("/").get_data(as_text=True)
        self.assertIn("Ensimmäisen pelaajan siirron pitää olla k, p tai s.", sivu)
        self.assertIn("Pelitilanne: 0 - 0", sivu)
        self.assertIn("Kierroksia pelattu: 0", sivu)

        self.client.post(
            "/kierros",
            data={"ekan_siirto": "k", "tokan_siirto": "x"},
        )
        sivu = self.client.get("/").get_data(as_text=True)
        self.assertIn("Toisen pelaajan siirron pitää olla k, p tai s.", sivu)
        self.assertIn("Pelitilanne: 0 - 0", sivu)
        self.assertIn("Kierroksia pelattu: 0", sivu)

    def test_uusi_peli_palauttaa_pelimuodon_valintaan(self):
        self.aloita_peli("b")
        self.client.post("/kierros", data={"ekan_siirto": "k"})
        self.client.post("/uusi-peli")
        self.aloita_peli("b")
        sivu = self.client.get("/").get_data(as_text=True)

        self.assertIn("Pelitilanne: 0 - 0", sivu)
        self.assertIn("Kierroksia pelattu: 0", sivu)

    def test_uusi_lopetusehto_toimii_kaikissa_pelimuodoissa(self):
        pelit = {
            "a": ([("k", "s")] * 3, "Pelitilanne: 3 - 0"),
            "b": ([("k", None), ("p", None), ("s", None)], "Pelitilanne: 0 - 3"),
            "c": ([("p", None), ("p", None), ("k", None)], "Pelitilanne: 3 - 0"),
        }

        for pelimuoto, (siirtosarja, lopputulos) in pelit.items():
            with self.subTest(pelimuoto=pelimuoto):
                self.client = app.test_client()
                self.aloita_peli(pelimuoto)

                for eka, toka in siirtosarja:
                    siirrot = {"ekan_siirto": eka}
                    if toka is not None:
                        siirrot["tokan_siirto"] = toka
                    self.client.post("/kierros", data=siirrot)
                    sivu = self.client.get("/").get_data(as_text=True)
                    if "Peli päättyi!" in sivu:
                        break

                self.assertIn("Peli päättyi!", sivu)
                self.assertIn(lopputulos, sivu)
                self.assertIn("voitti pelin!", sivu)
                self.assertNotIn('name="ekan_siirto"', sivu)
                kierroslaskuri = re.search(r"Kierroksia pelattu: (\d+)", sivu)
                self.assertIsNotNone(kierroslaskuri)
                self.assertEqual(int(kierroslaskuri.group(1)), len(siirtosarja))

                pisteet_ennen = re.search(r"Pelitilanne: (\d+) - (\d+)", sivu).groups()
                self.client.post("/kierros", data={"ekan_siirto": "k", "tokan_siirto": "s"})
                sivu = self.client.get("/").get_data(as_text=True)
                tulos_jalkeen = re.search(r"Pelitilanne: (\d+) - (\d+)", sivu)
                kierrokset_jalkeen = re.search(r"Kierroksia pelattu: (\d+)", sivu)

                self.assertIn("Peli on jo päättynyt", sivu)
                self.assertEqual(tulos_jalkeen.groups(), pisteet_ennen)
                self.assertEqual(kierrokset_jalkeen.group(1), kierroslaskuri.group(1))

    def test_kierroslaskuri_alkaa_nollasta_ja_kasvaa_kaikissa_pelimuodoissa(self):
        for pelimuoto in ("a", "b", "c"):
            with self.subTest(pelimuoto=pelimuoto):
                self.client = app.test_client()
                self.aloita_peli(pelimuoto)
                sivu = self.client.get("/").get_data(as_text=True)
                self.assertIn("Kierroksia pelattu: 0", sivu)

                siirrot = {"ekan_siirto": "k"}
                if pelimuoto == "a":
                    siirrot["tokan_siirto"] = "s"
                self.client.post("/kierros", data=siirrot)
                sivu = self.client.get("/").get_data(as_text=True)
                self.assertIn("Kierroksia pelattu: 1", sivu)


if __name__ == "__main__":
    unittest.main()
