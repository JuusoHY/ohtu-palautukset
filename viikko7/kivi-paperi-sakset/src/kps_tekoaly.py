from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly=None):
        self._tekoaly = tekoaly if tekoaly is not None else Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        siirto = self._valitse_toisen_siirto(ensimmaisen_siirto)
        print(f"Tietokone valitsi: {siirto}")
        return siirto

    def _valitse_toisen_siirto(self, ensimmaisen_siirto):
        return self._tekoaly.anna_siirto()

    def _kirjaa_ensimmaisen_siirto(self, ensimmaisen_siirto):
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)
