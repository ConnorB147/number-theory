# Number Theory

Short Python experiments in number theory: primitive roots, Gauss sums, elliptic curves over finite
fields, modular forms, and heights of rational points. Each script checks a theorem or conjecture
numerically and prints or plots the result.

![Error terms of two elliptic curves against the Hasse bound](images/hasse_bound.png)

## Scripts

| Script | What it does |
| --- | --- |
| [`artin_primitive_roots.py`](artin_primitive_roots.py) | For each a from 1 to 20, finds the share of primes below 10⁶ that have a as a primitive root |
| [`gauss_sums.py`](gauss_sums.py) | Computes the quadratic Gauss sum for every prime below 100 |
| [`elliptic_curve_points.py`](elliptic_curve_points.py) | Counts the points on y² = x³ + 1 and y² = x³ − x over 𝔽ₚ for primes below 10,000 |
| [`hasse_bound.py`](hasse_bound.py) | Plots how far each point count is from p + 1, against the Hasse bound ±2√p |
| [`eta_products.py`](eta_products.py) | Expands two eta products as power series in q, up to q¹⁰⁰ |
| [`height_growth.py`](height_growth.py) | Computes the multiples nP of P = (−1, 4) on y² = x³ + 17 and fits how fast their denominators grow |

## Running

Requires Python 3.10 or later.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows; on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python hasse_bound.py
```

Most scripts finish in a few seconds. `artin_primitive_roots.py` takes about 10 seconds and
`eta_products.py` about 20.

## Results

### Artin's primitive root conjecture

Artin conjectured that any integer a other than −1 that is not a perfect square is a primitive root
modulo infinitely many primes. He also predicted how often this happens: for most a, the share of
primes is Artin's constant, C ≈ 0.3740. Results for the 78,498 primes below one million:

| a | Share of primes | Why |
| --- | --- | --- |
| 2, 3, 6, 7, 10, … | 0.373 – 0.377 | Close to C |
| 4, 9, 16 | 0 | A perfect square is never a primitive root mod an odd prime |
| 8 | 0.2245 | A cube: the prediction is (3/5)·C ≈ 0.2244 |
| 5, 20 | 0.3935 | The square-free part is 5, which is 1 mod 4: the prediction is (1 + 1/19)·C ≈ 0.3936 |

### Gauss sums

For an odd prime p, the Gauss sum g(p) = Σ (a/p)·e^(2πia/p) equals √p when p ≡ 1 (mod 4) and
i√p when p ≡ 3 (mod 4). The output matches: g(5) ≈ 2.236 = √5, and g(3) ≈ 1.732i = i√3.

### The Hasse bound and modularity

Hasse's theorem says the number of points on an elliptic curve over 𝔽ₚ is within 2√p of p + 1.
The plot above shows this error for both curves at every prime below 10,000, and every point lies
inside the dashed ±2√p curves.

The line of points at zero is expected. Both curves have complex multiplication, so for half of
all primes the error is exactly 0: p ≡ 2 (mod 3) for y² = x³ + 1, and p ≡ 3 (mod 4) for
y² = x³ − x.

`eta_products.py` expands η(6τ)⁴ = q∏(1 − q⁶ⁿ)⁴ and η(4τ)²η(8τ)² = q∏(1 − q⁴ⁿ)²(1 − q⁸ⁿ)².
For each prime p (where the curve has good reduction), the coefficient of qᵖ equals
p + 1 − #E(𝔽ₚ) for y² = x³ + 1 and y² = x³ − x respectively. This was checked for every such
prime up to 100. It is the modularity theorem at work: these two series are the modular forms
attached to the two curves, of levels 36 and 32. (`hasse_bound.py` plots #E(𝔽ₚ) − (p + 1), the
negative of these coefficients.)

### Heights of rational points

P = (−1, 4) is a rational point on y² = x³ + 17. As n grows, the denominators in nP get large
quickly: the log of the denominator of y(nP) fits 2.18n² − 0.58n − 1.46. This quadratic growth is
what the theory of heights predicts, because the canonical height satisfies ĥ(nP) = n²·ĥ(P).

![Log denominators of nP growing quadratically](images/height_growth.png)
