ukoly = []


def pridat_ukol(nazev, popis):
    if nazev and popis:
        ukoly.append({"název": nazev, "popis": popis})
        return True
    return False


def zobrazit_ukoly():
    if not ukoly:
        return "Seznam úkolů je prázdný."
    vystup = ["--- Seznam úkolů ---"]
    for i, u in enumerate(ukoly, start=1):
        vystup.append(f"{i}. {u['název']} - {u['popis']}")
    return "\n".join(vystup)


def odstranit_ukol(index):
    if not ukoly:
        return False, "Seznam úkolů je prázdný, není co mazat."

    if 1 <= index <= len(ukoly):
        smazany = ukoly.pop(index - 1)
        return True, f"Úkol '{smazany['název']}' byl odstraněn."
    return False, "Chyba: neplatné číslo úkolu."


def hlavni_menu():
    while True:
        print("\n--- Hlavní menu ---")
        print("1 - Přidat úkol")
        print("2 - Zobrazit úkoly")
        print("3 - Odstranit úkol")
        print("4 - Konec programu")

        volba = input("Zadejte číslo volby: ").strip()

        if volba == "1":
            while True:
                nazev = input("Zadejte název úkolu: ").strip()
                popis = input("Zadejte popis úkolu: ").strip()
                if pridat_ukol(nazev, popis):
                    print("Úkol byl úspěšně přidán.")
                    break
                else:
                    print("Název i popis musí být vyplněné.")

        elif volba == "2":
            print(zobrazit_ukoly())

        elif volba == "3":
            if not ukoly:
                print("Seznam úkolů je prázdný, není co mazat.")
                continue

            while True:
                print(zobrazit_ukoly())
                vstup = input("Zadejte číslo úkolu k odstranění (nebo Q pro návrat): ").strip().upper()

                if vstup == "Q":
                    print("Mazání bylo zrušeno, návrat do hlavního menu.")
                    break

                try:
                    cislo = int(vstup)
                except ValueError:
                    print("Chyba: zadejte číslo nebo Q pro návrat.")
                    continue

                ok, zprava = odstranit_ukol(cislo)
                print(zprava)
                if ok:
                    break  # pokud se povedlo, vrať se do menu

        elif volba == "4":
            print("Program ukončen.")
            break
        else:
            print("Neplatná volba.")


if __name__ == "__main__":
    hlavni_menu()
