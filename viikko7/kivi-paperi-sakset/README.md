# Kivi-paperi-sakset

## Web-pelin käynnistäminen

Käynnistä web-peli projektin juurihakemistosta:

```powershell
uv run python src/web.py
```

Peli toimii paikallisesti osoitteessa http://127.0.0.1:5001. Valitse ensin
pelimuoto: ihminen vastaan ihminen, helppo tekoäly tai parannettu tekoäly.
Peli päättyy, kun jommallakummalla pelaajalla on vähintään kolme voittoa ja
vähintään kahden voiton johto. Esimerkiksi tilanteessa 3–2 peli jatkuu, mutta
tilanteessa 3–1 se päättyy. Tasapelit eivät kasvata voittojen määrää.
Päättyneen pelin jälkeen voi aloittaa uuden pelin.
Web-käyttöliittymä näyttää pelattujen hyväksyttyjen kierrosten määrän.
Tasapelit kasvattavat kierroslaskuria, mutta virheelliset tai päättyneen pelin
jälkeiset siirrot eivät.

## Konsolipelin käynnistäminen

```powershell
uv run python src/index.py
```

## Testien ajaminen

Python-yksikkötestit:

```powershell
$env:PYTHONPATH = "src"
uv run python -m unittest discover -s tests
```

Robot Frameworkin selaintestit voi ajaa yhdellä PowerShell-komennolla projektin
juurihakemistosta. Komento käynnistää web-palvelimen, ajaa testit ja sulkee
käynnistämänsä palvelimen:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\run_robot_tests.ps1
```

Selaintestit käyttävät Chromea ja SeleniumLibrarya. Testitulokset tallentuvat
`robot-results`-hakemistoon, joka on jätetty Gitin ulkopuolelle. Selenium
hakee selaimen kanssa yhteensopivan ChromeDriverin ja tallentaa sen välimuistiin.
Komennon `ExecutionPolicy Bypass` koskee vain tätä PowerShell-prosessia eikä
muuta koneen pysyvää suorituspolitiikkaa.
