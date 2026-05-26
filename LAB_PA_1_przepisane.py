import random
import time
import matplotlib.pyplot as plt

l1 = []
for _ in range(1, 20):
    l1.append(random.randint(0, 9))


# Zad_2
def linear_search(data, target):
    for l in range(len(data)):
        if data[l] == target:
            return l
    return -1


x = linear_search(l1, 9)

'''
Wyszukiwanie liniowe działa na zasadzie "przechodzenia" przez każdy element w liście i sprawdzania czy i-ty element 
listy jest dokładnie tym czego szukamy. Czas jego działania rośnie, ponieważ w podstawowym przypadku przechodzimy przez
całą listę, więc czas przeszukiwania będzie rósł wraz z jej długością. Jest to wynikiem sekwencyjnej natury tego algorytmu.
Takie zjawisko nazywa się złożonością liniową - O(n).
'''

# Zad_3
l1.sort()


def linear_search(data, target):
    steps = 0
    for i in range(len(data)):
        steps += 1
        if data[i] == target:
            return i, steps
    return -1, steps


def binary_search_iterative(data, target):
    low = 0
    high = len(data) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if data[mid] == target:
            return mid, steps
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps


target = 9
indeks_lin, steps_lin = linear_search(l1, target)
indeks_bin, steps_bin = binary_search_iterative(l1, target)

'''
Wyszukiwanie binarne działa na zasadzie dzielenia listy względem jej środkowej wartości i szukania jej elementu w
 podzbiorze w którym się znajduje. Właśnie dla tego działa ono wyłącznie dla list, które są uporządkowane rosnąco, bądź
 malejąco. Jak pokazuje wyświetlenie ilości kroków - wyszukiwanie binarne działa szybciej niż liniowe i jest to 
podyktowane tym, że w wyszukiwaniu liniowym trzeba przejść przez całą listę a w binarnym dzielimy ją i patrzymy tylko
na podfragmenty, które nas interesują.
'''

# Zad_4
random.seed(123)
l2 = [random.randint(0, 20) for _ in range(20)]
random.seed(123)
l3 = [random.randint(0, 20) for _ in range(20)]


def bubble_sort(data):
    sorted = data.copy()
    n = len(data)
    steps = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted[j] > sorted[j + 1]:
                sorted[j], sorted[j + 1] = sorted[j + 1], sorted[j]
                steps += 1
    return sorted, steps


def bubble_sort_check(data):
    n = len(data)
    steps = 0
    for i in range(n):
        swap = False
        steps += 1
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swap = True
        if not swap:
            break
    return data, steps


'''
Modyfikacja kończąca algorytm po wykryciu braku zmiany, poprawia efektywność dla sortowania bąbelkowego, działającego 
na liście conajmniej w pewnym stopniu uporządkowanej lub całkowicie posortowanej. Jeśli podczas przejścia przez całą 
listę nie wykonała się żadna zmiana algorytm "zyskuje" informację, że wszystkie elementy są już na właściwych 
miejscach. Zapobiega to sprawdzaniu już posortowanych danych. Zmniejsza się też czas działania wariantu optymistycznego
ze złożoności kwadratowej do liniowej.
'''

# Zad_5
random.seed(12)
rand_data = [random.randint(0, 20) for _ in range(20)]
half_sorted_data = [0, 0, 4, 4, 7, 8, 8, 11, 11, 11, 12, 20, 19, 16, 15, 14, 14, 15, 17, 19]


def insertion_sort(data):
    steps = 0
    li = data.copy()
    n_data = len(data)

    for i in range(1, n_data):
        key = li[i]
        j = i - 1
        while j >= 0 and li[j] > key:
            steps += 1
            li[j + 1] = li[j]
            j -= 1
        li[j + 1] = key
        if j >= 0:
            steps += 1
    return li, steps


'''
Sortowanie przez wstawianie zachowuje się korzystniej dla danych wstępnie uporządkowanych, ponieważ gdy algorytm 
natrafia na posortowaną sekwencję, nie musi przesuwać elementów. Wewnętrzna pętla kończy działanie, a program
przechodzi do sprawdzenia kolejnej liczby. Czas działania algorytmu zbliża się wtedy do złożoności liniowej O(n).
'''


# Zad_6
def selection_sort(data):
    sorted_list = data.copy()
    n = len(data)
    for i in range(n - 1):
        min = i
        for j in range(i + 1, n):
            if sorted_list[j] < sorted_list[min]:
                min = j
        if min != i:
            sorted_list[i], sorted_list[min] = sorted_list[min], sorted_list[i]

    return sorted_list


selection_sort(l2)

'''
Algorytm sortowania przez wybieranie drastycznie zmniejsza liczbę zamian elementów w porównaniu do sortowania 
bąbelkowego. Wynika to z faktu, że algorytm ten najpierw szuka najmniejszej liczby i później wykonuje jedną zamianę 
na koniec przebiegu pętli (lub wcale, gdy dane są posortowane). Sortowanie bąbelkowe natomiast nieustannie zamienia 
między sobą sąsiadujące elementy w trakcie pętli, co jest powodem zwiększenia ilości zmian elementów.
'''

# Zad_7
list_size = 2000
num_sim = 10

bubble_times = []
insertion_times = []
selection_times = []

for num in range(1, num_sim + 1):
    l7 = [random.randint(1, 2000) for _ in range(list_size)]

    bubble_copy = l7.copy()
    insertion_copy = l7.copy()
    selection_copy = l7.copy()

    # --- Sortowanie Bąbelkowe ---
    start_time1 = time.time()
    bubble_sort(bubble_copy)
    bubble_time = time.time() - start_time1
    bubble_times.append(bubble_time)

    # --- Sortowanie przez Wstawianie ---
    start_time2 = time.time()
    insertion_sort(insertion_copy)
    insertion_time = time.time() - start_time2
    insertion_times.append(insertion_time)

    # --- Sortowanie przez Wybieranie ---
    start_time3 = time.time()
    selection_sort(selection_copy)
    selection_time = time.time() - start_time3
    selection_times.append(selection_time)

num_axis = list(range(1, num_sim + 1))

plt.figure(figsize=(10, 6))

# Rysowanie linii dla każdego algorytmu
plt.plot(num_axis, bubble_times, label='Bubble sort', marker='o', color='red')
plt.plot(num_axis, selection_times, label='Selecion sort', marker='s', color='orange')
plt.plot(num_axis, insertion_times, label='Insertion sort', marker='_', color='green')

# Upiększanie wykresu
plt.title(f'Czasy działania algorytmów sortowania dla {num_sim} prób - {list_size} elementów')
plt.xlabel('Numer próby')
plt.ylabel('Czas sortowania (s)')
plt.legend()
plt.grid(True, linestyle='--')

'''
Patrząc na wyniki przykładowego eksperymentu:

bubble sort time: 0.32318[s]
insertion sort time: 0.15682[s]
selection sort time: 0.12515[s]

Widać, że do sortowania listy o rozmiarze 2000 z wartościami losowymi z przedziału [1, 2000], najlepiej sprawdził się 
selection sort (sortowanie przez wybieranie). Choć wszystkie trzy badane algorytmy mają taką samą złożoność czasową 
dla danych losowych O(n^2), sortowanie przez wybieranie wykonuje najmniejszą liczbę zamian wartości w liście, co 
przekłada się na szybszy czas wykonywania algorytmu. Sortowanie przez wstawianie (insertion sort) również bardzo dobrze 
sobie radzi z taką listą. W zależnosci od wylosowanego układu liczb, w niektórych próbach jest ono szybsze niż selection
sort, co można było zaobserwować na wykresach, po uruchomieniu programu zadania nr 7. Widać też, że sortowanie bąbelkowe
 jest najmniej efektywnym rodzajem sortowania z trzech badanych algorytmów, ponieważ wykonuje najwięcej kosztownych 
operacji zamiany sąsiadujących elementów.
'''

if __name__ == '__main__':
    # Zad_2
    print('Zad_2')
    print(l1)
    print(x)

    # Zad_3
    print('\nZad_3')
    print(l1)
    print(f"linear: Indeks {indeks_lin}\n steps: {steps_lin}")
    print(f"binary: Indeks {indeks_bin}\n steps: {steps_bin}")

    # Zad_4
    print('\nZad_4')
    print('bubble sort normal:', bubble_sort(l2))
    print('bubble sort with check:', bubble_sort_check(l3))

    # Zad_5
    print('\nZad_5')
    print('insertion sort on random data:', insertion_sort(rand_data))
    print('insertion sort on half sorted data:', insertion_sort(half_sorted_data))

    # Zad_6
    print('\nZad_6')

    # Zad_7
    print('\nZad_7')
    print(f'bubble sort time (last list): {bubble_time:.5f}[s]')
    print(f'insertion sort time (last list): {insertion_time:.5f}[s]')
    print(f'selection sort time (last list): {selection_time:.5f}[s]')

    plt.show()