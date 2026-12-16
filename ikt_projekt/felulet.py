ALLAPOTOK = ["Függőben", "Készül", "Kész", "Átvéve"]

def menu_kiirasa():
    print("\n" + "=" * 50)
    print("   CUKRÁSZDA MEGRENDELÉS-KEZELŐ RENDSZER")
    print("=" * 50)
    print("1. Összes rendelés listázása")
    print("2. Új rendelés felvétele")
    print("3. Keresés megrendelő neve alapján")
    print("4. Szűrés dátum alapján")
    print("5. Szűrés állapot alapján")
    print("6. Rendelés mennyiségének módosítása (ID alapján)")
    print("7. Rendelés állapotának frissítése (ID alapján)")
    print("8. Rendelés törlése (ID alapján)")
    print("9. Összes bevétel megtekintése")
    print("0. Mentés és kilépés")
    print("=" * 50)
    return input("Válassz egy menüpontot (0-9): ").strip()

#print(menu_kiirasa())