from abc import ABC, abstractmethod

from tuomari import Tuomari


class KiviPaperiSakset(ABC):
    """Yhteinen pelisilmukka kaikille pelimuodoille."""

    def pelaa(self):
        tuomari = Tuomari()

        while not tuomari.peli_paattynyt:
            ekan_siirto = self._ensimmaisen_siirto()

            if not self._onko_ok_siirto(ekan_siirto):
                break

            tokan_siirto = self._toisen_siirto(ekan_siirto)

            if not self._onko_ok_siirto(tokan_siirto):
                break

            self.pelaa_kierros(ekan_siirto, tokan_siirto, tuomari)

            print(tuomari)

        if tuomari.peli_paattynyt:
            voittaja = "1" if tuomari.voittaja == "eka" else "2"
            print(f"Pelaaja {voittaja} voitti pelin!")

        print("Kiitos!")
        print(tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None, tuomari=None):
        if tuomari is None:
            tuomari = Tuomari()

        if tuomari.peli_paattynyt:
            raise ValueError("Peli on jo päättynyt. Aloita uusi peli.")

        if not self._onko_ok_siirto(ekan_siirto):
            raise ValueError("Ensimmäisen pelaajan siirron pitää olla k, p tai s.")

        if tokan_siirto is None:
            tokan_siirto = self._valitse_toisen_siirto(ekan_siirto)

        if not self._onko_ok_siirto(tokan_siirto):
            raise ValueError("Toisen pelaajan siirron pitää olla k, p tai s.")

        tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        self._kirjaa_ensimmaisen_siirto(ekan_siirto)
        return tokan_siirto

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _valitse_toisen_siirto(self, ensimmaisen_siirto):
        raise ValueError("Toisen pelaajan siirto puuttuu.")

    @abstractmethod
    def _toisen_siirto(self, ensimmaisen_siirto):
        """Aliluokka toteuttaa toisen pelaajan siirron."""

    def _kirjaa_ensimmaisen_siirto(self, ensimmaisen_siirto):
        """Tekoalypeli voi paivittaa muistinsa kierroksen jalkeen."""
        pass

    @staticmethod
    def _onko_ok_siirto(siirto):
        return siirto in ("k", "p", "s")
