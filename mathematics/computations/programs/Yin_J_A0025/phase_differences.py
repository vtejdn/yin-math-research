"""Exact adjacent trace differences for one, two and three phases."""

from fractions import Fraction
from math import comb


def cosine_polynomial(degree):
    """Coefficients of cos(2 * degree * arcsin(sqrt(t)))."""
    previous = [1]
    current = [1, -2]
    for _ in range(1, degree):
        successor = [0] * (len(current) + 1)
        for j, entry in enumerate(current):
            successor[j] += 2 * entry
            successor[j + 1] -= 4 * entry
        for j, entry in enumerate(previous):
            successor[j] -= entry
        previous, current = current, successor
    return previous, current


def trace_difference(phases, n):
    before, after = cosine_polynomial(n + 1)
    before.append(0)
    total = Fraction(0)
    for j, (left, right) in enumerate(zip(before, after)):
        moment = Fraction(comb(2 * j, j), 4**j) ** phases
        slot_weight = Fraction(3, 4) + Fraction(1, 4 * 16**j)
        total += (left - right) * moment * slot_weight
    return total


def main():
    checks = [(1, 8), (2, 10), (3, 225)]
    certified = []
    for phases, n in checks:
        difference = trace_difference(phases, n)
        scaled = difference * 10**10
        lower = scaled.numerator // scaled.denominator
        if not (lower < scaled < lower + 1 <= 0):
            raise ArithmeticError((phases, n, difference))
        certified.append((phases, n, lower, lower + 1))
    print("phases n lower upper (strict bounds times 10^10)")
    for record in certified:
        print(*record)


if __name__ == "__main__":
    main()
