# class Klient:
#     next_id = 1
#     def __init__(self, imie, nazwisko):
#         self.klient_id = Klient.next_id
#         Klient.next_id += 1
#
#         self.imie = imie
#         self.nazwisko = nazwisko
#         self.wypozyczone_ksiazki = [] #każdy nowy klient zaczyna z pustą listą
#
#     def info_o_kliencie(self):
#         print(f' Imię: {self.imie}\n Nazwisko: {self.nazwisko} \n Wypożyczone książki:  {self.wypozyczone_ksiazki} \n ID: {self.klient_id}')
#
#     def wypozycz_ksiazke(self, ksiazka):
#         self.wypozyczone_ksiazki.append(ksiazka)
#
from sqlalchemy.orm import relationship

# def znajdz_dostepna_ksiazke(self, tytul):
            #     liczba_dost_ksiazek = 0
            #     for ksiazka in self.ksiazki:
            #         if ksiazka.tytul == tytul and ksiazka.dostepna:
            #             # print(ksiazka)
            #             liczba_dost_ksiazek += 1
            #     print(f"Liczba dostępnych książek o tym tytule wynosi: {liczba_dost_ksiazek}")


from database import Base
from sqlalchemy import Column, Integer, String, Boolean


class Klient(Base):  # dziedziczy po obiekcie Base
    __tablename__ = "Klienci"

    id = Column(Integer, primary_key=True, autoincrement=True)
    imie = Column(String)
    nazwisko = Column(String)
    wypozyczone_ksiazki = relationship("Ksiazka", back_populates="klient")

    def __repr__(self):
        return f'Imie: {self.imie}; Nazwisko: {self.nazwisko}; ID klienta: {self.id}'