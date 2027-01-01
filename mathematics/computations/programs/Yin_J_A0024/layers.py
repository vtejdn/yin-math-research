"""Exact low coefficients in the two divisibility tests of C2940.

Run with Python 3.9 or later. This checks only primes of order greater
than one from the finite table in C2301. The input is q = -8.
"""
from math import comb, prod

Q = -8
PRIMES = (19, 43, 73, 89, 113, 127, 139, 163, 193, 233, 251, 283)


def scaled_moments(p, r):
    """Return p**(n//r) M_n mod p for 0 <= n <= 3r < p."""
    values = [1]
    for n in range(1, 3 * r + 1):
        start = ((n - 1) // r) * r
        power = Q**n
        divisor = 1 - power
        if n % r == 0:
            divisor, remainder = divmod(divisor, p)
            if remainder:
                raise ArithmeticError("not a multiple of the modulus")
        rhs = sum(
            ((-1)**(n - j) * power * comb(n, j) - comb(2 * n, 2 * j))
            * values[j]
            for j in range(start, n)
        )
        values.append(rhs * pow(divisor, -1, p) % p)
    return values


def quotient(p, numerator, denominator):
    """Initial power series coefficients by multiplication back."""
    inverse = pow(denominator[0], -1, p)
    result = []
    for i, coefficient in enumerate(numerator):
        known = sum(result[j] * denominator[i - j] for j in range(i))
        result.append((coefficient - known) * inverse % p)
    return result


def row(p):
    r = next(n for n in range(1, p) if pow(Q, n, p) == 1)
    if r < 2 or 4 * r > p - 1 or pow(Q, r, p * p) == 1:
        raise ArithmeticError("unexpected order or valuation")
    u = scaled_moments(p, r)
    b = [u[i * r] for i in (1, 2, 3)]
    f = quotient(p, [u[1], u[r + 1]], [b[0], 2 * b[1]])
    g = quotient(
        p,
        [u[i * r + 1] * pow(i * r + 1, -1, p) for i in range(3)],
        [a * pow(r, -1, p) for a in b],
    )
    return (p, r, *b, f[1], g[2])


def main():
    rows = [row(p) for p in PRIMES]
    print("p r b1 b2 b3 F1 G2")
    for record in rows:
        print(*record)
    print("product", prod(PRIMES))


if __name__ == "__main__":
    main()
