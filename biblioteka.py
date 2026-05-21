from datetime import datetime, timezone, timedelta
from database import SessionLocal
from ksiazka import Ksiazka
from klient import Klient

class Biblioteka:
    # def __init__(self):
        # self.ksiazki = [Ksiazka('Bajki','Andrzej Nowak')]
        # self.klienci = [Klient('Janusz', 'Kowalski')]
    def __init__(self):
        self.db = SessionLocal()


    # def dodaj_ksiazke(self):
    #     tytul = input("Podaj tytuł książki: ")
    #     autor = input("Podaj autora książki: ")
    #     ksiazka = Ksiazka(tytul, autor)
    #     self.ksiazki.append(ksiazka)
    def wybor_klienta(self):
        self.wyswietl_wszystkich_klientow()
        klient_id_lista = [klient.id for klient in self.db.query(Klient).all()]

        while True:
            try:
                klient_id = int(input("Podaj ID klienta: "))
                if klient_id in klient_id_lista:
                    break
                else:
                    print("Nie ma takiego ID. Spróbuj ponownie.")
            except ValueError:
                print('ID klienta musi być numerem.')

        klient = next((k for k in self.db.query(Klient).all() if k.id == klient_id), None)

        if not klient:
            print("Nie znaleziono klienta o takim ID.")
            return

        return klient

    def wybor_ksiazki(self):
        #TODO: dodać dwie opcje, np wybor_ksiazki(self, option) - i w option zdefiniować czy wybór książki spośród wszystkich, czy tylko Dostępne
        self.wyswietl_wszystkie_ksiazki()
        ksiazka_id_lista = [ksiazka.id for ksiazka in self.db.query(Ksiazka).all()]

        while True:
            try:
                ksiazka_id = int(input("Podaj ID książki: "))
                if ksiazka_id in ksiazka_id_lista:
                    break
                else:
                    print("Nie ma takiego ID. Spróbuj ponownie.")
            except ValueError:
                print('ID książki musi być numerem.')
        ksiazka = next((k for k in self.db.query(Ksiazka).all() if k.id == ksiazka_id), None)

        if not ksiazka:
            print("Nie znaleziono książki o takim ID.")
            return

        return ksiazka

    def dodaj_ksiazke(self, tytul, autor):
        # tytul = input("Podaj tytuł książki: ")
        # autor = input("Podaj autora książki: ")
        ksiazka = Ksiazka(tytul = tytul, autor = autor)
        self.db.add(ksiazka) #zastępujemy appenda
        self.db.commit()

    # def zarejestruj_klienta(self):
    #     imie = input("Podaj imię: ")
    #     nazwisko = input("Podaj nazwisko: ")
    #     klient = Klient(imie, nazwisko)
    #     self.klienci.append(klient)

    def zarejestruj_klienta(self, imie, nazwisko):

        # imie = input("Podaj imię: ")
        # nazwisko = input("Podaj nazwisko: ")
        klient = Klient(imie = imie, nazwisko = nazwisko)
        self.db.add(klient)
        self.db.commit()

    def znajdz_dostepna_ksiazke(self, tytul):
        liczba_dost_ksiazek = 0
        # for ksiazka in self.ksiazki:
        for ksiazka in self.db.query(Ksiazka).all():
            if ksiazka.tytul == tytul and ksiazka.dostepna:
                #print(ksiazka)
                liczba_dost_ksiazek += 1
        print(f"Liczba dostępnych książek o tym tytule wynosi: {liczba_dost_ksiazek}")

#####################

    # def wypozycz_ksiazke(self):
    #     self.wyswietl_wszystkich_klientow()
    #     klient_id_lista = [klient.klient_id for klient in self.klienci]
    #
    #     while True:
    #         try:
    #             klient_id = int(input("Podaj ID klienta: "))
    #             if klient_id in klient_id_lista:
    #                 break
    #             else:
    #                 print("Nie ma takiego ID. Spróbuj ponownie.")
    #         except ValueError:
    #             print('ID klienta musi być numerem.')
    def wypozycz_ksiazke(self):

        klient = self.wybor_klienta()
        ksiazka = self.wybor_ksiazki()

        # 1. znajdź klienta
        # klient = next((k for k in self.klienci if k.klient_id == klient_id), None)
        #klient = next((k for k in self.db.query(Klient).all() if k.id == klient_id), None)

        # 2. znajdź książkę
        # ksiazka = next((k for k in self.ksiazki if k.ksiazka_id == ksiazka_id), None)

        # 3. sprawdź dostępność
        if not ksiazka.dostepna:
            print("Książka jest już wypożyczona.")
            return

        teraz = datetime.now(timezone.utc)
        ksiazka.data_wypozyczenia = teraz
        ksiazka.data_zwrotu = teraz + timedelta(days=30)

        # 4. wypożycz
        ksiazka.dostepna = False
        # self.wypozycz_ksiazke(klient.ksiazka.tytul)

        klient.wypozyczone_ksiazki.append(ksiazka)
        # Ładne wypisanie (w formacie lokalnym):
        print(
            f"Książka '{ksiazka.tytul}' została wypożyczona klientowi: "
            f"{klient.imie} {klient.nazwisko}.\n"
            f"Data wypożyczenia: {ksiazka.data_wypozyczenia.strftime('%Y-%m-%d %H:%M %Z')}\n"
            f"Data planowanego zwrotu: {ksiazka.data_zwrotu.strftime('%Y-%m-%d %H:%M %Z')}"
        )
        self.db.commit()

    ########################

    def zwroc_ksiazke(self):
        self.wyswietl_wszystkich_klientow()
        klient_id_lista = [klient.id for klient in self.db.query(Klient).all() if klient.wypozyczone_ksiazki]

        while True:
            try:
                klient_id = int(input("Podaj ID klienta: "))
                if klient_id in klient_id_lista:
                    break
                else:
                    print("Nie ma takiego ID. Spróbuj ponownie.")
            except ValueError:
                print('ID klienta musi być numerem.')

        # 1. znajdź klienta
        # klient = next((k for k in self.klienci if k.klient_id == klient_id), None)
        klient = next((k for k in self.db.query(Klient).all() if k.id == klient_id), None)

        if not klient:
            print("Nie znaleziono klienta o takim ID.")
            return

        self.wyswietl_wypozyczone_ksiazki(klient)
        # ksiazka_id_lista = [ksiazka.id for ksiazka in self.db.query(Ksiazka).all() if (not ksiazka.dostepna and ksiazka in klient.wypozyczone_ksiazki)]
        ksiazka_id_lista = [ksiazka.id for ksiazka in klient.wypozyczone_ksiazki]

        while True:
            try:
                ksiazka_id = int(input("Podaj ID książki: "))
                if ksiazka_id in ksiazka_id_lista:
                    break
                else:
                    print("Nie ma takiego ID. Spróbuj ponownie.")
            except ValueError:
                print('ID książki musi być numerem.')



        # 2. znajdź książkę
        # ksiazka = next((k for k in self.ksiazki if k.ksiazka_id == ksiazka_id), None)
        ksiazka = next((k for k in self.db.query(Ksiazka).all() if k.id == ksiazka_id), None)
        if not ksiazka:
            print("Nie znaleziono książki o takim ID.")
            return

        teraz = datetime.now(timezone.utc)
        ksiazka.data_wypozyczenia = None
        ksiazka.data_zwrotu = None

        # 4. zwróć
        ksiazka.dostepna = True
        # self.wypozycz_ksiazke(klient.ksiazka.tytul)

        klient.wypozyczone_ksiazki.remove(ksiazka)
        # Ładne wypisanie (w formacie lokalnym):
        print(
            f"Książka '{ksiazka.tytul}' została zwrócona do biblioteki."
        )
        self.db.commit()
    # @staticmethod
    # def zwroc_ksiazke(klient, ksiazka):
    #     if ksiazka in klient.wypozyczone_ksiazki:
    #         klient.wypozyczone_ksiazki.remove(ksiazka)
    #         ksiazka.dostepna = True
    #     else:
    #         print("Książka nie jest z naszej biblioteki")

    ### wyświetl info o wszystkich klientach
    def wyswietl_wszystkich_klientow(self):

        klienci = self.db.query(Klient).all()
        # for klient in klienci:
        #     print(f'ID: {klient.id}, imię: {klient.imie}, nazwisko: {klient.nazwisko}')
        result = ''
        for klient in klienci:
            result += f'ID: {klient.id}, imię: {klient.imie}, nazwisko: {klient.nazwisko}\n'
        return result

    # def wyswietl_wszystkie_ksiazki(self):
    #     for ksiazka in self.ksiazki:
    #         ksiazka.wydrukuj_info_o_ksiazce()
    #         print()
    def wyswietl_wszystkie_ksiazki(self, filter = False):
        ksiazki = self.db.query(Ksiazka).all()
        result = ''
        if filter:
            result = "Lista dostępnych książek:\n"
            for ksiazka in ksiazki:
                if ksiazka.dostepna:
                    result += (

                        f'ID : {ksiazka.id}, '
                        f'tytuł: {ksiazka.tytul}, '
                        f'autor: {ksiazka.autor}, '
                        f'status: {"Dostępna" if ksiazka.dostepna else "Niedostępna"}, '
                        f'data zwrotu: {ksiazka.data_zwrotu.strftime("%Y-%m-%d") if ksiazka.data_zwrotu else "Nie dotyczy"}\n'
                    )
        else:
            for ksiazka in ksiazki:
                result += (
                    f'ID : {ksiazka.id}, '
                    f'tytuł: {ksiazka.tytul}, '
                    f'autor: {ksiazka.autor}, '
                    f'status: {"Dostępna" if ksiazka.dostepna else "Niedostępna"}, '
                    f'data zwrotu: {ksiazka.data_zwrotu.strftime("%Y-%m-%d") if ksiazka.data_zwrotu else "Nie dotyczy"}\n'
                )
        return result

        # for ksiazka in ksiazki:
        #     print(
        #         f'ID : {ksiazka.id}, '
        #         f'tytuł: {ksiazka.tytul}, '
        #         f'autor: {ksiazka.autor}, '
        #         f'status: {"Dostępna" if ksiazka.dostepna else "Niedostępna"}, '
        #         f'data zwrotu: {ksiazka.data_zwrotu.strftime("%Y-%m-%d") if ksiazka.data_zwrotu else "Nie dotyczy"}'
        #     )
###tutaj zawęzić, żeby potem w zwroc_ksiazke wyswietlal tylko te, które nie maja Dostepna = True
    def wyswietl_wypozyczone_ksiazki(self, klient):
        if not klient.wypozyczone_ksiazki:
            print("Ten klient nie ma wypożyczonych książek.")

            ksiazki = self.db.query(Ksiazka).all()

        ksiazka_id_lista = [ksiazka.id for ksiazka in self.db.query(Ksiazka).all() if
                            (not ksiazka.dostepna and ksiazka in klient.wypozyczone_ksiazki)]

        for ksiazka in klient.wypozyczone_ksiazki:
            print(
                f'ID : {ksiazka.id}, '
                f'tytuł: {ksiazka.tytul}, '
                f'autor: {ksiazka.autor}, '
                f'status: {"Dostępna" if ksiazka.dostepna else "Niedostępna"}, '
                f'data zwrotu: {ksiazka.data_zwrotu.strftime("%Y-%m-%d") if ksiazka.data_zwrotu else "Nie dotyczy"}'
            )
    def usun_klienta(self):
        klient = self.wybor_klienta()

        #klient = self.db.query(Klient).filter(klient_id == Klient.id)    ###TODO: spróbuj użyć w wybor_klienta()
        if klient:
            self.db.delete(klient)
            self.db.commit()
            print(f"Klient {klient.imie} {klient.nazwisko} został usunięty z bazy.")
        else:
           return