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

def rendelesek_tablazatos_kiirasa(rendelesek):
    if not rendelesek:
        print("\nNincs megjeleníthető rendelés.")
        return

    fejlec = (
        f"{'ID':<4} | {'Megrendelő':<18} | {'Termék':<24} | "
        f"{'Db':>3} | {'Egységár':>10} | {'Végösszeg':>11} | "
        f"{'Dátum':<10} | {'Állapot':<10}"
    )
    print("\n" + "-" * len(fejlec))
    print(fejlec)
    print("-" * len(fejlec))

    for r in rendelesek:
        egysegar_str = f"{r['egysegar']:,} Ft".replace(",", " ")
        vegosszeg_str = f"{r['vegosszeg']:,} Ft".replace(",", " ")
        print(
            f"{r['id']:<4} | {r['nev']:<18} | {r['termek']:<24} | "
            f"{r['mennyiseg']:>3} | {egysegar_str:>10} | {vegosszeg_str:>11} | "
            f"{r['datum']:<10} | {r['allapot']:<10}"
        )
    print("-" * len(fejlec))
    
    
    
#import adattarolas
#rendelesek_tablazatos_kiirasa(adattarolas.rendelesek_betoltese())
