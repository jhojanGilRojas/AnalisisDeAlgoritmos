import time
import random

def miller_rabin(n, k=5):
    """
    Prueba de primalidad Miller-Rabin.
    n: número a probar.
    k: número de iteraciones (más iteraciones -> más precisión).
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    # Descomponer n - 1 como 2^r * d con d impar
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    # Probar k veces
    for _ in range(k):
        a = random.randrange(2, n - 1)