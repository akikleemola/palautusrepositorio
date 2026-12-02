# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    VOITTO_RAJA = 3

    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self.peli_paattynyt():
            raise ValueError("Peli on jo päättynyt")

        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
            return None
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
            return 1

        self.tokan_pisteet = self.tokan_pisteet + 1
        return 2

    def peli_paattynyt(self):
        return (
            self.ekan_pisteet >= self.VOITTO_RAJA
            or self.tokan_pisteet >= self.VOITTO_RAJA
        ) and (
            self.ekan_pisteet - self.tokan_pisteet >= 2
            or self.tokan_pisteet - self.ekan_pisteet >= 2
        )

    def voittaja(self):
        if self.ekan_pisteet >= self.VOITTO_RAJA:
            return 1
        if self.tokan_pisteet >= self.VOITTO_RAJA:
            return 2
        return None

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if (
            eka == "k"
            and toka == "s"
            or eka == "s"
            and toka == "p"
            or eka == "p"
            and toka == "k"
        ):
            return True

        return False
