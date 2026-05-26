import random
import numpy as np
import time

#Zad_2
def merge(list1, list2):
    result = []
    i = 0
    j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    return result

'''
ZADANIE 2 KOMENTARZ (Złożoność czasowa scalania):
Czas działania algorytmu scalania jest liniowy względem łącznej liczby elementów obu list, co zapisujemy jako O(N + M), 
gdzie N i M to długości list. Dzieje się tak, ponieważ w każdym kroku pętli while każdy element obu wejściowych list 
jest analizowany i kopiowany do listy wynikowej dokładnie jeden raz. Nie ma tu zagnieżdżonych pętli.
'''

# Zad_3
def merge_update(list1, list2):
    result = []
    i = 0
    j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
        # Dodanie pozostałych elementów z pierwszej listy
    while i < len(list1):
        result.append(list1[i])
        i += 1
        # Dodanie pozostałych elementów z drugiej listy
    while j < len(list2):
        result.append(list2[j])
        j += 1
    return result

'''
ZADANIE 3 KOMENTARZ (Stabilność):
Użycie operatora '<=' gwarantuje zachowanie stabilności sortowania. Jeśli elementy są równe, algorytm najpierw dobiera
 element z lewej  (wcześniejszej) listy, co sprawia, że pierwotny porządek równych elementów nie zostaje zaburzony.
'''

# Zad_4

def merge_sort(lista):
    if len(lista) <= 1:
        return lista

    mid = len(lista) // 2
    left_half = merge_sort(lista[:mid])
    right_half = merge_sort(lista[mid:])

    return merge_update(left_half, right_half)

#Zad_5

recursion_calls = 0

def merge_sort_count(lista):
    global recursion_calls
    recursion_calls += 1

    if len(lista) <= 1:
        return lista

    mid = len(lista) // 2
    left_half = merge_sort_count(lista[:mid])
    right_half = merge_sort_count(lista[mid:])

    return merge_update(left_half, right_half)

'''
ZADANIE 5 KOMENTARZ (Analiza liczby wywołań a złożoność czasowa): 

--- TESTOWANIE ZADANIA 5 (Licznik wywołań rekurencyjnych) ---
Dla n = 10    liczba wywołań rekurencyjnych wynosi: 19
Dla n = 50    liczba wywołań rekurencyjnych wynosi: 99
Dla n = 100   liczba wywołań rekurencyjnych wynosi: 199
Dla n = 500   liczba wywołań rekurencyjnych wynosi: 999
Dla n = 1000  liczba wywołań rekurencyjnych wynosi: 1999

Liczba wywołań rekurencyjnych dla tablicy o rozmiarze - n, wynosi dokładnie 2n - 1. Wynika to z faktu, że algorytm 
w trakcie "rozkładania" listy tworzy pełne drzewo binarne o n liściach - gdzie n to długość listy. Całkowita złożoność 
CZASOWA algorytmu to O(n * log n). Wynika to stąd, że drzewo wywołań ma wysokość log_2(n). Na każdym poziomie tego 
drzewa funkcja scalająca 'merge' wykonuje pracę proporcjonalną do 'n' (bo musi scalić łącznie 'n' elementów na 
danym poziomie). Stąd O(n * log n).
'''

#Zad_6

def quick_sort(lista):
    if len(lista) <= 1:
        return lista

    pivot = lista[0]

    less_or_equal = [x for x in lista[1:] if x <= pivot]
    greater = [x for x in lista[1:] if x > pivot]

    # Rekurencja
    return quick_sort(less_or_equal) + [pivot] + quick_sort(greater)

#Zad_7

def quick_sort(lista, pivot_type='first'):
    if len(lista) <= 1:
        return lista

    # Określenie indeksu piwotu
    if pivot_type == 'first':
        idx = 0
    elif pivot_type == 'last':
        idx = len(lista) - 1
    elif pivot_type == 'middle':
        idx = len(lista) // 2
    elif pivot_type == 'random':
        idx = random.randint(0, len(lista) - 1)

    pivot = lista[idx]
    # Nowa lista bez wybranego piwotu - aby nie brał udziału w podziale
    pozostale = lista[:idx] + lista[idx + 1:]

    less_or_equal = [x for x in pozostale if x <= pivot]
    greater = [x for x in pozostale if x > pivot]

    # Wywołanie rekurencyjne z zachowaniem  strategii piwotu
    return quick_sort(less_or_equal, pivot_type) + [pivot] + quick_sort(greater, pivot_type)


"""
Wpływ wyboru piwotu na efektywność algorytmu QuickSort:

Wydajność QuickSorta zależy od tego, jak równomiernie wybrany piwot dzieli listę na dwie części:

    1. Middle: Jeśli piwot dzieli dane na dwie równe (lub prawie równe) połowy, algorytm działa 
    optymalnie. Jego złożoność czasowa wynosi wtedy optymistycznie O(n log n).

    2. First lub Last: Algorytm działa dobrze. Problem pojawia się, gdy dane na wejściu są już posortowane 
    (rosnąco lub malejąco). Wybór pierwszego lub ostatniego elementu sprawia, że jedna podgrupa jest pusta, a druga 
    zawiera wszystkie pozostałe elementy. Powoduje to ogromny spadek wydajności - złożoność O(n^2) i może wywołać błąd 
    przepełnienia stosu rekurencji (RecursionError) dla dużych list.
       
Tak właśnie stało się po uruchomieniu algorytmu dla listy posortowanej

    3. Random: Wybór losowego piwotu jest bezpieczny dla działania, ponieważ zmniejsza prawdopodobieństwo 
    wystąpienia najgorszego przypadku. Dzieje się tak niezależnie od tego jak ułożone są dane wejściowe z kwestią, że
    wpływa to na czas działania algorytmu - po uruchomieniu programu wyniki czasu są zazwyczaj najgorsze z 4 badanych
    podejść wyboru piwotu.
    """

#Zad_8
'''     |Znajduje się na samym końcu programu|

Robiąc to zadanie zaimportowałem algorytmy sortowania z poprzedniej listy bezpośrednio z pliku tamtej listy.

WYNIKI POMIARÓW DLA URUCHOMIENIA PROGRAMU I ICH INTERPRETACJA:

--- TEST ZADANIA 8 ---

Rozmiar danych: 100

    Algorytm           | Losowe (s)    | Posortowane (s)
    -------------------------------------------------------
    Merge Sort         | 0.00040         | 0.00024        
    Quick Sort         | 0.00023         | 0.00115        
    Bubble Sort        | 0.00090         | 0.00041        
    Selection Sort     | 0.00039         | 0.00032        
    Insertion Sort     | 0.00070         | 0.00002        

Rozmiar danych: 1000

    Algorytm           | Losowe (s)    | Posortowane (s)
    -------------------------------------------------------
    Merge Sort         | 0.00354         | 0.00262        
    Quick Sort         | 0.00242         | BŁĄD REKURENCJI
    Bubble Sort        | 0.09650         | 0.06387        
    Selection Sort     | 0.04337         | 0.03718        
    Insertion Sort     | 0.03544         | 0.00017        

Rozmiar danych: 2500

    Algorytm           | Losowe (s)    | Posortowane (s)
    -------------------------------------------------------
    Merge Sort         | 0.00776         | 0.00718        
    Quick Sort         | 0.00524         | BŁĄD REKURENCJI
    Bubble Sort        | 0.59621         | 0.32518        
    Selection Sort     | 0.18465         | 0.19727        
    Insertion Sort     | 0.24305         | 0.00051        

Rozmiar danych: 5000

    Algorytm           | Losowe (s)    | Posortowane (s)
    -------------------------------------------------------
    Merge Sort         | 0.01694         | 0.01398        
    Quick Sort         | 0.01086         | BŁĄD REKURENCJI
    Bubble Sort        | 2.17974         | 1.14931        
    Selection Sort     | 0.82827         | 0.81549        
    Insertion Sort     | 1.17009         | 0.00130
    
DODATEK po zwiększeniu limitu rekursji na 10000

Algorytm i rozmiar  | Losowe (s)      | Posortowane (s)
-------------------------------------------------------   
Rozmiar danych: 100 |   
Quick Sort          | 0.00012         | 0.00052             
Rozmiar danych: 1000|     
Quick Sort          | 0.00166         | 0.04778          
Rozmiar danych: 2500|  
Quick Sort          | 0.00542         | 0.34415        
Rozmiar danych: 5000|  
Quick Sort          | 0.01044         | 1.27672        


Złożoność obliczeniowa algorytmów ma wpływ na ich czas wykonania, co widać szczególnie przy sortowaniu
list o długości 2500 i 5000 elementów.

    1. Różnice w złożoności przy danych losowych:
       - Algorytmy kwadratowe O(n^2), czyli Bubble Sort, Selection Sort i Insertion Sort, 
         dla 10 i 100 elementów działają szybko, natomiast przy 2500 i 5000 elementach
         czas ich wykonania wyraźnie wzrasta.
       - Algorytmy logarytmiczno-liniowe O(n log n), czyli Merge Sort i Quick Sort, 
         bardzo dobrze sobie radzą z losowymi danymi.
         
        Wię:
        1. Quick sort
        2. Merge sort
        3. W zależności od danych Selection sort i Insertion sort wypadają podobnie
        4. Bubble sort

    2. Różnice w złożoności przy danych posortowanych:
       - Insertion Sort dla danych posortowanych osiąga najszybszy czas sortowania listy bliski 0(n).
       - Selection Sort działa wolniej niż insertion i merge sort - O(n^2), na danych losowych. 
         ponieważ w każdym przebiegu musi przeszukać całą nieposortowaną część.
       - Merge Sort wykazuje stałą wydajność - O(n log n), niezależnie od tego, czy dane 
         są losowe, czy posortowane (mechanicznie dzieli listę).
       - Quick Sort, jeśli piwotem jest skrajny element, będzie miał bardzo niską wydajności. 
         Złożoność spada do O(n^2) - jest to najgorszy przypadek.
       - Bubble sort ma drugi najwolniejszy czas sortowania listy zaraz po Quick sorcie ze złożonością 0(n^2).

'''

if __name__ == "__main__":
    print("--- TEST Zad_2 (Funkcja merge) ---")
    list_a = [1, 3, 5, 7]
    list_b = [2, 4, 6, 8]
    print(f"Równe długości: {merge(list_a, list_b)}")

    list_c = [1, 2]
    list_d = [3, 4, 5, 6, 7]
    print(f"Różne długości: {merge(list_c, list_d)}")

    list_empty = []
    list_e = [1, 2, 3]
    print(f"Z jedną listą pustą: {merge(list_empty, list_e)}")
    print()

    print("--- TEST Zad_3 (Funkcja merge_update) ---")
    list_a = [1, 3, 5, 7]
    list_b = [2, 4, 6, 8]
    print(f"Równe długości: {merge_update(list_a, list_b)}")

    list_c = [1, 2]
    list_d = [3, 4, 5, 6, 7]
    print(f"Różne długości: {merge_update(list_c, list_d)}")

    list_empty = []
    list_e = [1, 2, 3]
    print(f"Z jedną listą pustą: {merge_update(list_empty, list_e)}")
    print()

    print("--- TEST ZADANIA 4 (Merge Sort - Poprawność) ---")
    random_data = [random.randint(1, 100) for _ in range(10)]
    sorted_data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print(f"Dane losowe (przed): {random_data}")
    print(f"Dane losowe (po):    {merge_sort(random_data)}")
    print(f"Dane posortowane (przed): {sorted_data}")
    print(f"Dane posortowane (po):    {merge_sort(sorted_data)}")
    print()

    print("--- TEST ZADANIA 5 ---")
    sizes = [10, 50, 100, 500, 1000]
    for size in sizes:
        test_array = [random.randint(1, 1000) for _ in range(size)]
        recursion_calls = 0
        merge_sort_count(test_array)
        print(f"Dla n = {size:<4}  liczba wywołań rekurencyjnych wynosi: {recursion_calls}")

    print("\n--- TEST ZADANIA 6 ---")

    np.random.seed(12)
    dane_losowe = [random.randint(1, 100) for _ in range(100)]

    print("Dane przed sortowaniem:")
    print(f'{dane_losowe}\n')


    dane_posortowane = quick_sort(dane_losowe)

    print("Dane po sortowaniu Quick Sort:")
    print(dane_posortowane)

    dane_poprawne = sorted(dane_losowe)
    if dane_posortowane == dane_poprawne:
        print(f"Test zaliczony: Algorytm Quick sort z pivotem jako pierwszy element listy działa poprawnie")
    else:
        print(f"Test niezaliczony: Wystąpił błąd w sortowaniu.")

    print("\n--- TEST ZADANIA 7 ---")
    #random.seed(123)
    #dane_losowe = np.random.randint(1, 5001, size=5000).tolist()
    dane_losowe = [random.randint(1, 5000) for _ in range(5000)]
    dane_poprawne = sorted(dane_losowe)
    dane_deterministyczne = np.arange(1, 5001)


    typy_pivotow = ['first', 'last', 'middle', 'random']
    dane_p = ['Dla first', 'Dla last', 'Dla middle', 'Dla random']

    dane_posortowane = []
    czasy_wykonania = []

    for typ in typy_pivotow:
        start = time.perf_counter()
        wynik = quick_sort(dane_losowe, typ)
        stop = time.perf_counter()

        dane_posortowane.append(wynik)
        czasy_wykonania.append(stop - start)

    print("Wyniki testów wydajnościowych algorytmów dla 5000 elementów):\n")

    # zip łączy trzy listy naraz, co ułatwia wyświetlanie
    for nazwa, wynik, czas in zip(dane_p, dane_posortowane, czasy_wykonania):
        if wynik == dane_poprawne:
            print(f"Dla pivot = {nazwa}:\nTest na losowych danych zaliczony, Czas: {czas:.5f} sekundy\n")
        else:
            print(f"Dla pivot = {nazwa}:\nTest niezaliczony: Wystąpił błąd w sortowaniu.\n")

    #dane_posortowane2 = []
    #czasy_wykonania2 = []
    #
    #for typ in typy_pivotow:
    #    start = time.perf_counter()
    #    wynik2 = quick_sort(dane_deterministyczne.tolist(), typ)
    #    stop = time.perf_counter()
    #
    #    dane_posortowane2.append(wynik2)
    #    czasy_wykonania2.append(stop - start)
    #
    #for nazwa, wynik, czas in zip(dane_p, dane_posortowane2, czasy_wykonania2):
    #    if wynik == dane_deterministyczne:
    #        print(f"Dla pivot = {nazwa}:\nTest na danych posortowanych zaliczony, Czas: {czas:.5f} sekundy\n")
    #    else:
    #        print(f"Dla pivot = {nazwa}:\nTest niezaliczony: Wystąpił błąd w sortowaniu.\n")

    print("\n--- TEST ZADANIA 8 ---")

    from LAB_PA_1_przepisane import bubble_sort, insertion_sort, selection_sort

    import sys
    sys.setrecursionlimit(10000)

    wielkosci = [100, 1000, 2500, 5000]

    def zmierz_czas(algorytm, dane):
        kopia_danych = dane.copy()  # !!!
        start = time.perf_counter()
        algorytm(kopia_danych)
        koniec = time.perf_counter()
        return koniec - start

    for num in wielkosci:
        print(f"\nRozmiar danych: {num}\n")

        #random.seed(2137)
        lista_losowa = [random.randint(1, 10000) for _ in range(num)]
        lista_posortowana = np.arange(1, num + 1).tolist()

        # Słownik z algorytmami do łatwego iterowania
        algorytmy = {
            "Merge Sort": merge_sort,
            "Quick Sort": quick_sort,
            "Bubble Sort": bubble_sort,
            "Selection Sort": selection_sort,
            "Insertion Sort": insertion_sort
        }
        print(f"{'Algorytm':<15} | {'Losowe (s)':<15} | {'Posortowane (s)':<15}")
        print("-" * 55)

        for nazwa, funkcja in algorytmy.items():
            czas_losowe = zmierz_czas(funkcja, lista_losowa)
            czas_posortowane = zmierz_czas(funkcja, lista_posortowana)
            try:
                print(f"{nazwa:<18} | {czas_losowe:<15.5f} | {czas_posortowane:<15.5f}")
            except RecursionError:
                print(f"{nazwa:<18} | {czas_losowe:<15.5f} | BŁĄD REKURENCJI")