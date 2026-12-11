# Kivi-paperi-sakset

## Web-pelin käynnistäminen

Käynnistä web-peli projektin juurihakemistosta:

```powershell
uv run python src/web.py
```

Peli toimii paikallisesti osoitteessa http://127.0.0.1:5001. Valitse ensin
pelimuoto: ihminen vastaan ihminen, helppo tekoäly tai parannettu tekoäly.

## Konsolipelin käynnistäminen

```powershell
uv run python src/index.py
```

## Testien ajaminen

```powershell
$env:PYTHONPATH = "src"
uv run python -m unittest discover -s tests
```
