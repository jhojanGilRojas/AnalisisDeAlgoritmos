import time
import math

def wilson_primality_test(n):
    """
    Prueba de primalidad basada en el teorema de Wilson.
    Es extremadamente lenta para números grandes debido al cálculo de factoriales.
    """
    if n < 2:
        return False
    # (n-1)! % n == n-1  <=> primo
    return math.factorial(n - 1) % n == n - 1

if __name__ == "__main__":
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar (pequeño para Wilson): "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    inicio = time.time()
    es_primo = wilson_primality_test(numero_a_probar)
    fin = time.time()

    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
