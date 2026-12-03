# Viikko 6, tehtävä 7: Suunnittele ensin, toteuta sitten

## Käytetty työkalu

GitHub Copilot, ensin Plan-tilassa ja myöhemmin toteutusvaiheessa.

## Millainen ensimmäinen suunnitelma oli ja mitä muutettiin?

Copilotin ensimmäinen suunnitelma sisälsi kolme vaihetta:

1. Yksittäisten kyselyehtojen jäsentäminen ja validointi.
2. AND- ja OR-ehtojen toteuttaminen sekä operaattorien etusija.
3. Integraatiotarkistukset ja dokumentaatio.

Pyysin Copilotia muuttamaan suunnitelmaa siten, että AND- ja
OR-operaattorien käsittely toteutetaan erillisinä vaiheina.
Pyysin myös testejä jokaisen vaiheen jälkeen.

Päivitetty suunnitelma sisälsi neljä vaihetta:

1. Yksittäiset ehdot ja validointi.
2. AND-ehtojen käsittely.
3. OR-ehtojen käsittely ja operaattorien etusija.
4. Integraatiotarkistukset ja dokumentaatio.

Näin toteutusta pystyi testaamaan pienemmissä osissa.

## Noudattiko agentti suunnitelmaa?

Copilotin toteutus eteni päivitetyn suunnitelman mukaisesti.
Se teki atomiehtojen jäsennyksen ensin, sen jälkeen AND-ehdot,
OR-ehdot ja lopuksi dokumentaation sekä integraatiotarkistukset.

Alussa tiedostojen muuttaminen epäonnistui, koska agentti oli
vielä Plan-tilassa. Toteutus jatkui tilan vaihtamisen jälkeen.

Ensimmäinen testikomento epäonnistui myös, koska Python ei löytänyt
src-hakemiston moduuleja. Copilot korjasi testausympäristön
asettamalla PYTHONPATH-muuttujan.

Lopuksi kaikki 19 yksikkötestiä menivät läpi. Molemmat tehtävän
esimerkkikyselyt palauttivat oikeat pelaajat: 3 ja 9 pelaajaa.
Myös aikaisempien tehtävien testit ja tarkistukset toimivat.

## Oliko koodi ymmärrettävää ja rakenteeltaan selkeää?

Toteutuksen rakenne vaikuttaa selkeältä siinä mielessä, että
merkkijonon jäsentäminen on erotettu omaksi query_parser.py-moduuliksi.

Parseri käyttää olemassa olevaa QueryBuilder-luokkaa eikä
toteuta pelaajien vertailulogiikkaa uudelleen. AND-ehtojen
käsitteleminen ennen OR-ehtoja tekee operaattorien etusijan
toteutustavasta perustellun.

Yksikkötestit ja QUERY_LANGUAGE.md-dokumentaatio helpottavat
koodin toiminnan ymmärtämistä.

## Mitä tehtävä opetti?

Tehtävä havainnollisti, miten kyselykieli voidaan rakentaa
olemassa olevien luokkien päälle ilman niiden logiikan kopiointia.

Lisäksi suunnittelun jakaminen pieniin testattaviin vaiheisiin
auttoi seuraamaan toteutuksen etenemistä ja havaitsemaan virheet
ajoissa. Myös Pythonin moduulien hakupolun merkitys tuli esille
testien suorittamisen yhteydessä.

## Lopputulos

Toteutukseen lisättiin parse()-funktio, yksikkötestit,
integraatiotarkistukset sekä QUERY_LANGUAGE.md-dokumentaatio,
joka sisältää Mermaid-kaavioita.