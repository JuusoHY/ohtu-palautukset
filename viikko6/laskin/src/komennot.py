"""Laskimen komento-oliot."""


class Kumoa:
    def __init__(self):
        self._edellinen_komento = None

    def aseta_edellinen(self, komento):
        self._edellinen_komento = komento

    def voi_kumota(self):
        return self._edellinen_komento is not None

    def suorita(self):
        if self._edellinen_komento is None:
            return

        komento = self._edellinen_komento
        self._edellinen_komento = None
        komento.kumoa()


class Laskukomento:
    def __init__(self, sovelluslogiikka, lue_syote, kumoa_komento):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._kumoa_komento = kumoa_komento
        self._edellinen_arvo = None

    def _lue_luku(self):
        try:
            return int(self._lue_syote())
        except (ValueError, TypeError):
            return 0

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._laske()
        self._kumoa_komento.aseta_edellinen(self)

    def kumoa(self):
        if self._edellinen_arvo is not None:
            self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)
            self._edellinen_arvo = None


class Summa(Laskukomento):
    def _laske(self):
        self._sovelluslogiikka.plus(self._lue_luku())


class Erotus(Laskukomento):
    def _laske(self):
        self._sovelluslogiikka.miinus(self._lue_luku())


class Nollaus(Laskukomento):
    def _laske(self):
        self._sovelluslogiikka.nollaa()