"""Bounded s=1 flag probe on explicitly generated common-character words.

This separate variant reuses verify.py's exact normalizer and changes none of
its earlier tests.  Arithmetic is exact over F_8 and F_8[s].
"""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path

from verify import inverse, normal_form


POSITIVES = "abcdefg"
PSI = dict(zip(POSITIVES, (6, 1, 0, 4, 2, 5, 3)))
IDENTITY_BITS = (1 << 0) | (1 << 4) | (1 << 8)


def gm(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return out


def gp(a, n):
    out = 1
    for _ in range(n):
        out = gm(out, a)
    return out


PARAM = {p: gp(2, 3 * PSI[p] % 7) for p in POSITIVES}


def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def add(a, b):
    out = list(a) + [0] * max(0, len(b) - len(a))
    for i, x in enumerate(b):
        out[i] ^= x
    return trim(out)


def mul(a, b, skew=False):
    out = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] ^= gm(x, gp(y, 2 ** (i % 3)) if skew else y)
    return trim(out)


def power(a, n, skew=False):
    out = (1,)
    for _ in range(n):
        out = mul(out, a, skew=skew)
    return out


def degree_data(word):
    m = sum(c.islower() for c in word)
    n = len(word) - m
    assert (m - n) % 3 == 0
    assert sum(PSI[c.lower()] * (1 if c.islower() else -1)
               for c in word) % 7 == 0
    return m, n, (m + 2 * n) // 3


def primitive_polynomial(word):
    out = (1,)
    for letter in word:
        c = PARAM[letter.lower()]
        factor = (c, 1) if letter.islower() else (gp(c, 6), gp(c, 4), 1)
        out = mul(out, factor, skew=True)
    return out


def splitting(poly):
    out = [[() for _ in range(3)] for _ in range(3)]
    for degree, coefficient in enumerate(poly):
        if not coefficient:
            continue
        q, r = divmod(degree, 3)
        for col in range(3):
            row = (r + col) % 3
            exponent = q + (r + col) // 3
            c = gp(coefficient, 2 ** ((3 - row) % 3))
            monomial = (0,) * exponent + (c,)
            out[row][col] = add(out[row][col], monomial)
    return out


def homogeneous_determinant(p, q):
    """Return coefficients of x^3,x^2*y,x*y^2,y^3 in det(x*p+y*q)."""
    out = [()] * 4
    for perm in permutations(range(3)):
        for mask in range(8):
            value = (1,)
            for row, col in enumerate(perm):
                value = mul(value, q[row][col] if mask >> row & 1 else p[row][col])
            i = mask.bit_count()
            out[i] = add(out[i], value)
    return out


def residue_bits(poly):
    columns = []
    for x in (1, 2, 4):
        value = 0
        for i, c in enumerate(poly):
            value ^= gm(c, gp(x, 2 ** (i % 3)))
        columns.append(value)
    return sum(((columns[col] >> row) & 1) << (3 * row + col)
               for row in range(3) for col in range(3))


def binary_rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot in basis:
                value ^= basis[pivot]
            else:
                basis[pivot] = value
                break
    return len(basis)


def matrix_rank(bits):
    return binary_rank([(bits >> (3 * row)) & 7 for row in range(3)])


def projected_residue(poly):
    value = residue_bits(poly)
    trace = ((value >> 0) ^ (value >> 4) ^ (value >> 8)) & 1
    return value ^ (IDENTITY_BITS if trace else 0)


def evaluate(poly, value):
    out = 0
    for c in reversed(poly):
        out = gm(out, value) ^ c
    return out


def mm(a, b):
    return [[_xor(gm(a[i][k], b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def _xor(values):
    out = 0
    for value in values:
        out ^= value
    return out


def inverse_matrix(a):
    n = len(a)
    rows = [r[:] + [int(i == j) for j in range(n)] for i, r in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = gp(rows[j][j], 6)
        rows[j] = [gm(scale, x) for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                scale = rows[i][j]
                rows[i] = [x ^ gm(scale, y) for x, y in zip(rows[i], rows[j])]
    result = [r[n:] for r in rows]
    assert mm(a, result) == [[int(i == j) for j in range(n)] for i in range(n)]
    return result


def determinant(a):
    rows = [r[:] for r in a]
    n = len(rows)
    out = 1
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return 0
        rows[j], rows[pivot] = rows[pivot], rows[j]
        value = rows[j][j]
        out = gm(out, value)
        for i in range(j + 1, n):
            scale = gm(rows[i][j], gp(value, 6))
            rows[i] = [x ^ gm(scale, y) for x, y in zip(rows[i], rows[j])]
    return out


OFF_DIAGONAL = [(i, j) for i in range(3) for j in range(3) if i != j]
TRACE_ZERO_BASIS = []
for i, j in OFF_DIAGONAL:
    a = [[0] * 3 for _ in range(3)]
    a[i][j] = 1
    TRACE_ZERO_BASIS.append(a)
for i in range(2):
    a = [[0] * 3 for _ in range(3)]
    a[i][i] = a[2][2] = 1
    TRACE_ZERO_BASIS.append(a)


def adjoint_difference(poly, s_value):
    a = [[evaluate(p, s_value) for p in row] for row in splitting(poly)]
    ai = inverse_matrix(a)
    columns = []
    for q in TRACE_ZERO_BASIS:
        aq = mm(mm(a, q), ai)
        out = [[aq[i][j] ^ q[i][j] for j in range(3)] for i in range(3)]
        assert out[0][0] ^ out[1][1] ^ out[2][2] == 0
        columns.append([out[i][j] for i, j in OFF_DIAGONAL] + [out[0][0], out[1][1]])
    return list(map(list, zip(*columns)))


def adjoint_nonzero_certificate(fu, fv):
    # A nonzero specialization is decisive.  Exhausting these 36 points with
    # zero values is only an unresolved bounded test, not an identity claim.
    for s_value in range(2, 8):
        a = adjoint_difference(fu, s_value)
        b = adjoint_difference(fv, s_value)
        for t_value in range(2, 8):
            pencil = [[gm(t_value, x) ^ y for x, y in zip(ar, br)]
                      for ar, br in zip(a, b)]
            value = determinant(pencil)
            if value:
                return {"s_bits": s_value, "t_bits": t_value, "det_bits": value}
    return None


def generated_words():
    originals = ["ccc", "CCC"]
    for p in POSITIVES:
        if p != "c":
            commutator = "c" + p + "C" + p.upper()
            originals.extend((commutator, inverse(commutator)))
    return originals, sorted({normal_form(w) for w in originals} - {""})


def run():
    originals, words = generated_words()
    cache = {}

    def data(word):
        word = normal_form(word)
        if word not in cache:
            assert word
            m, n, k = degree_data(word)
            f = primitive_polynomial(word)
            raw = residue_bits(f)
            assert matrix_rank(raw) == (2 if n == 0 else 1)
            assert projected_residue(f)
            assert homogeneous_determinant(splitting(f), [[()] * 3 for _ in range(3)])[0] == power((1, 1), 3 * k)
            cache[word] = (k, f, projected_residue(f))
        return cache[word]

    records = []
    counts = Counter()
    for u, v in combinations(words, 2):
        assert u != v
        w = normal_form(inverse(u) + v)
        assert w
        six = [u, inverse(u), v, inverse(v), w, inverse(w)]
        residues = [data(a)[2] for a in six]
        rank = binary_rank(residues)
        ku, fu, _ = data(u)
        kv, fv, _ = data(v)
        k = max(ku, kv)
        central = power((1, 0, 0, 1), k, skew=True)
        p = add(mul(power((1, 0, 0, 1), k - ku, skew=True), fu, skew=True), central)
        q = add(mul(power((1, 0, 0, 1), k - kv, skew=True), fv, skew=True), central)
        coeff = homogeneous_determinant(splitting(p), splitting(q))
        assert coeff[0]
        assert all(c in (0, 1) for polynomial in coeff for c in polynomial)
        common_norm = coeff[3] == coeff[0] and add(coeff[1], coeff[2]) == coeff[0]
        cubic = coeff[3] == coeff[0] and (
            (not coeff[1] and coeff[2] == coeff[0]) or
            (coeff[1] == coeff[0] and not coeff[2]))
        counts[f"residue_rank_{rank}"] += 1
        counts["common_norm_pass"] += int(common_norm)
        counts["original_cubic_pass"] += int(cubic)
        counts["rank_six_and_original_cubic_pass"] += int(rank == 6 and cubic)
        adjoint_certificate = adjoint_nonzero_certificate(fu, fv) if cubic else None
        counts["cubic_pass_with_adjoint_nonzero_certificate"] += int(cubic and adjoint_certificate is not None)
        counts["cubic_pass_with_adjoint_36_point_test_unresolved"] += int(cubic and adjoint_certificate is None)
        records.append({"u": u, "v": v, "u_inverse_v": w,
                        "residue_rank": rank, "six_residue_bits": residues,
                        "common_norm": common_norm, "original_cubic": cubic,
                        "adjoint_nonzero_certificate": adjoint_certificate,
                        "common_denominator_exponent": k,
                        "cubic_coefficient_polynomials": coeff})
    return {"input_rule": "c^3,c^-3 and [c,p] plus inverses for p in a,b,d,e,f,g",
            "input_words": originals, "distinct_nonidentity_normal_words": words,
            "unordered_pairs": len(records), "counts": dict(counts),
            "checked_primitive_words": len(cache), "pairs": records,
            "scope": "Only this explicit set; no search over all words and no general implication between the tests."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2] / "outputs" / "Yin_J_A0005" / "flag_probe.json")
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in result.items() if key != "pairs"}, indent=2))
    print(f"Output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
