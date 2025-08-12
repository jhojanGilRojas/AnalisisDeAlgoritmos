import time
import math

def determinar_numero_primo4(numero):
    """
    Determina si un número es primo usando:
    - Revisión hasta la raíz cuadrada del número (método más eficiente).
    """
    for i in range(2, int(math.sqrt(numero)) + 1):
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
    es_primo = determinar_numero_primo4(numero_a_probar)
    fin = time.time()

    # Mostrar resultados
    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
