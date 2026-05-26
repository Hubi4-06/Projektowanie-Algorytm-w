import time
import math
import random
import matplotlib.pyplot as plt

#Zad_2
def sum_dc(arr):
    if not arr:
        return 0

    if len(arr) == 1:
        return arr[0]

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return sum_dc(left_half) + sum_dc(right_half)

'''
Zad_2
liczby = [1, 2, 3, 4, 5, 6, 7, 8, 9]
Suma: 45
'''

#Zad_3
def FAST_POWER(a, n):
    if n == 0:
        return 1
    if n % 2 == 0:
        t = FAST_POWER(a, n/2)
        return t * t
    else:
        return a * FAST_POWER(a, n-1)

def iter_power(arr):
    wynik = 1
    for x in arr:
        wynik *= x
    return wynik

'''
Wynik:
Czas działania FAST_POWER() dla 100 potęgi: 1.3499986380338669e-05
Czas działania FAST_POWER() dla 1000 potęgi: 6.5998174250125885e-06
Czas działania FAST_POWER() dla 1000000 potęgi: 0.004397499840706587

Analogicznie dla tych samych potęg liczby 2:
Czas działania iter_power(): 2.239970490336418e-05 (100 potęga)
Czas działania iter_power(): 0.00012880004942417145 (1000 potęga)
Czas działania iter_power(): 17.88883929979056 (1000000 potęga)

'''

#Zad_4
def find_lcp_two_strings(s1, s2):

    min_len = min(len(s1), len(s2))
    for i in range(min_len):
        if s1[i] != s2[i]:
            return s1[:i]
    return s1[:min_len]

def longest_common_prefix(strs):

    if not strs:
        return ""

    if len(strs) == 1:
        return strs[0]

    mid = len(strs) // 2
    left_half = strs[:mid]
    right_half = strs[mid:]

    lcp_left = longest_common_prefix(left_half)
    lcp_right = longest_common_prefix(right_half)

    return find_lcp_two_strings(lcp_left, lcp_right)

'''
Zad_4
lista = ["kwiatek", "kwiat", "kwak", "kwidzyn"]
Najdłuższy wspólny prefiks to: 'kw'
'''

#Zad_5
def min_dist_1d(points):
    points.sort()
    return closest_recursive(points)

def closest_recursive(pts):
    n = len(pts)

    if n <= 1:
        return float('inf')

    if n == 2:
        return pts[1] - pts[0]

    mid = n // 2
    left_half = pts[:mid]
    right_half = pts[mid:]

    d_left = closest_recursive(left_half)
    d_right = closest_recursive(right_half)
    d_cross = pts[mid] - pts[mid - 1]

    return min(d_left, d_right, d_cross)

'''
Zad_5
Dla posortowanego wektora wartości: [1, 4, 7, 9, 15, 21]
Najmniejsza odległość to: 2
'''

#Zad_6
def dist(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

def min_d_if_max3(P):
    min_d = float('inf')
    pair = (None, None)
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            d = dist(P[i], P[j])
            if d < min_d:
                min_d = d
                pair = (P[i], P[j])
    return min_d, pair


def closest_pair_recursive(P_sorted_x):
    n = len(P_sorted_x)

    if n <= 3:
        return min_d_if_max3(P_sorted_x)

    mid = n // 2
    P_L = P_sorted_x[:mid]
    P_R = P_sorted_x[mid:]

    mid_x = P_sorted_x[mid][0]

    d_L, pair_L = closest_pair_recursive(P_L)
    d_R, pair_R = closest_pair_recursive(P_R)

    if d_L < d_R:
        delta, best_pair = d_L, pair_L
    else:
        delta, best_pair = d_R, pair_R

    strip = [p for p in P_sorted_x if abs(p[0] - mid_x) < delta]

    strip.sort(key=lambda p: p[1])

    for i in range(len(strip)):
        for j in range(i + 1, min(i + 8, len(strip))):
            d = dist(strip[i], strip[j])
            if d < delta:
                delta = d
                best_pair = (strip[i], strip[j])

    return delta, best_pair

def closest_pair(points):
    points_sorted = sorted(points, key=lambda p: p[0])
    return closest_pair_recursive(points_sorted)

'''
Zad_6

Test dla n = 20:
Minimalna odległość: 3.529720
Czas wykonania: 0.000081 s
Najbliższa para: ((8.449836875304861, 43.148235647521425), (4.920757817792987, 43.08096693822204))
20 punktów : [(39.35942632312742, 48.48146015668491), (18.447731250792167, 91.89594920911105), (28.62567018092973, 12.69949143830874), (70.66292721897732, 69.76330559267572), (73.44782112658584, 45.182830531696894), (95.3008838936852, 23.720781474517516), (61.346394614119994, 39.73727446149476), (64.93865247997098, 39.58107063304804), (30.740253123123196, 78.62959962521441), (15.014835294088302, 88.64006314659), (83.40397939875986, 41.088353995241675), (96.8265440766873, 44.11592374557615), (8.449836875304861, 43.148235647521425), (18.547830513871855, 57.81726100459543), (4.920757817792987, 43.08096693822204), (57.28125904740511, 63.736604258007745), (11.14740822630873, 10.374369725823096), (55.810099741588935, 40.92439117675228), (71.1180904768665, 16.98004986404744), (27.298911661087455, 3.135040663585953)]

Test dla n = 100:
Minimalna odległość: 2.588788
Czas wykonania: 0.000356 s
Najbliższa para: ((95.62136251824353, 29.019745157916056), (93.11296254393496, 29.65986567057928))
'''

#Zad_7
num_rec = 0
def FAST_POWER7(a, n):
    global num_rec
    num_rec += 1

    if n == 0:
        return 1
    if n % 2 == 0:
        t = FAST_POWER7(a, n // 2)
        return t * t
    else:
        return a * FAST_POWER7(a, n - 1)

num_rec_cp = 0
def closest_pair_recursive7(P_sorted_x):
    global num_rec_cp
    num_rec_cp += 1

    n = len(P_sorted_x)

    if n <= 3:
        return min_d_if_max3(P_sorted_x)

    mid = n // 2
    P_L = P_sorted_x[:mid]
    P_R = P_sorted_x[mid:]

    mid_x = P_sorted_x[mid][0]

    d_L, pair_L = closest_pair_recursive7(P_L)
    d_R, pair_R = closest_pair_recursive7(P_R)

    if d_L < d_R:
        delta, best_pair = d_L, pair_L
    else:
        delta, best_pair = d_R, pair_R

    strip = [p for p in P_sorted_x if abs(p[0] - mid_x) < delta]

    strip.sort(key=lambda p: p[1])

    for i in range(len(strip)):
        for j in range(i + 1, min(i + 8, len(strip))):
            d = dist(strip[i], strip[j])
            if d < delta:
                delta = d
                best_pair = (strip[i], strip[j])

    return delta, best_pair

def closest_pair7(points):
    points_sorted = sorted(points, key=lambda p: p[0])
    return closest_pair_recursive7(points_sorted)

'''
Zad_7 FAST_POWER
Liczba rekursji dla 100 potęgi: 10
Liczba rekursji dla 1000 potęgi: 16
Liczba rekursji dla 1000000 potęgi: 27

Zad_7 closest_pair_recursive7
Dla działania closest_pair (10 punktów) liczba rekurencji wynosi - 7
Dla działania closest_pair (100 punktów) liczba rekurencji wynosi - 71
Dla działania closest_pair (1000 punktów) liczba rekurencji wynosi - 975

Wynik zadania pokazuje, że istnieje zależność - im większy rozmiar danych tym więcej czasu algorytm potrzebuje do działania.
Faktem jest też to, że wersje rekurencyjne algorytmów działają o wiele szybciej dla dużych danych, aniżeli iteracyjne wersje. 

Algorytm Fast Power wykazuje logarytmiczną zależność liczby wywołań od rozmiaru danych (n). Oznacza to, że gdy n rośnie
1000-krotnie, liczba rekurencji rośnie tylko o ok. 10. Dla n = 1 000 000 zwykła pętla wykonałaby milion mnożeń, natomiast 
algorytm rekurencyjny osiąga wynik w 27 krokach.
'''

if __name__ == '__main__':

    #Zad2
    print('Zad_2')
    liczby = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"Suma: {sum_dc(liczby)}\n")

    #Zad3
    print('Zad_3')
    n = [100, 1000, 1000000]
    for num in n:
        start = time.perf_counter()
        fast_power = FAST_POWER(2, num)
        czas = time.perf_counter() - start
        print(f'Czas działania FAST_POWER() dla {num} potęgi: {czas}')
    print()

    # n = [[2]*100, [2]*1000, [2]*1000000]
    # for arr in n:
    #     start = time.perf_counter()
    #     power = iter_power(arr)
    #     czas = time.perf_counter() - start
    #     print(f'Czas działania iter_power(): {czas}')

    #Zad_4
    print('\nZad_4')
    lista = ["kwiatek", "kwiat", "kwak", "kwidzyn"]
    wynik = longest_common_prefix(lista)
    print(f"Najdłuższy wspólny prefiks to: '{wynik}'")

    #Zad_5
    print('\nZad_5')
    punkty = [15, 1, 9, 21, 4, 7]
    wynik = min_dist_1d(punkty)
    print(f'Dla posortowanego wektora wartości: {punkty}')
    print(f"Najmniejsza odległość to: {wynik}")

    #Zad_6
    print('\nZad_6')
    def run_6(n):
        points = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n)]

        start_time = time.perf_counter()
        min_d, pair = closest_pair_recursive(points)
        end_time = time.perf_counter()

        duration = end_time - start_time
        print(f"\nTest dla n = {n}:")
        print(f"Minimalna odległość: {min_d:.6f}")
        print(f"Czas wykonania: {duration:.6f} s")
        print(f"Najbliższa para: {pair}")

        return points, min_d, pair

    points_n20, min_d_n20, pair_n20 = run_6(20)
    print(f'20 punktów : {points_n20}')
    run_6(100)

    #Wykres
    plt.figure(figsize=(8, 8))
    x_coords, y_coords = zip(*points_n20)
    plt.scatter(x_coords, y_coords, color='blue', s=20, label='Punkty')

    px, py = zip(*pair_n20)
    plt.scatter(px, py, color='red', s=50, label='Najbliższa para')
    plt.plot(px, py, color='red', linestyle='--')

    plt.title(f"Najbliższa para punktów (n=100, d={min_d_n20:.4f})")
    plt.legend()
    plt.grid(True)
    plt.show()

    #Zad_7
    print('\nZad_7 FAST_POWER')
    n = [100, 1000, 1000000]
    for num in n:
        num_rec = 0
        start = time.perf_counter()
        fast_power7 = FAST_POWER7(2, num)
        czas = time.perf_counter() - start
        print(f'Liczba rekursji dla {num} potęgi: {num_rec}')

    print('\nZad_7 closest_pair_recursive7')
    n = [10, 100, 1000]
    for num in n:
        points = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(num)]
        num_rec_cp = 0
        closest_pair7(points)
        print(f'Dla działania closest_pair ({num} punktów) liczba rekurencji wynosi - {num_rec_cp}')