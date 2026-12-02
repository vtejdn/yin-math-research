"""Independent finite checks for the fixed C379 v2 operator table.

Run from the repository root:
  python -B mathematics/computations/programs/Yin_J_A0014/independent_matrix_unit_check.py

This program does not import the author's verify.py.  It compares the JSON to
an independent expansion of the printed rule families, checks literal tensor
matrix units and the shift sign, and multiplies exact normal-form matrix units
on each tested seed sector.  No unknown exterior bit is filled with a blank.
The universal invariant and the affiliated inverse remain mathematical proofs.
Outputs are replaceable; this program and controller.json suffice to rerun.
"""

from __future__ import annotations

import argparse
import itertools
import json
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def printed_rules():
    """Expand the finite families printed in C379 v2, separately from JSON."""
    result = set()

    def put(state, read, write, move, target):
        row = (state, read, write, move, target)
        assert row not in result
        result.add(row)

    put("Start", "", "", -2, "SaveLeft")
    for a in "01":
        put("SaveLeft", a + "0", "00", 2, "Scan_" + a)
        put("Scan_" + a, "11", "11", 2, "Scan_" + a)
        for b in "01":
            suffix = "_" + a + b
            put("Scan_" + a, "0" + b, "00", -2, "L" + suffix)
            for state, read, write, move, target in (
                ("F", "10", "10", 2, "F"),
                ("F", "11", "10", 2, "R"),
                ("R", "11", "11", 2, "R"),
                ("C", "11", "01", -2, "L"),
                ("C", "10", "11", -2, "G"),
                ("D", "10", "11", 2, "D"),
                ("D", "11", "10", 2, "E"),
                ("D", "01", "00", 2, "E"),
                ("E", "01", "00", 2, "E"),
            ):
                put(state + suffix, read, write, move, target + suffix)
            for word in ("00", "01"):
                put("F" + suffix, word, word, -2, "G" + suffix)
                put("R" + suffix, word, word, -2, "C" + suffix)
            for state, target in (("L", "F"), ("G", "D")):
                for word in ("01", "10", "11"):
                    put(state + suffix, word, word, -2, state + suffix)
                put(state + suffix, "00", "00", 2, target + suffix)
            for state in ("D", "E"):
                put(state + suffix, "00", "1" + b, -1, "Z_" + a)
        for state, read, write, move, target in (
            ("Z", "0", "0", -1, "Z"),
            ("Z", "1", "1", -1, "O"),
            ("O", "1", "1", -1, "O"),
            ("O", "0", "0", -1, "W"),
        ):
            put(state + "_" + a, read, write, move, target + "_" + a)
        put("W_" + a, "0", a, 2, "Accept")
    return result


def kron(a, b):
    return [[x * y for x in row_a for y in row_b]
            for row_a in a for row_b in b]


def rotate(bits, amount):
    amount %= len(bits)
    return bits[amount:] + bits[:amount]


def act(bits, offset, read, write):
    result = list(bits)
    sites = [(offset + i) % len(bits) for i in range(len(read))]
    if any(bits[j] != int(v) for j, v in zip(sites, read)):
        return None
    for j, v in zip(sites, write):
        result[j] = int(v)
    return tuple(result)


def primitive_checks(rules):
    """Check all rules, including those absent from the seed trajectories."""
    identity = [[1, 0], [0, 1]]
    dense_columns = 0
    translated_basis_cases = 0
    for rule in rules:
        read, write, delta = rule["read"], rule["write"], rule["move"]
        width = len(read)
        # Two spectator sites make failure to preserve exterior bits visible.
        matrix = identity
        for incoming, outgoing in zip(read, write):
            unit = [[int(i == int(outgoing) and j == int(incoming))
                     for j in range(2)] for i in range(2)]
            matrix = kron(matrix, unit)
        matrix = kron(matrix, identity)
        words = list(itertools.product((0, 1), repeat=width + 2))
        target_indices = {word: i for i, word in enumerate(words)}
        surviving = 0
        for column, word in enumerate(words):
            expected = act(word, 1, read, write)
            nonzero = [(row, matrix[row][column])
                       for row in range(len(words)) if matrix[row][column]]
            if expected is None:
                assert nonzero == [], (rule["id"], "wrong-read survival")
            else:
                assert nonzero == [(target_indices[expected], 1)]
                surviving += 1
            dense_columns += 1
        assert surviving == 4
        assert Fraction(surviving, len(words)) == Fraction(1, 2 ** width)
        # With S acting by left rotation, compare the two sides of
        # S^delta m S^h = S^(h+delta) (S^(-h) m S^h).
        for h in (-2, 0, 2):
            for word in itertools.product((0, 1), repeat=7):
                intermediate = act(rotate(word, h), 0, read, write)
                lhs = None if intermediate is None else rotate(intermediate, delta)
                translated = act(word, h, read, write)
                rhs = None if translated is None else rotate(translated, h + delta)
                assert lhs == rhs, (rule["id"], h, word, "shift sign")
                translated_basis_cases += 1
    return dense_columns, translated_basis_cases


def compose_rule(rule, head, factors):
    """Left-multiply a normal form S^head F by one rule's scalar part.

    A factor is E_output,input at an absolute original site.  Matrix-unit
    multiplication is E_write,read E_output,input =
    delta_read,output E_write,input.  An absent site is the identity, so reading
    one introduces a new input restriction instead of inventing a blank.
    """
    updated = factors.copy()
    for j, (incoming, outgoing) in enumerate(zip(rule["read"], rule["write"])):
        site = head + j
        old = updated.get(site)
        if old is not None and old[0] != int(incoming):
            return None
        original_column = int(incoming) if old is None else old[1]
        updated[site] = (int(outgoing), original_column)
    return head + rule["move"], updated


def phase_count(k):
    half = k // 2
    return (2 * k + 4
            + sum(2 * k - 2 * i + 2 for i in range(half))
            + k + (3 if k % 2 else 2)
            + 3 * k + 3)


def symbolic_sector(k, a, b, by_state, deadline):
    initial = {site: int(0 <= site < 2 * k)
               for site in range(-2, 2 * k + 2)}
    initial[-2], initial[2 * k + 1] = a, b
    factors = {site: (bit, bit) for site, bit in initial.items()}
    wanted = {site: (1 - bit if k <= site <= 2 * k else bit, bit)
              for site, bit in initial.items()}
    head, state, steps = 0, "Start", 0
    used = set()
    full_round_starts = 0
    decoding_entries = 0
    while True:
        if steps % 1024 == 0:
            assert time.monotonic() < deadline, "independent check deadline"
        assert steps <= 2 * phase_count(k) + 10, (k, "nontermination bound")
        # Check the proof's stage invariants in the output row of F.
        if state.startswith("F_") and head == 0:
            word = "".join(str(factors[i][0]) for i in range(2 * k))
            i = full_round_starts
            assert word == "10" * i + "11" * (k - 2 * i) + "01" * i
            full_round_starts += 1
        if state.startswith("D_") and head == 0:
            word = "".join(str(factors[i][0]) for i in range(2 * k))
            h = k // 2
            assert word == "10" * h + ("11" if k % 2 else "") + "01" * h
            decoding_entries += 1
        if state == "Accept":
            assert by_state[state] == []
            break
        surviving = []
        for rule in by_state[state]:
            product = compose_rule(rule, head, factors)
            if product is not None:
                surviving.append((rule, product))
        # A sum of rules is evaluated; a deterministic interpreter is not assumed.
        assert len(surviving) == 1, (k, a, b, state, head, "operator branch count")
        rule, (next_head, next_factors) = surviving[0]
        touched = set(range(head, head + len(rule["read"])))
        assert touched <= initial.keys(), (k, rule["id"], "unknown exterior read")
        assert next_factors.keys() == initial.keys()
        assert all(next_factors[site][1] == bit for site, bit in initial.items())
        # The last assertion verifies the exact initial support at every prefix.
        used.add(rule["id"])
        state, head, factors = rule["next"], next_head, next_factors
        steps += 1
    assert head == 0 and factors == wanted, (k, a, b, "wrong terminal operator")
    assert full_round_starts == k // 2 + 1 and decoding_entries == 1
    assert steps == phase_count(k)
    h = k // 2
    closed = 3 * h * h + (17 if k % 2 else 15) * h + (16 if k % 2 else 9)
    assert steps == closed
    return steps, used


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-k", type=int, default=64)
    parser.add_argument("--extra-k", type=int, nargs="*", default=[97, 128])
    parser.add_argument("--seconds", type=float, default=60)
    parser.add_argument("--input", type=Path, default=HERE / "inputs/controller.json")
    parser.add_argument("--output", type=Path,
                        default=HERE.parent.parent / "outputs" / HERE.name
                        / "independent_matrix_unit_validation.json")
    args = parser.parse_args()
    assert args.max_k >= 1 and all(k >= 1 for k in args.extra_k)
    assert 0 < args.seconds <= 60
    started = time.monotonic()
    deadline = started + args.seconds
    data = json.loads(args.input.read_text(encoding="utf-8"))
    rules = data["rules"]
    actual = {(r["state"], r["read"], r["write"], r["move"], r["next"])
              for r in rules}
    assert actual == printed_rules() and len(actual) == len(rules) == 111
    assert [r["id"] for r in rules] == list(range(1, 112))
    expected_states = {v for row in actual for v in (row[0], row[4])}
    assert set(data["states"]) == expected_states and len(data["states"]) == 39
    assert (data["entrance"], data["exit"]) == ("Start", "Accept")
    assert (data["alpha_numerator"], data["alpha_denominator"]) == (1, 256)
    by_state = defaultdict(list)
    for row in rules:
        by_state[row["state"]].append(row)
    for state, choices in by_state.items():
        widths = {len(row["read"]) for row in choices}
        assert len(widths) == 1
        assert len({row["read"] for row in choices}) == len(choices)
    assert by_state["Accept"] == []
    dense, shifted = primitive_checks(rules)
    cases, total_steps, seen, per_k = 0, 0, set(), []
    for k in sorted(set(range(1, args.max_k + 1)) | set(args.extra_k)):
        counts = set()
        for a, b in itertools.product((0, 1), repeat=2):
            steps, used = symbolic_sector(k, a, b, by_state, deadline)
            cases += 1
            total_steps += steps
            counts.add(steps)
            seen |= used
        assert len(counts) == 1
        per_k.append({"k": k, "steps": counts.pop(), "sectors": 4})
    scaled = Fraction(len(rules), 256)
    assert scaled < Fraction(1, 2) and 1 / (1 - scaled) == Fraction(256, 145)
    report = {
        "status": "complete_bounded_independent_check",
        "table_matches_printed_families": True,
        "states": 39, "rules": 111,
        "primitive_rule_coverage": 111,
        "exact_dense_matrix_columns": dense,
        "translated_basis_cases": shifted,
        "symbolic_sector_cases": cases,
        "symbolic_matrix_unit_steps": total_steps,
        "initial_support_preserved_at_every_prefix": True,
        "unique_accept_component_and_no_later_transition": True,
        "terminal_operator_equals_u_k_times_input_sector": True,
        "halting_counts_match_phase_sum_and_closed_formula": True,
        "seed_rules_seen": sorted(seen),
        "seed_rules_not_seen": sorted(set(range(1, 112)) - seen),
        "per_k": per_k,
        "scaled_norm_bound": [scaled.numerator, scaled.denominator],
        "inverse_norm_bound": [256, 145],
        "scope": "Exact finite table, matrix-unit and seed checks; not an all-k or affiliated-operator proof.",
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "per_k"}))


if __name__ == "__main__":
    main()
