import time
import random

def lehmann_primality_test(n, k=10):
    """
    Prueba de Lehmann (probabilística).
    n: número a probar (entero >= 2)
    k: número de iteraciones (más iteraciones -> menos probabilidad de error)
    Retorna True si n es "probablemente primo", False si es compuesto.
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    exp = (n - 1) // 2
    for _ in range(k):
        a = random.randrange(2, n - 1)
        r = pow(a, exp, n)
        # Si r no es 1 ni n-1 (es decir, ±1 mod n), entonces compuesto
        if r != 1 and r != n - 1:
            return False
        # si r == 1 o r == n-1 -> iteración inconclusa (probablemente primo para esta base)
    return True

if __name__ == "__main__":
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    # Opcional: pedir k al usuario (si desea ajustar precisión)
    try:
        k_input = input("Número de iteraciones k (enter para usar 10): ").strip()
        k = int(k_input) if k_input != "" else 10
    except ValueError:
        print("k debe ser un entero. Usando k = 10.")
        k = 10

    inicio = time.time()
    es_primo = lehmann_primality_test(numero_a_probar, k=k)
    fin = time.time()

    print(f"El número {numero_a_probar} {'es probablemente primo' if es_primo else 'no es primo'} (k={k})")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
