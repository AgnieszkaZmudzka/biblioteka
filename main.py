from biblioteka import Biblioteka
from database import engine, Base
import tkinter as tk

Base.metadata.create_all(engine) #ładuje wszystko z bazy danych

biblioteka = Biblioteka()
root = tk.Tk()

root.title("Biblioteka Chłopska")
root.geometry('1000x800') #wymiary okienka

def wyczysc_okno():
    for widget in root.winfo_children():
        widget.destroy()

def wyswietl_klientow():
    wyczysc_okno()
    text = tk.Text(root, width=100, height=25)
    text.pack(pady=20)

    wynik = biblioteka.wyswietl_wszystkich_klientow()
    text.insert(tk.END, wynik)

    tk.Button(root, text="Powrót", command=menu_glowne).pack(pady=10)


def wyswietl_ksiazki():
    wyczysc_okno()
    text = tk.Text(root, width=150, height=25)
    text.pack(pady=20)

    wynik = biblioteka.wyswietl_wszystkie_ksiazki()
    text.insert(tk.END, wynik)

    tk.Button(root, text="Powrót", command=menu_glowne).pack(pady=10)

def zarejestruj_klienta():
    wyczysc_okno()

    tk.Label(root, text="Podaj imię klienta").pack(pady=5)
    imie = tk.Entry(root)
    imie.pack(pady=5)

    tk.Label(root, text="Podaj nazwisko klienta").pack(pady=5)
    nazwisko = tk.Entry(root)
    nazwisko.pack(pady=5)

    def zapisz_klienta():
        biblioteka.zarejestruj_klienta(imie.get(), nazwisko.get())
        menu_glowne()

    tk.Button(root, text="Zatwierdź", command=zapisz_klienta).pack(pady=5)
    tk.Button(root, text="Powrót", command=menu_glowne).pack(pady=5)

def dodaj_ksiazke():
    wyczysc_okno()
    tk.Label(root, text = "Podaj tytuł książki").pack(pady=5)
    tytul = tk.Entry(root)
    tytul.pack(pady=5)

    tk.Label(root, text="Podaj imię i nazwisko autora").pack(pady=5)
    autor = tk.Entry(root)
    autor.pack(pady=5)

    def zapisz_ksiazke():
        biblioteka.dodaj_ksiazke(tytul.get(), autor.get())
        menu_glowne()

    tk.Button(root, text="Zatwierdź", command=zapisz_ksiazke).pack(pady=5)
    tk.Button(root, text="Powrót", command=menu_glowne).pack(pady=5)

def wypozycz_ksiazke():
    wyczysc_okno()

    text = tk.Text(root, width=150, height=25)
    text.pack(pady=20)

    wynik = biblioteka.wyswietl_wszystkie_ksiazki(True) #parametr true dotyczy filtra ksiazka.dostepna
    text.insert(tk.END, wynik)

    tk.Label(root, text="Podaj imię i nazwisko autora").pack(pady=5)
    autor = tk.Entry(root)
    autor.pack(pady=5)

    tk.Button(root, text="Powrót", command=menu_glowne).pack(pady=10)


##### MENU GŁÓWNE ##########
def menu_glowne():
    wyczysc_okno()

    tk.Button(root, text="Wyświetl klientów", width=50, command=wyswietl_klientow).pack(pady=5)
    tk.Button(root, text="Wyświetl książki", width=50, command=wyswietl_ksiazki).pack(pady=5)
    tk.Button(root, text="Zarejestruj klienta", width=50, command=zarejestruj_klienta).pack(pady=5)

    tk.Button(root, text="Dodaj książkę", width=50, command=dodaj_ksiazke).pack(pady=5)
    tk.Button(root, text="Wypożycz książkę", width=50, command=wypozycz_ksiazke).pack(pady=5)
    tk.Button(root, text="Zwróć książkę", width=50, command=biblioteka.zwroc_ksiazke).pack(pady=5)
    tk.Button(root, text="Usuń klienta", width=50, command=biblioteka.usun_klienta).pack(pady=5)

    tk.Button(root, text="Wyjdź", width=50, command=root.destroy).pack(pady=5)



menu_glowne()
root.mainloop() #zawsze na samym koncu

# #TODO - dodać opcje wychodzenia z pętli w każdym momencie, przez "q" albo coś
