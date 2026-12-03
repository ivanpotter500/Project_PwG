from datetime import datetime

statuss = ['nowe', 'w realizacji', 'zamkniete']
licznik = 0 
class Zgloszenia:
    def __init__(self, imie:str, nazwisko:str, sala:int, stanowisko:int, kategoria:str, opis:str, priorytet:int):
        Zgloszenia.licznik += 1
        self.numer = Zgloszenia.licznik

        self.numer = self.licznik

        self.imie = imie
        self.nazwisko = nazwisko
        self.sala = sala
        self.stanowisko = stanowisko
        self.kategoria = kategoria
        self.opis = opis
        self.priorytet = priorytet
        self.status = statuss[0]
        self.data_zgloszenia = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    def zmien_status(self, nowy_status:str):
        if nowy_status not in ['nowe', 'w realizacji', 'zamkniete']:
            return
        if self.status == 'zamkniete' and nowy_status == 'nowe':
            return
        self.status = nowy_status

    def __str__(self): #zwracanie stringa obowiazkowe!
        return f"Zgloszenie nr: {self.numer}\n" \
       f"Data zgloszenia: {self.data_zgloszenia}\n" \
        f"Imie i nazwisko: {self.imie} {self.nazwisko}\n" \
        f"Numer sali: {self.sala}\n" \
        f"Numer stanowiska: {self.stanowisko}\n" \
        f"Kategoria: {self.kategoria}\n" \
        f"Opis: {self.opis}\n" \
        f"Priorytet: {self.priorytet}\n" \
        f"Status: {self.status}\n"