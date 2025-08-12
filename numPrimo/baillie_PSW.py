import time
import math

# --- Miller-Rabin (una iteración base 2) ---
def miller_rabin_base2(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    # Descomponer n - 1 = 2^r * d
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    x = pow(2, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(r - 1):
        x = pow(x, 2, n)
        if x == n - 1:
            return True
    return False

# --- Prueba de Lucas ---
def is_square(n):
    root = int(math.isqrt(n))
    return root * root == n

def lucas_test(n):
    if is_square(n):
        return False

    # Encontrar parámetros para Lucas
    for D in range(5, 100000, 2):
        if D % 5 == 0:
            continue
        if pow(D, (n - 1) // 2, n) == n - 1:
            break
        if pow(D, (n - 1) // 2, n) == 1:
            return False

    P = 1
    Q = (1 - D) // 4
    U, V = 0, 2
    for bit in bin(n + 1)[3:]:
        U, V = (U * V) % n, (V * V - 2) % n
        if bit == '1':
            U, V = (P * U + V) % n, (D * U + P * V) % n
    return U == 0

# --- Baillie–PSW ---
def baillie_psw(n):
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    if n in small_primes:
        return True
    if any(n % p == 0 for p in small_primes):
        return False

    return miller_rabin_base2(n) and lucas_test(n)

if __name__ == "__main__":
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    inicio = time.time()
    es_primo = baillie_psw(numero_a_probar)
    fin = time.time()

    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
