import os
import secrets
import uuid

from flask import Flask, abort, redirect, render_template, request, session, url_for

from web_peli import PELIMUODOT, SIIRROT, WebPeli


app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
_pelit = {}
SIIRTO_NIMET = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}


def _hae_peli():
    peli_id = session.get("peli_id")
    if peli_id is None:
        return None
    return _pelit.get(peli_id)


def _nayta_sivu(virhe=None, status=200):
    peli = _hae_peli()
    return (
        render_template(
            "index.html",
            peli=peli,
            pelimuodot=PELIMUODOT,
            siirto_nimet=SIIRTO_NIMET,
            virhe=virhe,
        ),
        status,
    )


@app.get("/")
def etusivu():
    return _nayta_sivu()


@app.post("/aloita")
def aloita():
    pelimuoto = request.form.get("pelimuoto")
    if pelimuoto not in PELIMUODOT:
        return _nayta_sivu("Valitse jokin pelimuodoista.", 400)

    vanha_id = session.get("peli_id")
    if vanha_id is not None:
        _pelit.pop(vanha_id, None)

    peli_id = uuid.uuid4().hex
    _pelit[peli_id] = WebPeli(pelimuoto)
    session["peli_id"] = peli_id
    return redirect(url_for("etusivu"))


@app.post("/siirto")
def siirto():
    peli = _hae_peli()
    if peli is None:
        return _nayta_sivu("Aloita ensin uusi peli.", 400)
    if peli.peli_paattynyt:
        return _nayta_sivu("Peli on jo päättynyt. Aloita uusi peli.", 409)

    ekan_siirto = request.form.get("eka")
    if ekan_siirto not in SIIRROT:
        return _nayta_sivu("Valitse siirroksi kivi, paperi tai sakset.", 400)

    tokan_siirto = None
    if peli.pelimuoto == "kaksinpeli":
        tokan_siirto = request.form.get("toka")
        if tokan_siirto not in SIIRROT:
            return _nayta_sivu("Valitse myös toisen pelaajan siirto.", 400)

    peli.pelaa_kierros(ekan_siirto, tokan_siirto)
    return redirect(url_for("etusivu"))


@app.post("/uudelleen")
def uudelleen():
    peli_id = session.pop("peli_id", None)
    if peli_id is not None:
        _pelit.pop(peli_id, None)
    return redirect(url_for("etusivu"))


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5000)))
