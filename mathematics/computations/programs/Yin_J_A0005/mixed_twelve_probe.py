"""Exact bounded square-certificate test on the mixed twelve-generator face.

The literal labels are abdefgABDEFG: the c and C coefficients vanish.
The second polynomial element uses inverse labels.  Genuine adjoints have
w=conjugate(z), with arbitrary zero coefficients allowed.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
from time import monotonic

from verify import inverse, normal_form
from generator_alphabet_probe import (Budget, ResourceCap, add_scaled, eliminate,
                                      primitive, rational_entries, reconstruct,
                                      reduce_target, separating_functional)


LABELS = tuple("abdefgABDEFG")
SIZE = len(LABELS)
ZERO = (0,) * SIZE
NORMALIZATIONS = {}


def nf(word):
    result = normal_form(word)
    NORMALIZATIONS[word] = result
    return result


def increment(exp, *indices):
    result = list(exp)
    for i in indices:
        result[i] += 1
    return tuple(result)


def clean(rows):
    return {word: {m: c for m, c in row.items() if c}
            for word, row in rows.items() if any(row.values())}


def add_term(rows, word, exp, star, coefficient):
    rows[nf(word)][(exp, star)] += coefficient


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
    out = defaultdict(lambda: defaultdict(int))
    for word, row in rows.items():
        for (exp, star), coefficient in row.items():
            for i, label in enumerate(LABELS):
                updated = increment(exp, i)
                add_term(out, label + word, updated, star, coefficient)
                add_term(out, word + label, updated, star, -coefficient)
    return clean(out)


def recursive_rows():
    initial = defaultdict(lambda: defaultdict(int))
    for j, label in enumerate(LABELS):
        add_term(initial, inverse(label), ZERO, j, 1)
    h = commute(clean(initial))
    return h, commute(commute(h))


def full_specialization(path, h, e):
    if not path.is_file():
        return {"status": "not_available", "path": str(path)}
    source = json.loads(path.read_text(encoding="utf-8"))
    full_labels = list("abcdefgABCDEFG")
    assert source["input"]["literal_labels"] == full_labels
    selected = [full_labels.index(label) for label in LABELS]
    inverse_index = {i: j for j, i in enumerate(selected)}
    for name, actual in (("H", h), ("E", e)):
        basis = source["basis"][name]
        restricted = {}
        for row in source[f"{name}_integer_rows"]:
            values = {}
            for col, c in row["entries"]:
                m = basis[col]
                exp, star = m["z_exponents"], m["w_index"]
                if star in inverse_index and not any(degree and i not in inverse_index
                                                       for i, degree in enumerate(exp)):
                    values[(tuple(exp[i] for i in selected), inverse_index[star])] = c
            if values:
                restricted[row["group_normal_word"]] = values
        assert restricted == actual
    return {"status": "complete_integer_rows_equal", "path": str(path),
            "full_alphabet_selected_indices": selected}


def residual_second_commutator(h):
    """Fixed-input deduction after H is supported at C,c; no new solver."""
    residual_labels = ("C", "c")
    selected = (("aaC", "a", 1), ("beB", "b", -2),
                ("dbD", "d", -2), ("edE", "e", -2),
                ("ffC", "f", 1), ("ggC", "g", 1))
    contributors = {word: [] for word, _, _ in selected}
    direct = defaultdict(lambda: defaultdict(int))
    for i, j, parameter in product(range(SIZE), range(SIZE), range(2)):
        left, right, central = LABELS[i], LABELS[j], residual_labels[parameter]
        exp = increment(ZERO, i, j)
        terms = ((left + right + central, 1),
                 (left + central + right, -2),
                 (central + left + right, 1))
        for raw, coefficient in terms:
            word = nf(raw)
            direct[word][(exp, parameter)] += coefficient
            if word in contributors:
                contributors[word].append({"left_z_index": i, "right_z_index": j,
                                           "residual_parameter": parameter,
                                           "raw_word": raw, "coefficient": coefficient})
    direct = clean(direct)
    recursive = commute(commute({word: {(ZERO, i): 1}
                                 for i, word in enumerate(residual_labels)}))
    assert direct == recursive
    # Substitute the original integer H_C,H_c polynomials and independently
    # compare two recursive commutators of precisely those original rows.
    substituted = defaultdict(lambda: defaultdict(int))
    for word, row in direct.items():
        for (exp, parameter), coefficient in row.items():
            for (hexp, star), hc in h[residual_labels[parameter]].items():
                total = tuple(a + b for a, b in zip(exp, hexp))
                substituted[word][(total, star)] += coefficient * hc
    assert clean(substituted) == commute(commute({word: h[word] for word in residual_labels}))
    basis = [(increment(ZERO, *pair), parameter)
             for pair in combinations_with_replacement(range(SIZE), 2)
             for parameter in range(2)]
    columns = {m: i for i, m in enumerate(basis)}
    assert len(basis) == len(columns) == 156
    certificates = []
    for word, label, coefficient in selected:
        i = LABELS.index(label)
        expected = {(increment(ZERO, i, i), 0): coefficient}
        assert direct[word] == expected
        rebuilt = defaultdict(int)
        for occurrence in contributors[word]:
            assert nf(occurrence["raw_word"]) == word
            exp = increment(ZERO, occurrence["left_z_index"], occurrence["right_z_index"])
            rebuilt[(exp, occurrence["residual_parameter"])] += occurrence["coefficient"]
        assert {m: c for m, c in rebuilt.items() if c} == expected
        certificates.append({"group_normal_word": word, "z_index": i,
                             "residual_parameter": 0, "coefficient": coefficient,
                             "all_raw_contributors": contributors[word]})
    assert all(not any(exp[6:]) for exp, _ in h["C"])
    return {"parameter_labels": ["alpha=H_C", "beta=H_c"],
            "basis": [{"z_exponents": exp, "residual_parameter": parameter}
                      for exp, parameter in basis],
            "integer_rows": [{"group_normal_word": word,
                              "entries": sorted((columns[m], c) for m, c in row.items())}
                             for word, row in sorted(direct.items())],
            "direct_raw_occurrences": 3 * SIZE**2 * 2,
            "nonzero_rows": len(direct),
            "direct_and_recursive_equal": True,
            "original_H_substitution_and_recursive_equal": True,
            "six_single_monomial_coefficients": certificates,
            "H_C_has_only_positive_unstarred_variables": True}


def run(full_control_path):
    assert [nf(word) for word in LABELS] == list(LABELS)
    assert {inverse(label) for label in LABELS} == set(LABELS)
    h, e = direct_rows()
    hr, er = recursive_rows()
    assert h == hr and e == er
    # The inverse-closed alphabet makes the all-ones element selfadjoint.
    # Check its normality on all actual integer rows, not by an injectivity claim.
    assert all(sum(row.values()) == 0 for row in h.values())
    assert all(sum(row.values()) == 0 for row in e.values())
    assert not any(len(row) == 1 for row in e.values())
    h_inverses = {}
    for word, row in h.items():
        inverse_word = nf(inverse(word))
        transposed = {}
        for (exp, star), coefficient in row.items():
            i = next(i for i, degree in enumerate(exp) if degree)
            assert exp == increment(ZERO, i)
            transposed[(increment(ZERO, star), i)] = coefficient
        assert h[inverse_word] == transposed
        h_inverses[word] = inverse_word
    full_control = full_specialization(full_control_path, h, e)
    residual = residual_second_commutator(h)
    del hr, er

    eb = [(increment(ZERO, *triple), j)
          for triple in combinations_with_replacement(range(SIZE), 3)
          for j in range(SIZE)]
    hb = [(increment(ZERO, i), j) for i in range(SIZE) for j in range(SIZE)]
    assert len(eb) == len(set(eb)) == 4368
    ec = {m: j for j, m in enumerate(eb)}
    hc = {m: j for j, m in enumerate(hb)}
    e_words, h_words = sorted(e), sorted(h)
    rows = [{ec[m]: c for m, c in e[word].items()} for word in e_words]
    h_rows = [{hc[m]: c for m, c in h[word].items()} for word in h_words]
    targets = []
    for hi, word in enumerate(h_words):
        appearing = sorted({i for exp, _ in h[word] for i, degree in enumerate(exp) if degree})
        for i in appearing:
            vector = {ec[(increment(exp, i, i), star)]: c for (exp, star), c in h[word].items()}
            targets.append({"H_row": hi, "H_word": word, "z_index": i,
                            "vector": vector, "status": "not_tested"})
    base = sum(map(len, rows)) + sum(map(len, h_rows)) + sum(len(t["vector"]) for t in targets)
    base += sum(len(row["entries"]) for row in residual["integer_rows"])
    base += sum(len(item["all_raw_contributors"])
                for item in residual["six_single_monomial_coefficients"])
    del h, e
    state = {"basis": {}, "processed_E_rows": 0, "basis_complete": False}
    budget = Budget(base)
    try:
        index = {}
        index_nnz = 0
        for i, row in enumerate(rows):
            key, scale = primitive(row)
            if key not in index:
                budget.check(index_nnz + len(key) + 1)
                index[key] = (i, scale)
                index_nnz += len(key) + 1
        for target in targets:
            budget.check(index_nnz + len(target["vector"]))
            key, scale = primitive(target["vector"])
            if key in index:
                i, row_scale = index[key]
                combination = {i: Fraction(scale, row_scale)}
                assert reconstruct(combination, rows) == target["vector"]
                target.update(status="member", method="one_original_row", combination=combination)
                budget.certificate_nnz += 1
            else:
                target["status"] = "direct_row_unresolved"
        index.clear()
        unresolved = [t for t in targets if t["status"] != "member"]
        if unresolved:
            eliminate(rows, budget, state)
            stored = sum(len(row) + len(comb) for row, comb in state["basis"].values())
            for target in unresolved:
                budget.check(stored + len(target["vector"]))
                remainder, combination = reduce_target(target["vector"], state["basis"])
                rebuilt = reconstruct(combination, rows)
                add_scaled(rebuilt, remainder, Fraction(1))
                assert rebuilt == target["vector"]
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
    covered = []
    at_least_one = []
    for hi in range(len(h_words)):
        ts = [t for t in targets if t["H_row"] == hi]
        if all(t["status"] == "member" for t in ts):
            covered.append(h_words[hi])
        if any(t["status"] == "member" for t in ts):
            at_least_one.append(h_words[hi])
    inverse_pair_cover = []
    uncovered_pairs = []
    seen = set()
    for word in h_words:
        if word in seen:
            continue
        opposite = h_inverses[word]
        seen.update((word, opposite))
        choices = []
        for candidate in (word, opposite):
            if candidate in covered:
                candidate_tests = [t for t in targets if t["H_word"] == candidate]
                cost = (sum(len(t["combination"]) for t in candidate_tests),
                        sum(abs(c.numerator) + c.denominator
                            for t in candidate_tests for c in t["combination"].values()),
                        candidate)
                choices.append((cost, candidate, candidate_tests))
        if not choices:
            uncovered_pairs.append([word, opposite])
        else:
            _, selected, selected_tests = min(choices, key=lambda item: item[0])
            inverse_pair_cover.append({"representative": selected,
                                       "inverse_output": h_inverses[selected],
                                       "square_z_indices": [t["z_index"] for t in selected_tests]})
    # A square at either inverse output forces the same coefficient to vanish
    # under the genuine adjoint.  Their union can meet each monomial through
    # either its unstarred or conjugate variable, even if neither side alone
    # has all its unstarred-variable squares.
    joint_cover = []
    joint_uncovered = []
    seen = set()
    for hi, word in enumerate(h_words):
        if word in seen:
            continue
        opposite = h_inverses[word]
        seen.update((word, opposite))
        members = [t for t in targets if t["H_word"] in (word, opposite)
                   and t["status"] == "member"]
        variables = {t["z_index"] for t in members}
        monomial_hits = []
        unhit = []
        for column, coefficient in h_rows[hi].items():
            exp, star = hb[column]
            i = next(i for i, degree in enumerate(exp) if degree)
            if i in variables or star in variables:
                monomial_hits.append([column, i if i in variables else star])
            else:
                unhit.append([column, coefficient])
        if unhit:
            joint_uncovered.append({"outputs": [word, opposite],
                                    "unhit_integer_entries": sorted(unhit)})
        else:
            joint_cover.append({"representative": word, "inverse_output": opposite,
                                "joint_square_z_indices": sorted(variables),
                                "member_target_keys": [[t["H_word"], t["z_index"]]
                                                       for t in members],
                                "monomial_variable_hits": sorted(monomial_hits)})
    residual_closes = (len(joint_uncovered) == 1
                       and set(joint_uncovered[0]["outputs"]) == {"C", "c"}
                       and len(residual["six_single_monomial_coefficients"]) == 6)
    encoded = []
    for target in targets:
        entry = {k: v for k, v in target.items() if k not in ("vector", "combination", "separator", "pairing")}
        entry["target_integer_entries"] = sorted(target["vector"].items())
        if "combination" in target:
            entry["E_row_combination"] = rational_entries(target["combination"])
        if "separator" in target:
            entry["separating_functional"] = rational_entries(target["separator"])
            entry["target_pairing"] = [target["pairing"].numerator, target["pairing"].denominator]
        encoded.append(entry)
    encode_basis = lambda basis: [{"z_exponents": exp, "w_index": j} for exp, j in basis]
    return {
        "input": {"literal_labels": LABELS,
                  "scope": "D on abdefgABDEFG, Y on their inverses; arbitrary independent z,w including zero; c and C absent"},
        "basis": {"E": encode_basis(eb), "H": encode_basis(hb)},
        "E_integer_rows": [{"group_normal_word": word, "entries": sorted(row.items())}
                           for word, row in zip(e_words, rows)],
        "H_integer_rows": [{"group_normal_word": word, "entries": sorted(row.items())}
                           for word, row in zip(h_words, h_rows)],
        "group_normalizations": dict(sorted(NORMALIZATIONS.items())),
        "controls": {"direct_and_recursive_expansions_equal": True,
                     "full_support_all_ones_selfadjoint_control": True,
                     "H_inverse_coefficients_are_formal_z_w_transposes": True,
                     "full_alphabet_specialization": full_control},
        "targets": encoded,
        "partial_or_complete_echelon_basis": [
            {"pivot": p, "rational_row": rational_entries(row),
             "E_row_combination": rational_entries(comb)}
            for p, (row, comb) in sorted(state["basis"].items())],
        "fully_covered_H_words": covered,
        "genuine_adjoint_inverse_pair_cover": inverse_pair_cover,
        "uncovered_inverse_pairs": uncovered_pairs,
        "genuine_adjoint_joint_square_cover": joint_cover,
        "joint_square_uncovered_pairs": joint_uncovered,
        "residual_second_commutator": residual,
        "H_words_with_no_successful_square": [word for word in h_words if word not in at_least_one],
        "counts": {"E_columns": 4368, "H_columns": 144,
                   "E_raw_occurrences": 4 * SIZE**4, "H_raw_occurrences": 2 * SIZE**2,
                   "E_nonzero_rows": len(rows), "H_nonzero_rows": len(h_rows),
                   "E_monomial_rows": 0, "square_targets": len(targets),
                   "members": sum(t["status"] == "member" for t in targets),
                   "exact_nonmembers": sum(t["status"] == "nonmember" for t in targets),
                   "unresolved": sum(t["status"] not in ("member", "nonmember") for t in targets),
                   "H_rows_with_all_needed_squares": len(covered),
                   "H_rows_with_at_least_one_square": len(at_least_one),
                   "genuine_adjoint_inverse_pairs_covered": len(inverse_pair_cover),
                   "genuine_adjoint_inverse_pairs_uncovered": len(uncovered_pairs),
                   "joint_square_inverse_pairs_covered": len(joint_cover),
                   "joint_square_inverse_pairs_uncovered": len(joint_uncovered),
                   "echelon_rank": len(state["basis"])},
        "resource_boundary": {"seconds_cap": 120, "stored_nonzero_cap": 500000,
                              "certificate_phase_elapsed_seconds": monotonic() - budget.started,
                              "conservative_nnz_high_water": budget.high_water_nnz,
                              "stop_reason": budget.stop_reason,
                              "E_rows_processed_by_elimination": state["processed_E_rows"],
                              "elimination_complete": state["basis_complete"]},
        "outcome": ("Every required square certificate succeeded."
                    if len(covered) == len(h_words) else
                    "Only the recorded square certificates are established; uncovered questions retain their exact statuses."),
        "genuine_adjoint_outcome": ("Joint square certificates leave only H_C,H_c; six retained residual coefficients force H_C=H_c=0 with arbitrary zero coefficients."
                                     if residual_closes else
                                     "The retained joint inverse-pair cover and residual deduction do not close."),
        "not_run": ["nonlinear or Groebner solving", "any enlarged support"]}


def main():
    root = Path(__file__).resolve().parents[2] / "outputs" / "Yin_J_A0005"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=root / "mixed_twelve_probe.json")
    parser.add_argument("--full-control-output", type=Path, default=root / "generator_alphabet_probe.json")
    args = parser.parse_args()
    result = run(args.full_control_output)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ("counts", "controls", "resource_boundary", "outcome", "genuine_adjoint_outcome")}, indent=2))
    print(f"Output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
