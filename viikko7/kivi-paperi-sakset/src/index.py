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

        vastaus = input().strip()
        peli = luo_peli(vastaus)

        if peli is None:
            break

        print(
            "Peli loppuu, kun jommallakummalla pelaajalla on vähintään "
            "kolme voittoa ja vähintään kahden voiton johto. "
            "Virheellinen siirto eli jokin muu kuin k, p tai s lopettaa "
            "pelin."
        )

        peli.pelaa()


if __name__ == "__main__":
    main()
