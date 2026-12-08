import random
import json

class Vojak:
    def __init__(self, jmeno:str, hodnost:str, zdravi:int = 100, energie:int = 100):
        self.jmeno = jmeno
        self.hodnost = hodnost 
        self.zdravi = zdravi
        self.energie = energie
        pass
    def __str__(self):
        return f"{self.hodnost} {self.jmeno} (zdravi: {self.zdravi} %, energie: {self.energie})"
    
    def trenuj(self):
        vydej = random.randint(15,30)
        if self.energie >= vydej:
            self.energie -= vydej
            return f"{self.hodnost} {self.jmeno} absolvoval trénink: ztratil {vydej} % energie."
        else:
            return f"{self.hodnost} {self.jmeno} nemohl absolvovat trénink: nemá dostatek energie."
        
    def bitva(self):
        zraneni = random.randint(10,70)
        self.zdravi -= zraneni
        if self.zdravi < 0:
            self.zdravi = 0
        return f"{self.hodnost} {self.jmeno} v bitvě utržil zranění {zraneni} %, zbývá: {self.zdravi} % zdraví."
    def toDict(self):
        return {
            "jmeno" : self.jmeno,
            "hodnost": self.hodnost,
            "zdravi" : self.zdravi,
            "energie" : self.energie
        }
    
class Armada:
    def __init__(self, nazev:str):
        self.nazev = nazev
        self.vojaci = [] 
    
    def naberVojaka(self, vojak:Vojak):
        self.vojaci.append(vojak)
        print(f"Zařazen do jednotky: {vojak.hodnost} {vojak.jmeno}")

    def vypisArmadu(self):
        if len(self.vojaci) == 0:
            print(f"Jednotka {self.nazev} je prázdná.") 
        else:
            print(f"--sestava jednotky {self.nazev}--")
            for v in self.vojaci:
                print("-->", v)

    def odstranPadle(self):
        prezivsi = []
        for v in self.vojaci:
            if v.zdravi > 0:
                prezivsi.append(v)
            else:
                print(f"{v.hodnost} {v.jmeno} padl v boji.")
        self.vojaci = prezivsi

    def hromadnaAkce(self):
        if len(self.vojaci) == 0:
            print("nemáme žádné vojáky pro bitvu!")
            return
        print(f"jednotka {self.nazev} vzráží do boje")
        for v in self.vojaci:
            print(v.bitva())
        self.odstranPadle()
    def ulozDoSouboru(self, nazevSouboru = "armada.json"):
        dataKUlozeni = []
        for v in self.vojaci:
            dataKUlozeni.append(v.toDict())

    #stary zpusob reseni
    # soubor = open("armada.json", "w")    
    # json.dump(dataKUlozeni, soubor)
    # soubor.close()

        with open(nazevSouboru, mode="w", encoding="utf-8") as soubor:
            json.dump(dataKUlozeni, soubor, ensure_ascii=False, indent=3)
        print(f"úspěšně uloženo do soubotu {nazevSouboru}.")

    def nacistzeSouboru(self, nazevSouboru = "armada.json"):
        try:
            with open(nazevSouboru, mode="r", encoding="utf-8") as soubor:
                nactenaData = json.load(soubor)
            self.vojaci = []

            for dataVojaka in nactenaData:
                novyVojak = Vojak(
                    jmeno=dataVojaka["jmeno"],
                    hodnost=dataVojaka["hodnost"],
                    zdravi=dataVojaka["zdravi"],
                    energie=dataVojaka["energie"]
                )
                self.vojaci.append(novyVojak)
            print(f"Úspěšně načtená data ze souboru {nazevSouboru}")
            print(f"Načteno {len(self.vojaci)} vojáků.")

        except FileNotFoundError:
            print(f"Chyba! Soubor {nazevSouboru} nenalezen!")


#test = Vojak("Švejk", "vojín",5)

#print(test)
#print(test.trenuj())
#print(test.bitva())
#armada.vypisArmadu()
#print(armada.naberVojaka(test))
#armada.vypisArmadu()
#armada.hromadnaAkce
#armada.vypisArmadu()

armada = Armada("Armáda Leonida")
while True:
    print("="*30)
    print("=== HLAVNÍ MENU VELITELE ===")
    print("="*30)
    print("1. Nabrat vojáky")
    print("2. Výpis armády")
    print("3. Trénink vojáků")
    print("4. Hromadná bitva")
    print("5. Konec programu")
    print("6. Ulož hru")
    print("7. Načti ze souboru")

    volba = input("Zadej číslo akce (1-7)")

    match volba:
        case "1":
            jmeno = input("Zadej jméno vojáka: ")
            armada.naberVojaka(Vojak(jmeno, "vojín"))
        case "2":
            armada.vypisArmadu()
        case "3":
            if len(armada.vojaci) == 0:
                print("Jednotka je prázdná, trénování neproběhlo")
            else:
                print("Hromadný trénink")
                for v in armada.vojaci:
                    print(v.trenuj())
        case "4":
            armada.hromadnaAkce()
        case "5":
            print("velitel opustil základnu. Hra ukončena.")
            break
        case "6":
            armada.ulozDoSouboru()
        case "7":
            armada.nacistzeSouboru()
        case _:
            print("Neplatná volba, zkus to znova.")