"""Exact triple-commutator test on the fixed five-label Gardam support.

No support growth, parameter scan, or real/nonlinear solver is performed.
The two polynomial constructions are compared before any result is emitted.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

from verify import inverse, normal_form


LABELS = ("a", "A", "b", "B", "bb")
ZERO = (0,) * 5
NORMALIZATIONS = {}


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
    return {word: {monomial: coefficient for monomial, coefficient in row.items()
                   if coefficient}
            for word, row in rows.items() if any(row.values())}


def add_term(rows, word, z_exp, w_index, coefficient):
    rows[nf(word)][(z_exp, w_index)] += coefficient


def direct_h():
    rows = defaultdict(lambda: defaultdict(int))
    for i, j in product(range(5), repeat=2):
        exp = increment(ZERO, i)
        add_term(rows, LABELS[i] + inverse(LABELS[j]), exp, j, 1)
        add_term(rows, inverse(LABELS[j]) + LABELS[i], exp, j, -1)
    return clean(rows)


def direct_e():
    rows = defaultdict(lambda: defaultdict(int))
    for i, j, k, star in product(range(5), repeat=4):
        unstarred = (LABELS[i], LABELS[j], LABELS[k])
        exp = increment(ZERO, i, j, k)
        for position, coefficient in enumerate((-1, 3, -3, 1)):
            word = ("".join(unstarred[:position]) + inverse(LABELS[star])
                    + "".join(unstarred[position:]))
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


def serialize_rows(rows, column_index):
    return [{"group_normal_word": word,
             "entries": [[column_index[monomial], coefficient]
                         for monomial, coefficient in sorted(
                             row.items(), key=lambda item: column_index[item[0]])]}
            for word, row in sorted(rows.items())]


def run():
    normalized_labels = [nf(word) for word in LABELS]
    assert len(set(normalized_labels)) == 5
    assert normalized_labels == ["a", "A", "b", "B", "F"]
    assert all(nf(label + inverse(label)) == "" for label in LABELS)

    h = direct_h()
    e = direct_e()
    h_recursive, e_recursive = recursive_commutators()
    assert h == h_recursive
    assert e == e_recursive

    z_triples = list(combinations_with_replacement(range(5), 3))
    e_basis = [(increment(ZERO, *triple), j) for triple in z_triples for j in range(5)]
    h_basis = [(increment(ZERO, i), j) for i in range(5) for j in range(5)]
    assert len(e_basis) == len(set(e_basis)) == 175
    e_column = {monomial: i for i, monomial in enumerate(e_basis)}
    h_column = {monomial: i for i, monomial in enumerate(h_basis)}
    assert all(monomial in e_column for row in e.values() for monomial in row)
    assert all(monomial in h_column for row in h.values() for monomial in row)

    single_rows = sorted((word for word, row in e.items() if len(row) == 1),
                         key=lambda word: (len(word), word))
    if not single_rows:
        raise RuntimeError("No monomial row: the assigned quadratic row-space stage is required before publication.")
    selected = single_rows[0]
    (z_exp, w_index), coefficient = next(iter(e[selected].items()))
    # Independently reconstruct this row from the iterated-commutator result,
    # whose intermediate group words were normalized after each multiplication.
    assert e_recursive[selected] == {(z_exp, w_index): coefficient}
    assert coefficient != 0
    selected_occurrences = []
    reconstructed = defaultdict(int)
    for i, j, k, star in product(range(5), repeat=4):
        unstarred = (LABELS[i], LABELS[j], LABELS[k])
        exp = increment(ZERO, i, j, k)
        for position, term_coefficient in enumerate((-1, 3, -3, 1)):
            word = ("".join(unstarred[:position]) + inverse(LABELS[star])
                    + "".join(unstarred[position:]))
            if nf(word) == selected:
                reconstructed[(exp, star)] += term_coefficient
                selected_occurrences.append({"unstarred_indices": [i, j, k],
                                             "star_index": star,
                                             "star_position": position,
                                             "integer_coefficient": term_coefficient,
                                             "literal_word": word})
    assert {m: c for m, c in reconstructed.items() if c} == e[selected]

    basis_json = lambda basis: [{"z_exponents": exp, "w_index": j} for exp, j in basis]
    return {
        "input": {"literal_labels": LABELS, "normal_labels": normalized_labels,
                  "coefficient_scope": "all five coefficients nonzero in C, with w_i=conjugate(z_i)"},
        "basis": {"E": basis_json(e_basis), "H": basis_json(h_basis)},
        "E_integer_rows": serialize_rows(e, e_column),
        "H_integer_rows": serialize_rows(h, h_column),
        "group_normalizations": dict(sorted(NORMALIZATIONS.items())),
        "counts": {"E_columns": 175, "H_columns": 25,
                   "E_occurrences_before_collection": 2500,
                   "H_occurrences_before_collection": 50,
                   "E_nonzero_group_rows": len(e), "H_nonzero_group_rows": len(h),
                   "E_monomial_rows": len(single_rows),
                   "distinct_normalizations_used": len(NORMALIZATIONS)},
        "certificate": {"kind": "nonzero_monomial_E_row",
                        "group_normal_word": selected,
                        "E_column": e_column[(z_exp, w_index)],
                        "integer_coefficient": coefficient,
                        "z_exponents": z_exp, "w_index": w_index,
                        "all_occurrences_at_selected_word": selected_occurrences,
                        "all_monomial_group_rows": single_rows},
        "validation": {"direct_binomial_expansion_equals_three_recursive_commutators": True,
                       "selected_row_reconstructed_from_recursive_result": True},
        "outcome": "No full-support solution of E=0 on the fixed five labels; normality implication is vacuous.",
        "not_run": ["quadratic multiplier row-space tests", "proper support faces",
                    "Groebner or real-adjoint solver", "any enlarged support"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2]
                        / "outputs" / "Yin_J_A0005" / "normality_probe.json")
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    summary = {key: result[key] for key in ("input", "counts", "validation", "outcome", "not_run")}
    summary["certificate"] = {key: value for key, value in result["certificate"].items()
                              if key != "all_monomial_group_rows"}
    print(json.dumps(summary, indent=2))
    print(f"Output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
