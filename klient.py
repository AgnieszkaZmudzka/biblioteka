import uuid

class Klient:
    next_id = 1
    def __init__(self, imie, nazwisko):
        self.klient_id = Klient.next_id
        Klient.next_id += 1

        self.imie = imie
        self.nazwisko = nazwisko
        self.wypozyczone_ksiazki = [] #każdy nowy klient zaczyna z pustą listą

    def info_o_kliencie(self):
        print(f' Imię: {self.imie}\n Nazwisko: {self.nazwisko} \n Wypożyczone książki:  {self.wypozyczone_ksiazki} \n ID: {self.klient_id}')

    def wypozycz_ksiazke(self, ksiazka):
        self.wypozyczone_ksiazki.append(ksiazka)


            # def znajdz_dostepna_ksiazke(self, tytul):
            #     liczba_dost_ksiazek = 0
            #     for ksiazka in self.ksiazki:
            #         if ksiazka.tytul == tytul and ksiazka.dostepna:
            #             # print(ksiazka)
            #             liczba_dost_ksiazek += 1
            #     print(f"Liczba dostępnych książek o tym tytule wynosi: {liczba_dost_ksiazek}")
