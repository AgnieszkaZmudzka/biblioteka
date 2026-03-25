import uuid
class Ksiazka:
    next_id = 1 #zmienna klasowa

    def __init__(self, tytul, autor):
        self.ksiazka_id = Ksiazka.next_id
        Ksiazka.next_id += 1

        self.tytul = tytul
        self.autor = autor
        self.dostepna = True
        self.data_wypozyczenia = None   # datetime lub None
        self.data_zwrotu = None         # datetime lub None



    def wydrukuj_info_o_ksiazce(self):
        print(f' Tytuł: {self.tytul}\n Autor: {self.autor} \n {"Dostępna" if self.dostepna else "Obecnie wypożyczona"} \n ID: {self.ksiazka_id} \n Status: {self.dostepna}')