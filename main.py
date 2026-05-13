from biblioteka import Biblioteka
from database import engine, Base
Base.metadata.create_all(engine) #ładuje wszystko z bazy danych

biblioteka = Biblioteka()
#TODO - dodać opcje wychodzenia z pętli w każdym momencie, przez "q" albo coś
while True:
    print(""" 
Wybierz opcję:
1. Wyświetl klientów - a 
2. Wyświetl książki - b 
3. Dodaj klienta - c
4. Dodaj książkę - d
5. Wypożycz książkę - e
6. Zwróć książkę - f
7. Usuń klienta - g
8. Wyjdź - q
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
    elif user_choice == 'f': #zwróć książkę
        biblioteka.zwroc_ksiazke()
    elif user_choice == 'g': #usuń klienta
        biblioteka.usun_klienta()
    elif user_choice == 'q':
        break
    else:
        print("Nie ma takiej opcji")

##dodać opcję "usunięcie książki"
##usunięcie klienta