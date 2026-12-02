"""Exact finite projections used to sharpen the cyclic Laurent degree argument.

Input: the accepted complete E3 return certificate; C374's complete two-factor
table; C95 v9's proven box [-7,7]^2 for four signed transverse factors.
Integer coefficient arithmetic and the actual complete triangle normalizer.
No numerical coefficient tests or unbounded word search are performed.
"""
import argparse
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
from time import monotonic

import cyclic_e3_return_probe as R
from verify import normal_form, inverse

T = 'abdefg'
S = T + T.upper()


def signed_letter(p):
    return (0, p, 0) if p.islower() else R.INV[p.lower()]


def signed_two(p, n, q):
    a, p0, b = signed_letter(p)
    d, q0, e = signed_letter(q)
    target = R.two_transverse(p0, n+b+d, q0)
    return None if target is None else R.outside(target, a, e)


def extrema(records):
    out = {}
    for t in T:
        targets = [r['target'] for r in records if r['target'][1] == t]
        if targets:
            out[t] = {'x': [min(r[0] for r in targets), max(r[0] for r in targets)],
                      'y': [min(r[2] for r in targets), max(r[2] for r in targets)]}
    return out


def free_extrema(records):
    bounds = extrema(records)
    return {t: bounds[t]['x' if t in 'afg' else 'y'] for t in T}


def family_inverse(f):
    a, t, b = R.INV[f['target_rep']]
    slope, offset = f['right_c_exponent_affine']
    assert slope == 1
    # Invert r^-1 c^-n q^-1 p^-1 and substitute its parameter -n.
    return {'signed_shape': [inverse(p) for p in f['signed_shape'][::-1]],
            'target_rep': t, 'left_c_exponent_affine': [1, a-offset],
            'right_c_exponent': b-f['left_c_exponent']}


def main():
    ap = argparse.ArgumentParser()
    home = Path(__file__).resolve().parent
    outputs = home.parent.parent / 'outputs' / home.name
    ap.add_argument('--input', type=Path, default=outputs / 'cyclic_e3_exact_entry_resolution.json')
    ap.add_argument('--output', type=Path, default=outputs / 'cyclic_projected_degree_bounds.json')
    ap.add_argument('--seconds', type=float, default=120)
    args = ap.parse_args()
    started = monotonic()

    def tick():
        if monotonic()-started > args.seconds:
            raise RuntimeError('cooperative resource limit reached; no complete output published')

    data = json.loads(args.input.read_text(encoding='utf-8'))
    assert data['status'] == 'complete_exact_resolution'
    assert len(data['signed_finite_returns']) == 996
    assert len(data['signed_all_integer_families']) == 216
    two = []
    for p, q in product(S, repeat=2):
        for n in range(-2, 3):
            target = signed_two(p, n, q)
            if target is not None:
                assert normal_form(p+R.cw(n)+q) == normal_form(R.target_word(target))
                two.append({'signed_shape': [p, q], 'n': n, 'target': list(target)})
    three = data['signed_finite_returns']
    families = data['signed_all_integer_families']
    opposite = [{'signed_shape': [inverse(p) for p in r['signed_shape'][::-1]],
                 'n': -r['n'], 'target': list(R.inverse_target(r['target']))}
                for r in three]
    opposite_families = [family_inverse(f) for f in families]
    # The n=0 finite and infinite entries together classify all fixed triples.
    fixed_three = [r for r in three if r['n'] == 0]
    fixed_three += [{'signed_shape': f['signed_shape'], 'n': 0,
                     'target': [f['left_c_exponent'], f['target_rep'],
                                f['right_c_exponent_affine'][1]]} for f in families]
    for r in opposite:
        p,q,s = r['signed_shape']
        assert normal_form(p+q+R.cw(r['n'])+s) == normal_form(R.target_word(r['target']))
    tick()

    # C95 v9 proves this is a complete target universe for W12^4.
    target_lookup = {}
    for i, t, j in product(range(-7,8), T, range(-7,8)):
        target = (i,t,j)
        word = normal_form(R.target_word(target))
        assert word not in target_lookup
        target_lookup[word] = target
    four = []
    normal_forms = {}
    for letters in product(S, repeat=4):
        tick()
        word = ''.join(letters)
        nf = normal_form(word)
        normal_forms[word] = nf
        if nf in target_lookup:
            four.append({'word': word, 'target': list(target_lookup[nf])})
    # Collect commuting scalar monomials before declaring an E4 row nonzero.
    # Monomial key: sorted three z-indices and the index of the conjugate z.
    e4 = defaultdict(Counter)
    raw_occurrences = 0
    projected_occurrences = 0
    for indices in product(range(12), repeat=4):
        tick()
        unstar = indices[:3]
        star = indices[3]
        seq = [S[i] for i in unstar]
        monomial = (*sorted(unstar), star)
        for position, coefficient in enumerate((-1,3,-3,1)):
            raw_occurrences += 1
            word = ''.join(seq[:position])+inverse(S[star])+''.join(seq[position:])
            target = target_lookup.get(normal_forms[word])
            if target is not None:
                projected_occurrences += 1
                e4[target][monomial] += coefficient
    e4_records = []
    for target, row in sorted(e4.items()):
        clean = [[*monomial, coefficient] for monomial, coefficient in sorted(row.items())
                 if coefficient]
        if clean:
            e4_records.append({'target': list(target), 'coefficients': clean})
    # Separate coefficient construction already used in the accepted mixed face.
    import mixed_twelve_probe as accepted
    _, accepted_e4 = accepted.direct_rows()
    actual_rows = {normal_form(R.target_word(r['target'])): r for r in e4_records}
    assert set(actual_rows) == set(accepted_e4) & set(target_lookup)
    for word, row in actual_rows.items():
        expected = {}
        for (exponents, star), coefficient in accepted_e4[word].items():
            key = (*[i for i,n in enumerate(exponents) for _ in range(n)], star)
            expected[key] = coefficient
        assert expected == {tuple(a[:4]): a[4] for a in row['coefficients']}
    tick()
    free_bounds = {name: free_extrema(records) for name, records in (
        ('two', two), ('two_zero', [r for r in two if r['n'] == 0]),
        ('three_first_finite', three), ('three_second_finite', opposite),
        ('fixed_three', fixed_three), ('four_words', four), ('e4', e4_records))}
    for t in T:
        assert free_bounds['two_zero'][t] == [-1,1]
        assert free_bounds['fixed_three'][t] == [-2,2]
        assert free_bounds['four_words'][t] == [-3,3]
        assert free_bounds['e4'][t] == [-3,3]
        assert all(abs(n) <= 2 for n in free_bounds['two'][t])
        assert all(abs(n) <= 3 for name in ('three_first_finite','three_second_finite')
                   for n in free_bounds[name][t])
    for f in families:
        if f['target_rep'] in 'afg':
            assert f['left_c_exponent'] == 0
        else:
            assert f['right_c_exponent_affine'][0] == 1
            assert abs(f['right_c_exponent_affine'][1]) <= 1
    for f in opposite_families:
        if f['target_rep'] in 'afg':
            assert f['left_c_exponent_affine'][0] == 1
            assert abs(f['left_c_exponent_affine'][1]) <= 1
        else:
            assert f['right_c_exponent'] == 0
    output = {
        'status': 'complete_exact_projection', 'input': str(args.input),
        'alphabet': S, 'four_target_box': [-7,7],
        'two_returns': two, 'two_extrema': extrema(two),
        'two_zero_extrema': extrema([r for r in two if r['n'] == 0]),
        'three_finite_returns': three, 'three_finite_extrema': extrema(three),
        'three_infinite_families': families,
        'opposite_three_finite_returns': opposite,
        'opposite_three_finite_extrema': extrema(opposite),
        'opposite_three_infinite_families': opposite_families,
        'fixed_three_returns': fixed_three, 'fixed_three_extrema': extrema(fixed_three),
        'four_input_count': 12**4, 'four_returning_words': four,
        'four_word_extrema': extrema(four),
        'e4_raw_occurrences': raw_occurrences,
        'e4_projected_occurrences': projected_occurrences,
        'e4_nonzero_rows': e4_records, 'e4_extrema': extrema(e4_records),
        'free_coordinate_extrema': free_bounds,
        'accepted_direct_e4_crosscheck': 'all_projected_rows_and_integer_coefficients_equal',
        'elapsed_seconds': monotonic()-started,
    }
    assert raw_occurrences == 4*12**4
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix('.tmp')
    temporary.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    temporary.replace(args.output)
    print(json.dumps({k:output[k] for k in (
        'status','two_extrema','two_zero_extrema','three_finite_extrema',
        'opposite_three_finite_extrema','fixed_three_extrema','four_word_extrema',
        'e4_extrema','e4_projected_occurrences','elapsed_seconds')},indent=2))
    print('four returning words',len(four),'E4 rows',len(e4_records),
          'E4 monomial entries',sum(len(r['coefficients']) for r in e4_records))


if __name__ == '__main__':
    main()
