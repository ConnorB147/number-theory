import math
from math import gcd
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

def prime_factors(n):
    factors = set()
    i = 2
    while i * i <= n:
        while n % i == 0:
            factors.add(i)
            n //= i
        i += 1
    if n > 1:
        factors.add(n)
    return factors

def is_primitive(p, a) -> bool:
    if gcd(a, p) != 1:
        return False
    phi = p - 1
    for q in prime_factors(phi):
        if pow(a, phi // q, p) == 1:
            return False
    return True

def main(limit):
    primes = generate_primes(limit)
    for a in range(1, 21):
        count = 0
        for p in primes:
            if is_primitive(p, a):
                count+=1
        print("a: ",  a, " percentage: ", (count/len(primes)), count,"/",len(primes))
# print("100")
# main(100)
# print("1000")
# main(1000)
print("100000000000")
main(100000000000)