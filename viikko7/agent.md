# Viikko 7, tehtävä 5: Kokemukset ohjelmointiagentista

## Käytetty työkalu

Käytin GitHub Copilot -agenttia VS Codessa. Projekti oli
kivi-paperi-sakset-peli, jonka olin edellisessä tehtävässä
refaktoroinut Template Method -rakenteen ja tehdasfunktion avulla.

## Päätyikö agentti toimivaan ratkaisuun?

Agentti toteutti pelille Flask-pohjaisen web-käyttöliittymän.
Pelissä säilyivät kaikki kolme pelimuotoa: kaksinpeli, helppo
tekoäly ja parannettu tekoäly.

Toteutuksen toimintaa tarkistettiin Python-yksikkötesteillä,
Robot Framework -selaintesteillä ja HTTP-kokeilla.

Projektin loppuvaiheessa Copilot raportoi 22 onnistunutta
Python-yksikkötestiä ja 8 onnistunutta Robot-selaintestiä.
Suoritin myös itse Robot-testit eräässä aiemmassa vaiheessa,
jolloin kaikki kuusi senhetkistä testiä menivät läpi.

## Kuinka paljon agenttia piti ohjata?

Jaoin työn pieniin vaiheisiin. Ensin agentti toteutti
web-käyttöliittymän ja sen jälkeen Robot Framework -testit.
Seuraavaksi pyysin viiden voiton lopetusehdon ja
kierroslaskurin.

Jokaiselle vaiheelle annettiin erilliset vaatimukset,
testausohjeet ja Git-commitia koskevat ohjeet.

Ympäristössä ilmeni ongelmia Pythonin moduulien hakupolun,
PowerShellin suorituspolitiikan ja ChromeDriverin versioiden
kanssa. Agentti selvitti niitä ja sai testit toimimaan.

## Kuinka hyviä testit olivat?

Agentti lisäsi sekä yksikkötestejä että oikeassa selaimessa
suoritettavia Robot Framework -testejä.

Testit kattoivat muun muassa pelin aloittamisen,
kaikki kolme pelimoodia, pisteiden laskennan,
tasapelit, virheelliset syötteet, kierroslaskurin,
uuden pelin aloittamisen ja pelin lopetusehdon.

Lopetussäännön muuttamisen jälkeen agentti päivitti
testit esimerkiksi pistetilanteille 3-0, 3-2,
5-4 ja 7-5.

Katselmoinnissa havaittiin silti testikattavuuden
parannuskohteita. Tämä osoitti, että testien suuri
määrä ei yksin takaa täydellistä kattavuutta.

## Oliko koodi ymmärrettävää ja miten alkuperäinen koodi muuttui?

Agentti hyödynsi olemassa olevia Tuomari- ja tekoälyluokkia
sekä pelin aiempaa rakennetta.

Konsolipelin rinnalle lisättiin Flask-palvelin,
HTML-käyttöliittymä ja web-pelin testit.

Pelilogiikkaa ei tarvinnut toteuttaa kokonaan uudelleen.
Koodin jakaminen erillisiin osiin helpotti ymmärtämistä,
mutta web-palvelimen istuntojen ja pelitilojen hallinta
toi projektiin myös uusia käsitteitä.

## Oliko oman lopetussääntömuutoksen tekeminen helppoa?

Lopetussäännön muuttaminen oli rakenteellisesti
melko suoraviivaista, koska sääntö oli keskitetty
Tuomari-luokkaan.

Sääntö muutettiin siten, että peli päättyy, kun
jommallakummalla on vähintään kolme voittoa ja
vähintään kahden voiton johto.

Uusi sääntö tarkistettiin 11 erillisellä pistetilanteella.
Tämän jälkeen Copilot päivitti vanhat testit vastaamaan
muuttunutta toimintaa.

## Noudattiko agentti katselmointipromptin ohjeita?

Projektiin luotiin uudelleenkäytettävä
.github/prompts/katselmointi.prompt.md.

Ensimmäinen katselmointi ei noudattanut ohjeita
täysin: agentti aloitti tarkastelemalla Git-muutoksia,
vaikka katselmoinnin piti koskea koko projektia.

Agentti luki myöhemmin projektin lähdekoodi- ja
testitiedostoja, mutta raportista puuttuivat
osassa löydöksistä tarkat rivinumerot.

Tämän vuoksi prompt-tiedoston ohjeita tarkennettiin.
Kokemus osoitti, että agentin työskentelytapaa
ja raportin muotoa pitää tarkistaa erikseen.

## Mitä katselmointi löysi?

Katselmoinnissa havaittiin kolme korjauskohdetta:

1. Web-palvelimen muistissa säilytettävät pelitilat
   voivat jäädä sinne tarpeettoman pitkäksi aikaa.
2. Konsolipelin ohjeteksti ei enää kuvannut
   uutta lopetussääntöä oikein.
3. Web-lomakkeista puuttui erillinen CSRF-suojaus.

Lisäksi havaittiin mahdollisia puutteita
Robot Framework -testien kattavuudessa.

Valitsin korjattavaksi konsolipelin vanhentuneen
ohjetekstin. Agentti korjasi sen ja lisäsi uuden
yksikkötestin. Korjauksen jälkeen kaikki 22
Python-testiä ja 8 Robot-testiä menivät läpi.

## Mitä opin?

Opin, että ohjelmointiagenttia kannattaa ohjata
selkeästi rajatuilla tehtävillä ja tarkistaa
jokaisen vaiheen tulos ennen jatkamista.

Automaattiset testit olivat erityisen hyödyllisiä,
kun pelin lopetusehtoa muutettiin kesken toteutuksen.

Opin myös, että katselmointipromptin kirjoittaminen
ei yksin riitä: pitää varmistaa, että agentti
todella noudattaa kaikkia sen ohjeita.

Git-commitit auttoivat säilyttämään toimivat
välivaiheet ja erottamaan agentin tekemät muutokset
myöhemmistä korjauksista.
