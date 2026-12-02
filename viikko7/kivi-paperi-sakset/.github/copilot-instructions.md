# Projektin ohjeet

- Projekti käyttää Pythonia ja uv:ta.
- Asenna riippuvuudet komennolla `uv sync`.
- Lisää tarvittavat riippuvuudet komennolla `uv add`.
- Konsolipeli käynnistyy projektin juuresta komennolla
  `uv run python src/index.py`.
- Käytä nykyisiä luokkia ja toimintoja mahdollisimman paljon.
- Älä toteuta pelilogiikkaa uudelleen web-käyttöliittymään.
- Hyödynnä erityisesti nykyistä Tuomari-luokkaa ja tekoälyluokkia.
- Pidä käyttöliittymän käsittely erillään pelilogiikasta.
- Web-käyttöliittymän Robot Framework -testit ajetaan projektin juuresta komennolla
  `bash run_robot_tests.sh`. Testit käyttävät Browser-kirjastoa; asenna sen selain
  komennolla `uv run rfbrowser install chromium`.