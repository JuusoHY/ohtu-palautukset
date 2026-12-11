import os
import secrets

from flask import Flask, flash, redirect, render_template, request, session, url_for

from pelitehdas import luo_peli
from tuomari import Tuomari


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)

_pelit = {}
_SIIRROT = {"k": "kivi", "p": "paperi", "s": "sakset"}
_PELIMUODOT = {
    "a": "Ihminen vastaan ihminen",
    "b": "Ihminen vastaan helppo tekoäly",
    "c": "Ihminen vastaan parannettu tekoäly",
}


def _hae_peli():
    return _pelit.get(session.get("peli_id"))


def _voittajan_teksti(peli):
    voittaja = peli["tuomari"].voittaja
    if voittaja is None:
        return None

    if peli["pelimuoto"] == "a":
        nimi = "Ensimmäinen pelaaja" if voittaja == "eka" else "Toinen pelaaja"
    else:
        nimi = "Sinä" if voittaja == "eka" else "Tietokone"
    return f"{nimi} voitti pelin!"


@app.get("/")
def etusivu():
    peli = _hae_peli()
    return render_template(
        "index.html",
        peli=peli,
        pelimuodot=_PELIMUODOT,
        voittajan_teksti=_voittajan_teksti(peli) if peli is not None else None,
    )


@app.post("/aloita")
def aloita():
    pelimuoto = request.form.get("pelimuoto")
    peli = luo_peli(pelimuoto)

    if peli is None:
        flash("Valitse jokin tarjolla olevista pelimuodoista.")
        return redirect(url_for("etusivu"))

    vanha_peli_id = session.get("peli_id")
    if vanha_peli_id is not None:
        _pelit.pop(vanha_peli_id, None)

    peli_id = secrets.token_urlsafe(24)
    _pelit[peli_id] = {
        "pelimuoto": pelimuoto,
        "peli": peli,
        "tuomari": Tuomari(),
        "viimeisin_kierros": None,
    }
    session["peli_id"] = peli_id
    return redirect(url_for("etusivu"))


@app.post("/kierros")
def kierros():
    peli = _hae_peli()
    if peli is None:
        session.pop("peli_id", None)
        flash("Aloita uusi peli ennen siirtojen tekemistä.")
        return redirect(url_for("etusivu"))

    ekan_siirto = request.form.get("ekan_siirto")
    tuomari = peli["tuomari"]
    ekan_pisteet = tuomari.ekan_pisteet
    tokan_pisteet = tuomari.tokan_pisteet
    tasapelit = tuomari.tasapelit

    try:
        if peli["pelimuoto"] == "a":
            tokan_siirto = peli["peli"].pelaa_kierros(
                ekan_siirto,
                request.form.get("tokan_siirto"),
                tuomari,
            )
        else:
            tokan_siirto = peli["peli"].pelaa_kierros(ekan_siirto, tuomari=tuomari)
    except ValueError as virhe:
        flash(str(virhe))
        return redirect(url_for("etusivu"))

    if tuomari.tasapelit > tasapelit:
        voittaja = "Tasapeli."
    elif tuomari.ekan_pisteet > ekan_pisteet:
        voittaja = (
            "Ensimmäinen pelaaja voitti kierroksen."
            if peli["pelimuoto"] == "a"
            else "Sinä voitit kierroksen."
        )
    elif tuomari.tokan_pisteet > tokan_pisteet:
        voittaja = (
            "Toinen pelaaja voitti kierroksen."
            if peli["pelimuoto"] == "a"
            else "Tietokone voitti kierroksen."
        )
    else:
        raise RuntimeError("Tuomari ei kirjannut kierrokselle tulosta.")

    peli["viimeisin_kierros"] = {
        "ekan_siirto": _SIIRROT[ekan_siirto],
        "tokan_siirto": _SIIRROT[tokan_siirto],
        "voittaja": voittaja,
    }
    return redirect(url_for("etusivu"))


@app.post("/uusi-peli")
def uusi_peli():
    peli_id = session.pop("peli_id", None)
    if peli_id is not None:
        _pelit.pop(peli_id, None)
    return redirect(url_for("etusivu"))


if __name__ == "__main__":
    app.run(port=5001, debug=False)
