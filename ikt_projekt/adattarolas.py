
def rendelesek_betoltese(forras="ikt_projekt/rendelesek.txt"):
    rendelesek=[]
    with open (forras,"r", encoding="utf-8") as forrasfajl:
        for sor in forrasfajl:
            sor=sor.strip().split(';')
            rendeles={
                "id" : int(sor[0]),
                "nev": sor[1],
                "termek": sor[2],
                "mennyiseg": int(sor[3]),
                "egysegar": int(sor[4]),
                "vegosszeg": int(sor[5]),
                "datum": sor[6],
                "allapot": sor[7]
            }
            rendelesek.append(rendeles)
    return rendelesek

#print(rendelesek_betoltese())

def rendelesek_mentese(rendelesek,cel="ikt_projekt/rendelesek.txt"):
    with open(cel, "w", encoding="utf-8") as celfajl:
        for i in rendelesek:
             sor = f"{i['id']};{i['nev']};{i['termek']};{i['mennyiseg']};{i['egysegar']};{i['vegosszeg']};{i['datum']};{i['allapot']}\n"
             celfajl.write(sor)