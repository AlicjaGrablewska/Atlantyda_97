import random

class Gracz:
    def __init__(self, numer):
        self.numer = numer
        self.nazwa = "Gracz "+str(numer)
        self.majatek = 0
        self.ekwipunek = {"Fiat 126p":0, "Złoty zegarek":0, "Wisiorek z bursztynem":0, "Srebrna zastawa":0,
                          "Szczątki Smoka Wawelskiego":0, "Replika 'Bitwy pod Grunwaldem'":0, "Naszyjnik z pereł":0,
                          "Porcelanowa maselniczka":0, "Złota obrączka":0, "Perła Export":0, "Mocny Full":0, "Złom":0,
                          "Szabla Szermierza":0, "Beczka":0, "Skórzany but":0, "Brylant":0, "Zardzewiała puszka":0,
                          "Stary klucz":0, "Złamany pantograf":0, "Ryba":0, "Kostka brukowa":0}
        self.helikopter_count = 0
        self.pojemnosc = 1
        self.akcja = 2
    def nonzero_ekwipunek(self):
        nonzero = dict()
        for k,v in self.ekwipunek.items():
            if v > 0:
                nonzero[k] = v
        return nonzero
    def nurkowanie(self):
        #losowanie skarbu n razy, gdzie n=self.pojemnosc spośród skarbów z wagami: droższe są mniej prawdopodobne
        #dla każdego wydobytego skarbu: self.ekwipunek[skarb]+=1
        #self.akcja-=1
    def uzyj_przedmiotu(self, przedmiot, inny_gracz=None):
        #dla każdego przedmiotu zastosowanie danego przedmiotu i return

class Szabrownik(Gracz):
    def __init__(self, numer):
        super().__init__(numer)
        self.szansa_kradziezy = random.uniform(0.35,0.65)
    def kradnij(self, inny_gracz, obiekt="Pieniądze"):
        los = random.random()
        if obiekt == "Pieniądze":
            if inny_gracz.majatek == 0:
                raise ValueError(f"{inny_gracz.nazwa} nie ma pieniędzy")
            elif self.szansa_kradziezy >= los:
                kwota=random.randint(1000,10000)
                if inny_gracz.majatek < kwota:
                    kwota = inny_gracz.majatek
                self.majatek += kwota
                inny_gracz.majatek -= kwota
                print(f"Ukradziono {kwota} zł")
            else:
                print("Porażka")
        elif obiekt == "Helikopter":
            if inny_gracz.helikopter_count == 0:
                raise ValueError(f"{inny_gracz.nazwa} nie ma części helikoptera")
            elif 0.5*self.szansa_kradziezy >= los:
                self.helikopter_count += 1
                inny_gracz.helikopter_count -= 1
                print("Ukradziono części helikoptera")
            else:
                print("Porażka")
        self.akcja -= 1

class Sportowiec(Gracz):
    def __init__(self, numer):
        super().__init__(numer)
        self.pojemnosc = 2

class Handlowiec(Gracz):
    def transakcja(self, kupujacy, sprzedajacy, typ="skarb"):
        if typ == "skarb":
            i = 1
            lista_pomocnicza = []
            for k, v in sprzedajacy.nonzero_ekwipunek().items():
                print(f"{i}. \033[3m{k}\033[0m, ilość: {v}\n")
                lista_pomocnicza.append(k)
                i += 1
            if not lista_pomocnicza:
                print(f"{sprzedajacy.nazwa} nie posiada skarbów")
                return False
            j = int(input(f"{kupujacy.nazwa}: Podaj numer przedmiotu: "))
            if not 1 <= j <= len(lista_pomocnicza):
                raise ValueError("Numer spoza listy")
            ile = int(input(f"{kupujacy.nazwa}: Podaj liczbę sztuk: "))
            if not 1 <= ile <= sprzedajacy.ekwipunek[lista_pomocnicza[j - 1]]:
                raise ValueError("Niepoprawna liczba sztuk skarbu")
            if input(f"{sprzedajacy.nazwa}: Zgoda na sprzedaż \033[3m{lista_pomocnicza[j - 1]}\033[0m w ilości {ile}: ").lower() in ("t", "tak"):
                while True:
                    propozycja = int(input(f"{kupujacy.nazwa}: Propozycja ceny kupna: "))
                    if propozycja < 0:
                        raise ValueError("Cena nie może być ujemna")
                    if kupujacy.majatek < propozycja:
                        raise ValueError("Nie masz tyle pieniędzy")
                    if input(f"{sprzedajacy.nazwa}: Zgoda (t, n): ").lower() in ("t", "tak"):
                        kupujacy.majatek -= propozycja
                        kupujacy.ekwipunek[lista_pomocnicza[j - 1]] += ile
                        sprzedajacy.majatek += propozycja
                        sprzedajacy.ekwipunek[lista_pomocnicza[j - 1]] -= ile
                        return True
                    else:
                        kont = input(f"Kontynuować kupno {lista_pomocnicza[j - 1]}? (t, n): ").lower()
                        if kont in ("n", "nie"):
                            return False
        elif typ == "helikopter":
            if sprzedajacy.helikopter_count == 0:
                print(f"{sprzedajacy.nazwa} nie posiada części helikoptera")
                return False
            ileh = int(input(f"{kupujacy.nazwa}: Podaj liczbę części (do {sprzedajacy.helikopter_count}): "))
            if not 1 <= ileh <= sprzedajacy.helikopter_count:
                raise ValueError("Niepoprawna liczba części")
            if input(f"{sprzedajacy.nazwa}: Zgoda na sprzedaż {ileh} części helikoptera (t, n): ").lower() in ("t", "tak"):
                while True:
                    propozycjah = int(input(f"{kupujacy.nazwa}: Propozycja ceny kupna: "))
                    if propozycjah < 0:
                        raise ValueError("Cena nie może być ujemna")
                    if kupujacy.majatek < propozycjah:
                        raise ValueError("Nie masz tyle pieniędzy")
                    if input(f"{sprzedajacy.nazwa}: Zgoda (t, n): ").lower() in ("t", "tak"):
                        kupujacy.majatek -= propozycjah
                        kupujacy.helikopter_count += ileh
                        sprzedajacy.majatek += propozycjah
                        sprzedajacy.helikopter_count -= ileh
                        return True
                    else:
                        konth = input(f"Kontynuować kupno {ileh} części helikoptera? (t, n): ").lower()
                        if konth in ("n", "nie"):
                            return False
        return False


    def negocjacja_z_graczem(self, inny_gracz):
        print(f"\033[1mRozpoczęto negocjacje między Graczem {self.numer} a Graczem {inny_gracz.numer}\033[0m")
        dokonano_wymiany = False
        while True:
            wybor = input(f"{self.nazwa}: Kupno (k) czy sprzedaż (s)? ").lower()
            if wybor in ("k", "kupno"):
                typ = input(f"{self.nazwa}: Podaj typ przedmiotu (skarb (s) lub helikopter (h)): ").lower()
                if typ in ("s", "skarb"):
                    if self.transakcja(self, inny_gracz, "skarb"):
                        dokonano_wymiany = True
                elif typ in ("h", "helikopter"):
                    if self.transakcja(self, inny_gracz, "helikopter"):
                        dokonano_wymiany = True
            elif wybor in ("s", "sprzedaz", "sprzedaż"):
                typ = input(f"{self.nazwa}: Podaj typ przedmiotu (skarb (s) lub helikopter (h)): ").lower()
                if typ in ("s", "skarb"):
                    if self.transakcja(inny_gracz, self, "skarb"):
                        dokonano_wymiany = True
                elif typ in ("h", "helikopter"):
                    if self.transakcja(inny_gracz, self, "helikopter"):
                        dokonano_wymiany = True
            if input("Kontynuować negocjacje? (t, n) ").lower() in ("n", "nie"):
                break
        if dokonano_wymiany:
            self.akcja -= 1
            return