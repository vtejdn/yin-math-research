"""Exact jets and finite exceptions for b c^n a^2 = c^i a c^j.

Default: order-two jets, 12 positive and 4 negative residue representatives,
five finite exceptional exponents, and a 120-second cooperative time cap.
All-integer coverage depends on the proofs in the responsible draft/material.
"""
import argparse
import importlib.util
import json
import time
from pathlib import Path


def load_neighbor(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


F = load_neighbor('cyclic_three_field_helpers', 'cyclic_laurent_probe.py')
WORDS = load_neighbor('cyclic_three_word_helpers', 'verify.py')
DEGREE = 2


def psum(items):
    out = F.constant(0, DEGREE)
    for item in items:
        out = F.pa(out, item)
    return out


def mm(left, right):
    return [[psum(F.pm(left[i][k], right[k][j]) for k in range(3))
             for j in range(3)] for i in range(3)]


def pp(poly, n):
    out = F.constant(1, DEGREE)
    while n:
        if n & 1:
            out = F.pm(out, poly)
        poly = F.pm(poly, poly)
        n >>= 1
    return out


def matrix_jets(n, place, negative=False):
    left = F.transverse(F.power(2, 3), place, DEGREE)
    a = F.transverse(F.power(2, 4), place, DEGREE)
    right = mm(a, a)
    ds = []
    for k in range(3):
        slope = F.power(8, (k-place) % 3)
        ds.append([1 ^ slope, slope, 0])
    if negative:
        ds = [F.pm(ds[(k+1) % 3], ds[(k+2) % 3]) for k in range(3)]
    diagonal = [[pp(ds[i], n) if i == j else F.constant(0, DEGREE)
                 for j in range(3)] for i in range(3)]
    return mm(mm(left, diagonal), right)


def cword(n):
    return 'c' * n if n >= 0 else 'C' * (-n)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seconds', type=float, default=120)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    records, finite = [], []
    stopped = False
    for negative, period in ((False, 12), (True, 4)):
        for n in range(3, 3+period):
            if time.monotonic()-start > args.seconds:
                stopped = True
                break
            groups = [[], [], []]
            for place in range(3):
                matrix = matrix_jets(n, place, negative)
                assert matrix == matrix_jets(n+period, place, negative)
                for i in range(3):
                    for j in range(3):
                        if i == j:
                            continue
                        category = 1 if i == place else 2 if j == place else 0
                        groups[category].append([place, i, j, matrix[i][j]])
            vals = [[next((k for k, x in enumerate(e[3]) if x), 3)
                     for e in group] for group in groups]
            minima = [min(group) for group in vals]
            records.append({'sign': 'negative' if negative else 'positive',
                            'representative_magnitude': n, 'period': period,
                            'residue': n % period, 'entries': groups,
                            'valuation_minima': minima,
                            'all_category_entries_equal': all(min(v) == max(v) for v in vals),
                            'all_minima_known': all(v < 3 for v in minima),
                            'norm_rhs': '2*m+2' if negative else 'n+2'})
        if stopped:
            break
    if not stopped:
        for n in range(-2, 3):
            if time.monotonic()-start > args.seconds:
                stopped = True
                break
            k = n+2 if n >= 0 else -2*n+2
            lhs = WORDS.normal_form('b'+cword(n)+'aa')
            trials = []
            for h in range(k//2+1):
                for i in range(-h, k-2*h+1):
                    j = k-3*h-i
                    rhs = WORDS.normal_form(cword(i)+'a'+cword(j))
                    trials.append({'central_exponent_after_clearing': h,
                                   'i': i, 'j': j, 'right_normal_form': rhs,
                                   'equal': lhs == rhs})
            finite.append({'n': n, 'norm_count': k,
                           'left_normal_form': lhs, 'trials': trials})
    hits = [{'n': row['n'], 'i': trial['i'], 'j': trial['j']}
            for row in finite for trial in row['trials'] if trial['equal']]
    if not stopped:
        assert len(records) == 16 and len(finite) == 5
        assert all(r['all_category_entries_equal'] and r['all_minima_known'] for r in records)
        assert all(sum(r['valuation_minima']) <= 2 for r in records if r['sign'] == 'positive')
        assert all(r['valuation_minima'] == [1, 2, 0] for r in records if r['sign'] == 'negative')
        assert hits == [{'n': 0, 'i': -1, 'j': 0}]
    result = {'status': 'resource_stop' if stopped else 'complete',
              'jet_order': 2, 'records': records, 'finite_cases': finite,
              'finite_hits': hits, 'elapsed_seconds': time.monotonic()-start}
    output = args.output or (Path(__file__).resolve().parents[2] / 'outputs' /
                            Path(__file__).resolve().parent.name / 'cyclic_three_transverse_probe.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k not in ('records', 'finite_cases')}, indent=2))
    for record in records:
        print(record['sign'], record['residue'], record['valuation_minima'])


if __name__ == '__main__':
    main()
