---
description: Katselmoi koko projektin koodi ja testit
agent: agent
tools:
  - read/readFile
  - search/fileSearch
  - search/listDirectory
  - search/textSearch
---

Katselmoi nykyisen workspacen koko projekti ja raportoi löydökset
tässä keskustelussa.

## Työskentelytapa

1. Muodosta ensin luettelo kaikista projektin lähdekoodi- ja
   testitiedostoista. Huomioi myös HTML-tiedostot, ajoskriptit
   ja olennaiset asetustiedostot.
2. Lue jokainen luetteloimasi tiedosto kokonaan.
3. Älä rajaa katselmointia git diffiin tai viimeisimpiin muutoksiin.
4. Tee katselmointi itse. Älä delegoi työtä aliagentille.
5. Älä muuta tiedostoja äläkä tee korjauksia katselmoinnin aikana.
   Älä myöskään luo erillistä raporttitiedostoa.

## Tarkasteltavat näkökulmat

### Suunnitteluperiaatteet
Tarkista erityisesti toisteisuus, turhat riippuvuudet,
vastuiden jakautuminen ja olemassa olevan koodin hyödyntäminen.

### Toiminnallisuus ja testit
Tarkista ohjelman toiminta sekä testien kattavuus ja laatu.
Etsi puuttuvia rajatapauksia ja tarkista, että testit todella
varmistavat tarkoitetun käyttäytymisen.

### Tietoturva
Tarkista esimerkiksi debug-asetus, kovakoodatut salaisuudet,
istuntojen käsittely ja käyttäjän syötteiden validointi.
Perustele huomioiden merkitys tämän harjoitussovelluksen käytössä.

## Raportin muoto

- Käsittele jokainen näkökulma omassa osiossaan.
- Kerro jokaisesta löydöksestä tiedosto, rivinumerot, ongelma,
  sen vaikutus ja korjausehdotus.
- Jos näkökulmasta ei löydy huomautettavaa, kerro se perusteluineen.
- Luettele raportin lopussa kaikki läpikäydyt tiedostot.
- Jos jotakin tiedostoa ei voitu tarkistaa, kerro se erikseen.