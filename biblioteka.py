from datetime import datetime, date, timezone, timedelta
from ksiazka import Ksiazka
from klient import Klient
import uuid
class Biblioteka:
    def __init__(self):
        self.ksiazki = []
        self.klienci = []

    def dodaj_ksiazke(self):
        tytul = input("Podaj tytuł książki: ")
        autor = input("Podaj autora książki: ")
        ksiazka = Ksiazka(tytul, autor)
        self.ksiazki.append(ksiazka)
#zmiana
    def zarejestruj_klienta(self):
        imie = input("Podaj imię: ")
        nazwisko = input("Podaj nazwisko: ")
        klient = Klient(imie, nazwisko)
        self.klienci.append(klient)

    def znajdz_dostepna_ksiazke(self, tytul):
        liczba_dost_ksiazek = 0
        for ksiazka in self.ksiazki:
            if ksiazka.tytul == tytul and ksiazka.dostepna:
                #print(ksiazka)
                liczba_dost_ksiazek += 1
        print(f"Liczba dostępnych książek o tym tytule wynosi: {liczba_dost_ksiazek}")

#####################

    def wypozycz_ksiazke(self, klient_id, ksiazka_id):

        # 1. znajdź klienta
        klient = next((k for k in self.klienci if k.klient_id == klient_id), None)
        if not klient:
            print("Nie znaleziono klienta o takim ID.")
            return

        # 2. znajdź książkę
        ksiazka = next((k for k in self.ksiazki if k.ksiazka_id == ksiazka_id), None)
        if not ksiazka:
            print("Nie znaleziono książki o takim ID.")
            return

        # 3. sprawdź dostępność
        if not ksiazka.dostepna:
            print("Książka jest już wypożyczona.")
            return

        teraz = datetime.now(timezone.utc)
        ksiazka.data_wypozyczenia = teraz
        ksiazka.data_zwrotu = teraz + timedelta(days=30)

        # 4. wypożycz
        ksiazka.dostepna = False
        klient.wypozycz_ksiazke(ksiazka.tytul)

        # Ładne wypisanie (w formacie lokalnym):
        print(
            f"Książka '{ksiazka.tytul}' została wypożyczona klientowi: "
            f"{klient.imie} {klient.nazwisko}.\n"
            f"Data wypożyczenia: {ksiazka.data_wypozyczenia.strftime('%Y-%m-%d %H:%M %Z')}\n"
            f"Data planowanego zwrotu: {ksiazka.data_zwrotu.strftime('%Y-%m-%d %H:%M %Z')}"
        )

    ########################


    @staticmethod
    def zwroc_ksiazke(klient, ksiazka):
        if ksiazka in klient.wypozyczone_ksiazki:
            klient.wypozyczone_ksiazki.remove(ksiazka)
            ksiazka.dostepna = True
        else:
            print("Książka nie jest z naszej biblioteki")

    ### wyświetl info o wszystkich klientach
    def wyswietl_wszystkich_klientow(self):
        for klient in self.klienci:
            klient.info_o_kliencie()

    def wyswietl_wszystkie_ksiazki(self):
        for ksiazka in self.ksiazki:
            ksiazka.wydrukuj_info_o_ksiazce()

##timestampy do wypożyczeń - wyzerować po zwrocie
#zwrot książki


