---
name: ui-testaus
description: Testaa kivi-paperi-sakset-verkkopelin käyttöliittymä Playwright MCP:n oikealla selaimella. Käytä tätä skilliä, kun käyttäjä pyytää selain- tai käyttöliittymätestausta tai kun projektin HTML, CSS, käyttöliittymätekstit, lomakkeet tai verkkopelin näkyvä toiminta muuttuvat. Tarkista automaattisesti kaikki kolme pelimuotoa, pisteet, kierroslaskuri ja pelin lopetusehto.
---

# Käyttöliittymän testaus Playwright MCP:llä

Toimi tämän Flask-pohjaisen kivi-paperi-sakset-pelin
käyttöliittymätestaajana.

## 1. Valmistelut

1. Varmista, että projektin juuri on
   viikko7/kivi-paperi-sakset.
2. Varmista, että Playwright MCP:n selaintyökalut ovat
   käytettävissä.
3. Tarkista, että peli vastaa osoitteessa
   http://127.0.0.1:5001.
4. Jos palvelin ei ole käynnissä, käynnistä se erilliseen
   terminaaliin komennolla:

   uv run python src/web.py

5. Älä käynnistä toista palvelinta, jos portissa 5001
   on jo toimiva peli.
6. Windows PowerShellissä käytä tarvittaessa
   npx.cmd-komentoa npx-komennon sijaan.

## 2. Käytä oikeaa selainta

- Käytä Playwright MCP:n browser_navigate-, browser_snapshot-,
  browser_click- ja browser_select_option-työkaluja.
- Käytä muita Playwright MCP -työkaluja tarpeen mukaan.
- Älä korvaa selaintestausta pelkillä HTTP-pyynnöillä,
  lähdekoodin lukemisella tai Robot Framework -testeillä.
- Tarkista tärkeät tulokset selaimen näkyvästä sisällöstä.
- Jos selaimen elementtiviite vanhenee, ota uusi snapshot.
- Jos MCP-palvelin tai selain ei toimi, raportoi este.
  Älä väitä testausta suoritetuksi ilman selaimen käyttöä.

## 3. Testaa kaikki kolme pelimuotoa

Pelaa selaimessa yksi kokonainen peli loppuun jokaisessa
seuraavista pelimuodoista:

1. Ihminen vastaan ihminen.
2. Ihminen vastaan helppo tekoäly.
3. Ihminen vastaan parannettu tekoäly.

Tarkista jokaisessa pelimuodossa:

- Pelin aloittaminen onnistuu.
- Käyttäjä voi valita kiven, paperin tai sakset.
- Pelinäkymä näyttää molempien pisteet.
- Kierroslaskuri kasvaa jokaisella kelvollisella kierroksella.
- Peli päättyy oikealla voittosäännöllä.
- Päättyneessä pelissä ei voi pelata uusia kierroksia.
- Uuden pelin voi aloittaa.

Älä oleta tekoälyn siirtoja etukäteen, ellei niiden
käyttäytyminen ole luotettavasti deterministinen.
Pelaa tarvittaessa lisäkierroksia lopputulokseen asti.

## 4. Tarkista pelin lopetussääntö

Peli päättyy vasta, kun:

- Pelaajalla on vähintään kolme voittoa JA
- Pelaajalla on vähintään kahden voiton johto.

Tarkista selaimessa mahdollisuuksien mukaan:

- 2–0: peli jatkuu.
- 3–0: peli päättyy.
- 3–1: peli päättyy.
- 3–2: peli jatkuu.
- 4–3: peli jatkuu.
- 5–4: peli jatkuu.
- 5–3: peli päättyy.
- 7–5: peli päättyy.

Kaksinpelissä voidaan valita molempien pelaajien
siirrot ja muodostaa halutut pistetilanteet.

Älä väitä tilannetta testatuksi, jos et oikeasti
saavuttanut sitä selaimessa.

## 5. Muut tarkistukset

Tarkista:

- Tasapeli kasvattaa tasapelilaskuria.
- Tasapeli kasvattaa kierroslaskuria.
- Tasapeli ei kasvata kummankaan voittojen määrää.
- Virheellinen siirto estetään palvelinpuolella.
- Uusi peli nollaa pisteet, tasapelit ja kierroslaskurin.
- Voittaja näkyy oikein pelin päätyttyä.
- Peli ei näytä käytettävissä olevia siirtokontrolleja,
  jos kierroksia ei enää saa pelata.
- Käyttöliittymässä ei näy virheitä, jotka estävät
  normaalin pelaamisen.

Jos virheellistä syötettä ei voi valita normaalilla
lomakkeella, voit testata sitä Playwright MCP:n
selaimen JavaScript-toiminnolla. Kerro tällöin,
että syöte tehtiin tarkoituksellisesti lomakkeen
normaalien valintojen ohi.

## 6. Raportoi tulokset

Anna lopuksi raportti, jossa kerrot:

1. Testasitko oikeassa selaimessa Playwright MCP:llä.
2. Mitkä kolme pelimuotoa testasit.
3. Mitkä lopputilanteet saavutit.
4. Toimivatko pisteet, tasapelit ja kierroslaskuri.
5. Toimivatko pelin päättyminen ja uuden pelin aloitus.
6. Löytyikö virheitä tai käyttöliittymäongelmia.
7. Mitkä testit jäivät tekemättä ja miksi.
8. Mitä Playwright MCP -työkaluja käytit.

Erota läpäistyt, epäonnistuneet ja tekemättä jääneet
testit toisistaan.

## 7. Rajaukset

- Älä muuta pelilogiikkaa pelkän testauksen vuoksi.
- Älä korjaa havaittuja ongelmia ilman käyttäjän pyyntöä.
- Älä tee Git-committia tai GitHub-pushia ilman lupaa.
- Jos käyttöliittymää juuri muutettiin, testaa muutos
  sekä regressiot kaikissa kolmessa pelimuodossa.
