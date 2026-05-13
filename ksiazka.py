#stary approach przed dodaniem bazy danych
# class Ksiazka:
#     next_id = 1 #zmienna klasowa
    # def __init__(self, tytul, autor):
    #     self.ksiazka_id = Ksiazka.next_id
    #     Ksiazka.next_id += 1
    #
    #     self.tytul = tytul
    #     self.autor = autor
    #     self.dostepna = True
    #     self.data_wypozyczenia = None   # datetime lub None
    #     self.data_zwrotu = None         # datetime lub None
from sqlalchemy.orm import relationship

# def wydrukuj_info_o_ksiazce(self):
    #     print(f' Tytuł: {self.tytul}\n Autor: {self.autor} \n {"Dostępna" if self.dostepna else "Obecnie wypożyczona"} \n ID: {self.ksiazka_id} \n Status: {self.dostepna}')


from database import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey


class Ksiazka(Base): #dziedziczy po obiekcie Base
    __tablename__ = "Ksiazki"

    id = Column(Integer, primary_key = True, autoincrement = True)
    tytul = Column(String)
    autor = Column(String)
    dostepna = Column(Boolean, default = True)
    data_wypozyczenia = Column(DateTime)
    data_zwrotu = Column(DateTime)

    klient_id = Column(Integer, ForeignKey("Klienci.id"))
    klient = relationship("Klient", back_populates="wypozyczone_ksiazki")


    def __repr__(self):
        return f'Tytuł: {self.tytul}; autor: {self.autor}'



