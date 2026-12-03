# Project_PwG
Pliki i potrzebna informacja dla danego projektu 

# DOKUMENTACJA<br>

<b>Podzial dokumentacji projektu:</b><br>

- Dokumentacja techniczna (najbardziej potrzebna dla tego projektu)<br>
- Dokumentacja administracyjna i konfiguracyjna<br>
- Dokumentacja uzytkownika<br>

<b>Kluczowe elementy, ktore musza sie w niej znalesz:</b><br>

- Diagram przepływu statusów (State Machine). Jasny schemat pokazujący, jakie statusy może mieć zgłoszenie (np. Nowe -> Przydzielone -> W drodze -> W trakcie naprawy -> Oczekuje na części -> Zakończone) oraz kto i pod jakim warunkiem może je zmienić.
- Macierz ról i uprawnień. Tabela określająca, co wolno poszczególnym użytkownikom (np. klient widzi tylko swoje zgłoszenia, serwisant widzi tylko przypisane zadania, dyspozytor może je przepisywać, a administrator usuwać).
- Słownik pojęć i reguł biznesowych. Jednoznaczne definicje, np. czym różni się Incydent od Przeglądu okresowego, jak system liczy czas SLA (czy zatrzymuje zegar w weekendy lub gdy zgłoszenie ma status Oczekuje na odpowiedź klienta).
- Opis integracji zewnętrznych. Instrukcje połączenia systemu z programami księgowo-magazynowymi (ERP – np. pobieranie stanów części zamiennych i wystawianie faktur), bramkami SMS, mapami GPS czy centralami telefonicznymi.
- Scenariusze wyjątków i błędów. Co się dzieje, gdy serwisant w terenie straci zasięg internetu (tryb offline w aplikacji mobilnej) lub gdy klient odpowie na zamknięte już zgłoszenie.<br>

<b>Dobre praktyki pisania i utrzymania dokumentacji</b><br>

- Stosowanie zasady Docs as Code dla części technicznej: Trzymaj dokumentację techniczną w repozytorium kodu (np. w plikach Markdown obok kodu źródłowego), aby programiści aktualizowali ją przy każdej zmianie w funkcji.
- Pisz językiem korzyści i akcji:  W instrukcjach dla serwisantów unikaj żargonu IT. Zamiast „Zainicjuj obiekt protokołu w bazie”, napisz „Kliknij przycisk Zakończ zlecenie, aby wygenerować protokół dla klienta”.
- Używaj wizualizacji: Jeden prosty schemat blokowy (np. stworzony w Mermaid.js, Miro lub Draw.io) wyjaśnia obieg zgłoszenia szybciej niż trzy strony tekstu.
- Wersjonuj zmiany (Changelog): Prowadź przejrzystą listę nowości po każdej aktualizacji oprogramowania, aby użytkownicy wiedzieli, co zmieniło się w interfejsie.<br>

|Narzedzie| Do czego jest najlepsze? |
| :--- | :--- |
| Confluence / Notion | Wewnętrzna baza wiedzy, specyfikacje wymagań, diagramy procesów |
| Swagger / Postman| Interaktywna dokumentacja API dla programistów i integratorów |
| GitBook / Docusaurus | Publiczne centrum pomocy (Help Center) dla klientów i serwisantów |
| Draw.io / Mermaid.js | Tworzenie schematów obiegu zgłoszeń i architektury bazy danych |

# STRUKTURA PROJEKTU <br>
zgloszenia/<br>
├── zgloszenie.py <b>#klasa</b><br>
├── algorytmy.py  <b>#sortowanie</b><br>
|                 <b>#statystyki</b><br>
├── walidacja.py  <b>#sprawdzanie</b><br>
|                 <b>#danych</b><br>
├── gui.py        <b># okno tkinter</b><br> 
├── main_konsola.py <b>#część I</b><br> 
├── test_projekt.py <b>#testy</b><br> 
└── README.txt <b>#ustalenia</b>


