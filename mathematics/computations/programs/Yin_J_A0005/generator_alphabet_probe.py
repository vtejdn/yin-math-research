"""Bounded exact square-certificate test on all fourteen triangle letters.

The certificate phase is capped at 120 seconds and 500000 stored nonzero
linear-algebra entries, including original rows and certificate combinations.
A cap produces an unfinished calculation, never a nonmembership verdict.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json
from math import gcd
from pathlib import Path
from time import monotonic

from verify import inverse, normal_form
import normality_symmetric_probe as six


LABELS = tuple("abcdefgABCDEFG")
SIZE = len(LABELS)
ZERO = (0,) * SIZE
NORMALIZATIONS = {}
SECONDS_CAP = 120
NNZ_CAP = 500000


def nf(word):
    value = normal_form(word)
    NORMALIZATIONS[word] = value
    return value


def increment(exponents, *indices):
    result = list(exponents)
    for i in indices:
        result[i] += 1
    return tuple(result)


def clean(rows):
    return {word: {m: c for m, c in row.items() if c}
            for word, row in rows.items() if any(row.values())}


def add_term(rows, word, exponents, star, coefficient):
    rows[nf(word)][(exponents, star)] += coefficient


def direct_rows():
    h = defaultdict(lambda: defaultdict(int))
    e = defaultdict(lambda: defaultdict(int))
    for i, j in product(range(SIZE), repeat=2):
        exp = increment(ZERO, i)
        add_term(h, LABELS[i] + inverse(LABELS[j]), exp, j, 1)
        add_term(h, inverse(LABELS[j]) + LABELS[i], exp, j, -1)
    for i, j, k, star in product(range(SIZE), repeat=4):
        seq = (LABELS[i], LABELS[j], LABELS[k])
        exp = increment(ZERO, i, j, k)
        for position, coefficient in enumerate((-1, 3, -3, 1)):
            word = ("".join(seq[:position]) + inverse(LABELS[star])
                    + "".join(seq[position:]))
            add_term(e, word, exp, star, coefficient)
    return clean(h), clean(e)


def commute(rows):
    result = defaultdict(lambda: defaultdict(int))
    for word, polynomial in rows.items():
        for (exp, star), coefficient in polynomial.items():
            for i, label in enumerate(LABELS):
                updated = increment(exp, i)
                add_term(result, label + word, updated, star, coefficient)
                add_term(result, word + label, updated, star, -coefficient)
    return clean(result)


def recursive_rows():
    initial = defaultdict(lambda: defaultdict(int))
    for j, label in enumerate(LABELS):
        add_term(initial, inverse(label), ZERO, j, 1)
    h = commute(clean(initial))
    return h, commute(commute(h))


def evaluate(row, coefficients):
    result = 0
    for (exp, star), c in row.items():
        value = c * coefficients[star]
        for x, degree in zip(coefficients, exp):
            value *= x**degree
        result += value
    return result


def restrict_to_six(rows):
    selected = [LABELS.index(normal_form(word)) for word in six.LABELS]
    inverse_index = {i: j for j, i in enumerate(selected)}
    restricted = {}
    for word, row in rows.items():
        new_row = {}
        for (exp, star), c in row.items():
            if star not in inverse_index or any(degree and i not in inverse_index
                                               for i, degree in enumerate(exp)):
                continue
            key = (tuple(exp[i] for i in selected), inverse_index[star])
            new_row[key] = c
        if new_row:
            restricted[word] = new_row
    return restricted


def add_scaled(dst, src, scale):
    if not scale:
        return
    for key, value in src.items():
        updated = dst.get(key, Fraction(0)) + scale * value
        if updated:
            dst[key] = updated
        else:
            dst.pop(key, None)


def reconstruct(combination, rows):
    result = {}
    for i, c in combination.items():
        add_scaled(result, rows[i], c)
    return result


def dot(left, right):
    return sum((c * right.get(j, Fraction(0)) for j, c in left.items()), Fraction(0))


def rational_entries(values):
    return [[j, c.numerator, c.denominator] for j, c in sorted(values.items()) if c]


def primitive(row):
    """Integer primitive direction and the signed integer scale."""
    content = 0
    for c in row.values():
        content = gcd(content, abs(c))
    if row[min(row)] < 0:
        content = -content
    return tuple((j, c // content) for j, c in sorted(row.items())), content


class ResourceCap(Exception):
    pass


class Budget:
    def __init__(self, base_nnz):
        self.started = monotonic()
        self.base_nnz = base_nnz
        self.certificate_nnz = 0
        self.high_water_nnz = base_nnz
        self.stop_reason = None

    def check(self, extra=0):
        total = self.base_nnz + self.certificate_nnz + extra
        self.high_water_nnz = max(self.high_water_nnz, total)
        elapsed = monotonic() - self.started
        if total > NNZ_CAP:
            self.stop_reason = "stored_nonzero_cap"
            raise ResourceCap
        if elapsed > SECONDS_CAP:
            self.stop_reason = "elapsed_seconds_cap"
            raise ResourceCap


def short_certificate(target, rows, direction_index, budget):
    key, scale = primitive(target)
    if key in direction_index:
        i, row_scale = direction_index[key]
        result = {i: Fraction(scale, row_scale)}
        assert reconstruct(result, rows) == target
        return result, "one_original_row"
    # If two rows cancel outside the target, their normalized outside parts
    # agree. Quotienting the remaining inside part by the target gives a key.
    # This is a sufficient two-row search; failure is not nonmembership.
    pivot = min(target)
    seen = {}
    stored = 0
    for i, row in enumerate(rows):
        outside = {j: c for j, c in row.items() if j not in target}
        if not outside:
            continue
        outside_key, row_scale = primitive(outside)
        inside = {j: Fraction(row.get(j, 0), row_scale) for j in target if row.get(j, 0)}
        along = inside.get(pivot, Fraction(0)) / target[pivot]
        quotient = dict(inside)
        add_scaled(quotient, target, -along)
        combined_key = (outside_key, tuple(sorted(quotient.items())))
        if combined_key in seen:
            old_i, old_scale, old_along = seen[combined_key]
            difference = along - old_along
            if difference:
                result = {i: 1 / (row_scale * difference),
                          old_i: -1 / (old_scale * difference)}
                assert reconstruct(result, rows) == target
                return result, "two_original_rows"
        else:
            budget.check(stored + len(outside_key) + len(quotient) + 2 + len(row) + len(target))
            seen[combined_key] = (i, row_scale, along)
            stored += len(outside_key) + len(quotient) + 2
        if i % 64 == 0:
            budget.check(stored + len(row) + len(target))
    return None, None


def eliminate(rows, budget, state):
    basis = state["basis"]
    stored = 0
    for i, original in enumerate(rows):
        budget.check(stored + 2 * len(original) + 1)
        row = {j: Fraction(c) for j, c in original.items()}
        combination = {i: Fraction(1)}
        while row:
            pivot = min(row)
            if pivot not in basis:
                scale = 1 / row[pivot]
                row = {j: c * scale for j, c in row.items()}
                combination = {j: c * scale for j, c in combination.items()}
                budget.check(stored + len(row) + len(combination))
                assert reconstruct(combination, rows) == row
                basis[pivot] = (row, combination)
                stored += len(row) + len(combination)
                break
            previous, old_combination = basis[pivot]
            scale = row[pivot]
            # Conservative upper bound before the sparse updates prevents
            # admitting more stored nonzero entries than the stated cap.
            budget.check(stored + len(row) + len(combination)
                         + len(previous) + len(old_combination))
            add_scaled(row, previous, -scale)
            add_scaled(combination, old_combination, -scale)
        assert reconstruct(combination, rows) == row
        state["processed_E_rows"] = i + 1
    state["basis_complete"] = True


def reduce_target(target, basis):
    value = {j: Fraction(c) for j, c in target.items()}
    combination = {}
    for pivot in sorted(basis):
        row, representation = basis[pivot]
        scale = value.get(pivot, Fraction(0))
        if scale:
            add_scaled(value, row, -scale)
            add_scaled(combination, representation, scale)
    assert not (set(value) & set(basis))
    return value, combination


def separating_functional(target, remainder, basis, rows):
    free = min(remainder)
    result = {free: Fraction(1)}
    for pivot in sorted(basis, reverse=True):
        row = basis[pivot][0]
        c = -sum((v * result.get(j, Fraction(0)) for j, v in row.items()
                  if j != pivot), Fraction(0))
        if c:
            result[pivot] = c
    assert all(dot(row, result) == 0 for row in rows)
    pairing = dot(target, result)
    assert pairing == remainder[free] and pairing != 0
    return result, pairing


def run():
    assert [nf(word) for word in LABELS] == list(LABELS)
    h, e = direct_rows()
    hr, er = recursive_rows()
    assert h == hr and e == er
    control = tuple(range(1, 8)) * 2
    assert all(evaluate(row, control) == 0 for row in h.values())
    assert all(evaluate(row, control) == 0 for row in e.values())
    assert not any(len(row) == 1 for row in e.values())
    assert restrict_to_six(h) == six.direct_h()
    assert restrict_to_six(e) == six.direct_e()
    del hr, er

    e_basis = [(increment(ZERO, *triple), j)
               for triple in combinations_with_replacement(range(SIZE), 3)
               for j in range(SIZE)]
    h_basis = [(increment(ZERO, i), j) for i in range(SIZE) for j in range(SIZE)]
    assert len(e_basis) == len(set(e_basis)) == 7840
    columns = {m: j for j, m in enumerate(e_basis)}
    h_columns = {m: j for j, m in enumerate(h_basis)}
    e_words = sorted(e)
    rows = [{columns[m]: c for m, c in e[word].items()} for word in e_words]
    h_words = sorted(h)
    h_rows = [{h_columns[m]: c for m, c in h[word].items()} for word in h_words]
    targets = []
    for hi, word in enumerate(h_words):
        appearing = sorted({i for exp, _ in h[word] for i, degree in enumerate(exp) if degree})
        for i in appearing:
            target = {columns[(increment(exp, i, i), star)]: c
                      for (exp, star), c in h[word].items()}
            targets.append({"H_row": hi, "H_word": word, "z_index": i,
                            "vector": target, "status": "not_tested"})
    base_nnz = sum(map(len, rows)) + sum(map(len, h_rows)) + sum(len(t["vector"]) for t in targets)
    # Integer polynomial rows no longer need a duplicate monomial-key copy.
    del e, h
    direction_index = {}
    direction_nnz = 0
    for i, row in enumerate(rows):
        key, scale = primitive(row)
        if key not in direction_index:
            direction_index[key] = (i, scale)
            direction_nnz += len(key) + 1
    budget = Budget(base_nnz + direction_nnz)
    state = {"basis": {}, "processed_E_rows": 0, "basis_complete": False}
    try:
        budget.check()
        for target in targets:
            combination, method = short_certificate(target["vector"], rows, direction_index, budget)
            if combination is not None:
                budget.check(len(combination))
                target.update(status="member", method=method, combination=combination)
                budget.certificate_nnz += len(combination)
            else:
                target["status"] = "short_search_unresolved"
        unresolved = [target for target in targets if target["status"] != "member"]
        if unresolved:
            direction_index.clear()
            budget.base_nnz -= direction_nnz
            eliminate(rows, budget, state)
            stored = sum(len(row) + len(c) for row, c in state["basis"].values())
            for target in unresolved:
                budget.check(stored + len(target["vector"]))
                remainder, combination = reduce_target(target["vector"], state["basis"])
                reconstructed = reconstruct(combination, rows)
                add_scaled(reconstructed, remainder, Fraction(1))
                assert reconstructed == target["vector"]
                if not remainder:
                    budget.check(stored + len(combination))
                    assert reconstruct(combination, rows) == target["vector"]
                    target.update(status="member", method="complete_sparse_QQ_elimination",
                                  combination=combination)
                    budget.certificate_nnz += len(combination)
                else:
                    functional, pairing = separating_functional(target["vector"], remainder,
                                                                state["basis"], rows)
                    budget.check(stored + len(functional))
                    target.update(status="nonmember", separator=functional, pairing=pairing)
                    budget.certificate_nnz += len(functional)
        budget.check()
    except ResourceCap:
        pass

    for target in targets:
        if target["status"] == "member":
            assert reconstruct(target["combination"], rows) == target["vector"]
    full_rows = []
    at_least_one = []
    for hi in range(len(h_words)):
        entries = [t for t in targets if t["H_row"] == hi]
        if all(t["status"] == "member" for t in entries):
            full_rows.append(hi)
        if any(t["status"] == "member" for t in entries):
            at_least_one.append(hi)
    encoded_targets = []
    for target in targets:
        entry = {k: v for k, v in target.items()
                 if k not in ("vector", "combination", "separator", "pairing")}
        entry["target_integer_entries"] = sorted(target["vector"].items())
        if "combination" in target:
            entry["E_row_combination"] = rational_entries(target["combination"])
        if "separator" in target:
            entry["separating_functional"] = rational_entries(target["separator"])
            entry["target_pairing"] = [target["pairing"].numerator, target["pairing"].denominator]
        encoded_targets.append(entry)
    basis_json = lambda basis: [{"z_exponents": exp, "w_index": j} for exp, j in basis]
    elapsed = monotonic() - budget.started
    return {
        "input": {"literal_labels": LABELS, "coefficient_scope": "arbitrary independent complex z,w, including zeros"},
        "basis": {"E": basis_json(e_basis), "H": basis_json(h_basis)},
        "E_integer_rows": [{"group_normal_word": word, "entries": sorted(row.items())}
                           for word, row in zip(e_words, rows)],
        "H_integer_rows": [{"group_normal_word": word, "entries": sorted(row.items())}
                           for word, row in zip(h_words, h_rows)],
        "group_normalizations": dict(sorted(NORMALIZATIONS.items())),
        "controls": {"full_support_selfadjoint_real_coefficients": control,
                     "selfadjoint_H_and_E_zero": True,
                     "direct_and_recursive_expansions_equal": True,
                     "six_label_specialization_equals_frozen_native_rows": True},
        "targets": encoded_targets,
        "partial_or_complete_echelon_basis": [
            {"pivot": p, "rational_row": rational_entries(row),
             "E_row_combination": rational_entries(c)}
            for p, (row, c) in sorted(state["basis"].items())],
        "resource_boundary": {"seconds_cap": SECONDS_CAP, "stored_nonzero_cap": NNZ_CAP,
                              "certificate_phase_elapsed_seconds": elapsed,
                              "conservative_nnz_high_water": budget.high_water_nnz,
                              "stop_reason": budget.stop_reason,
                              "E_rows_processed_by_elimination": state["processed_E_rows"],
                              "elimination_complete": state["basis_complete"]},
        "counts": {"E_columns": 7840, "H_columns": 196,
                   "E_raw_occurrences": 4 * SIZE**4, "H_raw_occurrences": 2 * SIZE**2,
                   "E_nonzero_rows": len(rows), "H_nonzero_rows": len(h_rows),
                   "E_monomial_rows": 0, "square_targets": len(targets),
                   "members": sum(t["status"] == "member" for t in targets),
                   "exact_nonmembers": sum(t["status"] == "nonmember" for t in targets),
                   "unresolved": sum(t["status"] not in ("member", "nonmember") for t in targets),
                   "H_rows_with_all_needed_squares": len(full_rows),
                   "H_rows_with_at_least_one_square": len(at_least_one),
                   "echelon_rank": len(state["basis"])},
        "fully_covered_H_words": [h_words[i] for i in full_rows],
        "H_words_with_no_successful_square": [word for i, word in enumerate(h_words) if i not in at_least_one],
        "outcome": ("All needed square certificates verified; zero-safe commutation implication is established on this fixed alphabet."
                    if len(full_rows) == len(h_words) else
                    "Only the recorded square certificates are established; the remaining target statuses have their exact individual scope."),
        "not_run": ["nonlinear or Groebner solving", "any enlarged support"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2]
                        / "outputs" / "Yin_J_A0005" / "generator_alphabet_probe.json")
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ("counts", "resource_boundary", "outcome")}, indent=2))
    print(f"Output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
