import time

def determinar_numero_primo5(numero):
    """
    Determina si un número es primo usando:
    - Verificación de número menor que 2.
    - Ciclo que se detiene cuando i * i supera el número.
    """
    if numero < 2:
        return False
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            return False
    return True

if __name__ == "__main__":
    # Solicitar número al usuario
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    # Medir tiempo de ejecución
    inicio = time.time()
    es_primo = determinar_numero_primo5(numero_a_probar)
    fin = time.time()

    # Mostrar resultados
    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
