---
description: Katselmoi koko kivi-paperi-sakset-projekti, sen arkkitehtuuri, testit ja tietoturva.
---

# Koko projektin koodikatselmointi

Toimi ohjelmistotuotannon koodikatselmoijana.

Tee perusteellinen katselmointi KOKO projektista.

## Pakollinen työskentelytapa

1. Katselmointi koskee koko nykyistä workspacea, ei vain viimeisimpiä muutoksia.
2. Älä rajaa katselmointia git diffiin tai uusimpiin committeihin.
3. Muodosta ensin luettelo kaikista projektin lähdekoodi- ja testitiedostoista.
4. Käy jokainen lähdekoodi- ja testitiedosto kokonaan läpi.
5. Tarkista myös tarpeelliset HTML-, PowerShell-, konfiguraatio- ja riippuvuustiedostot.
6. Voit jättää tarkastamatta generoidut .venv-, __pycache__- ja robot-results-hakemistot.
7. Tee katselmointi itse. ÄLÄ delegoi sitä aliagentille.
8. ÄLÄ muuta, luo tai poista projektin tiedostoja katselmoinnin aikana.
9. ÄLÄ tee Git-committia tai GitHub-pushia.
10. Älä oleta tiedoston olevan kunnossa pelkän nimen tai testituloksen perusteella. Lue sen sisältö.

## 1. Suunnitteluperiaatteet

Arvioi erityisesti:

- Template Method -rakenteen toteutus
- Pelitehtaan käyttö
- Toisteinen koodi (DRY)
- Turhat riippuvuudet ja kytkennät
- Vastuiden jakautuminen luokkien välillä
- Ylläpidettävyys
- Pelilogiikan ja käyttöliittymän erottaminen
- Konsoli- ja web-version yhteinen logiikka
- Ymmärrettävyys ja nimeäminen

Tarkastele toteutusta Ohjelmistotuotanto-kurssin osan 4 suunnitteluperiaatteiden näkökulmasta.

## 2. Testien kattavuus ja laatu

Tarkista:

- Python-yksikkötestien kattavuus
- Robot Framework -selaintestien kattavuus
- Testien luotettavuus ja riippumattomuus
- Turha testitoisteisuus
- Mahdolliset puuttuvat reunatapaukset
- Kaikki kolme pelimoodia
- Kierroslaskuri
- Tasapelit
- Virheellinen syöte
- Uuden pelin aloitus
- Pelin päättyminen vähintään kolmeen voittoon ja kahden voiton johtoon
- Lisäsiirtojen estäminen päättyneen pelin jälkeen

Erota selkeästi testatut ja testaamatta jääneet tilanteet.

## 3. Tietoturva

Tarkista ainakin:

- Onko Flaskissa debug=True
- Onko kovakoodattuja salaisuuksia
- Validoidaanko kaikki käyttäjän syötteet
- Voiko virheellisellä HTTP-pyynnöllä ohittaa pelin sääntöjä
- Istuntojen ja pelitilan käsittely
- Mahdolliset CSRF-riskit
- Riippuvuuksien ja palvelimen turvallinen käyttö
- Virheilmoitusten sisältämät tiedot

Älä väitä haavoittuvuutta varmaksi, jos sen olemassaoloa ei voi osoittaa.

## 4. Raportin muoto

Kirjoita raportti Markdown-muodossa seuraavin osioin:

### A. Tarkastuksen laajuus

Luettele ensin kaikki tunnistetut lähdekoodi- ja testitiedostot.

Kerro, miten varmistit, että jokainen tuli luetuksi.

### B. Suunnitteluperiaatteet

Luettele havainnot ja korjausehdotukset.

### C. Testien kattavuus ja laatu

Luettele havainnot ja korjausehdotukset.

### D. Tietoturva

Luettele havainnot ja korjausehdotukset.

### E. Korjausehdotusten tärkeysjärjestys

Luokittele löydökset vakavuuden mukaan:

- Kriittinen
- Merkittävä
- Pieni

Suosittele lopuksi yksi konkreettinen löydös, joka olisi hyvä korjata ensimmäisenä.

### F. Kaikki läpikäydyt tiedostot

Luettele jokainen tarkastettu tiedosto erikseen.

## Yksittäisen löydöksen muoto

Jokaisesta löydöksestä on ilmoitettava:

- Vakavuus
- Tiedoston polku
- Tarkat rivinumerot
- Mikä ongelma on
- Miksi se on ongelma
- Konkreettinen korjausehdotus

Jos jollakin tarkastelun osa-alueella ei löydy huomautettavaa, sano se selvästi ja perustele miksi.

Älä keksi löydöksiä väkisin.

## Lopuksi

Kerro erikseen:

1. Kävitkö varmasti läpi kaikki lähdekoodi- ja testitiedostot?
2. Delegoitko mitään työtä aliagentille?
3. Muutitko yhtään tiedostoa?
4. Oliko raportti yllä pyydetyssä muodossa?
5. Mikä yksi löydös kannattaa korjata seuraavaksi?

Älä aloita korjauksia. Odota käyttäjän seuraavia ohjeita.

## Tarkennus: koko projektin tarkastaminen

Edellinen katselmointi aloitettiin git diff- ja git show
-komennoilla. Se ei vastannut täysin tehtävänannon vaatimuksia.

Noudata seuraavassa katselmoinnissa erityisesti näitä sääntöjä:

1. ÄLÄ aloita git diff-, git show- tai git log -komennoilla.
2. ÄLÄ rajaa tarkastelua viimeisimpiin muutoksiin.
3. Listaa ensin kaikki projektin lähdekoodi- ja testitiedostot.
4. Lue kaikki listatut tiedostot kokonaan.
5. Tarkista myös projektin HTML-, konfiguraatio- ja testiskriptit.
6. Tee katselmointi itse, ilman aliagentteja.
7. Älä muuta projektin tiedostoja.
8. Ilmoita JOKAISESTA löydöksestä tarkka tiedostopolku
   ja NUMEERINEN riviväli, esimerkiksi src/web.py:35-48.
9. Pelkkä tiedostonimen mainitseminen ei riitä.
10. Älä merkitse tiedostoa kokonaan luetuksi, jos olet lukenut
    siitä vain osan.
11. Käsittele suunnitteluperiaatteet, testien laadun
    ja tietoturvan havainnot erillisissä osioissa.
12. Jos jossakin osa-alueessa ei ole huomautettavaa,
    ilmoita se perusteluineen.
13. Raportin lopussa tulee olla täydellinen luettelo
    tarkastetuista tiedostoista.

Tarkista myös uudelleen aiemmat kolme havaintoa:
- pelitilojen mahdollinen muistivuoto
- konsolipelin vanhentunut ohjeteksti
- CSRF-suojauksen puuttuminen

Vahvista niiden olemassaolo lähdekoodista.
Älä oleta aiempaa raporttia automaattisesti oikeaksi.

Älä tee korjauksia. Anna vain katselmointiraportti.
