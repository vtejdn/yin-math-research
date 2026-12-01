"""Certify the transverse imaginary derivative of the limiting pulse at i."""

from fractions import Fraction
from itertools import combinations, permutations
from math import comb

from verify import pencil, witness


def imag_determinant(values):
    size = len(values)
    result = 0
    for cols in permutations(range(size)):
        re, im = 1, 0
        for row, col in enumerate(cols):
            x, y = values[row][col]
            re, im = re*x - im*y, re*y + im*x
        inversions = sum(a > b for i, a in enumerate(cols) for b in cols[i + 1:])
        result += (-1)**inversions * im
    return result


def derivative_coefficients():
    raw, _ = witness()
    scale = 10**12
    _, colors = pencil()
    # Each nonzero row of an affine color selects one row of the vacuum matrix.
    def sources(color):
        return {i: row[:6].index(1) for i, row in enumerate(color[:6]) if 1 in row[:6]}

    xs, ys = (sources(a) for a in colors[:2])
    coefficients = []
    for k in range(4):
        value = 0
        for xset in combinations(xs, k):
            for yrow, source in ys.items():
                if yrow in xset:
                    continue
                rows = {i: xs[i] for i in xset}
                rows[yrow] = source
                cols = sorted(rows)
                minor = [
                    [(raw[rows[i]][j], raw[6 + rows[i]][j]) for j in cols]
                    for i in cols
                ]
                value += imag_determinant(minor)
        coefficients.append(Fraction(value, scale**(k + 1)))
    return coefficients


def main():
    coefficients = derivative_coefficients()
    lo, hi = Fraction(-172, 100), Fraction(-168, 100)
    center = (lo + hi) / 2
    radius = (hi - lo) / 2
    # Interval bounds after translating the cubic to the middle of the root enclosure.
    shifted = [sum(comb(k, j) * a * center**(k-j)
                   for k, a in enumerate(coefficients) if k >= j) for j in range(4)]
    variation = sum(abs(a) * radius**j for j, a in enumerate(shifted) if j)
    eps = Fraction(2, 100000)
    error = sum(3 * comb(3, k) * (k + 1) * (2 + eps)**k * eps * abs(lo)**k
                for k in range(4))
    assert error < Fraction(18, 1000)
    assert shifted[0] - variation - error > Fraction(3, 10)
    assert shifted[0] + variation + error < Fraction(38, 100)
    # Derivative of the real cubic at every possible real zero.
    assert (567 + 2*263*lo + 3*160*hi**2) / 1000 > Fraction(1)
    assert (568 + 2*261*hi + 3*162*lo**2) / 1000 < Fraction(6, 5)
    print("Imaginary derivative in (0.30, 0.38) throughout the real root enclosure.")
    print("Real derivative in (1, 1.2). The implicit root has imaginary slope below -1/4.")


if __name__ == "__main__":
    main()
