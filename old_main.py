from biblioteka import Biblioteka
from database import engine, Base
import tkinter as tk

Base.metadata.create_all(engine) #ładuje wszystko z bazy danych

biblioteka = Biblioteka()
root = tk.Tk()

root.title("Biblioteka Chłopska")
root.geometry('600x600') #wymiary okienka

tk.Button(root, text = "Wyświetl klientów", width=50, command = biblioteka.wyswietl_wszystkich_klientow).pack(pady = 5) #jeśli podamy wyswietl_klientow() - to wyswietli przed kliknieciem buttona, bez nawiasów działa onclick
tk.Button(root, text = "Wyświetl książki", width=50, command = biblioteka.wyswietl_wszystkie_ksiazki).pack(pady = 5)
tk.Button(root, text = "Zarejestruj klienta", width=50, command = biblioteka.zarejestruj_klienta).pack(pady = 5)
tk.Button(root, text = "Dodaj książkę", width=50, command = biblioteka.dodaj_ksiazke).pack(pady = 5)
tk.Button(root, text = "Wypożycz książkę", width=50, command = biblioteka.wypozycz_ksiazke).pack(pady = 5)
tk.Button(root, text = "Zwróć książkę", width=50, command = biblioteka.zwroc_ksiazke).pack(pady = 5)
tk.Button(root, text = "Usuń klienta", width=50, command = biblioteka.usun_klienta).pack(pady = 5)
tk.Button(root, text = "Wyjdź", width=50, command = root.destroy).pack(pady = 5)
root.mainloop() #zawsze na samym koncu

# #TODO - dodać opcje wychodzenia z pętli w każdym momencie, przez "q" albo coś
# while True:
#     print("""
# Wybierz opcję:
# 1. Wyświetl klientów - a
# 2. Wyświetl książki - b
# 3. Dodaj klienta - c
# 4. Dodaj książkę - d
# 5. Wypożycz książkę - e
# 6. Zwróć książkę - f
# 7. Usuń klienta - g
# 8. Wyjdź - q
#     """)
#     user_choice = input("Twój wybór: ")
#     if user_choice == 'a': #wyświetl klientów
#         biblioteka.wyswietl_wszystkich_klientow()
#     elif user_choice == 'b': #wyświetl książki
#         biblioteka.wyswietl_wszystkie_ksiazki()
#     elif user_choice == 'c': #dodaj klienta
#         biblioteka.zarejestruj_klienta()
#     elif user_choice == 'd': #dodaj książkę
#         biblioteka.dodaj_ksiazke()
#     elif user_choice == 'e': #wypożycz książkę
#         biblioteka.wypozycz_ksiazke()
#     elif user_choice == 'f': #zwróć książkę
#         biblioteka.zwroc_ksiazke()
#     elif user_choice == 'g': #usuń klienta
#         biblioteka.usun_klienta()
#     elif user_choice == 'q':
#         break
#     else:
#         print("Nie ma takiej opcji")

##dodać opcję "usunięcie książki"
##usunięcie klienta