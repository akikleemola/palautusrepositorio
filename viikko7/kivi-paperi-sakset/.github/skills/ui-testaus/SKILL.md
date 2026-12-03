---
name: ui-testaus
description: 'Testaa kivi-paperi-sakset-sovelluksen web-käyttöliittymä selaimella. Käytä kun käyttöliittymää muutetaan tai pyydetään tarkistamaan, että käyttöliittymä tai sovellus toimii.'
---

# Käyttöliittymän testaus

1. Käynnistä sovellus projektin juuresta komennolla
   `uv run python src/web.py`, ellei se ole jo käynnissä.
   Oletusosoite on http://127.0.0.1:5000.

2. Avaa sovellus selaimella Playwright MCP:n avulla.
   Tee tarkistukset oikeasti selaimessa.

3. Pelaa yksi peli loppuun jokaisessa pelimoodissa:
   kaksinpeli, tavallinen tekoäly ja parannettu tekoäly.

4. Tarkista pisteiden, kierroshistorian ja voittajailmoituksen
   oikeellisuus. Peli päättyy, kun pelaajalla on vähintään
   kolme voittoa ja vähintään kahden voiton johto.

5. Testaa kaksinpelissä myös tasapeli ja jatkoa vaativa peli:
   etene tilanteeseen 2–2 ja siitä tilanteisiin 3–2, 3–3,
   3–4 ja 3–5. Pelin tulee jatkua tilanteessa 3–2 ja päättyä
   tilanteessa 3–5 pelaajan 2 voittoon.

6. Tarkista virheellisen syötteen käsittely, jos käyttöliittymä
   sallii sellaisen syöttämisen. Muuten mainitse tämä raportissa.

7. Raportoi testatut tilanteet ja kunkin lopputulos.
   Kerro löydetyt ongelmat ja mahdolliset testaamatta jääneet asiat.
   Älä korjaa tiedostoja pelkän testauspyynnön perusteella.