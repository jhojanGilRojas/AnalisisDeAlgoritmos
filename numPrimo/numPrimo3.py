import time

def determinar_numero_primo3(numero):
    """
    Determina si un número es primo usando:
    - Revisión hasta numero / 2
    - 'break' para detenerse si encuentra un divisor
    """
    i = 2
    for i in range(2, numero // 2 + 1):
        if numero % i == 0:
            break
    if numero // 2 < i:
        return True
    else:
        return False

if __name__ == "__main__":
    # Solicitar número al usuario
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    # Medir tiempo de ejecución
    inicio = time.time()
    es_primo = determinar_numero_primo3(numero_a_probar)
    fin = time.time()

    # Mostrar resultados
    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
