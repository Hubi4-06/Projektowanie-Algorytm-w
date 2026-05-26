import matplotlib.pyplot as plt
import math

def nwd_euklides(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def czynniki_pierwsze(n):
    if n <= 1:
        return []

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return czynniki_pierwsze(i) + czynniki_pierwsze(n // i)

    return [n]

#Zad_1
def euler_phi(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1

    czynniki = set(czynniki_pierwsze(n))

    phi = n
    for p in czynniki:
        # phi = phi * (1 - 1/p)
        # na liczbach całkowitych, aby uniknąć błędów float:
        phi = phi // p * (p - 1)

    return phi

#Zad_2
def czy_pierwsza(n):

    if n <= 1:
        return False
    if n <= 3:
        return True

    if n % 2 == 0:
        return False

    for i in range(3, int(n ** 0.5 ) + 1, 2):
        if n % i == 0:
            return False
    return True


def znajdz_nastepna_pierwsza(start):

    obecna = start + 1
    while not czy_pierwsza(obecna):
        obecna += 1
    return obecna

#Zad_3
def diffie_hellman_symulacja():
    # "duża" liczba pierwsza
    #1000000000000066600000000000001, 2
    p = 997

    g = 7
    print(f"Parametry publiczne: p = {p}, g = {g}\n")

    # Użytkownik A
    print("Losowanie kluczy prywatnych i obliczanie publicznych")
    a = 153 #Tajny klucz A
    A = pow(g, a, p) #A = g^a mod p
    print(f"A wybiera tajne 'a' = {a}")
    print(f"A wysyła publiczne 'A' = {A}")

    # Użytkownik B
    b = 89 #Tajny klucz B
    B = pow(g, b, p) #B = g^b mod p
    print(f"B wybiera tajne 'b' = {b}")
    print(f"B wysyła publiczne 'B' = {B}\n")

    print("Wymiana wartości przez niezabezpieczony kanał")
    print(f"(A otrzymuje B={B}, B otrzymuje A={A})\n")

    print("Obliczanie wspólnego klucza symetrycznego")
    klucz_A = pow(B, a, p)  # klucz_A = B^a mod p
    klucz_B = pow(A, b, p)  # klucz_B = A^b mod p

    print(f"A wylicza wspólny klucz: {klucz_A}")
    print(f"B wylicza wspólny klucz:    {klucz_B}")

    if klucz_A == klucz_B:
        print("\nObie strony wyliczyły identyczny klucz")
        return klucz_A
    else:
        print("\nKlucze są różne")
        return None


def proste_szyfrowanie_xor(wiadomosc, klucz):

    zaszyfrowana = "".join(chr(ord(znak) ^ klucz) for znak in wiadomosc)
    return zaszyfrowana

# Zad_4
def RSA_symulacja():

    p = 61
    q = 53
    print(f"Wybrane liczby pierwsze: p = {p}, q = {q}")

    n = p * q
    print(f"Moduł n (p * q) = {n}")

    phi_n = (p - 1) * (q - 1)
    print(f"Wartość funkcji Eulera phi(n) = {phi_n}")

    # klucz publiczny e musi być względnie pierwszy z phi_n
    e = 17

    print(f'Sprawdzenie, czy "e" spełnia warunek - NWD(e,phi):{nwd_euklides(e,phi_n)}')

    if math.gcd(e, phi_n) != 1:
        raise ValueError("Liczba 'e' musi być względnie pierwsza z phi(n)")
    print(f"Wybrany publiczny wykładnik e = {e}")

    # Klucz prywatny d
    # Szukamy takiej liczby d, aby (d * e) mod phi_n == 1
    # W Pythonie 3.8+ można to łatwo obliczyć za pomocą pow(e, -1, phi_n)
    d = pow(e, -1, phi_n)
    print(f"Wyliczony prywatny wykładnik d = {d}")

    print("\nPodsumowanie wygenerowanych kluczy")
    print(f"Klucz publiczny B: (e={e}, n={n})")
    print(f"Klucz prywatny B: (d={d}, n={n})\n")

    print("Szyfrowanie wiadomości (Nadawca - A)")

    # Wiadomość m musi być liczbą całkowitą mniejszą od n
    # Niech 65 oznacza np. literę 'A' w kodzie ASCII
    m = 65
    print(f"A chce wysłać do B tajną wiadomość: m = {m}")

    # Szyfrowanie wzorem: c = m^e mod n
    c = pow(m, e, n)
    print(f"A szyfruje kluczem publicznym B: c = {m}^{e} mod {n}")
    print(f"A wysyła w świat szyfrogram: c = {c}\n")

    print("Deszyfrowanie wiadomości (Odbiorca - B)")

    # Deszyfrowanie wzorem: m = c^d mod n
    # Ponieważ (m^e)^d mod n = m^(e*d) mod n = m^1 mod n = m
    m_odszyfrowane = pow(c, d, n)
    print(f"B używa swojego klucza prywatnego do deszyfrowania: m = {c}^{d} mod {n}")
    print(f"Odszyfrowana wiadomość: m = {m_odszyfrowane}")

    if m == m_odszyfrowane:
        print("\nWiadomość powróciła do oryginalnej postaci")
    else:
        print("\nBŁĄD")

"""
Analiza i porównanie: RSA/Diffie-Hellman

RSA przesyła zaszyfrowany klucz symetryczny od jednej strony do drugiej przy użyciu asymetrycznej pary kluczy 
(przesyłanie klucza), podczas gdy protokół Diffie-Hellman pozwala na obustronne i niezależne wyliczenie tego samego 
wyniku na podstawie wymiany wartości publicznych i wyliczenie wartości (uzgadnianie klucza). 

Oba algorytmy działają na bazie potęgowania modularnego oraz liczb pierwszych. W RSA używane są do problemu faktoryzacji "n", 
a w Diffie-Hellmanie tworzą grupę cykliczną, w której problem logarytmu dyskretnego jest nierozwiązywalny. 
Głównym ograniczeniem implementacji jest użycie małych liczb co sprawia, że są proste do złamania bruteforce'm. 
Aby zapewnić bezpieczeństwo kryptograficzne z kluczami o długości 2048 bitów, potrzebne by było zaimplementowanie 
testów pierwszości np. Millera-Rabina, ponieważ naiwne metody poszukiwania dzielników ekstremalnie wydłużyłyby czas obliczeń.
"""

if __name__ == '__main__':
    #Zad_1
    print("\nZad_1")
    test_values = [10, 12, 21, 35, 100, 6942067]

    print("Wyniki dla wybranych wartości")
    for val in test_values:
        phi_val= euler_phi(val)
        prime_factors = czynniki_pierwsze(val)
        print(f"n = {val} | Czynniki pierwsze: {prime_factors} | phi({val}) = {phi_val}")

    print("\nAnaliza rosnącego przedziału (n od 1 do 30)")
    print(f"{'n':<4} | {'phi(n)':<4} |")
    print("-" * 13)
    for i in range(1, 31):
        phi_val= euler_phi(i)
        print(f"{i:<4} | {phi_val:<4} |")

    x = [i for i in range(1,31)]
    y = []
    for i in range(1, 31):
        phi_val= euler_phi(i)
        y.append(phi_val)

    plt.bar(x, y, color='orange')
    plt.title("Wartość funkcji φ(n) dla liczb od 1 do 30")
    plt.xlabel("n")
    plt.ylabel("Czynniki pierwsze")
    plt.grid()
    plt.show()

    #Zad_2
    print("\nZad_2")
    wartosci_startowe = [100, 500, 1000]

    for val in wartosci_startowe:
        nast = znajdz_nastepna_pierwsza(val)
        print(f"Pierwsza liczba pierwsza większa od {val:<4} to {nast}")

    #Zad_3
    print("\nZad_3")
    wspolny_klucz = diffie_hellman_symulacja()

    print("\nUżycie klucza do szyfrowania")
    wiadomosc = "Tajne/przez_poufne"
    print(f"Oryginalna wiadomość: {wiadomosc}")

    # Szyfrowanie A
    szyfrogram = proste_szyfrowanie_xor(wiadomosc, wspolny_klucz)
    print(f"Zaszyfrowana postać (przesyłana siecią): {szyfrogram}")

    # Deszyfrowanie B
    odszyfrowana = proste_szyfrowanie_xor(szyfrogram, wspolny_klucz)
    print(f"Wiadomość odszyfrowana przez Boba: {odszyfrowana}")

    #Zad_4
    print('\nZad_4')
    RSA_symulacja()