import random
import csv

TYTULY = ["Lalka", "Pan Tadeusz", "Zbrodnia i kara", "Mały Książę", "Potop", "Wesele"]
AUTORZY = ["Bolesław Prus", "Adam Mickiewicz", "Fiodor Dostojewski", "A. Saint-Exupéry", "Henryk Sienkiewicz", "Stanisław Wyspiański"]

def generuj_ksiazki(n):
    katalog = []
    for _ in range(n):
        ksiazka = (
            random.choice(TYTULY),
            random.choice(AUTORZY),
            random.randint(1900, 2026),
            random.choice([0, 1])
        )
        katalog.append(ksiazka)
    return katalog

def wyswietl_tabele(katalog):
    header = f"{'TYTUŁ':<20} | {'AUTOR':<20} | {'ROK':<5} | {'DOSTĘPNA'}"
    print(header)
    print("-" * len(header))

    for k in katalog:
        dostepnosc = "TAK" if k[3] == 1 else "NIE"
        print(f"{k[0]:<20} | {k[1]:<20} | {k[2]:<5} | {dostepnosc}")

def zapisz(katalog, nazwa_pliku="biblioteka.csv"):
    with open(nazwa_pliku, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(katalog)
    print(f"\nZapisano dane do pliku: {nazwa_pliku}")

def wczytaj(nazwa_pliku="biblioteka.csv"):
    katalog = []
    with open(nazwa_pliku, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            ksiazka = (row[0], row[1], int(row[2]), int(row[3]))
            katalog.append(ksiazka)
    return katalog

#Zad_2
def push(z):
    tytul = input("Podaj tytuł: ")
    autor = input("Podaj autora: ")

    rok = int(input("Podaj rok wydania (1900-2026): "))
    dostepna = int(input("Czy dostępna? (1-tak, 0-nie): "))
    nowa_ksiazka = (tytul, autor, rok, dostepna)

    z.append(nowa_ksiazka)
    print("Książka dodana na stos.")

def pop(z):
    if not z:  # Sprawdzenie pusty z
        print("\nBłąd, stos jest pusty")
        return None

    ksiazka = z.pop()

    print("\nZdjęto ze stosu:")
    print(f"TYTUŁ: {ksiazka[0]} | AUTOR: {ksiazka[1]} | ROK: {ksiazka[2]}")
    return ksiazka

def clear(z):
    if not z:
        print("\nStos jest pusty")
        return

    print("\nCzyszczenie stosu")
    while z:
        ksiazka = z.pop()
        print(f"Usunięto: {ksiazka[0]} ({ksiazka[1]})")
    print("Stos został opróżniony")

#Zad_3
N = 5
kolejka = [None] * N
glowa = 0
ogon = 0


def czy_pusta():
    return glowa == ogon

def czy_pelna():
    return (ogon + 1) % N == glowa

def enqueue(title, author, year, available):
    global ogon
    if czy_pelna():
        print("\nBłąd, kolejka jest pełna")
        return

    tytul = title
    autor = author
    rok = year
    dostepna = available

    ksiazka = (tytul, autor, rok, dostepna)

    kolejka[ogon] = ksiazka
    ogon = (ogon + 1) % N
    print(f"Dodano do {title} kolejki na pozycję {ogon - 1 if ogon > 0 else N - 1}")


def dequeue():
    global glowa
    if czy_pusta():
        print("\nBłąd, kolejka jest pusta")
        return None

    ksiazka = kolejka[glowa]
    kolejka[glowa] = None  # Opcjonalne czyszczenie miejsca
    glowa = (glowa + 1) % N

    print(f"KSIĄŻKA: {ksiazka[0]} | AUTOR: {ksiazka[1]}")
    return ksiazka


def clear_kolejka():
    print("\nCzyszczenie kolejki")
    if czy_pusta():
        print("Kolejka jest pusta")
        return

    while not czy_pusta():
        dequeue()

    print("Kolejka wyczyszczona")

#Zad_4
class Wezel:
    def __init__(self, tytul, autor, rok, dostepna):
        self.tytul = tytul
        self.autor = autor
        self.rok = rok
        self.dostepna = dostepna
        self.klucz = f"{tytul.lower().replace(' ', '')}_{rok}"
        self.nastepny = None  # Wskaźnik na kolejny węzeł

class ListaBiblioteczna:
    def __init__(self):
        self.glowa = None

    def dodaj(self, tytul, autor, rok, dostepna):

        nowy = Wezel(tytul, autor, rok, dostepna)
        nowy.nastepny = self.glowa
        self.glowa = nowy

        print(f"Dodano: {tytul}, {autor} ({rok}). Klucz: {nowy.klucz}")

    def wyszukaj(self, klucz_szukany):
        aktualny = self.glowa
        while aktualny:
            if aktualny.klucz == klucz_szukany.lower():
                print("\nZnaleziono książkę:")
                print(f"Tytuł: {aktualny.tytul}")
                print(f"Autor: {aktualny.autor}")
                print(f"Rok: {aktualny.rok}")
                print(f"Dostępność: {'Tak' if aktualny.dostepna else 'Nie'}")
                return aktualny
            aktualny = aktualny.nastepny
        print("\nNie znaleziono książki o takim kluczu.")
        return None

    def usun(self, klucz_szukany):
        aktualny = self.glowa
        poprzedni = None

        while aktualny:
            if aktualny.klucz == klucz_szukany.lower():
                if poprzedni:
                    poprzedni.nastepny = aktualny.nastepny
                else:
                    self.glowa = aktualny.nastepny
                print(f"\nUsunięto książkę: {aktualny.tytul}")
                return True
            poprzedni = aktualny
            aktualny = aktualny.nastepny

        print("\nBłąd, brak książki o danym kluczu")
        return False

    def wyswietl_wszystkie(self):
        print("\nWyświetlanie wszystkich książek")
        aktualny = self.glowa
        if not aktualny:
            print("Lista jest pusta.")
            return
        while aktualny:
            print(f"{aktualny.klucz}; {aktualny.tytul} ({aktualny.autor})")
            aktualny = aktualny.nastepny

#Zad_5
class UnionFind:
    def __init__(self, dzialy):
        # Każdy dział jest swoim własnym rodzicem na starcie
        self.rodzic = {d: d for d in dzialy}
        self.rank = {d: 0 for d in dzialy}

    def find(self, i):
        if self.rodzic[i] == i:
            return i
        # kompresja ścieżki?!
        self.rodzic[i] = self.find(self.rodzic[i])
        return self.rodzic[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i != root_j:
            if self.rank[root_i] < self.rank[root_j]:
                self.rodzic[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.rodzic[root_j] = root_i
            else:
                self.rodzic[root_i] = root_j
                self.rank[root_j] += 1
            return True
        return False

def analizuj_biblioteke(dzialy, krawedzie):
    uf = UnionFind(dzialy)

    for d1, d2 in krawedzie:
        uf.union(d1, d2)
    return uf

def wyswietl_skladowe(uf, dzialy):
    skladowe = {}
    for d in dzialy:
        root = uf.find(d)
        if root not in skladowe:
            skladowe[root] = []
        skladowe[root].append(d)

    print("\nSpójne składowe katalogu")
    for i, lista in enumerate(skladowe.values(), 1):
        print(f"Grupa {i}: {', '.join(lista)}")

def sprawdz_polaczenie(uf, d1, d2):
    if uf.find(d1) == uf.find(d2):
        print(f"Działy '{d1}' i '{d2}' są połączone")
    else:
        print(f"Działy '{d1}' i '{d2}' są rozłączne")


if __name__ == "__main__":
    #Zad_1
    # n = int(input("Ile książek wygenerować? "))
    # moja_biblioteka = generuj_ksiazki(n)
    # wyswietl_tabele(moja_biblioteka)
    # zapisz_do_pliku(moja_biblioteka)
    '''
    TYTUŁ                | AUTOR                | ROK   | DOSTĘPNA
--------------------------------------------------------------
Wesele               | Henryk Sienkiewicz   | 2022  | TAK
Lalka                | A. Saint-Exupéry     | 1904  | TAK
Zbrodnia i kara      | Stanisław Wyspiański | 2013  | TAK
Potop                | A. Saint-Exupéry     | 1998  | TAK
Lalka                | A. Saint-Exupéry     | 1912  | TAK
Lalka                | Adam Mickiewicz      | 1992  | TAK
Pan Tadeusz          | Fiodor Dostojewski   | 1934  | NIE
Potop                | Stanisław Wyspiański | 1943  | NIE
Mały Książę          | Fiodor Dostojewski   | 1955  | TAK
Zbrodnia i kara      | Henryk Sienkiewicz   | 1988  | NIE
    '''

    wczytana_biblioteka = wczytaj('biblioteka.csv')
    wyswietl_tabele(wczytana_biblioteka)

    '''
    TYTUŁ                | AUTOR                | ROK   | DOSTĘPNA
--------------------------------------------------------------
Wesele               | Henryk Sienkiewicz   | 2022  | TAK
Lalka                | A. Saint-Exupéry     | 1904  | TAK
Zbrodnia i kara      | Stanisław Wyspiański | 2013  | TAK
Potop                | A. Saint-Exupéry     | 1998  | TAK
Lalka                | A. Saint-Exupéry     | 1912  | TAK
Lalka                | Adam Mickiewicz      | 1992  | TAK
Pan Tadeusz          | Fiodor Dostojewski   | 1934  | NIE
Potop                | Stanisław Wyspiański | 1943  | NIE
Mały Książę          | Fiodor Dostojewski   | 1955  | TAK
Zbrodnia i kara      | Henryk Sienkiewicz   | 1988  | NIE
    '''
    #Zad_2
    print('\nZad_2')
    #push(wczytana_biblioteka)
    print(wczytana_biblioteka)
    zapisz(wczytana_biblioteka)

    wczytana_biblioteka2 = wczytaj('biblioteka.csv')
    pop(wczytana_biblioteka2)
    print(wczytana_biblioteka2)

    clear(wczytana_biblioteka2)
    print(wczytana_biblioteka2)

    #Zad_3
    print('\nZad_3')
    enqueue(title='Wesele', author='Stanisław Wyspiański', year=1910, available=1)
    enqueue(title='Lalka', author='Bolesław Prus', year=1911, available=0)
    enqueue(title='Pan Tadeusz', author='Adam Mickiewicz', year=1912, available=1)
    enqueue(title='Mały Książę ', author='A. Saint-Exupéry', year=1913, available=0)
    # enqueue(title='Iliada', author='Homer', year=1914, available=1)
    print(kolejka)

    dequeue()
    print(kolejka)

    enqueue(title='Iliada', author='Homer', year=1915, available=1)
    enqueue(title='Antygona', author='Sofokles', year=1915, available=0)
    print(kolejka)
    dequeue()
    print(kolejka)

    clear_kolejka()
    print(kolejka)

    #Zad_4
    print('\nZad_4')
    biblioteka = ListaBiblioteczna()
    n = 10
    for i in range(n):
        biblioteka.dodaj(tytul=random.choice(TYTULY), autor=random.choice(AUTORZY), rok=random.randint(1900, 2026),
                         dostepna=random.choice([0, 1]))
    biblioteka.dodaj("Wiedźmin", "Andrzej Sapkowski", 1992, 1)
    biblioteka.wyswietl_wszystkie()

    k = "wiedźmin_1992"
    biblioteka.wyszukaj(k)

    biblioteka.usun(k)
    biblioteka.wyswietl_wszystkie()

    #Zad_5
    lista_dzialow = ["Historia", "Matematyka", "Fantastyka", "Fizyka", "Kryminał", "Biologia"]
    relacje = [
        ("Historia", "Kryminał"),
        ("Matematyka", "Fizyka"),
        ("Fizyka", "Biologia")]

    print('\nZad_5')
    system_uf = analizuj_biblioteke(lista_dzialow, relacje)
    wyswietl_skladowe(system_uf, lista_dzialow)

    sprawdz_polaczenie(system_uf, "Matematyka", "Biologia")
    sprawdz_polaczenie(system_uf, "Historia", "Fantastyka")