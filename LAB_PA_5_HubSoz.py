import numpy as np
import time
import random
import sys

sys.setrecursionlimit(100000)


# Zad_1
def analyze_list(a):
    """
    Funkcja analizuje listę liczb: znajduje wartość maksymalną,
    sumę elementów, liczbę elementów dodatnich oraz średnią.
    """
    if len(a) == 0:
        return None

    max_val = a[0]
    sum_val = 0
    positive_count = 0

    for i in a:
        sum_val += i
        if i > max_val:
            max_val = i
        if i > 0:
            positive_count += 1
    avg = sum_val / len(a)

    return max_val, sum_val, positive_count, avg


"""
ANALIZA ZADANIA 1:
Złożoność teoretyczna: O(n); n - liczba elementów na liście.

Analiza i wnioski: Funkcja przechodzi przez listę dokładnie jeden raz w pętli for. Czas wykonania rośnie liniowo wraz 
z rozmiarem danych wejściowych.

Zależność teoria-eksperyment: Przy zwiększeniu n z 10 do 1 000 000, czas wykonania rośnie proporcjonalnie. Złożoność 
czasowa pamięciowa to O(1), ponieważ używamy stałej liczby zmiennych pomocniczych niezależnie od wielkości listy.

ZADANIE 1:
Czas działania dla listy 10 elem: 0.00000790 s
Czas działania dla listy 1000000 elem: 0.10580540 s
"""


# Zad_2
def iter_sum(a):
    """Oblicza sumę elementów listy iteracyjnie."""
    total = 0
    for i in a:
        total += i
    return total


def recur_sum(a, n):
    """Oblicza sumę elementów listy rekurencyjnie."""
    if n == 0:
        return 0
    else:
        return a[n - 1] + recur_sum(a, n - 1)


"""
ANALIZA ZADANIA 2:
Złożoność teoretyczna: 
- iter_sum: O(n) czasowa, O(1) pamięciowa.
- recur_sum: O(n) czasowa, O(n) pamięciowa (stos wywołań).

Analiza i wnioski: Obie metody dają ten sam wynik, jednak rekurencja narzuca duży narzut pamięciowy i czasowy związany z
odkładaniem na stos wywołań. Dla bardzo dużych list (np. 100 000 elementów) rekurencja spowoduje błąd RecursionError.

Zależność teoria-eksperyment: Iteracja w Pythonie jest szybsza niż rekurencja ze względu na brak tworzenia nowych 
ramek stosu dla każdego wywołania.

ZADANIE 2 
iteracyjnie:
Czas działania dla listy 10 elem: 0.00000260 s
Czas działania dla listy 100 elem: 0.00000540 s

Rekurencyjnie:
Czas działania dla listy 10 elem: 0.00000390 s
Czas działania dla listy 100 elem: 0.00001080 s
"""


# Zad_3
def matrix_multiply(A, B, n):
    """
    Mnoży dwie macierze kwadratowe A i B o wymiarach n x n.
    Zwraca macierz wynikową C oraz liczbę wykonanych operacji mnożenia.
    """
    C = np.zeros((n, n))
    l_mnozen = 0

    for i in range(n):
        for j in range(n):
            current_sum = 0
            for k in range(n):
                l_mnozen += 1
                current_sum += A[i][k] * B[k][j]
            C[i][j] = current_sum
    return C, l_mnozen


"""
ANALIZA ZADANIA 3:
Złożoność teoretyczna: O(n^3) - algorytm mnożenia macierzy.

Analiza i wnioski: W funkcji są trzy zagnieżdżone pętle for, z których każda iteruje od 0 do n-1. Powoduje to 
n * n * n = n^3 operacji mnożenia.

Zależność teoria-eksperyment: Po podwojeniu wymiaru macierzy - n (np. z 10 na 20), czas wykonania rośnie w przybliżeniu 
8-krotnie (2^3). Wyniki z tabeli pokazują tą zależność (duży skok czasowy pomiędzy n = 10 a n = 100).

POMIARY CZASU WYKONANIA (W SEKUNDACH):
n      | O(n^3) [Zad 3] 
------------------------------
10     | 0.000170        
Liczba mnożeń: 1000 
20     | 0.001134        
Liczba mnożeń: 8000 
30     | 0.003655        
Liczba mnożeń: 27000 
40     | 0.009172        
Liczba mnożeń: 64000 
50     | 0.015874        
Liczba mnożeń: 125000 
100    | 0.138625        
Liczba mnożeń: 1000000 
"""

# Zad_4
l_wyw = 0


def potegowanie(a, n):
    """
    Potęgowanie szybkie (rekurencyjne) typu 'dziel i zwyciężaj'.
    Wymaga zmiennej globalnej l_wyw do śledzenia wywołań (do celów testowych).
    """
    global l_wyw
    l_wyw += 1

    if n == 0:
        return 1
    if n % 2 == 0:
        x = potegowanie(a, n // 2)
        return x * x
    else:
        return a * potegowanie(a, n - 1)


def power_iterative(a, n):
    """Potęgowanie iteracyjne - mnożenie podstawy n razy."""
    result = 1
    for _ in range(n):
        result = result * a
    return result


"""
ANALIZA ZADANIA 4:
Złożoność teoretyczna: 
- potegowanie  (rekurencyjne i szybkie): O(log n)
- power_iterative (naiwne): O(n)

Analiza i wnioski: Algorytm rekurencyjny mocno redukuje liczbę operacji dla dużych wykładników potęg - n, dzięki 
właściwości a^n = (a^(n/2))^2. 

Zależność teoria-eksperyment: Dla n=10000 iteracja wykona 10000 kroków, a szybkie potęgowanie 19 kroków. 
Eksperyment wykaże ogromną przewagę algorytmu potęgowania rekurencyjnego.

ZADANIE 4:
(2^10000)
Czas działania potęgowania rekurencyjnego 0.00008680 s | Liczba wywołań potęgowania req.: 19
Czas działania potęgowania iteracyjnego 0.00557890 s

(2^10)
Czas działania potęgowania rekurencyjnego 0.00000290 s  | Czas wywołań potęgowania req.: 6
Czas działania potęgowania iteracyjnego 0.00000220 s
"""


# Zad_5
def zero_subset(A):
    """
    Sprawdza, czy w tablicy A istnieje niepusty podzbiór o sumie równej zero.
    Zwraca: (czy_znaleziono, liczba_podzbiorow, liczba_wywolan)
    """
    stats = {'calls': 0, 'subsets': 0}
    n = len(A)

    def generate_subsets(index, current_sum, is_empty):
        stats['calls'] += 1

        if index == n:
            stats['subsets'] += 1

            if not is_empty and current_sum == 0:
                return True
            return False

        if generate_subsets(index + 1, current_sum, is_empty):
            return True

        if generate_subsets(index + 1, current_sum + A[index], False):
            return True

        return False

    found = generate_subsets(0, 0, True)
    return found, stats['subsets'], stats['calls']


def run_experiment5():

    print(f"{'n':<4} | {'Liczba podzbiorów (2^n)':<25} | {'Liczba wywołań (2^(n+1)-1)':<30} | {'Wniosek'}")
    print("-" * 85)

    # Generowanie tablic, aby podzbiór o sumie 0 nie istniał.
    # Wymusza to na algorytmie pesymistyczną złożoność i pełne rozwinięcie drzewa.
    for n in range(1, 16):
        A = [1] * n
        _, subsets, calls = zero_subset(A)

        expected_subsets = 2 ** n
        expected_calls = (2 ** (n + 1)) - 1

        # Wniosek dla każdego kroku
        wniosek = "Zgodne z teorią" if (subsets == expected_subsets and calls == expected_calls) else "Błąd"

        print(f"{n:<4} | {subsets:<25} | {calls:<30} | {wniosek}")


"""
ANALIZA ZADANIA 5:
Złożoność teoretyczna: O(n * 2^n)

Analiza i wnioski: Zewnętrzna pętla uruchamia się 2^n - 1 razy. Wewnętrzna pętla iteruje n razy, co daje wykładniczą 
złożoność. Algorytm działa bardzo długo już dla n > 25.

Zależność teoria-eksperyment: Z każdym dodatkowym elementem listy, czas wykonania rośnie dwukrotnie. Jest to przykład 
problemu o złożoności wykładniczej.

Zad_5
n    | Liczba podzbiorów (2^n)   | Liczba wywołań (2^(n+1)-1)     | Wniosek
-------------------------------------------------------------------------------------
1    | 2                         | 3                              | Zgodne z teorią
2    | 4                         | 7                              | Zgodne z teorią
3    | 8                         | 15                             | Zgodne z teorią
4    | 16                        | 31                             | Zgodne z teorią
5    | 32                        | 63                             | Zgodne z teorią
6    | 64                        | 127                            | Zgodne z teorią
7    | 128                       | 255                            | Zgodne z teorią
8    | 256                       | 511                            | Zgodne z teorią
9    | 512                       | 1023                           | Zgodne z teorią
10   | 1024                      | 2047                           | Zgodne z teorią
11   | 2048                      | 4095                           | Zgodne z teorią
12   | 4096                      | 8191                           | Zgodne z teorią
13   | 8192                      | 16383                          | Zgodne z teorią
14   | 16384                     | 32767                          | Zgodne z teorią
15   | 32768                     | 65535                          | Zgodne z teorią
"""


# Zad_6
def ciag_fib(n):
    """
    Wyznacza n-ty wyraz ciągu Fibonacciego korzystając z naiwnej rekurencji.
    """
    if n <= 1:
        return n
    else:
        return ciag_fib(n - 1) + ciag_fib(n - 2)

"""
ANALIZA ZADANIA 6:
Złożoność teoretyczna: O(2^n)

Analiza i wnioski: Ze względu na wielokrotne obliczanie tych samych podproblemów (brak spamiętywania), drzewo
rekurencji rozrasta się w tempie wykładniczym.

Zależność teoria-eksperyment: Dla n=40 obliczenia zajmują dziesiątki sekund, a dla n=100 ukończenie programu
zajęłoby bardzo dużo czasu, przez co ograniczyłem obliczenia do n = 40. 

Zad_6

POMIARY CZASU WYKONANIA (W SEKUNDACH):
n      | O(n) [Zad 1]    | O(n^3) [Zad 3]  | O(2^n) [Zad 6] 
------------------------------------------------------------
10     | 0.000004        | 0.000226        | 0.000017       
15     | 0.000003        | 0.000774        | 0.000167       
20     | 0.000004        | 0.001622        | 0.001879       
25     | 0.000006        | 0.002769        | 0.023279       
30     | 0.000005        | 0.004974        | 0.244792       
40     | 0.000008        | 0.010713        | 30.015158      
100    | 0.000022        | 0.190536        | Zbyt wolny (O(2^n))
200    | 0.000029        | 1.538373        | Zbyt wolny (O(2^n))

"""


def run_performance_tests6():
    sizes = [10, 15, 20, 25, 30, 40, 100, 200]

    print("\nPOMIARY CZASU WYKONANIA (W SEKUNDACH):")
    print(f"{'n':<6} | {'O(n) [Zad 1]':<15} | {'O(n^3) [Zad 3]':<15} | {'O(2^n) [Zad 6]':<15}")
    print("-" * 60)

    for n in sorted(sizes):
        data_n = [random.randint(1, 1000) for _ in range(n)]
        matrix_A = np.random.randint(1, 100, size=(n, n)).tolist()
        matrix_B = np.random.randint(1, 100, size=(n, n)).tolist()

        repeats = 3

        # Pomiar O(n)
        start_time = time.perf_counter()
        for _ in range(repeats):
            analyze_list(data_n)
        time_n = (time.perf_counter() - start_time) / repeats

        # Pomiar O(n^3)
        start_time = time.perf_counter()
        for _ in range(repeats):
            matrix_multiply(matrix_A, matrix_B, n)
        time_n3 = (time.perf_counter() - start_time) / repeats

        # Pomiar O(2^n) - blokada dla zbyt dużych n >35
        if n <= 40:
            start_time = time.perf_counter()
            for _ in range(repeats):
                ciag_fib(n)
            time_2n = (time.perf_counter() - start_time) / repeats
            time_2n_str = f"{time_2n:.6f}"
        else:
            time_2n_str = "Zbyt wolny (O(2^n))"

        print(f"{n:<6} | {time_n:<15.6f} | {time_n3:<15.6f} | {time_2n_str:<15}")


if __name__ == '__main__':

    # Zad_1
    a_small = [1, 2, 3, 4, 5, -6, 7, 8, 9, 10]
    a_large = [random.randint(1, 1000) for _ in range(1000000)]
    a_large2 = [random.randint(1, 1000) for _ in range(10000)]

    print("ZADANIE 1:")
    start = time.perf_counter()
    analyze_list(a_small)
    time1 = time.perf_counter() - start
    print(f"Czas działania dla listy {len(a_small)} elem: {time1:.8f} s")

    start = time.perf_counter()
    analyze_list(a_large)
    time1_1 = time.perf_counter() - start
    print(f"Czas działania dla listy {len(a_large)} elem: {time1_1:.8f} s\n")

    # Zad_2
    print("ZADANIE 2 iteracyjnie:")
    start = time.perf_counter()
    iter_sum(a_small)
    time1 = time.perf_counter() - start
    print(f"Czas działania dla listy {len(a_small)} elem: {time1:.8f} s")

    start = time.perf_counter()
    iter_sum(a_large2)
    time1 = time.perf_counter() - start
    print(f"Czas działania dla listy {len(a_large2)} elem: {time1:.8f} s\n")

    print("Rekurencyjnie:")
    start = time.perf_counter()
    recur_sum(a_small, len(a_small))
    time1_1 = time.perf_counter() - start
    print(f"Czas działania dla listy {len(a_small)} elem: {time1_1:.8f} s")

    start = time.perf_counter()
    recur_sum(a_large2, len(a_large2))
    time1_1 = time.perf_counter() - start
    print(f"Czas działania dla listy {len(a_large2)} elem: {time1_1:.8f} s\n")

    # Zad_3
    sizes = [10, 20, 30, 40, 50, 100]

    print("\n--- POMIARY CZASU WYKONANIA (W SEKUNDACH) ---")
    print(f"{'n':<6} | {'O(n^3) [Zad 3]':<15}")
    print("-" * 30)

    for n in sorted(sizes):
        matrix_A = np.random.randint(1, 100, size=(n, n)).tolist()
        matrix_B = np.random.randint(1, 100, size=(n, n)).tolist()

        # Pomiar O(n^3)
        start_time = time.perf_counter()
        w, l_m = matrix_multiply(matrix_A, matrix_B, n)
        time_n3 = time.perf_counter() - start_time

        print(f"{n:<6} | {time_n3:<15.6f} ")
        print(f'Liczba mnożeń: {l_m} ')

    # Zad_4
    print("\nZADANIE 4:\n"
          "(2^10000)")
    l_wyw = 0
    start = time.perf_counter()
    potegowanie(2, 10000)
    time1 = time.perf_counter() - start
    print(f"Czas działania potęgowania rekurencyjnego {time1:.8f} s | Liczba wywołań potęgowania req.: {l_wyw}")

    start = time.perf_counter()
    power_iterative(2, 10000)
    time1 = time.perf_counter() - start
    print(f"Czas działania potęgowania iteracyjnego {time1:.8f} s")

    print(f'\n(2^10)')
    l_wyw =0
    start = time.perf_counter()
    potegowanie(2, 10)
    time1 = time.perf_counter() - start
    print(f"Czas działania potęgowania rekurencyjnego {time1:.8f} s  | Czas wywołań potęgowania req.: {l_wyw}")

    start = time.perf_counter()
    power_iterative(2, 10)
    time1 = time.perf_counter() - start
    print(f"Czas działania potęgowania iteracyjnego {time1:.8f} s")

    # Zad_5
    print(f'\nZad_5')
    #run_experiment5()

    # Zad_6
    print(f'\nZad_6')
    #run_performance_tests6()