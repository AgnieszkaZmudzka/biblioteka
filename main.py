
from klient import Klient
from ksiazka import Ksiazka
from biblioteka import Biblioteka

biblioteka = Biblioteka()

while True:
    print(""" 
Wybierz opcję:
1. Wyświetl klientów - a 
2. Wyświetl dostępne książki - b 
3. Dodaj klienta - c
4. Dodaj książkę - d
X. Wypożycz książkę - e
5. Wyjdź - q
    """)
    user_choice = input("Twój wybór: ")
    if user_choice == 'a': #wyświetl klientów
        biblioteka.wyswietl_wszystkich_klientow()
    elif user_choice == 'b': #wyświetl książki
        biblioteka.wyswietl_wszystkie_ksiazki()
    elif user_choice == 'c': #dodaj klienta
        biblioteka.zarejestruj_klienta()
    elif user_choice == 'd': #dodaj książkę
        biblioteka.dodaj_ksiazke()
    elif user_choice == 'e': #wypożycz książkę
        biblioteka.wypozycz_ksiazke()
    elif user_choice == 'q':
        break
    else:
        print("Nie ma takiej opcji")

##wrzucić na gita ten projekt - podesłać Bartkowi