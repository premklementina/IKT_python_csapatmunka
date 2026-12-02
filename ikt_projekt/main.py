#Főprogram (modulok összekötése)

#FELADATOK:
# 1. Modulok importálása:
#    import adattarolas
#    import logika
#    import felulet
#
# 2. Induláskor az adatok betöltése a fájlból:
#    rendelesek = adattarolas.rendelesek_betoltese()
#
# 3. Fő ciklus (while True):
#    - Menü megjelenítése és választás bekérése a felulet.py-ból.
#    - A választott menüpont alapján a logika.py függvényeinek meghívása
#      (listázás, új rendelés, keresés, szűrés, módosítás, törlés, bevétel).
#
# 4. Kilépéskor (0-s menüpont) mentés fájlba és kilépés a ciklusból:
#    adattarolas.rendelesek_mentese(rendelesek)
