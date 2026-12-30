class Grill:
    def __init__(self):
        ### słownik 1: zdarzenia - klucze: nazwy zdarzeń, wartości: waga, jak częste jest to zdarzenie
        ### słownik 2: zdarzenia - klucze: nazwy zdarzeń, wartości: opis zdarzenia
    def grilluj(self):
        #losowanie "karty" z talii zdarzeń
        #wywołanie zdarzenia wraz z wyświetleniem jego opisu - dla każdej opcji inną rzecz robi funkcja grilluj()
        # -1 do wartości w słowniku 1: 1 "karta poza talią"
class Sklep:
    def __init__(self):
        self.cennik = {"Fiat 126p":50000, "Złoty zegarek":11000, "Wisiorek z bursztynem":5000, "Srebrna zastawa":5000,
                       "Szczątki Smoka Wawelskiego":10000, "Replika 'Bitwy pod Grunwaldem'":15000, "Naszyjnik z pereł":12000,
                       "Porcelanowa maselniczka":500, "Złota obrączka":1000, "Perła Export":2000, "Mocny Full":2000, "Złom":100,
                       "Szabla Szermierza":1000, "Beczka":500, "Skórzany but":500, "Brylant":5000, "Zardzewiała puszka":200,
                       "Stary klucz":1000, "Złamany pantograf tramwajowy":3000, "Ryba":200, "Kostka brukowa":250}
    def negocjacja_w_sklepie(self,gracz):
        #gracz proponuje cenę po otzrymaniu od sklepikarza propozycji: dla normlanego gracza równej cennikowi a dla handlarza
# wyższą o k% (k do ustalenia)
        #sznasa przyjęcia ceny przez sklepikarza jest proporcjonalna do różnicy między ceną oryginalną a zaproponowaną
        #gdy sklepikarz odrzuci cenę gracza, zaproponuje nieco niższą cenę niż oryginalnie
        #gdy sklepikarz odrzuci cenę 3 raz w ciągu tury, gracz zostanie wyproszony ze sklepu do końca tury