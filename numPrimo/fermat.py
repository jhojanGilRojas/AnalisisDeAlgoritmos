import time
import random

def fermat_primality_test(n, k=5):
    """
    Prueba de primalidad de Fermat.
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
        # Si a^(n-1) % n != 1 entonces no es primo
        if pow(a, n - 1, n) != 1:
            return False
    return True

if __name__ == "__main__":
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    inicio = time.time()
    es_primo = fermat_primality_test(numero_a_probar, k=10)
    fin = time.time()

    print(f"El número {numero_a_probar} {'es probablemente primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
