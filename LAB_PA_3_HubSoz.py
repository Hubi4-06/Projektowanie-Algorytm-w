import random

#Zad_2

def counting_sort(A, key):
    n = len(A)

    C = [0] * (key + 1)

    for j in range(n):
        C[A[j]] += 1

    for i in range(1, key + 1):
        C[i] = C[i] + C[i - 1]

    B = [0] * n

    for j in range(n - 1, -1, -1):
        B[C[A[j]] - 1] = A[j]
        C[A[j]] -= 1
    return B

def generalized_counting_sort(A, key=lambda x: x):
    if not A:
        return []

    # Znalezienie wartości minimalnej i maksymalnej (z uwzględnieniem funkcji klucza)
    min_val = key(min(A, key=key))
    max_val = key(max(A, key=key))

    # rozmiar tablicy zliczeń
    range_of_elements = max_val - min_val + 1

    C = [0] * range_of_elements
    B = [None] * len(A)

    # zliczanie wystąpień
    for item in A:
        C[key(item) - min_val] += 1

    for i in range(1, range_of_elements):
        C[i] += C[i - 1]

    for i in range(len(A) - 1, -1, -1):
        item = A[i]
        normalized_key = key(item) - min_val
        B[C[normalized_key] - 1] = item
        C[normalized_key] -= 1

    return B

'''
Zad_2
[1, 1, 2, 2, 3, 5, 5, 6, 7, 7, 9, 10, 11, 12, 14, 14, 16, 16, 18, 19]

TEST 1: Losowe dane z liczbami ujemnymi i duplikatami
Input: [-8, 6, 10, -9, -5, -4, 9, -3, 4, 3, -7, 10, -5, 5, 0]
Output: [-9, -8, -7, -5, -5, -4, -3, 0, 3, 4, 5, 6, 9, 10, 10]
Wynik poprawny

TEST 2: Test stabilności
Input:
(4, 'A') (2, 'B') (4, 'C') (1, 'D') (2, 'E') (4, 'F') 
Dane posortowane:
(1, 'D') (2, 'B') (2, 'E') (4, 'A') (4, 'C') (4, 'F') 
'''

#Zad_3

ALFABET = "abcdefghijklmnopqrstuvwxyz"

def msd_radix_string_sort(A, index=0):

    if len(A) <= 1:
        return A

    buckets = {}

    for word in A:
        char_key = '' if index >= len(word) else word[index]

        if char_key not in buckets:
            buckets[char_key] = []

        buckets[char_key].append(word)

    # pobieranie słów, które się już skończyły lub pustą listę, jeśli ich nie ma
    result = buckets.get('', [])

    # iterowanie po stałej ALFABET
    for char in ALFABET:
        if char in buckets:
            result.extend(msd_radix_string_sort(buckets[char], index + 1))

    return result

def lsd_radix_string_sort(A):

    if not A:
        return []

    max_len = max(len(w) for w in A)
    padded_arr = [w.ljust(max_len, chr(0)) for w in A]

    for i in range(max_len - 1, -1, -1):
        buckets = {}
        for word in padded_arr:
            char_key = word[i]
            if char_key not in buckets:
                buckets[char_key] = []
            buckets[char_key].append(word)

        padded_arr = []
        if chr(0) in buckets:
            padded_arr.extend(buckets[chr(0)])

        for char in ALFABET:
            if char in buckets:
                padded_arr.extend(buckets[char])

    return [w.rstrip(chr(0)) for w in padded_arr]

def counting_sort_digit(A, base, exp):

    n = len(A)
    output = [0] * n
    count = [0] * base

    for i in range(n):
        index = (A[i] // exp) % base
        count[index] += 1

    for i in range(1, base):
        count[i] += count[i - 1]

    i = n - 1
    while i >= 0:
        index = (A[i] // exp) % base
        output[count[index] - 1] = A[i]
        count[index] -= 1
        i -= 1

    for i in range(n):
        A[i] = output[i]

    return output

def radix_sort_int_base(A, base=10):

    if not A:
        return []
    max_val = max(A)
    exp = 1

    result = A[:]
    while max_val // exp > 0:
        result = counting_sort_digit(result, base, exp)
        exp *= base
    return result

'''
TEST: MSD vs LSD (Stringi, N=100000)
MSD Radix Sort: 0.3002 [s]
LSD Radix Sort: 0.4478 [s]

TEST: Wpływ Bazy na Radix Sort (Liczby 32-bit, N=100000)
Radix Sort (Base   2): 2.9517 sekund
Radix Sort (Base   8): 1.3423 sekund
Radix Sort (Base  10): 1.0330 sekund
Radix Sort (Base 256): 0.3931 sekund

'''

#Zad_4
# Bucket Sort (Uogólniony zakres)

def insertion_sort_for_bucket(bucket_arr):
    for i in range(1, len(bucket_arr)):
        key = bucket_arr[i]
        j = i - 1
        # elementy większe od klucza przesuwane o jedną pozycję w prawo
        while j >= 0 and key < bucket_arr[j]:
            bucket_arr[j + 1] = bucket_arr[j]
            j -= 1
        bucket_arr[j + 1] = key

def bucket_sort(A, num_buckets):

    if not A or num_buckets <= 0:
        return []

    min_val, max_val = min(A), max(A)

    # Jeśli wszystkie elementy są takie same
    if min_val == max_val:
        return A[:]

    buckets = [[] for _ in range(num_buckets)]

    for val in A:
        index = int(((val - min_val) / (max_val - min_val + 1)) * num_buckets)
        buckets[index].append(val)

    # Sortowanie poszczególnych kubełków i wyniki
    result = []
    for bucket in buckets:
        bucket.sort()
        result.extend(bucket)

    return result

'''
Wynik dla 10 kubełków Bucket Sorta
1. Python sorted() (Timsort): 0.0299 [s]
3. Bucket Sort (    10 kub.): 0.0584 [s]
2. Counting Sort:             0.1166 [s]

Wynik dla 100 kubełków Bucket Sorta
1. Python sorted() (Timsort): 0.0253 [s]
3. Bucket Sort (   100 kub.): 0.0504 [s]
2. Counting Sort:             0.0809 [s]

Wynik dla 1000 kubełków Bucket Sorta
1. Python sorted() (Timsort): 0.0240 [s]
3. Bucket Sort (  1000 kub.): 0.0720 [s]
2. Counting Sort:             0.1102 [s]

Wynik dla 10000 kubełków Bucket Sorta
1. Python sorted() (Timsort): 0.0247 [s]
3. Bucket Sort ( 10000 kub.): 0.0692 [s]
2. Counting Sort:             0.1181 [s]

Wynik dla 100000 kubełków Bucket Sorta
1. Python sorted() (Timsort): 0.0237 [s]
3. Bucket Sort (100000 kub.): 0.1105 [s]
2. Counting Sort:             0.1129 [s]

1. Wbudowany Python sorted():
   Algorytm sortowania Timsort wbudowany w funkcje sortowania dostępne w pythonie jest najlepszy pod względem czasu sortowania. 
   Algorytm ten napisany jest w C i jest zoptymalizowany pod architekturę interpretera Pythona, przez co jest szybszy 
   niż algorytmy pisane w pythonie.

2. Counting Sort:
   Dla zakresu -50000 do 50000 (rozpiętość 100 000, podobnie jak N) działa bardzo 
   szybko, ustępując wbudowanemu Timsortowi tylko ze względu na 
   narzut interpretera. Jeśli zwiększylibyśmy znacząco zakres danych (np. do 
   miliardów), czas i zużycie pamięci dla Counting Sort drastycznie by wzrosły, 
   gdy inne algorytmy nie ucierpiałyby aż tak bardzo.

3. Bucket Sort i wpływ liczby kubełków (num_buckets):
   - Zbyt mało kubełków (np. 10): Wiele elementów wpada do jednego kubełka, co sprawia, 
     że większość pracy zrzucana jest na wbudowane sortowanie (w tym wypadku Bucket Sort 
     degeneruje się po prostu do dzielenia tablicy na 10 dużych części). Czas jest słaby.
   - Opcja zbalansowana (np. 1000 - 10000). Elementy są równomiernie rozłożone, kubełki są małe 
    (kilka-kilkadziesiąt elementów), więc ich sortowanie jest bardzo szybkie. Czas zbliża się do Counting Sorta.
   - Zbyt dużo kubełków (np. 100 000): Ujawnia się narzut inicjalizacji pamięci (tworzenie 
     100 000 pustych list w Pythonie), a pusta pętla iterująca po nich pochłania zasoby. 
     Większość kubełków jest w ogóle pusta, co jest skrajnie nieefektywne czasowo i pamięciowo.
   - Wersja zaimplementowana w kodzie jest lekko szybsza niż Counting Sort zewzględu na zastosowanie
     funkcji sort() w sortowaniu kubełków. Przy użyciu innego algorytmu sortowania w tamtym miejscu czas drastycznie
     wzrastał (zrobiłem próbę z insertion sortem i wyniki czasu sortowania osiągały ponad 40 sekund w przypadku małej
     liczby kubełków)
'''

if __name__ == '__main__':
    print('Zad_2')
    A = [random.randint(1, 20) for _ in range(20)]

    A_1 = counting_sort(A, key=20)
    print(A_1)

    print("\nTEST 1: Losowe dane z liczbami ujemnymi i duplikatami")
    random_data = [random.randint(-10, 10) for _ in range(15)]
    print(f"Input: {random_data}")

    sorted_data = generalized_counting_sort(random_data)
    print(f"Output: {sorted_data}")

    # weryfikacja poprawności z sorted()
    assert sorted_data == sorted(random_data), "Błąd: Tablice nie są identyczne"
    print("Wynik poprawny")

    print("\nTEST 2: Test stabilności")
    # Elementy o tej samej pierwszej wartości muszą zachować swoją oryginalną kolejność względem siebie (zgodnie z ich ID).
    stability_test_data = [
        (4, 'A'),
        (2, 'B'),
        (4, 'C'),
        (1, 'D'),
        (2, 'E'),
        (4, 'F')
    ]
    print("Input:")
    for item in stability_test_data:
        print(item, end=" ")
    print()

    # Wywołujemy Counting Sort, podając jako klucz pierwszy element krotki (indeks 0)
    sorted_stability_data = generalized_counting_sort(stability_test_data, key=lambda x: x[0])

    print("Dane posortowane:")
    for item in sorted_stability_data:
        print(item, end=" ")
    print()

    #ZAD_3
    print('\nZad_3')

    import random
    import time

    # Dane
    strings = [''.join(random.choices(ALFABET, k=random.randint(3, 15))) for _ in range(100000)]
    integers = [random.randint(0, 4294967295) for _ in range(100000)]

    print("\nTEST: MSD vs LSD (Stringi, N=100000)")
    start = time.time()
    msd_radix_string_sort(strings)
    stop = time.time()
    print(f"MSD Radix Sort: {stop - start:.4f} [s]")

    start = time.time()
    lsd_radix_string_sort(strings)
    stop = time.time()
    print(f"LSD Radix Sort: {stop - start:.4f} [s]")

    print("\nTEST: Wpływ Bazy na Radix Sort (Liczby 32-bit, N=100000)")
    for base in [2, 8, 10, 256]:
        start = time.time()
        radix_sort_int_base(integers, base=base)
        stop = time.time()
        print(f"Radix Sort (Base {base:3}): {stop - start:.4f} sekund")

    #ZAD_4

    def run_benchmarks():

        N = 100000
        MIN_VAL = -50000
        MAX_VAL = 50000

        data = [random.randint(MIN_VAL, MAX_VAL) for _ in range(N)]

        buckets = [10, 100, 1000, 10000, 100000]

        for bucket_num in buckets:

            print(f'\nWynik dla {bucket_num} kubełków Bucket Sorta')
            # Wbudowane sortowanie Pythona (Timsort)
            start_time = time.time()
            python_sorted = sorted(data)
            python_time = time.time() - start_time
            print(f"1. Python sorted() (Timsort): {python_time:.4f} [s]")

            # Bucket Sort
            start_time = time.time()
            bs_sorted = bucket_sort(data, num_buckets=bucket_num)
            bs_time = time.time() - start_time
            print(f"3. Bucket Sort ({bucket_num:6} kub.): {bs_time:.4f} [s]")
            assert bs_sorted == python_sorted, f"Błąd w Bucket Sort dla {bucket_num} kubełków"

            # Uogólniony Counting Sort
            start_time = time.time()
            cs_sorted = generalized_counting_sort(data)
            cs_time = time.time() - start_time
            print(f"2. Counting Sort:             {cs_time:.4f} [s]")
            assert cs_sorted == python_sorted, "Błąd w Counting Sort!"

    run_benchmarks()