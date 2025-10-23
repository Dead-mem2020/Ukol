import random

class Osoba:
    def __init__(self, jmeno: str, vek: int):
        self.jmeno = str(jmeno)
        self.vek = int(vek)

    def Predstav_se(self):
        return f"Jmenuji se {self.jmeno} a je mi {self.vek} let"
    

class Student(Osoba):
    def __init__(self, jmeno: str, vek: int, trida: str):
        super().__init__(jmeno, vek)
        self.trida = str(trida)

    def Studovat(self, x):
        x = random()
        if x < 0.5:
            return f"Student nepřišel"
        
        elif x < 0.5:
            return f"Student přišel"
        

class Zamestnanec(Osoba):
    def __init__(self, jmeno: str, vek: int, platova_trida: int):
        super().__init__(jmeno, vek)
        self.plat = int(platova_trida)

    def Pracovat(self, x):
        x = random()
        if x < 0.5:
            return f"Zamestnanec nepřišel"
        
        elif x < 0.5:
            return f"Zamestnanec přišel"
        

class Učitel(Zamestnanec):
    def __init__(self, jmeno: str, vek: int, platova_trida: int, predmet: str):
        super().__init__(jmeno, vek, platova_trida)
        self.predmet = str(predmet)

    def Zlobiva(self, x):
        x = random()
        if x < 0.5:
            return f"[Neúspěch] Takže děti, všechno z lavic..."
        
        elif x > 0.5:
            return f"[Úspěch] Dneska se podíváme na..."


class Sekretářka(Zamestnanec):
    def __init__(self, jmeno: str, vek: int, platova_trida: int, oddeleni: str):
        super().__init__(jmeno, vek, platova_trida)
        self.oddeleni = str(oddeleni)

    def Schuzka(self, x):
        x = random()
        if x < 0.5:
            return f"Dnes jen 'schůzka' se šéfem"
        
        elif x > 0.5:
            return f"Důležitá schůzka je naplánovaná"


class Kuchařka(Zamestnanec):
    def __init__(self, jmeno: str, vek: int, platova_trida: int, kuchyne: str):
        super().__init__(jmeno, vek, platova_trida)
        self.kuchyne = str(kuchyne)

    def Pripravit_menu(self, x):
        x = random()
        if x < 0.5:
            return f"To i prasata jí lépe..."
        
        elif x > 0.5:
            return f"Dnes se tu žere jako u šlechty!"


class Uklízečka(Zamestnanec):
    def __init__(self, jmeno: str, vek: int, platova_trida: int, pracovni_smena: int):
        super().__init__(jmeno, vek, platova_trida)
        self.smena = int(pracovni_smena)

    def Naplanovat_uklid(self, x):
        x = random()
        if x < 0.5:
            return f"Byla tu vůbec uklízečka...?"
        
        elif x > 0.5:
            return f"Skvělá uklízecí práce"
        


VOsoba = Osoba("Adam", 18)
Pan_Adam = Zamestnanec("Adam", 18, 10)

print(Pan_Adam)