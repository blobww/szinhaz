
import random

székek = []

# 5 sor, soronként 8 szék
for i in range(5):
    sor = []
    for j in range(8):
        sor.append("szabad")
    székek.append(sor)


def nézőtér():
    print("\n--- Nézőtér ---")

    for i in range(5):
        print(i + 1, "sor:", end=" ")

        for j in range(8):
            if székek[i][j] == "szabad":
                print("[O]", end=" ")
            else:
                print("[X]", end=" ")

        print()

    print("O = szabad")
    print("X = foglalt")


def jegyvásárlás():
    szabad = []

    for i in range(5):
        for j in range(8):
            if székek[i][j] == "szabad":
                szabad.append((i, j))

    if len(szabad) == 0:
        print("Minden jegy elkelt!")
        return

    print("\n1 - Saját hely választása")
    print("2 - Véletlenszerű hely")

    választás = input("Mit szeretnél? ")

    if választás == "1":
        nézőtér()

        try:
            sor = int(input("Melyik sorba szeretnél ülni? "))
            szék = int(input("Hányadik szék legyen? "))

            if sor < 1 or sor > 5 or szék < 1 or szék > 8:
                print("Ilyen hely nincs!")
                return

            if székek[sor - 1][szék - 1] == "foglalt":
                print("Ez a szék már foglalt!")
                return

            székek[sor - 1][szék - 1] = "foglalt"

        except ValueError:
            print("Hibás adat!")
            return

    elif választás == "2":
        hely = random.choice(szabad)
        sor = hely[0] + 1
        szék = hely[1] + 1

        székek[sor - 1][szék - 1] = "foglalt"

    else:
        print("Rossz választás!")
        return

    print("\nSikeres vásárlás!")
    print("A jegyed:")
    print("Sor:", sor)
    print("Szék:", szék)
    print("Jó szórakozást!")


while True:
    print("\n===== SZÍNHÁZI JEGYVÁSÁRLÁS =====")
    print("1 - Nézőtér megtekintése")
    print("2 - Jegyvásárlás")
    print("3 - Szabad helyek")
    print("4 - Kilépés")

    menü = input("Válassz: ")

    if menü == "1":
        nézőtér()

    elif menü == "2":
        jegyvásárlás()

    elif menü == "3":
        db = 0

        for i in range(5):
            for j in range(8):
                if székek[i][j] == "szabad":
                    db += 1

        print("Ennyi szabad hely van:", db)

    elif menü == "4":
        print("Köszönjük a vásárlást!")
        break

    else:
        print("Érvénytelen választás!")
