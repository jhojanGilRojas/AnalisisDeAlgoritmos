import time

def determinar_numero_primo2(numero):
    """
    Determina si un número es primo usando la lógica optimizada:
    - Se detiene si encuentra un divisor.
    - Solo recorre hasta numero / 2.
    """
    centi = True
    i = 2
    while i <= numero // 2 and centi:
        if numero % i == 0:
            centi = False
        i += 1
    return centi

if __name__ == "__main__":
    # Solicitar número al usuario
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    # Medir tiempo de ejecución
    inicio = time.time()
    es_primo = determinar_numero_primo2(numero_a_probar)
    fin = time.time()

    # Mostrar resultados
    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
