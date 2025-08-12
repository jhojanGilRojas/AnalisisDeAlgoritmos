import time

def lucas_lehmer_test(p):
    """
    Prueba de Lucas-Lehmer para verificar si 2^p - 1 es primo.
    Funciona SOLO si p es primo.
    Retorna True si M_p es primo, False si es compuesto.
    """
    if p == 2:
        return True  # 2^2 - 1 = 3 es primo

    M = 2 ** p - 1
    s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % M

    return s == 0

if __name__ == "__main__":
    try:
        p = int(input("Ingrese un número primo p para verificar si 2^p - 1 es primo: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    inicio = time.time()
    resultado = lucas_lehmer_test(p)
    fin = time.time()

    print(f"M_{p} = 2^{p} - 1 {'es primo' if resultado else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
