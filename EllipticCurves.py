import sympy as sp
import matplotlib.pyplot as plt

# Fast Legendre symbol (a|p)
def legendre_symbol(a, p):
    return pow(a, (p - 1) // 2, p)

# Count solutions to y^2 = x^3 + kx + m mod p
def count_points(p, k, m):
    count = 0
    for x in range(p):
        rhs = (x**3 + k*x + m) % p
        ls = legendre_symbol(rhs, p)
        if rhs == 0:
            count += 1  # y = 0
        elif ls == 1:
            count += 2  # two y solutions
        # ls == p-1 (i.e., -1) ⇒ no solutions
    return count + 1  # add the point at infinity

# Get all primes ≤ 10,000
primes = list(sp.primerange(2, 10000))

# Count points for both curves
# counts1 = [count_points(p, 0, 1) for p in primes]   # y^2 = x^3 + 1
counts2 = [count_points(p, -1, 0) for p in primes]  # y^2 = x^3 - x

# Plot results
plt.figure(figsize=(10,6))
# plt.scatter(primes, counts1, color='blue', s=8, label=r'$y^2 = x^3 + 1$')
plt.scatter(primes, counts2, color='red', s=8, label=r'$y^2 = x^3 - x$')
plt.xlabel("Prime p")
plt.ylabel("Number of points mod p")
plt.title("Number of $\mathbb{Z}/p\mathbb{Z}$-points on two elliptic curves")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
