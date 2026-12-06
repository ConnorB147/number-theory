import sympy as sp

# Define the variable and maximum power
q = sp.Symbol('q')
max_deg = 100

# 1) q * ∏ (1 - q^(6n))^4
expr1 = q
for n in range(1, max_deg + 1):
    expr1 *= (1 - q**(6*n))**4
    expr1 = sp.series(expr1, q, 0, max_deg+1).removeO()  # truncate to degree 100 each time

# 2) q * ∏ (1 - q^(4n))^2 (1 - q^(8n))^2
expr2 = q
for n in range(1, max_deg + 1):
    expr2 *= (1 - q**(4*n))**2 * (1 - q**(8*n))**2
    expr2 = sp.series(expr2, q, 0, max_deg+1).removeO()

# Print the results nicely
print("=== Expansion 1: q * Π(1 - q^(6n))^4 ===")
print(sp.expand(expr1))

print("\n=== Expansion 2: q * Π(1 - q^(4n))^2 (1 - q^(8n))^2 ===")
print(sp.expand(expr2))
