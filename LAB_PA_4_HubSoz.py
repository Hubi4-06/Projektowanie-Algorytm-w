import time
import random
import string
import os

#Zad_1
def brute_force(text, pattern):
    """Wyszukiwanie wzorca metodą naiwną (Brute Force)"""
    positions = []
    n, m = len(text), len(pattern)
    for i in range(n - m + 1):
        match = True
        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            positions.append(i)
    return positions

def kmp_build_lps(pattern):
    """Budowa tablicy LPS dla algorytmu KMP"""
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    """Wyszukiwanie wzorca algorytmem Knutha-Morrisa-Pratta"""
    positions = []
    n, m = len(text), len(pattern)
    lps = kmp_build_lps(pattern)
    i = 0
    j = 0
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == m:
            positions.append(i - j)
            j = lps[j - 1]
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return positions

def rabin_karp(text, pattern, base=256, mod=101):
    """Wyszukiwanie wzorca algorytmem Rabina-Karpa"""
    positions = []
    n, m = len(text), len(pattern)
    if m > n:
        return positions
    hpattern = 0
    htext = 0
    h = 1

    for _ in range(m - 1):
        h = (h * base) % mod

    for i in range(m):
        hpattern = (base * hpattern + ord(pattern[i])) % mod
        htext = (base * htext + ord(text[i])) % mod

    for i in range(n - m + 1):
        if hpattern == htext:
            if text[i:i + m] == pattern:
                positions.append(i)
        if i < n - m:
            htext = (base * (htext - ord(text[i]) * h) + ord(text[i + m])) % mod
            htext = (htext + mod) % mod

    return positions

def generate_text(length=100000):
    """Generowanie losowego tekstu"""
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

#Zad_2
def tes_t__algorithms():
    """Porównanie czasu działania algorytmów wyszukiwania"""
    text_1 = generate_text(50000)
    text_2 = generate_text(100000)
    pattern = "abc"
    algorithms = [
        ("BruteForce", brute_force),
        ("KMP", kmp_search),
        ("RabinKarp", rabin_karp)
    ]

    print('Próba dla 50000 znaków:')
    for name, func in algorithms:
        start = time.time()
        result = func(text_1, pattern)
        end = time.time()
        print(f"{name}: znaleziono {len(result)} dopasowań, czas: {end - start:.6f}s")

    print('\nPróba dla 100000 znaków:')
    for name, func in algorithms:
        start = time.time()
        result = func(text_2, pattern)
        end = time.time()
        print(f"{name}: znaleziono {len(result)} dopasowań, czas: {end - start:.6f}s")

#Zad_3
def build_bad_char_table(pattern):

    bad_char = {}
    for i in range(len(pattern)):
        bad_char[pattern[i]] = i
    return bad_char

def boyer_moore(text, pattern):
    positions = []
    n, m = len(text), len(pattern)
    if m == 0 or m > n: return positions

    bad_char = build_bad_char_table(pattern)

    s = 0
    while s <= n - m:
        j = m - 1

        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1

        if j < 0:
            positions.append(s)
            if s + m < n:
                s += max(1, m - bad_char.get(text[s + m], -1))
            else:
                s += 1
        else:
            # niezgodność - przesunięcie wzorca na podstawie reguły złego znaku
            zly_znak = text[s + j]
            s += max(1, j - bad_char.get(zly_znak, -1))
    return positions

def tes_t_algorithms_with_boyer():

    text_1 = generate_text(50000)
    text_2 = generate_text(100000)
    pattern = "abc"
    algorithms = [
        ("BoyerMoore", boyer_moore),
        ("BruteForce", brute_force),
        ("KMP", kmp_search),
        ("RabinKarp", rabin_karp)
    ]

    print('Próba dla 50000 znaków:')
    for name, func in algorithms:
        start = time.time()
        result = func(text_1, pattern)
        end = time.time()
        print(f"{name}: znaleziono {len(result)} dopasowań, czas: {end - start:.6f}s")

    print('\nPróba dla 100000 znaków:')
    for name, func in algorithms:
        start = time.time()
        result = func(text_2, pattern)
        end = time.time()
        print(f"{name}: znaleziono {len(result)} dopasowań, czas: {end - start:.6f}s")

#Zad_4
def tes_t_aaaab():

    text_1 = 'a'*100000
    pattern = "aaaaab"
    algorithms = [
        ("BoyerMoore", boyer_moore),
        ("BruteForce", brute_force),
        ("KMP", kmp_search),
        ("RabinKarp", rabin_karp)
    ]

    print('\nPróba dla znaku 100000*a:')
    for name, func in algorithms:
        start = time.time()
        result = func(text_1, pattern)
        end = time.time()
        print(f"{name}: znaleziono {len(result)} dopasowań, czas: {end - start:.6f}s")

#Zad_5
def rabin_karp_colision(text, pattern, base=256, mod=101):

    positions = []
    collisions = 0
    n, m = len(text), len(pattern)

    if m > n:
        return positions, collisions

    hpattern = 0
    htext = 0
    h = 1

    for _ in range(m - 1):
        h = (h * base) % mod

    for i in range(m):
        hpattern = (base * hpattern + ord(pattern[i])) % mod
        htext = (base * htext + ord(text[i])) % mod

    for i in range(n - m + 1):
        if hpattern == htext:
            # Hasze zgodne - sprwdzanie czy to prawdziwe dopasowanie
            if text[i:i + m] == pattern:
                positions.append(i)
            else:
                collisions += 1

        # hasz dla następnego okna
        if i < n - m:
            htext = (base * (htext - ord(text[i]) * h) + ord(text[i + m])) % mod
            htext = (htext + mod) % mod

    return positions, collisions

def rabin_karp_analysis():
    text_length = 1000000
    text = ''.join(random.choice(string.ascii_lowercase) for _ in range(text_length))
    pattern = "tgr"

    # dodanie wzorca - 2
    text = text[:50000] + pattern + text[50000:150000] + pattern + text[150000:]

    test_cases = [
        (256, 7),
        (256, 13),
        (256, 101),
        (256, 997),
        (256, 1000000007),

        (10, 1000000007),
        (1024, 1000000007),

        (10, 101),
        (88, 101),
        (190, 101),
        (256, 101),
        (1024, 101),
    ]

    print(f"\nDługość tekstu: {len(text)} znaków")
    print(f"Wzorzec do znalezienia: '{pattern}'")
    print(f"{'Base':<6} | {'Mod':<10} | {'Czas (s)':<10} | {'Kolizje':<8}")
    print("-" * 50)

    for base, mod in test_cases:
        start_time = time.time()
        positions, collisions = rabin_karp_colision(text, pattern, base=base, mod=mod)
        end_time = time.time()
        elapsed = end_time - start_time

        print(f"{base:<6} | {mod:<10} | {elapsed:<10.4f} | {collisions:<8}")

#Zad_6
def txt_file_opener_analyser():

    filename = input("Podaj nazwę pliku .txt: \n").strip()

    if not os.path.exists(filename):
        print(
            f"\nBŁĄD: Nie znaleziono pliku o nazwie '{filename}'")
        return

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()
    except Exception as e:
        print(f"\nBłąd podczas odczytu pliku: {e}")
        return

    print(f"Wczytano plik. Długość tekstu: {len(text)} znaków.\n")

    pattern = input("Podaj wzorzec do wyszukania: \n")

    algorithms = [
        ("BruteForce", brute_force),
        ("KMP", kmp_search),
        ("RabinKarp", rabin_karp),
        ("BoyerMoore", boyer_moore),
    ]

    for name, algorithm in algorithms:
        start_time = time.time()
        positions = algorithm(text, pattern)
        end_time = time.time()

        print("-" * 40)
        print(f"Wyniki wyszukiwania dla patternu: '{pattern}', algorytmem {name}")
        print(f"Czas wyszukiwania: {end_time - start_time:.6f} s")
        print(f"Całkowita liczba dopasowań: {len(positions)}")

        if positions:
            limit = 5
            wyswietlane = positions[:limit]
            print(f"Pierwsze wystąpienia (indeksy): {wyswietlane}")

            if len(positions) > limit:
                print(f"oraz {len(positions) - limit} innych.")

#Zad_7
def algprithms_comparison():
    filename = input("Podaj nazwę pliku .txt: \n").strip()

    if not os.path.exists(filename):
        print(
            f"\nBŁĄD: Nie znaleziono pliku o nazwie '{filename}'")
        return

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()
    except Exception as e:
        print(f"\nBłąd podczas odczytu pliku: {e}")
        return

    print(f"Wczytano plik. Długość tekstu: {len(text)} znaków.\n")

    pattern = input("Wprowadź pattern: \n")

    algorithms = [
        ("BruteForce", brute_force),
        ("KMP", kmp_search),
        ("RabinKarp", rabin_karp),
        ("BoyerMoore", boyer_moore),
    ]

    baseline_name, baseline_func = algorithms[0]
    baseline_result = baseline_func(text, pattern)
    print(f"\n[{baseline_name} - baseline] Znalazł dopasowań: {len(baseline_result)}")

    all_match = True

    for name, func in algorithms[1:]:
        result = func(text, pattern)

        if result == baseline_result:
            print(f"{name:<12} -> Wynik zgodny z bazowym.")
        else:
            all_match = False
            print(f"{name:<10} -> Znalazł {len(result)} dopasowań - Niezgodność")

            # diagnostyka różnic
            missing = set(baseline_result) - set(result)
            extra = set(result) - set(baseline_result)
            if missing: print(f"    Brakuje indeksów: {sorted(list(missing))}")
            if extra: print(f"    Nadmiarowe indeksy: {sorted(list(extra))}")

    print('Wynik końcowy porównania:\n')
    if all_match:
        print("Wszystkie algorytmy zwróciły te same pozycje dopasowań")
        print(f"Indeksy wystąpień: {baseline_result}")

if __name__ == "__main__":

    #Zad_2
    #tes_t__algorithms()
    '''
    Próba dla 50000 znaków:
    BruteForce: znaleziono 4 dopasowań, czas: 0.011999s
    KMP: znaleziono 4 dopasowań, czas: 0.008001s
    RabinKarp: znaleziono 4 dopasowań, czas: 0.017195s
    
    Próba dla 100000 znaków:
    BruteForce: znaleziono 5 dopasowań, czas: 0.022722s
    KMP: znaleziono 5 dopasowań, czas: 0.017000s
    RabinKarp: znaleziono 5 dopasowań, czas: 0.032697s
    '''

    #Zad_3
    #tes_t_algorithms_with_boyer()
    '''
    Próba dla 50000 znaków:
    BoyerMoore: znaleziono 2 dopasowań, czas:   0.007156s
    BruteForce: znaleziono 2 dopasowań, czas:   0.012011s
    KMP: znaleziono 2 dopasowań, czas:          0.008004s
    RabinKarp: znaleziono 2 dopasowań, czas:    0.016997s

    Próba dla 100000 znaków:
    BoyerMoore: znaleziono 4 dopasowań, czas:   0.014002s
    BruteForce: znaleziono 4 dopasowań, czas:   0.022998s
    KMP: znaleziono 4 dopasowań, czas:          0.017684s
    RabinKarp: znaleziono 4 dopasowań, czas:    0.033004s
    '''

    #Zad_4
    #tes_t_aaaab()
    '''
    Próba dla znaku 100000*a:
    BoyerMoore: znaleziono 0 dopasowań, czas: 0.044506s
    BruteForce: znaleziono 0 dopasowań, czas: 0.060724s
    KMP: znaleziono 0 dopasowań, czas: 0.020169s
    RabinKarp: znaleziono 0 dopasowań, czas: 0.033953s
    '''

    #Zad_5
    #rabin_karp_analysis()
    '''
    Długość tekstu: 1000006 znaków
    Wzorzec do znalezienia: 'tgr'
    Base   | Mod        | Czas (s)   | Kolizje 
    --------------------------------------------------
    256    | 7          | 0.3766     | 142887  
    256    | 13         | 0.3562     | 76443   
    256    | 101        | 0.3387     | 9874    
    256    | 997        | 0.3895     | 997     
    256    | 1000000007 | 0.3807     | 0       
    10     | 1000000007 | 0.3756     | 156     
    1024   | 1000000007 | 0.4027     | 0       
    10     | 101        | 0.3402     | 8953    
    88     | 101        | 0.3389     | 9844    
    190    | 101        | 0.3406     | 9670    
    256    | 101        | 0.3400     | 9874    
    1024   | 101        | 0.3525     | 9850
    
    Długość tekstu: 1000006 znaków
    Wzorzec do znalezienia: 'tgr'
    Base   | Mod        | Czas (s)   | Kolizje 
    --------------------------------------------------
    256    | 7          | 0.3555     | 142603  
    256    | 13         | 0.3494     | 77078   
    256    | 101        | 0.3399     | 9812    
    256    | 997        | 0.3819     | 1035    
    256    | 1000000007 | 0.3872     | 0       
    10     | 1000000007 | 0.3731     | 154     
    1024   | 1000000007 | 0.3997     | 0       
    10     | 101        | 0.3946     | 8999    
    88     | 101        | 0.3494     | 9832    
    190    | 101        | 0.3432     | 9685    
    256    | 101        | 0.3444     | 9812    
    1024   | 101        | 0.3481     | 9859  

    Kolizje:
    Eksperyment wskazuje na to, że zmiana bazy nie wpływa w znaczącym stopniu na ilość powstających kolizji podczas 
    działania algorytmu. Natomiast Zmiana modulo drastycznie wpływa na ilość kolizji. Dla bardzo małej wartości (7)
    ilość kolizji dla badanego testu wynosiła 142952, natomiast im większa wartość modulo tym mniejsza była ilość kolizji.
    
    Czas działania:
    Eksperyment wskazuje na to, że zmiana bazy nie ma znaczącego wpływu na czas działania algorytmu. Tak samo jest ze
    zmianą parametru modulo. Istnieją pewne warośći optymalne dla każdych rodzajów znaków - Każdy znak z tablicy ASCII 
    ma przypisaną unikalną wartość w systemie liczbowym o podstawie 256, co gwarantuje unikalne hasze pred operacją modulo.
    
    Podsumowanie:
    Aby algorytm Rabin-Karp działał optymalnie i z prędkością zbliżoną do czasu liniowego, parametr base powinien być równy 
    co najmniej rozmiarowi używanego alfabetu (np. 256 dla ASCII), a mod powinno być jak największą liczbą pierwszą 
    która mieści się w standardowym typie całkowitym, by zapobiec spowolnieniu obliczeń arytmetycznych.
    '''

    #Zad_6
    #txt_file_opener_analyser()
    '''
    Wynik programu:
    
    Podaj nazwę pliku .txt: LAB_PA_4.txt
    Wczytano plik. Długość tekstu: 11562 znaków.

    Podaj wzorzec do wyszukania: ipsum
    ----------------------------------------
    Wyniki wyszukiwania dla patternu: 'ipsum', algorytmem BruteForce
    Czas wyszukiwania: 0.004246 s
    Całkowita liczba dopasowań: 14
    Pierwsze wystąpienia (indeksy): [1417, 3018, 3625, 3832, 3981]
    oraz 9 innych.
    ----------------------------------------
    Wyniki wyszukiwania dla patternu: 'ipsum', algorytmem KMP
    Czas wyszukiwania: 0.002176 s
    Całkowita liczba dopasowań: 14
    Pierwsze wystąpienia (indeksy): [1417, 3018, 3625, 3832, 3981]
    oraz 9 innych.
    ----------------------------------------
    Wyniki wyszukiwania dla patternu: 'ipsum', algorytmem RabinKarp
    Czas wyszukiwania: 0.005050 s
    Całkowita liczba dopasowań: 14
    Pierwsze wystąpienia (indeksy): [1417, 3018, 3625, 3832, 3981]
    oraz 9 innych.
    ----------------------------------------
    Wyniki wyszukiwania dla patternu: 'ipsum', algorytmem BoyerMoore
    Czas wyszukiwania: 0.000989 s
    Całkowita liczba dopasowań: 14
    Pierwsze wystąpienia (indeksy): [1417, 3018, 3625, 3832, 3981]
    oraz 9 innych.
    '''

    #Zad_7
    algprithms_comparison()
    '''
    Wynik:
    
    Podaj nazwę pliku .txt: 
    LAB_PA_4.txt
    Wczytano plik. Długość tekstu: 11562 znaków.

    Wprowadź pattern: 
    ipsum
    
    [BruteForce - baseline] Znalazł dopasowań: 14
    KMP          -> Wynik zgodny z bazowym.
    RabinKarp    -> Wynik zgodny z bazowym.
    BoyerMoore   -> Wynik zgodny z bazowym.
    Wynik końcowy porównania:

    Wszystkie algorytmy zwróciły te same pozycje dopasowań
    Indeksy wystąpień: [1417, 3018, 3625, 3832, 3981, 5789, 5996, 6145, 6190, 7725, 9326, 9933, 10140, 10289]
    '''