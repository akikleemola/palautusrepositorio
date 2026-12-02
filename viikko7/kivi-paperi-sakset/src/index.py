from pelitehdas import luo_peli


def main():
    while True:
        print(
            "Valitse pelataanko"
            "\n (a) Ihmistä vastaan"
            "\n (b) Tekoälyä vastaan"
            "\n (c) Parannettua tekoälyä vastaan"
            "\nMuilla valinnoilla lopetetaan"
        )

        vastaus = input()
        peli = luo_peli(vastaus)

        if peli is None:
            break

        print(
            "Peli päättyy, kun pelaaja antaa virheellisen siirron "
            "tai jompikumpi pelaaja saavuttaa viisi voittoa."
        )
        peli.pelaa()


if __name__ == "__main__":
    main()
