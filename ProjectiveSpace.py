from fractions import Fraction
import math
import numpy as np
import matplotlib.pyplot as plt

# Elliptic curve: y^2 = x^3 + 17
a = 0
b = 17


P = (Fraction(-1), Fraction(4))

def add_points(P, Q):
    """Add two points P and Q on y^2 = x^3 + a*x + b."""
    if P is None: return Q
    if Q is None: return P

    x1, y1 = P
    x2, y2 = Q

    # Check for additive inverse
    if x1 == x2 and y1 == -y2:
        return None  # point at infinity

    if P != Q:
        m = (y2 - y1) / (x2 - x1)
    else:
        m = (3 * x1**2 + a) / (2 * y1)

    x3 = m**2 - x1 - x2
    y3 = m * (x1 - x3) - y1
    return (Fraction(x3), Fraction(y3))

def multiply_point(P, n):
    """Compute nP via double-and-add."""
    Q = None
    R = P
    while n > 0:
        if n & 1:
            Q = add_points(Q, R)
        R = add_points(R, R)
        n >>= 1
    return Q

# Compute denominators and logs
denoms = []
ln_denoms = []
points = []

N = 10
for n in range(1, N + 1):
    Pn = multiply_point(P, n)
    if Pn is None:
        break
    x_n, y_n = Pn

    # Compute denominators and logs
    denom = y_n.denominator
    denoms.append(denom)
    ln_denoms.append(math.log(denom))
    points.append(Pn)

    # Print fraction and decimal forms
    print(f"{n}P = ({x_n}, {y_n}) "
          f"≈ ({float(x_n):.6f}, {float(y_n):.6f})")


# Fit quadratic to ln(denom(y_n))
x_vals = np.arange(1, len(ln_denoms) + 1)
coeffs = np.polyfit(x_vals, ln_denoms, 2)
fit = np.polyval(coeffs, x_vals)

# Print results
print(" n | y_n (fraction) | denom(y_n) | ln(denom(y_n))")
print("-" * 60)
for n, (_, y_n), d, l in zip(x_vals, points, denoms, ln_denoms):
    print(f"{n:2d} | {y_n} | {d} | {l:.5f}")

print("\nQuadratic fit coefficients (a, b, c):")
print(coeffs)
print(f"Model: ln(denom(y_n)) ≈ {coeffs[0]:.5f}*n^2 + {coeffs[1]:.5f}*n + {coeffs[2]:.5f}")

# Plot
plt.scatter(x_vals, ln_denoms, label="data")
plt.plot(x_vals, fit, color="red", label="quadratic fit")
plt.xlabel("n")
plt.ylabel("ln(denom(y_n))")
plt.title("Growth of denominators of y_n for y^2 = x^3 + 17")
plt.legend()
plt.show()
