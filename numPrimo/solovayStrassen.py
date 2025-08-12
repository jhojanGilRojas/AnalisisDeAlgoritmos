import time
import random
import math

def jacobi(a, n):
    """
    Calcula el símbolo de Jacobi (a/n).
    """
    if n <= 0 or n % 2 == 0:
        return 0
    a %= n
    result = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0

def solovay_strassen(n, k=5):
    """
    Prueba de primalidad Solovay–Strassen.
    n: número a probar.
    k: número de iteraciones (más iteraciones -> más precisión).
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = jacobi(a, n)
        if x == 0 or pow(a, (n - 1) // 2, n) != (x % n):
            return False
    return True

if __name__ == "__main__":
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    inicio = time.time()
    es_primo = solovay_strassen(numero_a_probar, k=10)
    fin = time.time()

    print(f"El número {numero_a_probar} {'es probablemente primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")

