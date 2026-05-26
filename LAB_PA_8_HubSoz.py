import cmath
import math
import time
import random
import matplotlib.pyplot as plt

#Zad_1
def dft(a):
    N = len(a)
    X = []

    if N < 1:
        return X

    for k in range(N):
        X_k = 0j
        for n in range(N):
            exponent = -2j * cmath.pi * n * k / N
            X_k += a[n] * cmath.exp(exponent)
        X.append(X_k)
    return X

#Zad_2
def cool_tuk_fft(a):
    n = len(a)

    if n <= 1:
        return a

    omega_n = cmath.exp(2j * cmath.pi / n)
    omega = 1 + 0j

    a_0 = cool_tuk_fft(a[0::2])
    a_1 = cool_tuk_fft(a[1::2])

    y = [0j] * n

    half_n = n // 2
    for k in range(half_n - 1):
        y[k] = a_0[k] + omega * a_1[k]
        y[half_n + k] = a_0[k] - omega * a_1[k]
        omega = omega * omega_n
    return y

#Zad_3
def calculate_fft(a, inverse=False):
    n = len(a)
    if n <= 1:
        return a

    # Dla odwrotnej transformaty (IFFT) zmiana znaku w potędze e
    sign = 1 if inverse else -1
    omega_n = cmath.exp(sign * 2j * cmath.pi / n)
    omega = 1 + 0j

    a_0 = calculate_fft(a[0::2], inverse)
    a_1 = calculate_fft(a[1::2], inverse)

    y = [0j] * n
    half_n = n // 2
    for k in range(half_n):
        y[k] = a_0[k] + omega * a_1[k]
        y[half_n + k] = a_0[k] - omega * a_1[k]
        omega *= omega_n
    return y


def ifft(a):
    n = len(a)
    result = calculate_fft(a, inverse=True)
    return [val / n for val in result]

def polymul_naive(A, B):
    len_a, len_b = len(A), len(B)
    result = [0] * (len_a + len_b - 1)

    for i in range(len_a):
        for j in range(len_b):
            result[i + j] += A[i] * B[j]
    return result


def polymul_fft(A, B):
    target_len = len(A) + len(B) - 1
    n = 1
    while n < target_len:
        n *= 2

    A_padded = A + [0] * (n - len(A))
    B_padded = B + [0] * (n - len(B))

    fft_A = calculate_fft(A_padded)
    fft_B = calculate_fft(B_padded)

    fft_result = [a * b for a, b in zip(fft_A, fft_B)]

    result = ifft(fft_result)

    final_result = [round(val.real) for val in result[:target_len]]
    return final_result

#Zad_4

'''
Wnioski:
Wykres wyraźnie pokazuje różnicę w szybkości działania algorytmów fft, fft i szybkiego mnożenia wielomianów.
'''


if __name__ == "__main__":

#Zad_1
    n_values = [128, 512, 2048]
    print("Pomiary czasu wykonania DFT:")
    for n in n_values:
        signal = [random.random() for _ in range(n)]

        start_time = time.perf_counter()
        dft(signal)
        end_time = time.perf_counter()

        measure_time = end_time - start_time
        print(f"Dla n = {n} | czas wykonania = {measure_time} sekundy")

#Zad_2
    print("\nPorównanie DFT i FFT:")
    for n in n_values:
        signal = [random.random() for _ in range(n)]

        # DFT
        start_time_dft = time.perf_counter()
        dft_result = dft(signal)
        time_dft = time.perf_counter() - start_time_dft

        # FFT
        start_time_fft = time.perf_counter()
        fft_result = cool_tuk_fft(signal)
        time_fft = time.perf_counter() - start_time_fft

        print(f"\nDla N = {n}:")
        print(f"Czas DFT: {time_dft:.5f} s")
        print(f"Czas FFT: {time_fft:.5f} s")

#Zad_3
    degrees = [20, 40, 80, 100, 200, 300, 1000, 2000]
    degrees2 = [20, 30, 40, 80, 100, 150, 200, 250, 300, 350, 400, 500, 600, 700, 1000, 2000]
    print("\nPorównanie mnożenia wielomianów: Metoda naiwna i FFT\n")

    fft = []
    naive = []
    fft2 = []
    naive2 = []

    for deg in degrees2:
        poly_size = deg + 1

        A = [random.randint(1, 10) for _ in range(poly_size)]
        B = [random.randint(1, 10) for _ in range(poly_size)]

        start_fft = time.perf_counter()
        res_fft = polymul_fft(A, B)
        time_fft = time.perf_counter() - start_fft
        fft2.append(time_fft)

        start_naive = time.perf_counter()
        res_naive = polymul_naive(A, B)
        time_naive = time.perf_counter() - start_naive
        naive2.append(time_naive)

    for deg in degrees:
        poly_size = deg + 1

        A = [random.randint(1, 10) for _ in range(poly_size)]
        B = [random.randint(1, 10) for _ in range(poly_size)]

        start_naive = time.perf_counter()
        res_naive = polymul_naive(A, B)
        time_naive = time.perf_counter() - start_naive
        naive.append(time_naive)

        start_fft = time.perf_counter()
        res_fft = polymul_fft(A, B)
        time_fft = time.perf_counter() - start_fft
        fft.append(time_fft)

        zgodne = (res_naive == res_fft)

        print(f"Stopień wielomianów: {deg} (ilość współczynników: {poly_size})")
        print(f"Czas metody naiwnej: {time_naive:.5f} s")
        print(f"Czas metody FFT:     {time_fft:.5f} s")
        print(f"Wyniki zgodne:       {'TAK' if zgodne else 'NIE'}\n")

    plt.figure()
    plt.plot(degrees, naive, label="Naiwne mnożenie")
    plt.plot(degrees, fft, label="Mnożenie FFT")
    plt.title('Wykresy czasów działania algorytmów w zależności od wielkości danych wejściowych')
    plt.xlabel('n wartości')
    plt.ylabel('czas')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()

    plt.plot(degrees2, naive2, label ='Naiwne mnożenie')
    plt.plot(degrees2, fft2, label='Mnożenie FFT')
    plt.title('Wykres działania algorytmu fft w zależności od wielkości danych wejściowych')
    plt.xlabel('n wartości')
    plt.ylabel('czas')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()

#Zad_4

    n_values = [64, 128, 256, 512, 1024, 2048]
    dft_time = []
    fft_time = []
    polymul_fft_time = []

    for n in n_values:
        signal = [random.random() for _ in range(n)]

        # DFT
        start_time_dft = time.perf_counter()
        dft_result = dft(signal)
        time_dft = time.perf_counter() - start_time_dft
        dft_time.append(time_dft)

        # FFT
        start_time_fft = time.perf_counter()
        fft_result = cool_tuk_fft(signal)
        time_fft = time.perf_counter() - start_time_fft
        fft_time.append(time_fft)

    for deg in n_values:
        poly_size = deg + 1

        A = [random.randint(1, 10) for _ in range(poly_size)]
        B = [random.randint(1, 10) for _ in range(poly_size)]

        start_fft = time.perf_counter()
        res_fft = polymul_fft(A, B)
        time_fft = time.perf_counter() - start_fft
        polymul_fft_time.append(time_fft)

    plt.figure()
    plt.plot(n_values, dft_time, label="DFT")
    plt.plot(n_values, fft_time, label="FFT")
    plt.plot(n_values, polymul_fft_time, label="Mnożenie FFT")
    plt.title('Wykresy czasów działania algorytmów w zależności od wielkości danych wejściowych')
    plt.xlabel('n wartości')
    plt.ylabel('czas')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()

#Zad_5
    N = 1024
    Fs = 200.0
    T = 1.0 / Fs

    # Oś czasu
    t = [n * T for n in range(N)]

    f1, f2 = 15, 40

    print(f"Sygnał oryginalny składa się z częstotliwości: {f1} Hz oraz {f2} Hz.")
    signal = [5 * math.sin(2 * math.pi * f1 * time) + 2 * math.cos(2 * math.pi * f2 * time) for time in t]

    fft_result5 = calculate_fft(signal)

    freqs = [k * Fs / N for k in range(N // 2)]
    amplitudes = []

    for k in range(N // 2):
        amp = abs(fft_result5[k]) / N
        if k > 0:
            amp *= 2  # *2 (z wyjątkiem składowej stałej k=0) żeby uzyskać fizyczną amplitudę
        amplitudes.append(amp)

    freq_to_remove = float(input("Podaj częstotliwość do wyzerowania: "))

    filtered_fft = fft_result5.copy()
    for k in range(N):
        freq = k * Fs / N
        if freq > Fs / 2:
            freq = Fs - freq

        if abs(freq - freq_to_remove) <= 1.0:
            filtered_fft[k] = 0j

    filtered_amplitudes = []
    for k in range(N // 2):
        ampli = abs(filtered_fft[k]) / N
        if k > 0: ampli *= 2
        filtered_amplitudes.append(ampli)

    reconstructed_complex = ifft(filtered_fft)

    reconstructed = [val.real for val in reconstructed_complex]

    plt.figure(figsize=(10, 12))

    #Sygnał oryginalny
    plt.subplot(4, 1, 1)
    plt.plot(t[:200], signal[:200])
    plt.title('Sygnał oryginalny (fragment)')
    plt.xlabel('Czas [s]')
    plt.ylabel('Amplituda')
    plt.grid(alpha=0.2)

    #Widmo oryginalne
    plt.subplot(4, 1, 2)
    plt.plot(freqs, amplitudes)
    plt.title('Widmo amplitudowe oryginalne')
    plt.xlabel('Częstotliwość [Hz]')
    plt.ylabel('Amplituda')
    plt.xlim(0, 60)  #zakresie do 60 Hz
    plt.grid(alpha=0.2)

    #Widmo po filtracji
    plt.subplot(4, 1, 3)
    plt.plot(freqs, filtered_amplitudes)
    plt.title(f'Widmo po filtracji (wyzerowano {freq_to_remove} Hz)')
    plt.xlabel('Częstotliwość [Hz]')
    plt.ylabel('Amplituda')
    plt.xlim(0, 60)
    plt.grid(alpha=0.2)

    #Sygnał po rekonstrukcji
    plt.subplot(4, 1, 4)
    plt.plot(t[:200], reconstructed[:200], color='orange')
    plt.title('Sygnał po rekonstrukcji (fragment)')
    plt.xlabel('Czas [s]')
    plt.ylabel('Amplituda')
    plt.grid(alpha=0.2)

    plt.tight_layout()
    plt.show()