#Zad2 + Zad3
import time
#Zad3
import matplotlib.pyplot as plt
from collections import Counter
#Zad_4
import random

#ROZWIĄZANIA ===========================================================================================================
#Zad_1
def czynniki_pierwsze(n):
    if n <= 1:
        return []

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return czynniki_pierwsze(i) + czynniki_pierwsze(n // i)

    return [n]

'''
Czynniki pierwsze liczby 60: [2, 2, 3, 5]
Czynniki pierwsze liczby 121: [11, 11]
Czynniki pierwsze liczby 997: [997]
'''

#Zad_2
def sito_eratostenesa(p):
    if p < 2:
        return []

    Tablica = [True] * (p + 1)
    Tablica[0] = False
    Tablica[1] = False

    # eliminacja wielokrotności
    for i in range(2, int(p ** 0.5) + 1):
        if Tablica[i]:
            for j in range(i * i, p + 1, i):
                Tablica[j] = False

    return [x for x in range(p + 1) if Tablica[x]]

#funkcja porównawcza
def czy_pierwsza(n):
    if n < 2: return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prosta_metoda(p):
    return [x for x in range(2, p + 1) if czy_pierwsza(x)]

'''
Wyniki dla wartości p = 50
Liczby pierwsze do 50: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
Czas działania (Sito):          0.000027 s
Czas działania (Prosta metoda): 0.000035 s

Wyniki dla wartości p = 100
Liczby pierwsze do 100: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
Czas działania (Sito):          0.000013 s
Czas działania (Prosta metoda): 0.000068 s

Wyniki dla wartości p = 500
Liczby pierwsze do 500: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499]
Czas działania (Sito):          0.000058 s
Czas działania (Prosta metoda): 0.000486 s

Wyniki dla wartości p = 1000
Liczby pierwsze do 1000: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601, 607, 613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691, 701, 709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 809, 811, 821, 823, 827, 829, 839, 853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937, 941, 947, 953, 967, 971, 977, 983, 991, 997]
Czas działania (Sito):          0.000147 s
Czas działania (Prosta metoda): 0.001028 s
'''

#Zad_3
# NWD metodą faktoryzacji
def nwd_faktoryzacja(a, b):

    if a == 0: return b
    if b == 0: return a

    czynniki_a = Counter(czynniki_pierwsze(a))
    czynniki_b = Counter(czynniki_pierwsze(b))

    nwd = 1
    for czynnik, ilosc_a in czynniki_a.items():
        if czynnik in czynniki_b:
            ilosc_b = czynniki_b[czynnik]
            nwd *= czynnik ** min(ilosc_a, ilosc_b)
    return nwd


# NWD Algorytmem Euklidesa
def nwd_euklides(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def sprawdzanie_wydajnosci():
    ustalone_a = 987654321
    m = 1000

    czasy_faktoryzacja = []
    czasy_euklides = []
    wartosci_b = list(range(1, m + 1))

    for b in wartosci_b:

        # faktoryzacja
        start = time.perf_counter()
        nwd_faktoryzacja(ustalone_a, b)
        t_k = time.perf_counter() - start
        czasy_faktoryzacja.append(t_k)

        # euklides
        start = time.perf_counter()
        nwd_euklides(ustalone_a, b)
        t_k = time.perf_counter() - start
        czasy_euklides.append(t_k)

    plt.figure(figsize=(10,5))
    plt.plot(wartosci_b, czasy_faktoryzacja, label='NWD Faktoryzacja', color='red', linewidth=1)
    plt.plot(wartosci_b, czasy_euklides, label='NWD Euklides', color='blue', linewidth=1)

    plt.title(f'Porównanie czasu wykonania NWD (ustalone a = {ustalone_a})')
    plt.xlabel('Wartość b')
    plt.ylabel('Czas działania (sekundy)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.show()

#Zad_4
def szybkie_potegowanie(podstawa, wykladnik, modulo):
    wynik = 1
    podstawa = podstawa % modulo
    while wykladnik > 0:
        if wykladnik % 2 == 1:
            wynik = (wynik * podstawa) % modulo

        wykladnik = wykladnik // 2
        podstawa = (podstawa * podstawa) % modulo
    return wynik


# Test Fermata
def t_fermata(p, k=5):
    if p <= 1: return False
    if p <= 3: return True
    if p % 2 == 0: return False

    for _ in range(k):
        a = random.randint(2, p - 2)
        #a = 2
        # Małe Tw. Fermata: a^(p-1) % p == 1
        if szybkie_potegowanie(a, p - 1, p) != 1:
            return False

    return True


# TEST MILLERA-RABINA
def t_miller_rabin(p, k=5):
    if p <= 1: return False
    if p <= 3: return True
    if p % 2 == 0: return False

    #  p - 1 w postaci (2^s) * d, gdzie d jest nieparzyste
    s = 0
    d = p - 1
    while d % 2 == 0:
        s += 1
        d //= 2

    for _ in range(k):
        a = random.randint(2, p - 2)
        x = szybkie_potegowanie(a, d, p)

        if x == 1 or x == p - 1:
            continue

        zlozona = True
        # Podnosimy do kwadratu s-1 razy
        for _ in range(s - 1):
            x = szybkie_potegowanie(x, 2, p)
            if x == p - 1:
                zlozona = False
                break

        if zlozona:
            return False  # złożona
    return True  # pierwsza

'''
Liczba   | Prawdziwy stan  | Test Fermata    | Test Millera-Rabina
-----------------------------------------------------------------
17       | Pierwsza        | Pierwsza        | Pierwsza
21       | Złożona         | Złożona         | Złożona
97       | Pierwsza        | Pierwsza        | Pierwsza
561      | Złożona         | Złożona         | Złożona
1105     | Złożona         | Złożona         | Złożona

dla a = 2 w teście fermata wychodzą ciekawe wyniki:

Liczba   | Prawdziwy stan  | Test Fermata    | Test Millera-Rabina
-----------------------------------------------------------------
17       | Pierwsza        | Pierwsza        | Pierwsza
21       | Złożona         | Złożona         | Złożona
97       | Pierwsza        | Pierwsza        | Pierwsza
561      | Złożona         | Pierwsza        | Złożona
1105     | Złożona         | Pierwsza        | Złożona
'''


if __name__ == "__main__":

#Zad_1
    liczby = [60, 121, 997]

    for liczba in liczby:
        wynik = czynniki_pierwsze(liczba)
        print(f"Czynniki pierwsze liczby {liczba}: {wynik}")

#Zad_2

    wartosci_p = [50, 100, 500, 1000]

    for p in wartosci_p:
        print(f"\nWyniki dla wartości p = {p}")

        start_sito = time.perf_counter()
        wynik_sito = sito_eratostenesa(p)
        czas_sito = time.perf_counter() - start_sito

        start_prosta = time.perf_counter()
        wynik_prosta = prosta_metoda(p)
        czas_prosta = time.perf_counter() - start_prosta

        print(f"Liczby pierwsze do {p}: {wynik_sito}")
        print(f"Czas działania (Sito):          {czas_sito:.6f} s")
        print(f"Czas działania (Prosta metoda): {czas_prosta:.6f} s")

#Zad_3
    sprawdzanie_wydajnosci()

#Zad_4
    liczby_do_testu = [17, 21, 97, 561, 1105]
    liczba_prob = 10

    print(f"\n{'Liczba':<8} | {'Prawdziwy stan':<15} | {'Test Fermata':<15} | {'Test Millera-Rabina'}")
    print("-" * 65)

    for n in liczby_do_testu:
        prawdziwy_stan = "Pierwsza" if n in (17, 97) else "Złożona"

        wynik_fermata = "Pierwsza" if t_fermata(n, liczba_prob) else "Złożona"
        wynik_millera = "Pierwsza" if t_miller_rabin(n, liczba_prob) else "Złożona"

        print(f"{n:<8} | {prawdziwy_stan:<15} | {wynik_fermata:<15} | {wynik_millera}")