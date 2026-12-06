import sympy as sp
import matplotlib.pyplot as plt

# Fast Legendre symbol
def legendre_symbol(a, p):
    return pow(a, (p - 1) // 2, p)

# Count projective points on y^2 = x^3 + kx + m over F_p
def count_points(p, k, m):
    count = 0
    for x in range(p):
        rhs = (x**3 + k*x + m) % p
        if rhs == 0:
            count += 1  # y = 0 is one solution
        else:
            ls = legendre_symbol(rhs, p)
            if ls == 1:
                count += 2  # two y-values
    return count + 1  # +1 for point at infinity

# All primes ≤ 10,000
primes = list(sp.primerange(2, 10000))

# Compute total number of points and error terms
points_1 = [count_points(p, 0, 1) for p in primes]   # y^2 = x^3 + 1
points_2 = [count_points(p, -1, 0) for p in primes]  # y^2 = x^3 - x

# Compute a_p = N_p - (p + 1)
a_p_1 = [N - (p + 1) for N, p in zip(points_1, primes)]
a_p_2 = [N - (p + 1) for N, p in zip(points_2, primes)]

# Plot the error terms
plt.figure(figsize=(10,6))
plt.scatter(primes, a_p_1, s=8, color='blue', label=r'$y^2 = x^3 + 1$')
plt.scatter(primes, a_p_2, s=8, color='red', label=r'$y^2 = x^3 - x$')

# Plot the Hasse bound lines: ±2√p
import numpy as np
sqrtp = [2 * (p**0.5) for p in primes]
plt.plot(primes, sqrtp, color='gray', linewidth=1, linestyle='--', label=r'$2\sqrt{p}$')
plt.plot(primes, [-s for s in sqrtp], color='gray', linewidth=1, linestyle='--', label=r'$-2\sqrt{p}$')

plt.xlabel("Prime p")
plt.ylabel("a_p = #E(F_p) - (p + 1)")
plt.title("Error Terms a_p for Two Elliptic Curves Mod p")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
