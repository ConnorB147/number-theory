import math
import cmath
def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_primes(limit):
    primes = []
    for i in range(0, limit):
        if(is_prime(i)):
            primes.append(i)

    return primes

def legendre_symbol(a: int, p: int):
    a = a % p
    if a == 0:
        return 0
    result = pow(a, (p - 1) // 2, p)
    
    if result == p - 1:
        return -1
    return result


def gauss_sum(p):
    total = 0
    for i in range(1, p):
        total += legendre_symbol(i, p) * cmath.exp(2j * math.pi * i / p)
    # Round off floating-point noise
    if abs(total.imag) < 1e-10:
        total = total.real  # drop tiny imaginary part
    print(f"p = {p}, Gauss sum ≈ {total}")

primes = generate_primes(100)

for p in primes:
    gauss_sum(p)