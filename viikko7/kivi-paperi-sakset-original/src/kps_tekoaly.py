from kivi_paperi_sakset import KiviPaperiSakset


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly):
        self._tekoaly = tekoaly
        self._ensimmainen_kierros = True

    def _toisen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {tokan_siirto}")

        if not self._ensimmainen_kierros:
            self._tekoaly.aseta_siirto(ensimmaisen_siirto)

        self._ensimmainen_kierros = False
        return tokan_siirto
