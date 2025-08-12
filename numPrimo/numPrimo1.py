import time

def determinar_numero_primo1(numero):
    """
    Determina si un número es primo usando la misma lógica del código Java original.
    """
    resultado = 0
    for i in range(2, numero):
        if numero % i == 0:
            resultado = 1
    return resultado == 0

if __name__ == "__main__":
    # Solicitar número al usuario
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    # Medir tiempo de ejecución
    inicio = time.time()
    es_primo = determinar_numero_primo1(numero_a_probar)
    fin = time.time()

    # Mostrar resultados
    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
