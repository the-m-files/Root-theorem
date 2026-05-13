from fractions import Fraction
from math import isqrt

# Find all factors of a number
def factors(n):
    n = abs(n)
    result = set()

    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            result.add(i)
            result.add(n // i)

    return result


# Evaluate polynomial at x
def evaluate(coeffs, x):
    total = 0

    degree = len(coeffs) - 1

    for i, coeff in enumerate(coeffs):
        power = degree - i
        total += coeff * (x ** power)

    return total


# Rational Root Theorem solver
def rational_roots(coeffs):
    leading = coeffs[0]
    constant = coeffs[-1]

    p_factors = factors(constant)
    q_factors = factors(leading)

    candidates = set()

    # Generate ±p/q
    for p in p_factors:
        for q in q_factors:
            frac = Fraction(p, q)

            candidates.add(frac)
            candidates.add(-frac)

    roots = []

    # Test each candidate
    for root in candidates:
        if evaluate(coeffs, root) == 0:
            roots.append(root)

    return sorted(roots)


# USER INPUT
print("Enter coefficients separated by spaces.")
print("Example: 2 -3 -8 12")

user_input = input("Coefficients: ")

coeffs = list(map(int, user_input.split()))

roots = rational_roots(coeffs)

print("\nPossible rational roots that work:")

if roots:
    for r in roots:
        print(r)
else:
    print("No rational roots found.")
