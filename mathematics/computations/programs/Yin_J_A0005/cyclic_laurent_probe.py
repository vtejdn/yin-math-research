"""Exact bounded jets for the cyclic two-transverse comparison.

GF(64)=GF(8)[omega]/(omega^2+omega+1), GF(8)=F2[theta]/(theta^3+theta+1).
The output is a finite jet certificate. Its all-exponent interpretation requires
the periodicity and projective-valuation argument in the responsible proof.
"""
import argparse
import importlib.util
import json
import time
from pathlib import Path


def m8(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return out


def mul(a, b):
    a0, a1, b0, b1 = a & 7, a >> 3, b & 7, b >> 3
    return (m8(a0, b0) ^ m8(a1, b1)) | (
        (m8(a0, b1) ^ m8(a1, b0) ^ m8(a1, b1)) << 3)


def power(a, n):
    out = 1
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out


def xor(items):
    out = 0
    for item in items:
        out ^= item
    return out


def pa(a, b):
    return [x ^ y for x, y in zip(a, b)]


def pm(a, b):
    out = [0] * len(a)
    for i, x in enumerate(a):
        for j in range(len(a) - i):
            out[i+j] ^= mul(x, b[j])
    return out


def constant(a, degree):
    return [a] + [0] * degree


def linear_power(a, b, n, degree):
    return [mul(power(a, n-j), power(b, j))
            if j <= n and (n & j) == j else 0
            for j in range(degree+1)]


def transverse(alpha, place, degree):
    omega = 8
    conjugates = [alpha, power(alpha, 4), power(alpha, 2)]
    matrix = []
    for i in range(3):
        row = []
        for j in range(3):
            value = xor(mul(conjugates[k], power(omega, ((i-j)*k) % 3))
                        for k in range(3))
            entry = constant(value, degree)
            if i == j:
                slope = power(omega, (i-place) % 3)
                entry[0] ^= slope
                if degree:
                    entry[1] = slope
            row.append(entry)
        matrix.append(row)
    return matrix


def product_jets(alpha, beta, n, place, degree):
    left = transverse(alpha, place, degree)
    right = transverse(beta, place, degree)
    diagonals = []
    for k in range(3):
        slope = power(8, (k-place) % 3)
        diagonals.append(linear_power(1 ^ slope, slope, n, degree))
    result = []
    for i in range(3):
        row = []
        for j in range(3):
            entry = constant(0, degree)
            for k in range(3):
                entry = pa(entry, pm(pm(left[i][k], diagonals[k]), right[k][j]))
            row.append(entry)
        result.append(row)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--jet-order', type=int, default=2, choices=range(1, 9))
    parser.add_argument('--seconds', type=float, default=120)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    degree = args.jet_order
    period = 3 * (1 << degree.bit_length())
    start = time.monotonic()
    assert power(2, 3) ^ 2 ^ 1 == 0
    assert mul(8, 8) ^ 8 ^ 1 == 0
    assert all(power(a, 63) == 1 for a in range(1, 64))
    letters = dict(zip('abdefg', [power(2, e) for e in (4, 3, 5, 6, 1, 2)]))
    inverse_letters = {value: key for key, value in letters.items()}
    for alpha in letters.values():
        assert all(transverse(alpha, 0, degree)[i][j][0]
                   for i in range(3) for j in range(3) if i != j)
    records = []
    stopped = False
    for p, alpha in letters.items():
        for q, beta in letters.items():
            for n in range(degree+1, degree+1+period):
                if time.monotonic()-start > args.seconds:
                    stopped = True
                    break
                entries = [[], [], []]
                for place in range(3):
                    matrix = product_jets(alpha, beta, n, place, degree)
                    assert matrix == product_jets(alpha, beta, n+period, place, degree)
                    for i in range(3):
                        for j in range(3):
                            if i == j:
                                continue
                            category = 1 if i == place else 2 if j == place else 0
                            entries[category].append([place, i, j, matrix[i][j]])
                vals = [[next((k for k, x in enumerate(e[3]) if x), degree+1)
                         for e in group] for group in entries]
                minima = [min(group) for group in vals]
                inconsistent = any(any(v != m for v in group)
                                   for m, group in zip(minima, vals))
                known = all(v <= degree for v in minima)
                gamma = mul(alpha, beta)
                target_trace = gamma ^ power(gamma, 2) ^ power(gamma, 4)
                assert target_trace in (0, 1)
                diagonal_bound = (2 * (minima[1] + minima[2]) + target_trace - 1
                                  if minima[1] <= degree and minima[2] <= degree else None)
                records.append({'p': p, 'q': q, 'n_residue': n % period,
                                'representative': n, 'entries': entries,
                                'valuation_minima': minima,
                                'inconsistent_target_valuations': inconsistent,
                                'all_minima_known': known,
                                'character_target': 'cyclic' if gamma == 1 else 'transverse',
                                'target_trace': target_trace,
                                'n_upper_bound_from_diagonal': diagonal_bound,
                                'only_possible_n_from_norm': sum(minima)-1 if known else None,
                                'cyclic_target_excluded': any(v <= degree for v in minima)})
            if stopped:
                break
        if stopped:
            break
    unknown = [r for r in records if r['character_target'] == 'transverse'
               and not r['inconsistent_target_valuations']
               and not r['all_minima_known'] and r['n_upper_bound_from_diagonal'] is None]
    candidates = [r for r in records if not r['inconsistent_target_valuations']
                  and r['character_target'] == 'transverse'
                  and r['all_minima_known']
                  and r['only_possible_n_from_norm'] >= degree+1
                  and r['only_possible_n_from_norm'] % period == r['n_residue']]
    unresolved_bounds = [r for r in records if r['character_target'] == 'transverse'
                         and not r['inconsistent_target_valuations']
                         and not r['all_minima_known']
                         and r['n_upper_bound_from_diagonal'] is not None
                         and any(n % period == r['n_residue']
                                 for n in range(degree+1, r['n_upper_bound_from_diagonal']+1))]
    spec = importlib.util.spec_from_file_location('gardam_cyclic_word_interface',
                                                 Path(__file__).with_name('verify.py'))
    words = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(words)

    def cword(exponent):
        return 'c' * exponent if exponent >= 0 else 'C' * (-exponent)

    exceptions = []
    for record in candidates:
        n = record['only_possible_n_from_norm']
        h, left, right = record['valuation_minima']
        gamma = mul(letters[record['p']], letters[record['q']])
        target = (left-h, inverse_letters[gamma], right-h)
        lhs = words.normal_form(record['p']+cword(n)+record['q'])
        rhs = words.normal_form(cword(target[0])+target[1]+cword(target[2]))
        exceptions.append({'p': record['p'], 'q': record['q'], 'n': n,
                           'target': target, 'left_normal_form': lhs,
                           'right_normal_form': rhs, 'equal': lhs == rhs})
    base_cases = []
    if not stopped:
        for n in range(3):
            for p, alpha in letters.items():
                for q, beta in letters.items():
                    lhs = words.normal_form(p+cword(n)+q)
                    gamma = mul(alpha, beta)
                    trials = []
                    if gamma == 1:
                        target_list = [(h, n+2-3*h, '', 0)
                                       for h in range((n+2)//2+1)]
                    else:
                        trace = gamma ^ power(gamma, 2) ^ power(gamma, 4)
                        target_list = [(h, a, inverse_letters[gamma], n+1-3*h-a)
                                       for h in range((n+1+trace)//2+1)
                                       for a in range(-h, n+2-2*h)]
                    for h, a, r, b in target_list:
                        rhs = words.normal_form(cword(a)+r+cword(b))
                        trials.append({'central_exponent': h, 'target': [a, r, b],
                                       'right_normal_form': rhs, 'equal': lhs == rhs})
                    base_cases.append({'p': p, 'q': q, 'n': n,
                                       'left_normal_form': lhs, 'trials': trials})
    out = {'jet_order': degree, 'period': period, 'n_min': degree+1,
           'status': 'resource_stop' if stopped else 'complete',
           'records': records, 'unresolved_records': len(unknown),
           'possible_positive_n_records': len(candidates),
           'unresolved_bounded_n_records': len(unresolved_bounds),
           'finite_jet_candidates': exceptions,
           'base_cases': base_cases,
           'base_case_hits': [{'p': r['p'], 'q': r['q'], 'n': r['n'], 'target': t['target']}
                              for r in base_cases for t in r['trials'] if t['equal']],
           'all_cyclic_targets_excluded': all(r['cyclic_target_excluded'] for r in records),
           'elapsed_seconds': time.monotonic()-start}
    output = args.output or (Path(__file__).resolve().parents[2] / 'outputs' /
                            Path(__file__).resolve().parent.name / 'cyclic_laurent_probe.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in out.items() if k not in ('records', 'base_cases')}, indent=2))
    for r in unknown+candidates+unresolved_bounds:
        print(json.dumps({k: v for k, v in r.items() if k != 'entries'}))


if __name__ == '__main__':
    main()
