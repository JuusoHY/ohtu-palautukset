from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly


def luo_peli(tyyppi):
    """Luo valintaa vastaavan pelin tai palauttaa None."""

    peliluokat = {
        "a": KPSPelaajaVsPelaaja,
        "b": KPSTekoaly,
        "c": KPSParempiTekoaly,
    }

    peliluokka = peliluokat.get(tyyppi)

    return peliluokka() if peliluokka is not None else None
