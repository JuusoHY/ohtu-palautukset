# Viikko 7, tehtävä 6: MCP ja skillit

## Playwright MCP:n käyttöönotto

Kokeilin Playwright MCP -palvelinta kivi-paperi-sakset-pelin
käyttöliittymän testaamiseen VS Codessa.

Käyttöönotossa tuli vastaan muutamia ongelmia.
Node.js ei ensin ollut asennettuna, ja Windowsin
MSI-asennus epäonnistui virheeseen 1603.
Sain Node.js:n toimimaan Windows ARM64 -ZIP-paketilla.

PowerShell esti npx.ps1-skriptin suorittamisen.
Ongelma ratkesi käyttämällä npx.cmd-komentoa
muuttamatta PowerShellin suorituspolitiikkaa.

Ensimmäisellä Playwright MCP -käynnistyksellä
selain puuttui, joten se piti asentaa erikseen.
Myöhemmin selainprofiilin lukitus aiheutti ongelmia.
MCP-asetuksiin lisättiin --isolated, jonka avulla
erilliset testausistunnot voitiin suorittaa.

## Miten selaintestaus onnistui?

Copilot käytti Playwright MCP:n selaintyökaluja
pelin avaamiseen, painikkeiden klikkaamiseen,
valintojen tekemiseen ja sivun tilan lukemiseen.

Kaikki kolme pelimuotoa testattiin:

- Ihminen vastaan ihminen
- Ihminen vastaan helppo tekoäly
- Ihminen vastaan parannettu tekoäly

Pelit pelattiin selaimessa loppuun.

Kaksinpelissä tarkistettiin myös lopetussäännön
rajatilanteita: esimerkiksi 2–0 ja 3–2 eivät
päätä peliä, mutta 3–0 päättää.

Lisäksi tarkistettiin tasapelit, pisteet,
kierroslaskuri, uuden pelin aloittaminen,
voittajan näyttäminen ja päättyneen pelin
siirtokontrollien poistuminen.

Virheellinen syöte kokeiltiin myös selaimen
normaalien valintojen ohi. Palvelin esti sen.

## Mitä ongelmia testauksessa ilmeni?

Ensimmäisessä testauksessa Playwrightin selain
piti asentaa erikseen. Toisessa kokeilussa
selainprofiilin lukitus esti MCP-selaimen
käytön, jolloin agentti käytti vaihtoehtoista
integroitua Playwright-selainta.

Myöhemmässä testauksessa Playwright MCP toimi
varsinaisilla browser_navigate-, browser_snapshot-,
browser_click-, browser_select_option- ja
browser_evaluate-työkaluilla.

Käyttöliittymämuutoksen jälkeen vanha Flask-palvelin
näytti ensin aiemman HTML-version. Agentti käynnisti
palvelimen uudelleen ja uusi teksti tuli näkyviin.

Agentti törmäsi myös liian yleiseen painikevalitsimeen,
joka vastasi kahta eri painiketta. Tarkempi valitsin
ratkaisi ongelman.

Robot Framework -testit epäonnistuivat eräässä
Copilotin ajossa, koska koneen vanha ChromeDriver
ei sopinut asennettuun Chrome-versioon. Projektin
run_robot_tests.ps1-skripti ratkaisee ongelman
sallimalla yhteensopivan ajurin käytön.

## UI-testaus-skill

Projektia varten luotiin tiedosto

.github/skills/ui-testaus/SKILL.md

Skillin tarkoitus on ohjata agenttia testaamaan
käyttöliittymä aina näkyvien muutosten jälkeen.

Se sisältää ohjeet Flask-sovelluksen käynnistämiseen,
Playwright MCP:n käyttämiseen, kaikkien kolmen
pelimuodon testaamiseen, lopetussäännön
rajatilanteisiin sekä tulosten raportointiin.

Aluksi skill ei näkynyt VS Coden /skills-listassa.
Kun projektikansio avattiin oikein ja VS Code
ladattiin uudelleen, skill löytyi.

Skillin toimintaa kokeiltiin myös erikseen.
Agentti luki ui-testaus-skillin ja testasi
selaimessa pelin toiminnallisuutta.

## Käynnistyikö skill automaattisesti?

Kyllä. Pyysin agenttia tekemään pienen
käyttöliittymäparannuksen ja testaamaan pelin,
mutta en käyttänyt /ui-testaus-komentoa.

Agentin työskentelylokissa näkyi
Read skill ui-testaus ennen HTML-muutosta.

Agentti päivitti aloitusnäkymän ohjetekstin
ja testasi muutoksen Playwright MCP:llä.

Tämän perusteella skillin automaattinen
valinta toimi tässä kokeilussa.

Automaattinen valinta riippuu kuitenkin
tehtävänannosta ja skillin kuvauksesta,
eikä sitä voi pitää taattuna kaikissa tilanteissa.

## Skill, prompt ja projektin yleiset ohjeet

Projektin copilot-instructions.md sisältää
yleisiä työskentelysääntöjä. Ne koskevat
agentin toimintaa projektissa laajemmin.

Katselmointiprompti on erillinen komento,
jolla voidaan pyytää tietty koodikatselmointi.

UI-testaus-skill taas kuvaa uudelleenkäytettävän
työvaiheen, jonka agentti voi valita automaattisesti
tehtävän perusteella tai jota voidaan kutsua
erikseen nimeltä.

Skill sopii siksi toistuvaan käyttöliittymätestaukseen,
kun taas prompt sopii yksittäisen tarkasti määritellyn
tehtävän käynnistämiseen.

## Mitä opin?

Opin, että MCP-palvelin antaa agentille mahdollisuuden
käyttää oikeaa selainta, eikä sen tarvitse päätellä
käyttöliittymän toimintaa pelkästään lähdekoodista.

Selainpohjainen testaus paljasti myös käytännön
ongelmia, kuten vanhan palvelinprosessin,
selainprofiilin lukituksen ja epäselvät valitsimet.

Skillien avulla samat testausohjeet voidaan
säilyttää projektissa ja käyttää uudelleen.

Tärkeää on silti tarkistaa agentin lokista,
käyttikö se todella oikeaa MCP-työkalua ja
mitkä tilanteet se testasi käytännössä.
