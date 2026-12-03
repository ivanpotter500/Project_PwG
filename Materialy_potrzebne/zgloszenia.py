import csv
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

sale = ("103", "104", "08", "12")
kategorie = ("Sprzet", "Oprogramowanie", "Siec", "Inne")
naglowki = ("Imię i nazwisko", "Sala", "Stanowisko", "Kategoria", "Priorytet", "Opis")

# pusta lista, do której odkładane są wszystkie poprawnie dodane zgłoszenia podczas działania okna.
lista_zgloszen = []


# walidacja imienia i nazwiska
def waliduj_imie_nazwisko(imie_nazwisko):
    czlony = imie_nazwisko.strip().split()
    if len(czlony) < 2:
        return False

    for czlon in czlony:
        if not czlon[0].isupper():
            return False

    return True


# czyszczenie zapisanych wartości na podstawie listy zgłoszeń (tych prawidłowych)
def odswiez_tabele():
    for wiersz in tabela.get_children():
        tabela.delete(wiersz)

    for z in lista_zgloszen:
        tabela.insert(
            "",
            "end",
            values=(z["osoba"], z["sala"], z["stanowisko"], z["kategoria"], z["priorytet"], z["opis"])
        )


# funkcja zapisująca zgłoszenia do tablicy lista zgłoszeń
def dodaj():
    # pobieranie wartości z pól formularza
    osoba = entry_osoba.get().strip()
    sala = combo_sala.get()
    stanowisko = spin_stanowisko.get().strip()
    kategoria = var_kategoria.get()
    priorytet = round(scale_priorytet.get())
    opis = text_opis.get("1.0", "end-1c").strip()

    # walidacja imienia i nazwiska
    if not waliduj_imie_nazwisko(osoba):
        messagebox.showerror(
            "Błąd danych",
            "Pole 'Imię i nazwisko' nie może być puste, a każdy człon musi zaczynać się wielką literą."
        )
        return

    # jeśli nie ma numeru spośród wybranych
    if not sala:
        messagebox.showerror("Błąd danych", "Wybierz numer sali.")
        return

    # jeśli stanowisko nie jest cyfrą lub nie jest wartością przekonwertowaną na liczbę całkowitą mieszczącą się w przedziale [1, 16]
    if not stanowisko.isdigit() or not (1 <= int(stanowisko) <= 16):
        messagebox.showerror("Błąd danych", "Numer stanowiska musi być liczbą od 1 do 16.")
        return

    # jeśli opis nie mieści się w przedziale
    if not (10 <= len(opis) <= 200):
        messagebox.showerror(
            "Błąd danych",
            f"Opis musi mieć od 10 do 200 znaków (obecnie: {len(opis)})."
        )
        return

    # dodawanie do tablicy
    lista_zgloszen.append({
        "osoba": osoba,
        "sala": sala,
        "stanowisko": int(stanowisko),
        "kategoria": kategoria,
        "priorytet": priorytet,
        "opis": opis.replace("\n", " "),
        "data": datetime.now()
    })

    odswiez_tabele()
    wyczysc()


# sortowanie zgłoszeń według priorytetu i czasu malejąco w dół
def sortuj():
    for i in range(1, len(lista_zgloszen)):
        klucz = lista_zgloszen[i]
        j = i - 1
        while j >= 0 and (
            lista_zgloszen[j]["priorytet"] < klucz["priorytet"]
            or (
                lista_zgloszen[j]["priorytet"] == klucz["priorytet"]
                and lista_zgloszen[j]["data"] > klucz["data"]
            )
        ):
            lista_zgloszen[j + 1] = lista_zgloszen[j]
            j -= 1
        lista_zgloszen[j + 1] = klucz

    odswiez_tabele()


# zapisywanie listy zgłoszeń do pliku zgloszenia.csv w kodowaniu dla Excela
def zapisz_do_pliku():
    if not lista_zgloszen:
        messagebox.showwarning("Brak danych", "Brak zgłoszeń do zapisania.")
        return

    with open("zgloszenia.csv", mode="w", newline="", encoding="utf-8-sig") as plik:
        writer = csv.writer(plik, delimiter=";")
        writer.writerow(naglowki)
        for z in lista_zgloszen:
            writer.writerow([
                z["osoba"],
                z["sala"],
                z["stanowisko"],
                z["kategoria"],
                z["priorytet"],
                z["opis"]
            ])

    messagebox.showinfo("Zapisano", "Dane zostały zapisane do pliku zgloszenia.csv.")


# czyszczenie formularzy po dodaniu
def wyczysc():
    entry_osoba.delete(0, tk.END)
    combo_sala.set("")
    spin_stanowisko.set("")  # Ustawienie stanowiska na puste pole
    var_kategoria.set(kategorie[0])
    text_opis.delete("1.0", tk.END)
    scale_priorytet.set(1)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Zgloszenia awari")
    root.minsize(800, 700)

    ramka = ttk.LabelFrame(root, text="Nowe zgloszenie", padding=10)
    ramka.pack(fill="x", padx=10, pady=10)
    ramka.columnconfigure(1, weight=1)

    ttk.Label(ramka, text="Imie i nazwisko:").grid(row=0, column=0, sticky="w", pady=3)
    entry_osoba = ttk.Entry(ramka)
    entry_osoba.grid(row=0, column=1, sticky="ew", pady=3)

    ttk.Label(ramka, text="Numer sali:").grid(row=1, column=0, sticky="w", pady=3)
    combo_sala = ttk.Combobox(ramka, values=sale, state="readonly", width=10)
    combo_sala.grid(row=1, column=1, sticky="w", pady=3)

    ttk.Label(ramka, text="Numer stanowiska:").grid(row=2, column=0, sticky="w", pady=3)
    spin_stanowisko = ttk.Spinbox(ramka, from_=1, to=16, width=8)
    spin_stanowisko.set("")
    spin_stanowisko.grid(row=2, column=1, sticky="w", pady=3)

    var_kategoria = tk.StringVar(value=kategorie[0])
    ttk.Label(ramka, text="Kategoria:").grid(row=3, column=0, sticky="w", pady=3)
    ramka_kat = ttk.Frame(ramka)
    ramka_kat.grid(row=3, column=1, sticky="w", pady=3)
    for kat in kategorie:
        ttk.Radiobutton(ramka_kat, text=kat, value=kat, variable=var_kategoria).pack(side="left", padx=(0, 12))

    ttk.Label(ramka, text="Opis:").grid(row=4, column=0, sticky="nw", pady=3)
    text_opis = tk.Text(ramka, height=5, wrap="word")
    text_opis.grid(row=4, column=1, sticky="ew", pady=3)

    ttk.Label(ramka, text="Priorytet (1–5):").grid(row=5, column=0, sticky="w", pady=3)
    scale_priorytet = ttk.Scale(ramka, from_=1, to=5, orient="horizontal", length=200)
    scale_priorytet.set(1)
    scale_priorytet.grid(row=5, column=1, sticky="w", pady=3)

    ramka_btn = ttk.Frame(ramka)
    ramka_btn.grid(row=6, column=0, columnspan=2, pady=(10, 0), sticky="e")

    przyciski = (
        ("Dodaj", dodaj),
        ("Sortuj", sortuj),
        ("Zapisz do pliku", zapisz_do_pliku),
        ("Wyczysc", wyczysc)
    )
    for tekst, funkcja in przyciski:
        ttk.Button(ramka_btn, text=tekst, command=funkcja).pack(side="left", padx=4)

    ramka_tab = ttk.Frame(root)
    ramka_tab.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    tabela = ttk.Treeview(ramka_tab, columns=naglowki, show="headings")
    for kol, szer in zip(naglowki, (160, 50, 80, 110, 70, 300)):
        tabela.heading(kol, text=kol)
        tabela.column(kol, width=szer, anchor="w")

    pasek = ttk.Scrollbar(ramka_tab, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=pasek.set)
    tabela.pack(side="left", fill="both", expand=True)
    pasek.pack(side="right", fill="y")

    root.mainloop()
