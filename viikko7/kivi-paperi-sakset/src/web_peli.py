from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


PELIMUODOT = {
    "kaksinpeli": "Kaksinpeli",
    "tekoaly": "Tavallinen tekoäly",
    "parempi_tekoaly": "Parannettu tekoäly",
}
SIIRROT = ("k", "p", "s")


class WebPeli:
    def __init__(self, pelimuoto):
        if pelimuoto not in PELIMUODOT:
            raise ValueError("Tuntematon pelimuoto")

        self.pelimuoto = pelimuoto
        self.tuomari = Tuomari()
        self.viimeisin_kierros = None
        self.kierroshistoria = []
        self._ensimmainen_kierros = True

        if pelimuoto == "tekoaly":
            self._tekoaly = Tekoaly()
        elif pelimuoto == "parempi_tekoaly":
            self._tekoaly = TekoalyParannettu(10)
        else:
            self._tekoaly = None

    @property
    def peli_paattynyt(self):
        return self.tuomari.peli_paattynyt()

    @property
    def voittaja(self):
        return self.tuomari.voittaja()

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        if self.peli_paattynyt:
            raise ValueError("Peli on jo päättynyt")

        if ekan_siirto not in SIIRROT:
            raise ValueError("Ensimmäisen pelaajan siirto ei kelpaa")

        if self.pelimuoto == "kaksinpeli":
            if tokan_siirto not in SIIRROT:
                raise ValueError("Toisen pelaajan siirto ei kelpaa")
        else:
            tokan_siirto = self._tekoaly.anna_siirto()
            if not self._ensimmainen_kierros:
                self._tekoaly.aseta_siirto(ekan_siirto)
            self._ensimmainen_kierros = False

        kierroksen_voittaja = self.tuomari.kirjaa_siirto(
            ekan_siirto, tokan_siirto
        )
        self.viimeisin_kierros = {
            "eka": ekan_siirto,
            "toka": tokan_siirto,
        }
        self.kierroshistoria.append(
            {
                "numero": len(self.kierroshistoria) + 1,
                "eka": ekan_siirto,
                "toka": tokan_siirto,
                "voittaja": kierroksen_voittaja,
            }
        )
