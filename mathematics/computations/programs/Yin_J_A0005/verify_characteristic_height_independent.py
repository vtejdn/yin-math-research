"""Independent fixed-word check in a split 3 by 3 model over GF(64).

No author arithmetic or normalizer is imported.  For each of 62 nonzero
parameters other than one, compare all nine-dimensional adjoint entries
and evaluate the characteristic polynomial at ten distinct field points.
The recorded denominator and degree bounds make these finite checks exact
for the six recorded rational characteristic polynomials, not a proof of
the all-integer height theorem.  See the C386 independent review for scope.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from time import monotonic


def raw_product(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 64:
            a ^= 67  # Z^6+Z+1
    return result


MUL = [[raw_product(a, b) for b in range(64)] for a in range(64)]
INV = [0] + [next(b for b in range(1, 64) if MUL[a][b] == 1)
             for a in range(1, 64)]


def power(a, n):
    result = 1
    for _ in range(n):
        result = MUL[result][a]
    return result


THETA = next(a for a in range(2, 64) if power(a, 3) ^ a ^ 1 == 0)
PSI = dict(zip('abcdefg', (6, 1, 0, 4, 2, 5, 3)))
WORDS = ('c', 'bca', 'cc', 'acA', 'C', 'ccc')


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    result = [[0] * len(b[0]) for _ in a]
    for i, row in enumerate(a):
        for k, value in enumerate(row):
            for j, other in enumerate(b[k]):
                result[i][j] ^= MUL[value][other]
    return result


def inverse(a):
    n = len(a)
    rows = [list(row) + identity(n)[i] for i, row in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        factor = INV[rows[j][j]]
        rows[j] = [MUL[factor][x] for x in rows[j]]
        for i in range(n):
            if i != j:
                factor = rows[i][j]
                rows[i] = [x ^ MUL[factor][y]
                           for x, y in zip(rows[i], rows[j])]
    assert [row[:n] for row in rows] == identity(n)
    return [row[n:] for row in rows]


def determinant(a):
    rows = [list(row) for row in a]
    value = 1
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if pivot is None:
            return 0
        rows[j], rows[pivot] = rows[pivot], rows[j]
        entry = rows[j][j]
        value = MUL[value][entry]
        for i in range(j + 1, len(rows)):
            factor = MUL[rows[i][j]][INV[entry]]
            for k in range(j, len(rows)):
                rows[i][k] ^= MUL[factor][rows[j][k]]
    return value


def peval(bits, value):
    result = 0
    for i in reversed(range(bits.bit_length())):
        result = MUL[result][value] ^ ((bits >> i) & 1)
    return result


def poly_product(a, b):
    result = 0
    for i in range(b.bit_length()):
        if (b >> i) & 1:
            result ^= a << i
    return result


def poly_divide(a, b):
    assert b
    quotient = 0
    while a and a.bit_length() >= b.bit_length():
        shift = a.bit_length() - b.bit_length()
        quotient ^= 1 << shift
        a ^= b << shift
    return quotient, a


def poly_gcd(a, b):
    while b:
        a, b = b, poly_divide(a, b)[1]
    return a


def spower(n):
    result = 1
    for _ in range(n):
        result = poly_product(result, 3)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    output_home = Path(__file__).resolve().parents[2] / 'outputs' / Path(__file__).resolve().parent.name
    parser.add_argument('--input', type=Path, default=output_home / 'characteristic_height_probe.json')
    parser.add_argument('--output', type=Path, default=output_home / 'characteristic_height_independent.json')
    parser.add_argument('--seconds', type=float, default=120)
    args = parser.parse_args()
    if not 0 < args.seconds <= 120:
        parser.error('--seconds must be in (0,120]')
    start = monotonic()
    native = json.loads(args.input.read_text(encoding='utf-8'))
    assert native['status'] == 'complete_fixed_word_diagnostic'
    records = native['records'] + [native['inverse_control'], native['height_forced_candidate']]
    assert tuple(row['word'] for row in records) == WORDS
    primitives = {
        'c': [5, 3, 2, 6, 2, 2, 6, 2, 3, 5],
        'cc': [17, 5, 4, 20, 4, 4, 20, 4, 5, 17],
        'bca': [85, 119, 62, 42, 54, 54, 42, 62, 119, 85],
    }
    aliases = {'c': 'c', 'acA': 'c', 'C': 'c', 'cc': 'cc', 'bca': 'bca', 'ccc': 'bca'}
    for row in records:
        length = len(row['word'])
        assert row['adjoint_denominator'] == spower(length)
        assert all(x.bit_length() - 1 <= length for line in row['adjoint_numerator_matrix'] for x in line)
        coordinates = primitives[aliases[row['word']]]
        assert row['primitive_projective_coordinates'] == coordinates
        assert row['height'] == max(x.bit_length() - 1 for x in coordinates)
        gcd = 0
        for entry in coordinates:
            gcd = poly_gcd(gcd, entry)
        assert gcd == 1
        coefficients = row['characteristic_coefficients_descending']
        assert len(coefficients) == 10
        for i, ((num, den), coord) in enumerate(zip(coefficients, coordinates)):
            assert den and poly_gcd(num, den) == 1
            assert poly_product(num, coordinates[0]) == poly_product(coord, den)
            quotient, remainder = poly_divide(spower(length * i), den)
            assert remainder == 0
            assert poly_product(num, quotient).bit_length() - 1 <= length * i
    diag = [[power(THETA, 1 << i) if i == j else 0 for j in range(3)] for i in range(3)]
    parameter_count = 0
    matrix_columns = 0
    determinant_values = 0
    for parameter in range(2, 64):
        if monotonic() - start > args.seconds:
            raise TimeoutError('No complete independent result published')
        x = [[0, 1, 0], [0, 0, 1], [parameter, 0, 0]]
        assert mm(mm(x, x), x) == [[parameter if i == j else 0 for j in range(3)] for i in range(3)]
        assert mm(x, diag) == mm(mm(diag, diag), x)
        bases = []
        xp = identity(3)
        for j in range(3):
            dp = identity(3)
            for i in range(3):
                bases.append(mm(dp, xp))
                dp = mm(dp, diag)
            xp = mm(xp, x)
        change = [[basis[i // 3][i % 3] for basis in bases] for i in range(9)]
        inverse(change)  # certifies that these nine matrices are a basis
        letters = {}
        for letter in 'abc':
            cp = power(THETA, 3 * PSI[letter])
            value = [[x[i][j] ^ (power(cp, 1 << i) if i == j else 0)
                      for j in range(3)] for i in range(3)]
            letters[letter] = value
            letters[letter.upper()] = inverse(value)
        for row in records:
            value = identity(3)
            for letter in row['word']:
                value = mm(value, letters[letter])
            value_inv = inverse(value)
            adjoint = [[0] * 9 for _ in range(9)]
            for j in range(9):
                unit = [[int(3 * r + c == j) for c in range(3)] for r in range(3)]
                image = mm(mm(value, unit), value_inv)
                for i in range(9):
                    adjoint[i][j] = image[i // 3][i % 3]
            denominator_inverse = INV[peval(row['adjoint_denominator'], parameter)]
            recorded = [[MUL[peval(entry, parameter)][denominator_inverse]
                         for entry in line] for line in row['adjoint_numerator_matrix']]
            assert mm(adjoint, change) == mm(change, recorded)
            matrix_columns += 9
            coefficients = [MUL[peval(num, parameter)][INV[peval(den, parameter)]]
                            for num, den in row['characteristic_coefficients_descending']]
            for t in range(10):
                polynomial_value = 0
                for coefficient in coefficients:
                    polynomial_value = MUL[polynomial_value][t] ^ coefficient
                shifted = [[entry ^ (t if i == j else 0) for j, entry in enumerate(line)]
                           for i, line in enumerate(adjoint)]
                assert determinant(shifted) == polynomial_value
                determinant_values += 1
        parameter_count += 1
    assert parameter_count == 62
    result = {
        'status': 'complete_independent_fixed_word_check',
        'words': list(WORDS),
        'parameter_field': 'GF(64)=F2[Z]/(Z^6+Z+1)',
        'theta_bits': THETA,
        's_parameters': parameter_count,
        'adjoint_columns_compared': matrix_columns,
        'characteristic_determinants_compared': determinant_values,
        'characteristic_numerator_degree_bound': 27,
        'heights': {row['word']: row['height'] for row in records},
        'scope': 'Exact six fixed rational characteristic polynomials and primitive heights; no universal height, conjugacy, or nilpotence theorem.',
        'elapsed_seconds': monotonic() - start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix('.tmp')
    temporary.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    temporary.replace(args.output)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
