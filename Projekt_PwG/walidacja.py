def validate(imie:str, nazwisko:str, sala:int, stanowisko:int, kategoria:str, opis:str, priorytet:int):
    
    #poprawienie wypisania zmiennych, bo po przecinku nie przejdzie!
    imie = str(imie).strip()#.lower().capitalize()
    nazwisko = str(nazwisko).strip()#.lower().capitalize() 
    sala = int(sala)
    stanowisko = int(stanowisko)
    kategoria = str(kategoria).strip()#.lower() 
    opis = str(opis).strip() 
    priorytet = int(priorytet)

    #sprawdzenie imienia i nazwiska uzytkownika, bo tego zapomniales
    if not imie or not nazwisko:
        return ('Error', 'Imię i nazwisko nie mogą być puste')
    if not (imie[0].isupper() and imie.isalpha()) or not (nazwisko[0].isupper() and nazwisko.isalpha()): #issupper sprawdza wielkie litery, isalpha sprawdza czy sa same litery
        return ('Error', 'Imię i nazwisko muszą składać się z liter i zaczynać wielką literą')

    if any(x.isdigit() for x in imie) or any(x.isdigit() for x in nazwisko):
        return ('Error', 'Imie i nazwisko zostały błędnie wprowadzone')
    if sala not in [103, 104, 8, 12]:
        return ('Error', 'Numer sali źle wprowadzony')
    if not 1 <= stanowisko <= 16:
        return ('Error', 'Numer stanowiska źle wprowadzony')
    if kategoria not in ['sprzet', 'oprogramowanie', 'siec']:
        return ('Error', 'Kategoria błędnie wprowadzona')
    if not 10 <= len(opis) <= 200:
        return ('Error', 'Teks musi mieć znaków: <10, 200>')
    if not 1 <= priorytet <= 5:
        return ('Error', 'Priorytet ma być w przedziale <1, 5>')


    return {'imie':imie, 'nazwisko':nazwisko, 'sala':sala, 'stanowisko':stanowisko, 'kategoria':kategoria, 'opis':opis, 'priorytet':priorytet}