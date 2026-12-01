"""Exact QQ certificate test on one fixed inverse-closed six-label support.

This program does not modify or widen the earlier five-label or flag probes.
It stops after the quadratic-multiplier test, with no nonlinear solving.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

from verify import inverse, normal_form


LABELS = ("a", "A", "b", "B", "bb", "BB")
SIZE = len(LABELS)
ZERO = (0,) * SIZE
NORMALIZATIONS = {}


def nf(word):
    result = normal_form(word)
    NORMALIZATIONS[word] = result
    return result


def increment(exponents, *indices):
    result = list(exponents)
    for i in indices:
        result[i] += 1
    return tuple(result)


def clean(rows):
    return {word: {m: c for m, c in row.items() if c}
            for word, row in rows.items() if any(row.values())}


def add_term(rows, word, z_exp, w_index, coefficient):
    rows[nf(word)][(z_exp, w_index)] += coefficient


def direct_h():
    rows = defaultdict(lambda: defaultdict(int))
    for i, j in product(range(SIZE), repeat=2):
        exp = increment(ZERO, i)
        add_term(rows, LABELS[i] + inverse(LABELS[j]), exp, j, 1)
        add_term(rows, inverse(LABELS[j]) + LABELS[i], exp, j, -1)
    return clean(rows)


def direct_e():
    rows = defaultdict(lambda: defaultdict(int))
    for i, j, k, star in product(range(SIZE), repeat=4):
        seq = (LABELS[i], LABELS[j], LABELS[k])
        exp = increment(ZERO, i, j, k)
        for position, coefficient in enumerate((-1, 3, -3, 1)):
            word = ("".join(seq[:position]) + inverse(LABELS[star])
                    + "".join(seq[position:]))
            add_term(rows, word, exp, star, coefficient)
    return clean(rows)


def commute_with_d(rows):
    result = defaultdict(lambda: defaultdict(int))
    for word, polynomial in rows.items():
        for (z_exp, w_index), coefficient in polynomial.items():
            for i, label in enumerate(LABELS):
                exp = increment(z_exp, i)
                add_term(result, label + word, exp, w_index, coefficient)
                add_term(result, word + label, exp, w_index, -coefficient)
    return clean(result)


def recursive_commutators():
    initial = defaultdict(lambda: defaultdict(int))
    for j, label in enumerate(LABELS):
        add_term(initial, inverse(label), ZERO, j, 1)
    h = commute_with_d(clean(initial))
    return h, commute_with_d(commute_with_d(h))


def evaluate_row(row, z, w):
    total = 0
    for (exp, j), c in row.items():
        value = c * w[j]
        for zi, degree in zip(z, exp):
            value *= zi ** degree
        total += value
    return total


def add_scaled(dst, src, scale):
    if not scale:
        return
    for key, value in src.items():
        updated = dst.get(key, Fraction(0)) + scale * value
        if updated:
            dst[key] = updated
        else:
            dst.pop(key, None)


def dot(left, right):
    return sum((c * right.get(j, Fraction(0)) for j, c in left.items()), Fraction(0))


def reconstruct(combination, original_rows):
    result = {}
    for i, c in combination.items():
        add_scaled(result, original_rows[i], c)
    return result


def echelon_rows(original_rows):
    basis = {}
    for index, row in enumerate(original_rows):
        value = {j: Fraction(c) for j, c in row.items()}
        combination = {index: Fraction(1)}
        while value:
            pivot = min(value)
            if pivot not in basis:
                scale = 1 / value[pivot]
                value = {j: c * scale for j, c in value.items()}
                combination = {j: c * scale for j, c in combination.items()}
                basis[pivot] = (value, combination)
                break
            old, old_combination = basis[pivot]
            scale = value[pivot]
            add_scaled(value, old, -scale)
            add_scaled(combination, old_combination, -scale)
        assert reconstruct(combination, original_rows) == value
    for value, combination in basis.values():
        assert reconstruct(combination, original_rows) == value
    return dict(sorted(basis.items()))


def reduce_target(target, basis):
    value = {j: Fraction(c) for j, c in target.items()}
    combination = {}
    for pivot, (row, old_combination) in basis.items():
        scale = value.get(pivot, Fraction(0))
        if scale:
            add_scaled(value, row, -scale)
            add_scaled(combination, old_combination, scale)
    assert not (set(value) & set(basis))
    return value, combination


def separator(remainder, basis, original_rows, target):
    free = min(remainder)
    functional = {free: Fraction(1)}
    for pivot in reversed(basis):
        row = basis[pivot][0]
        value = -sum((c * functional.get(j, Fraction(0))
                      for j, c in row.items() if j != pivot), Fraction(0))
        if value:
            functional[pivot] = value
    assert all(dot(row, functional) == 0 for row in original_rows)
    pairing = dot(target, functional)
    assert pairing == remainder[free] and pairing != 0
    return functional, pairing


def rational_entries(values):
    return [[j, c.numerator, c.denominator] for j, c in sorted(values.items()) if c]


def integer_rows(rows, columns):
    return [{columns[m]: c for m, c in row.items()} for _, row in sorted(rows.items())]


def run():
    normalized = [nf(word) for word in LABELS]
    assert normalized == ["a", "A", "b", "B", "F", "f"]
    assert len(set(normalized)) == SIZE
    assert set(normalized) == {nf(inverse(w)) for w in LABELS}
    h, e = direct_h(), direct_e()
    hr, er = recursive_commutators()
    assert h == hr and e == er
    control = (1, 1, 2, 2, 3, 3)
    assert all(evaluate_row(row, control, control) == 0 for row in h.values())
    assert all(evaluate_row(row, control, control) == 0 for row in e.values())
    assert not any(len(row) == 1 for row in e.values())

    e_basis = [(increment(ZERO, *triple), j)
               for triple in combinations_with_replacement(range(SIZE), 3)
               for j in range(SIZE)]
    h_basis = [(increment(ZERO, i), j) for i in range(SIZE) for j in range(SIZE)]
    assert len(e_basis) == len(set(e_basis)) == 336
    e_columns = {m: j for j, m in enumerate(e_basis)}
    h_columns = {m: j for j, m in enumerate(h_basis)}
    original_rows = integer_rows(e, e_columns)
    echelon = echelon_rows(original_rows)
    for row in original_rows:
        remainder, combination = reduce_target(row, echelon)
        assert not remainder and reconstruct(combination, original_rows) == row

    tests = []
    summaries = []
    for h_index, (word, row) in enumerate(sorted(h.items())):
        successful = []
        for r, s in combinations_with_replacement(range(SIZE), 2):
            target = {e_columns[(increment(exp, r, s), j)]: c
                      for (exp, j), c in row.items()}
            remainder, combination = reduce_target(target, echelon)
            reconstructed = reconstruct(combination, original_rows)
            add_scaled(reconstructed, remainder, Fraction(1))
            assert reconstructed == target
            entry = {"H_row": h_index, "H_word": word, "multiplier": [r, s],
                     "member": not remainder,
                     "target_integer_entries": sorted(target.items())}
            if not remainder:
                assert reconstruct(combination, original_rows) == target
                entry["E_row_combination"] = rational_entries(combination)
                successful.append([r, s])
            else:
                functional, pairing = separator(remainder, echelon, original_rows, target)
                entry["separating_functional"] = rational_entries(functional)
                entry["target_pairing"] = [pairing.numerator, pairing.denominator]
                entry["nonzero_echelon_remainder"] = rational_entries(remainder)
            tests.append(entry)
        summaries.append({"H_row": h_index, "H_word": word,
                          "successful_multipliers": successful})

    uncovered = [row for row in summaries if not row["successful_multipliers"]]
    selected_certificates = []
    for row in summaries:
        successful_tests = [test for test in tests
                            if test["H_row"] == row["H_row"] and test["member"]]
        if successful_tests:
            selected = min(successful_tests,
                           key=lambda test: (len(test["E_row_combination"]),
                                             sum(abs(n) + d for _, n, d in test["E_row_combination"]),
                                             test["multiplier"]))
            selected_certificates.append({"H_word": row["H_word"],
                                          "multiplier": selected["multiplier"],
                                          "E_row_combination": selected["E_row_combination"]})
    encode_basis = lambda basis: [{"z_exponents": exp, "w_index": j} for exp, j in basis]
    encode_rows = lambda words, rows: [{"group_normal_word": word,
                                      "entries": sorted(row.items())}
                                     for word, row in zip(words, rows)]
    return {
        "input": {"literal_labels": LABELS, "normal_labels": normalized,
                  "scope": "all six complex coefficients nonzero, usual adjoint"},
        "basis": {"E": encode_basis(e_basis), "H": encode_basis(h_basis)},
        "E_integer_rows": encode_rows(sorted(e), original_rows),
        "H_integer_rows": encode_rows(sorted(h), integer_rows(h, h_columns)),
        "group_normalizations": dict(sorted(NORMALIZATIONS.items())),
        "selfadjoint_control": {"real_coefficients": control, "all_H_and_E_rows_zero": True},
        "echelon_basis": [{"pivot": p, "rational_row": rational_entries(row),
                            "E_row_combination": rational_entries(comb)}
                           for p, (row, comb) in echelon.items()],
        "tests": tests, "H_summaries": summaries,
        "selected_certificates": selected_certificates,
        "uncovered_H_rows": uncovered,
        "counts": {"E_columns": 336, "H_columns": 36,
                   "E_occurrences": 4 * SIZE**4, "H_occurrences": 2 * SIZE**2,
                   "E_nonzero_rows": len(e), "H_nonzero_rows": len(h),
                   "E_monomial_rows": 0, "E_QQ_rank": len(echelon),
                   "quadratic_multipliers_per_H": 21, "membership_tests": len(tests),
                   "members": sum(t["member"] for t in tests),
                   "nonmembers": sum(not t["member"] for t in tests),
                   "uncovered_H_coefficients": len(uncovered),
                   "normalizations_used": len(NORMALIZATIONS)},
        "validation": {"direct_and_recursive_polynomials_equal": True,
                       "every_echelon_row_reconstructed_from_E": True,
                       "every_E_row_reduced_to_zero": True,
                       "every_success_reconstructed_from_original_E_rows": True,
                       "every_separator_annihilates_all_E_rows": True,
                       "every_separator_is_nonzero_on_its_target": True},
        "outcome": ("C95 v2 quadratic-multiplier certificate succeeds for the full six-label support."
                    if not uncovered else
                    "C95 v2 quadratic-multiplier certificate fails for the listed H coefficients; genuine-adjoint solvability is not decided."),
        "not_run": ["proper support faces", "nonlinear or Groebner solving", "any enlarged support"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2]
                        / "outputs" / "Yin_J_A0005" / "normality_symmetric_probe.json")
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ("input", "selfadjoint_control", "counts",
                                                  "uncovered_H_rows", "outcome", "not_run")}, indent=2))
    print(f"Output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
