"""Separate finite checks for the exact marked coefficients."""

import math
from fractions import Fraction

from walks import evaluate, examples, first_passages, two_walks


def require(condition, reason):
    if not condition:
        raise AssertionError(reason)


def compose(s, t):
    for letter in t:
        if s and s[-1] == -letter:
            s = s[:-1]
        else:
            s += (letter,)
    return s


def product(a, b):
    result = {}
    for s, u in a.items():
        for t, v in b.items():
            w = compose(s, t)
            result[w] = result.get(w, 0) + u * v
    return {w: v for w, v in result.items() if v}


def add(a, b, sign=1):
    out = a.copy()
    for w, v in b.items():
        out[w] = out.get(w, 0) + sign * v
    return {w: v for w, v in out.items() if v}


def star(a):
    return {tuple(-letter for letter in w[::-1]): v for w, v in a.items()}


def direct_words():
    # m=4 and T=[1]. Strip the common left d_0. Letters 1,...,4 are w_i.
    # Letters 5,6 are u_0,u_1. Store the columns multiplied by 4.
    x = {(t + 1, -5): 1 for t in range(4)}
    y = {(t + 1, -6): (-1) ** (t % 2) for t in range(4)}
    z = [y, x]
    q = [[add({(): 16} if i == j else {}, product(star(z[i]), z[j]), -1)
          for j in range(2)] for i in range(2)]
    d = add({(): 16}, product(y, star(y)), -1)
    col = [{}, {(): 1}]
    row = x
    # F has mass 3/4 at one and 1/4 at zero. Use both signed addresses.
    a, v = two_walks([1] + [3 * 36**k // 4 for k in range(1, 4)], 4, 1)
    for l in range(3):
        col = [add(product(r[0], col[0]), product(r[1], col[1])) for r in q]
        residual = product(star(x), row)
        for flip in (1, 2):
            marker = (5, -1, 1 + flip, -5)
            require(-col[1][marker] * 9 ** (l + 1) == a[l + 1], ("a", l, flip))
            require(residual[marker] * 9 ** (l + 1) == v[l + 1], ("v", l, flip))
        row = product(d, row)
    print("Both marked words agree with direct free reduction at times 0, 1, 2.")


def escape_projection(k, m, size, alpha, mass):
    # For H = alpha times a projection of normalized trace mass,
    # (1-z)d(1-cd) = z alpha (mass-cd)(1-d), with c=size/m.
    scale = 9 * m * m
    c = Fraction(size, m)
    d, square = [0], [0]
    for q in range(1, k + 1):
        sq = sum(d[i] * d[q - i] for i in range(1, q))
        value = c * sq + scale * (
            (alpha * mass if q == 1 else 0)
            + (1 - alpha * (mass + c)) * d[-1] + c * (alpha - 1) * square[-1]
        )
        require(value.denominator == 1, ("escape", q))
        square.append(sq)
        d.append(value.numerator)
    return d


def projection_values(n, alpha, mass, length, stop_at_drop=False):
    m = 1 << (12 * n - 1).bit_length()
    scale = 9 * m * m
    j, N = 3 * n - 2, 3 * n - 1
    dn = escape_projection(length, m, N, alpha, mass)
    dj = escape_projection(length, m, j, alpha, mass)
    # Check the series using (m-i d) and (1-d)(m-i d) directly.
    # For A, (1-Kz)(m-N d) A = (1-d)d, K=9m^2.
    a, v, prev, denominator = [0], [0], 0, 1
    vd = [0]
    for q in range(1, length + 1):
        inner = range(1, q)
        na = dn[q] - sum(dn[t] * dn[q - t] for t in inner)
        prev = scale * prev + na
        ca, ra = divmod(prev + N * sum(dn[t] * a[q - t] for t in inner), m)
        vd.append((m + j) * dj[q] - j * sum(dj[t] * dj[q - t] for t in inner))
        cv, rv = divmod(dj[q] + sum(vd[t] * v[q - t] for t in inner), m)
        require(not ra and not rv, ("divisibility", q))
        a.append(ca)
        v.append(cv)
        denominator *= scale
        drop = 9 * m * m * N * ca < denominator
        yield Fraction(ca, denominator), Fraction(cv, denominator)
        if stop_at_drop and drop:
            break


def check_examples():
    projection_data = {
        "full": (Fraction(1), Fraction(3, 16)),
        "deficient": (Fraction(1), Fraction(3, 32)),
        "order-two": (Fraction(4, 9), Fraction(3, 32)),
    }
    passages = {
        "full": (34, 271, 1),
        "deficient": (None, None, None),
        "infinite-cyclic": (None, None, 27),
        "order-two": (244, None, None),
    }
    for name, counts in examples():
        rows = list(evaluate(counts))
        n = counts[0]
        if name in projection_data:
            reference = projection_values(n, *projection_data[name], len(rows))
            for row, (a, v) in zip(rows, reference, strict=True):
                require((a, v) == (row["a"], row["v"]), (name, row["time"]))
        else:
            for k, count in enumerate(counts):
                expected = sum(math.comb(k, 2*i) * math.comb(2*i, i) * 7**(k - 2*i)
                               for i in range(k // 2 + 1))
                require(expected == count, (name, k))
        require(rows[0]["a"] == rows[0]["v"], name)
        require(all(r["a"] >= 0 and r["v"] >= 0 for r in rows), name)
        require(first_passages(rows) == passages[name], ("first passages", name))
        print(name, len(rows), first_passages(rows), flush=True)


def check_full_drop():
    # The free projection lower edge (sqrt(42)-sqrt(26))^2/256 is > 1/144.
    # Hence a_{k-1} <= (143/144)^k. Stop at the first successful comparison.
    bound = 1
    while 4608 * 143**bound >= 144**bound:
        bound += 1
    values = projection_values(1, Fraction(1), Fraction(3, 16), bound, True)
    for l, (a, _) in enumerate(values):
        if 4608 * a < 1:
            require(l == 271, ("full first drop", l))
            print("full first drop", l, "certified search length", bound)
            return
    raise AssertionError("no response before the spectral upper bound")


if __name__ == "__main__":
    direct_words()
    check_examples()
    check_full_drop()
