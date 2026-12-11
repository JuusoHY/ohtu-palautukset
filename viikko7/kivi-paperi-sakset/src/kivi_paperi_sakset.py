from abc import ABC, abstractmethod

from tuomari import Tuomari


class KiviPaperiSakset(ABC):
    """Yhteinen pelisilmukka kaikille pelimuodoille."""

    def pelaa(self):
        tuomari = Tuomari()

        while True:
            ekan_siirto = self._ensimmaisen_siirto()

            if not self._onko_ok_siirto(ekan_siirto):
                break

            tokan_siirto = self._toisen_siirto(ekan_siirto)

            if not self._onko_ok_siirto(tokan_siirto):
                break

            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            self._kirjaa_ensimmaisen_siirto(ekan_siirto)

            print(tuomari)

        print("Kiitos!")
        print(tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def _toisen_siirto(self, ensimmaisen_siirto):
        """Aliluokka toteuttaa toisen pelaajan siirron."""

    def _kirjaa_ensimmaisen_siirto(self, ensimmaisen_siirto):
        """Tekoalypeli voi paivittaa muistinsa kierroksen jalkeen."""
        pass

    @staticmethod
    def _onko_ok_siirto(siirto):
        return siirto in ("k", "p", "s")
