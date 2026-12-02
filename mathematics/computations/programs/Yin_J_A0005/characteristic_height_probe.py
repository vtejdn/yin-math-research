"""Four actual-word characteristic-height diagnostics over F2(s).

The general height theorem is proved separately. No word search is performed.
Polynomial integers encode coefficient bits, least significant bit first.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from time import monotonic

import flag_probe as F
from verify import normal_form

WORDS = ('c', 'bca', 'cc', 'acA')
PARITY = dict(zip('abcdefg', (0, 1, 1, 1, 1, 0, 0)))
SIZE = 9
S = 3  # s+1


def pmul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out


def pdiv(a, b):
    if not b:
        raise ZeroDivisionError
    q = 0
    while a and a.bit_length() >= b.bit_length():
        n = a.bit_length() - b.bit_length()
        q ^= 1 << n
        a ^= b << n
    return q, a


def exact_div(a, b):
    q, remainder = pdiv(a, b)
    assert not remainder
    return q


def pgcd(a, b):
    while b:
        a, b = b, pdiv(a, b)[1]
    return a


def ppow(a, n):
    out = 1
    while n:
        if n & 1:
            out = pmul(out, a)
        a = pmul(a, a)
        n >>= 1
    return out


def text_poly(a):
    return '+'.join('1' if j == 0 else 's' if j == 1 else f's^{j}'
                    for j in reversed(range(a.bit_length())) if a >> j & 1) or '0'


def basis_product(left, right):
    i, j = left % 3, left // 3
    k, ell = right % 3, right // 3
    value = F.gm(1 << i, F.gp(1 << k, 1 << j))
    power, residue = divmod(j + ell, 3)
    return tuple((r + 3 * residue, power) for r in range(3) if value >> r & 1)


PRODUCTS = [[basis_product(i, j) for j in range(SIZE)] for i in range(SIZE)]


def emul(a, b):
    out = [0] * SIZE
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if not y:
                continue
            product = pmul(x, y)
            for k, shift in PRODUCTS[i][j]:
                out[k] ^= product << shift
    return out


def element(terms):
    out = [0] * SIZE
    for power, value in terms:
        for i in range(3):
            if value >> i & 1:
                out[i + 3 * power] ^= 1
    return out


def identity(scale=1):
    return [[scale if i == j else 0 for j in range(SIZE)] for i in range(SIZE)]


def mm(a, b):
    out = [[0] * SIZE for _ in range(SIZE)]
    for i in range(SIZE):
        for k in range(SIZE):
            if a[i][k]:
                for j in range(SIZE):
                    if b[k][j]:
                        out[i][j] ^= pmul(a[i][k], b[k][j])
    return out


def conjugation_numerator(left, right):
    out = [[0] * SIZE for _ in range(SIZE)]
    for col in range(SIZE):
        e = [int(i == col) for i in range(SIZE)]
        image = emul(emul(left, e), right)
        for row, value in enumerate(image):
            out[row][col] = value
    return out


def letter_matrices(letter):
    c = F.PARAM[letter]
    left = element(((0, c), (1, 1)))
    right = element(((0, F.gp(c, 6)), (1, F.gp(c, 4)), (2, 1)))
    assert emul(left, right) == [S] + [0] * 8
    assert emul(right, left) == [S] + [0] * 8
    positive = conjugation_numerator(left, right)
    negative = conjugation_numerator(right, left)
    assert mm(positive, negative) == identity(ppow(S, 2))
    assert mm(negative, positive) == identity(ppow(S, 2))
    return positive, negative


def charpoly(matrix, check_time):
    # Subset determinant of T I + matrix; signs disappear in characteristic two.
    dp = [None] * (1 << SIZE)
    dp[0] = [1]
    for mask in range(1 << SIZE):
        check_time()
        if dp[mask] is None or mask.bit_count() == SIZE:
            continue
        row = mask.bit_count()
        for col in range(SIZE):
            if mask >> col & 1:
                continue
            target = mask | 1 << col
            if dp[target] is None:
                dp[target] = [0] * (row + 2)
            for degree, coefficient in enumerate(dp[mask]):
                dp[target][degree] ^= pmul(coefficient, matrix[row][col])
                if row == col:
                    dp[target][degree + 1] ^= coefficient
    return list(reversed(dp[-1]))


def record(word, matrices, check_time):
    matrix = identity()
    for letter in word:
        matrix = mm(matrix, matrices[letter])
    numerators = charpoly(matrix, check_time)
    coefficients = []
    common = 1
    for i, numerator in enumerate(numerators):
        denominator = ppow(S, len(word) * i)
        divisor = pgcd(numerator, denominator)
        numerator = exact_div(numerator, divisor)
        denominator = exact_div(denominator, divisor)
        coefficients.append([numerator, denominator])
        common = pmul(exact_div(common, pgcd(common, denominator)), denominator)
    coordinates = [pmul(n, exact_div(common, d)) for n, d in coefficients]
    divisor = 0
    for coordinate in coordinates:
        divisor = pgcd(divisor, coordinate)
    assert divisor == 1
    assert coefficients[0] == coefficients[-1] == [1, 1]
    assert coefficients == list(reversed(coefficients))
    return {
        'word': word,
        'actual_normal_form': ''.join(normal_form(word)),
        'type_mod3': sum(1 if c.islower() else -1 for c in word) % 3,
        'psi_mod7': sum(F.PSI[c.lower()] * (1 if c.islower() else -1) for c in word) % 7,
        'parity_mod2': sum(PARITY[c.lower()] for c in word) % 2,
        'adjoint_numerator_matrix': matrix,
        'adjoint_denominator': ppow(S, len(word)),
        'characteristic_coefficients_descending': coefficients,
        'coefficient_text': [text_poly(n) if d == 1 else f'({text_poly(n)})/({text_poly(d)})'
                             for n, d in coefficients],
        'primitive_projective_coordinates': coordinates,
        'height': max(c.bit_length() - 1 for c in coordinates),
        'inverse_spectral_symmetry': True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seconds', type=float, default=120)
    default = Path(__file__).resolve().parents[2] / 'outputs' / Path(__file__).resolve().parent.name / 'characteristic_height_probe.json'
    parser.add_argument('--output', type=Path, default=default)
    args = parser.parse_args()
    if not 0 < args.seconds <= 120:
        parser.error('--seconds must be in (0,120]')
    start = monotonic()
    def check_time():
        if monotonic() - start > args.seconds:
            raise TimeoutError('Cooperative time bound reached; no complete output published.')
    matrices = {}
    for letter in sorted({c.lower() for w in WORDS for c in w}):
        check_time()
        matrices[letter], matrices[letter.upper()] = letter_matrices(letter)
    records = [record(w, matrices, check_time) for w in WORDS]
    by_word = {row['word']: row for row in records}
    inverse_c = record('C', matrices, check_time)
    assert by_word['c']['characteristic_coefficients_descending'] == inverse_c['characteristic_coefficients_descending']
    assert by_word['c']['characteristic_coefficients_descending'] == by_word['acA']['characteristic_coefficients_descending']
    assert by_word['cc']['height'] == 2 * by_word['c']['height']
    # One derived candidate, forced by the exact height ratio; no word search.
    assert by_word['bca']['height'] == 3 * by_word['c']['height']
    candidate = record('ccc', matrices, check_time)
    assert candidate['characteristic_coefficients_descending'] == by_word['bca']['characteristic_coefficients_descending']
    assert all(sum(PARITY[c] for c in relator) % 2 == 0
               for relator in ('acb', 'add', 'afg', 'bbf', 'cef', 'cdg', 'eeg'))
    assert candidate['parity_mod2'] == 1 and by_word['bca']['parity_mod2'] == 0
    result = {
        'status': 'complete_fixed_word_diagnostic',
        'field': 'F2(s), with GF8 constants theta^3+theta+1=0',
        'basis': ['theta^%d X^%d' % (i,j) for j in range(3) for i in range(3)],
        'polynomial_encoding': 'integer coefficient bits in ascending powers of s',
        'word_inputs': list(WORDS),
        'inverse_control': inverse_c,
        'height_forced_candidate': candidate,
        'bca_versus_c_powers': {
            'height_candidates': [-3, 3],
            'characteristic_polynomial_filter': 'both pass by exact equality and inverse symmetry',
            'parity_character_filter': 'both excluded',
        },
        'records': records,
        'conjugacy_control': 'acA=a c a^-1; exact characteristic polynomial equals c',
        'scope': 'Only four specified words, inverse c and the one height-forced candidate c^3; not a universal proof or group-conjugacy algorithm.',
        'elapsed_seconds': monotonic()-start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix('.tmp')
    temporary.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    temporary.replace(args.output)
    print(json.dumps({row['word']: {'height':row['height'], 'coefficients':row['coefficient_text']}
                      for row in records}, indent=2))
    print('elapsed_seconds', result['elapsed_seconds'])
    print('output', args.output)


if __name__ == '__main__':
    main()
