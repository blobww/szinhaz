
import random
import json

# A nézőtér mérete
SOROK = 5
SZEK = 8

# Korábbi foglalások betöltése
try:
    with open("foglalasok.json", "r", encoding="utf-8") as fajl:
        jegyek = json.load(fajl)
except (FileNotFoundError, json.JSONDecodeError):
    jegyek = []


# Megnézi, hogy egy szék foglalt-e
def foglalt_e(sor, szek):
    for jegy in jegyek:
        if jegy["sor"] == sor and jegy["szek"] == szek:
            return True

    return False


# Összegyűjti a szabad helyeket
def szabad_helyek():
    helyek = []

    for sor in range(1, SOROK + 1):
        for szek in range(1, SZEK + 1):
            if not foglalt_e(sor, szek):
                helyek.append((sor, szek))

    return helyek


# A nézőtér megjelenítése
def nezoter():
    print("\n========== NÉZŐTÉR ==========")
    print("      ", end="")

    for szek in range(1, SZEK + 1):
        print(szek, end="  ")

    print()

    for sor in range(1, SOROK + 1):
        print(sor, "sor: ", end="")

        for szek in range(1, SZEK + 1):
            if foglalt_e(sor, szek):
                print("[X]", end=" ")
            else:
                print("[O]", end=" ")

        print()

    print("\nO = Szabad hely")
    print("X = Foglalt hely")
    print("=============================")


# A szabad férőhelyek számának megjelenítése
def kapacitas():
    szabad = len(szabad_helyek())
    foglalt = SOROK * SZEK - szabad

    print("\nÖsszes férőhely:", SOROK * SZEK)
    print("Foglalt helyek:", foglalt)
    print("Szabad helyek:", szabad)


# A jegyvásárlás
def jegyvasarlas():
    helyek = szabad_helyek()

    if len(helyek) == 0:
        print("\nSajnos minden jegy elkelt!")
        return

    print("\n1 - Saját hely választása")
    print("2 - Véletlenszerű hely sorsolása")

    valasztas = input("Válassz: ")

    if valasztas == "1":
        nezoter()

        try:
            sor = int(input("Add meg a sor számát: "))
            szek = int(input("Add meg a szék számát: "))

        except ValueError:
            print("Hibás adat!")
            return

        if sor < 1 or sor > SOROK or szek < 1 or szek > SZEK:
            print("Ilyen hely nem létezik!")
            return

        if foglalt_e(sor, szek):
            print("Ez a hely már foglalt!")
            return

    elif valasztas == "2":
        hely = random.choice(helyek)
        sor = hely[0]
        szek = hely[1]

    else:
        print("Érvénytelen választás!")
        return

    nev = input("Add meg a vásárló nevét: ")

    # Új jegy létrehozása
    jegy = {
        "jegyszam": len(jegyek) + 1,
        "nev": nev,
        "sor": sor,
        "szek": szek
    }

    jegyek.append(jegy)

    # Foglalások mentése fájlba
    with open("foglalasok.json", "w", encoding="utf-8") as fajl:
        json.dump(jegyek, fajl, ensure_ascii=False, indent=4)

    # Jegy kiállítása
    print("\n========== SZÍNHÁZI JEGY ==========")
    print("Jegy száma:", jegy["jegyszam"])
    print("Vásárló neve:", nev)
    print("Előadás: Színházi előadás")
    print("Sor:", sor)
    print("Szék:", szek)
    print("Státusz: ÉRVÉNYES")
    print("===================================")

    print("\nSikeres vásárlás!")

    kapacitas()


# A megvásárolt jegyek megtekintése
def jegyek_megtekintese():
    if len(jegyek) == 0:
        print("\nMég nincs eladott jegy.")
        return

    print("\n========== ELADOTT JEGYEK ==========")

    for jegy in jegyek:
        print("Jegy száma:", jegy["jegyszam"])
        print("Vásárló:", jegy["nev"])
        print("Hely:", jegy["sor"], "sor,", jegy["szek"], "szék")
        print("------------------------------------")


# Főmenü
while True:
    print("\n===== SZÍNHÁZI JEGYÉRTÉKESÍTÉS =====")
    print("1 - Nézőtér megtekintése")
    print("2 - Jegyvásárlás")
    print("3 - Szabad helyek megtekintése")
    print("4 - Eladott jegyek megtekintése")
    print("5 - Kilépés")

    valasztas = input("Válassz egy menüpontot: ")

    if valasztas == "1":
        nezoter()

    elif valasztas == "2":
        jegyvasarlas()

    elif valasztas == "3":
        kapacitas()

    elif valasztas == "4":
        jegyek_megtekintese()

    elif valasztas == "5":
        print("Köszönjük a vásárlást!")
        break

    else:
        print("Érvénytelen választás!")
