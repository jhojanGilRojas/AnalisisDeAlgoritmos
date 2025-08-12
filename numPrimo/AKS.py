import time
import math

def is_perfect_power(n):
    """Verifica si n es una potencia perfecta."""
    for b in range(2, int(math.log2(n)) + 1):
        a = int(round(n ** (1 / b)))
        if a ** b == n:
            return True
    return False

def multiplicative_order(n, r):
    """Calcula el orden multiplicativo de n módulo r."""
    if math.gcd(n, r) != 1:
        return 0
    k = 1
    val = n % r
    while val != 1:
        val = (val * n) % r
        k += 1
        if k > r:
            return 0
    return k

def aks(n):
    if n < 2:
        return False
    if is_perfect_power(n):
        return False

    # Paso 2: encontrar el menor r tal que el orden multiplicativo de n módulo r > log²(n)
    logn2 = math.log2(n) ** 2
    r = 2
    while True:
        if math.gcd(n, r) == 1 and multiplicative_order(n, r) > logn2:
            break
        r += 1

    # Paso 3: si 1 < a < r y a divide a n, entonces compuesto
    for a in range(2, min(r, n)):
        if math.gcd(a, n) > 1 and a < n:
            return False

    # Paso 4: si n ≤ r, primo
    if n <= r:
        return True

    # Paso 5: comprobar (x + a)^n ≡ x^n + a (mod x^r - 1, n) para a=1..sqrt(phi(r))log(n)
    from sympy import symbols, expand
    x = symbols('x')
    max_a = int(math.sqrt(r) * math.log2(n))
    for a in range(1, max_a + 1):
        left = expand((x + a) ** n, modulus=n)
        right = (x ** n + a) % (x ** r - 1)
        if left % (x ** r - 1) != right % (x ** r - 1):
            return False

    return True

if __name__ == "__main__":
    try:
        numero_a_probar = int(input("Ingrese el número que desea verificar (pequeño para AKS): "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        exit()

    inicio = time.time()
    es_primo = aks(numero_a_probar)
    fin = time.time()

    print(f"El número {numero_a_probar} {'es primo' if es_primo else 'no es primo'}")
    print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
