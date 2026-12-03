from datetime import datetime
import unittest

from AplikacjaKonsolowa import Zgloszenie, sortuj_zgloszenia
from zgloszenia import waliduj_imie_nazwisko


class TestSystemuZgloszen(unittest.TestCase):

    # 1. Test poprawności sortowania (malejąco wg priorytetu, rosnąco wg daty)
    def test_01_sortowanie_poprawne(self):
        z1 = Zgloszenie(103, 1, "sprzęt", "Opis usterki numer jeden", 2, datetime(2026, 12, 1, 10, 0))
        z2 = Zgloszenie(103, 2, "sieć", "Opis usterki numer dwa", 5, datetime(2026, 12, 1, 11, 0))
        z3 = Zgloszenie(104, 3, "sprzęt", "Opis usterki numer trzy", 5, datetime(2026, 12, 1, 9, 0))

        wynik = sortuj_zgloszenia([z1, z2, z3])
        self.assertEqual(wynik, [z3, z2, z1])

    # 2. Test sortowania listy pustej
    def test_02_sortowanie_lista_pusta(self):
        wynik = sortuj_zgloszenia([])
        self.assertEqual(wynik, [])

    # 3. Test sortowania listy jednoelementowej
    def test_03_sortowanie_lista_jednoelementowa(self):
        z1 = Zgloszenie(103, 1, "sprzęt", "Pojedyncze zgłoszenie", 4, datetime(2026, 12, 1, 10, 0))
        wynik = sortuj_zgloszenia([z1])
        self.assertEqual(wynik, [z1])

    # 4. Test odrzucenia niedozwolonej zmiany statusu (zamknięte -> nowe)
    def test_04_niedozwolona_zmiana_statusu(self):
        z = Zgloszenie(103, 5, "oprogramowanie", "Błąd aktualizacji", 3, datetime(2026, 12, 1, 12, 0))
        z.zmien_status("zamknięte")
        with self.assertRaises(ValueError):
            z.zmien_status("nowe")

    # 5. Test funkcji walidującej imię i nazwisko — dane poprawne
    def test_05_walidacja_imie_nazwisko_poprawne(self):
        self.assertTrue(waliduj_imie_nazwisko("Jan Kowalski"))
        self.assertTrue(waliduj_imie_nazwisko("Anna Maria Nowak-Kowalska"))
        self.assertTrue(waliduj_imie_nazwisko("Łukasz Żółć"))

    # 6. Test funkcji walidującej imię i nazwisko — małe litery
    def test_06_walidacja_imie_nazwisko_male_litery(self):
        self.assertFalse(waliduj_imie_nazwisko("jan kowalski"))
        self.assertFalse(waliduj_imie_nazwisko("Jan kowalski"))

    # 7. Test funkcji walidującej imię i nazwisko — puste lub tylko jeden człon
    def test_07_walidacja_imie_nazwisko_puste_lub_niepelne(self):
        self.assertFalse(waliduj_imie_nazwisko(""))
        self.assertFalse(waliduj_imie_nazwisko("   "))
        self.assertFalse(waliduj_imie_nazwisko("Jan"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
