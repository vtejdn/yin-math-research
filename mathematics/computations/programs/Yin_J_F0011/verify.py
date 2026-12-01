"""Verify the finite rational witness for the free single-edge cubic."""

from fractions import Fraction


def zero(n):
    return [[0] * n for _ in range(n)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def product(a, b):
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in a]


def combine(a, b, left=1, right=1):
    return [[left * x + right * y for x, y in zip(row, other)]
            for row, other in zip(a, b)]


def real_form(real, imag):
    top = [r + [-x for x in s] for r, s in zip(real, imag)]
    bottom = [s + r for r, s in zip(real, imag)]
    return top + bottom


def squared_hs(a):
    return sum(x * x for row in a for x in row)


def max_row_sum(a):
    return max(sum(abs(x) for x in row) for row in a)


def lower_gershgorin(a):
    assert a == [list(row) for row in zip(*a)]
    return min(2 * row[i] - sum(abs(x) for x in row) for i, row in enumerate(a))


def pencil():
    real, imag = zero(6), zero(6)
    real[0][1], imag[1][0], real[1][1] = 1, 1, 2
    for i, j in [(2, 3), (4, 5)]:
        real[i][j] = real[j][i] = -1
    colors = [zero(6) for _ in range(3)]
    x, y, z = colors
    x[0][2] = x[2][0] = x[1][1] = 1
    y[0][3] = y[3][0] = y[5][5] = 1
    z[0][4] = z[4][0] = 1
    return real_form(real, imag), [real_form(a, zero(6)) for a in colors]


def witness():
    real, imag = zero(6), zero(6)
    imag[0][0], imag[0][1] = 565336856564, -354731778440
    real[0][2] = real[2][0] = 62445784097
    imag[0][3] = imag[3][0] = 55228828062
    real[1][0], real[1][1] = 354731778440, 442484089599
    imag[1][2], real[2][1] = 61888715304, 61888715304
    real[1][3], imag[3][1] = -144126700317, 144126700317
    imag[2][2], imag[3][3] = 436875867691, 385749546966
    real[2][3] = real[3][2] = -778871340248
    imag[4][4], imag[5][5] = 359097235035, 450567311348
    real[4][5] = real[5][4] = -796989097945
    t_real, t_imag = zero(6), zero(6)
    for i, value in enumerate([269, 69, 111, 111, 111, 113]):
        t_real[i][i] = value
    t_imag[0][1], t_imag[1][0] = -10, 10
    t_imag[0][2], t_imag[2][0] = -1, 1
    t_real[0][3] = t_real[3][0] = 20
    t_real[1][2] = t_real[2][1] = -44
    return real_form(real, imag), real_form(t_real, t_imag)


def coefficient_intervals(m, scale):
    # J swaps the first two features in the order (physical 1, auxiliary 1, physical 2).
    cols = [0, 2, 1, 6, 8, 7]
    rows = [2, 0, 1, 8, 6, 7]
    v = [[m[i][j] for j in cols] for i in rows]
    power = identity(6)
    traces = []
    for k in range(1, 4):
        power = product(power, v)
        assert sum(power[i + 3][i] for i in range(3)) == 0
        traces.append(Fraction(sum(power[i][i] for i in range(3)), scale**k))
    a, b, c = traces
    coefficients = [a, (a*a - b)/2, (a**3 - 3*a*b + 2*c)/6]
    bounds = [(567, 568), (261, 263), (160, 162)]
    error = Fraction(2, 100000)
    for value, factor, (low, high) in zip(coefficients, [3, 13, 13], bounds):
        assert Fraction(low, 1000) < value - factor * error
        assert value + factor * error < Fraction(high, 1000)
    lo, hi = Fraction(-172, 100), Fraction(-168, 100)
    assert 1 + (567*lo + 263*lo**2 + 160*lo**3)/1000 < 0
    assert 1 + (568*hi + 261*hi**2 + 162*hi**3)/1000 > 0
    assert 263**2 < 3 * 160 * 567


def main():
    scale = 10**12
    unit = identity(12)
    drift, colors = pencil()
    m, t = witness()
    covariance, energy, size = zero(12), zero(12), zero(12)
    for a in colors:
        covariance = combine(covariance, product(product(a, m), a))
        b = product(m, a)
        energy = combine(energy, product(product(list(zip(*b)), t), b))
        size = combine(size, product(a, a))
    residual = combine(product(combine(drift, covariance, scale, -1), m),
                       unit, 1, -scale**2)
    assert squared_hs(m) < 2 * (2 * scale)**2
    assert squared_hs(residual) < 2 * (3 * scale)**2
    assert max_row_sum(size) <= 3
    assert lower_gershgorin(t) > 0 and max_row_sum(t) <= 310
    assert lower_gershgorin(combine(t, energy, scale**2, -1)) > 10 * scale**2
    # The free inverse bound is 300000. The sum of squared residual multipliers is < 400.
    assert 1 + 3 * 31 * 4 < 400
    assert Fraction(300000 * 3 * 20, scale) < Fraction(2, 100000)
    coefficient_intervals(m, scale)
    print("Verified the word-energy and residual bounds using integer arithmetic.")
    print("Cubic coefficients in (0.567,0.568), (0.261,0.263), (0.160,0.162).")
    print("Strictly positive derivative. Unique real cubic root in (-1.72,-1.68).")


if __name__ == "__main__":
    main()
