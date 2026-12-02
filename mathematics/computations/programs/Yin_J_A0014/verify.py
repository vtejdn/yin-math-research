"""Verify the retained finite controller on a bounded exact seed family.

The interpreter consumes the fixed input table.  Its oracle is the separate
closed-form output word, restored exterior bits, final head, and halting time.
The universal proof and the actual affiliated inverse are mathematical inputs,
not conclusions of this finite run.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEFAULT_INPUT = HERE / "inputs" / "controller.json"
DEFAULT_OUTPUT = HERE.parent.parent / "outputs" / HERE.name / "controller_validation.json"


def expected_time(k: int) -> int:
    half, odd = divmod(k, 2)
    if odd:
        return 3 * half * half + 17 * half + 16
    return 3 * half * half + 15 * half + 9


def inspect_table(data: dict) -> tuple[dict, dict]:
    states = data["states"]
    rules = data["rules"]
    assert len(states) == len(set(states)) == 39
    assert len(rules) == 111
    assert data["entrance"] == "Start" and data["exit"] == "Accept"
    assert (data["alpha_numerator"], data["alpha_denominator"]) == (1, 256)
    assert 2 * len(rules) < data["alpha_denominator"]
    by_state: dict[str, dict[str, dict]] = {}
    widths: dict[str, int] = {}
    for number, rule in enumerate(rules, 1):
        assert rule["id"] == number
        state, target = rule["state"], rule["next"]
        read, write = rule["read"], rule["write"]
        assert state in states and target in states
        assert len(read) == len(write) and len(read) in (0, 1, 2)
        assert set(read + write) <= {"0", "1"}
        assert rule["move"] in (-2, -1, 2)
        width = len(read)
        assert widths.setdefault(state, width) == width
        choices = by_state.setdefault(state, {})
        assert read not in choices
        choices[read] = rule
    assert not by_state.get("Accept")
    assert all(state in by_state or state == "Accept" for state in states)
    return by_state, widths


def run_seed(
    by_state: dict,
    widths: dict,
    k: int,
    exterior_left: int,
    exterior_right: int,
    deadline: float,
) -> dict:
    # Additional exterior sites carry a fixed nonconstant context.
    # An out-of-range read is separately rejected, rather than filled with blanks.
    tape = {site: (3 * site + 1) % 2 for site in range(-4, 2 * k + 5)}
    for site in range(2 * k):
        tape[site] = 1
    tape[-1] = tape[2 * k] = 0
    tape[-2], tape[2 * k + 1] = exterior_left, exterior_right
    initial = dict(tape)
    state, head, steps = "Start", 0, 0
    visited_rules: set[int] = set()
    touched: set[int] = set()
    while state != "Accept":
        if steps % 1024 == 0 and time.perf_counter() > deadline:
            raise TimeoutError(f"Deadline in seed {(k, exterior_left, exterior_right)}")
        assert steps <= expected_time(k), (k, state, head, steps, "late acceptance")
        width = widths[state]
        sites = list(range(head, head + width))
        assert all(-2 <= site <= 2 * k + 1 for site in sites), (
            k, state, head, "read outside the two saved exterior bits"
        )
        read = "".join(str(tape[site]) for site in sites)
        assert read in by_state[state], (k, state, head, read, "unexpected seed halt")
        rule = by_state[state][read]
        visited_rules.add(rule["id"])
        touched.update(sites)
        for site, bit in zip(sites, rule["write"]):
            tape[site] = int(bit)
        head += rule["move"]
        state = rule["next"]
        steps += 1

    expected = dict(initial)
    for site in range(k, 2 * k + 1):
        expected[site] = 1 - expected[site]
    assert tape == expected, (k, exterior_left, exterior_right, "wrong final tape")
    assert head == 0 and steps == expected_time(k)
    assert tape[-2] == exterior_left and tape[2 * k + 1] == exterior_right
    assert min(touched) == -2 and max(touched) == 2 * k + 1
    return {
        "k": k,
        "left": exterior_left,
        "right": exterior_right,
        "steps": steps,
        "rules": visited_rules,
        "read_min": min(touched),
        "read_max": max(touched),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--max-k", type=int, default=64)
    parser.add_argument("--seconds", type=float, default=120.0)
    args = parser.parse_args()
    if args.max_k < 1 or not 0 < args.seconds <= 120:
        parser.error("Use max-k >= 1 and 0 < seconds <= 120.")
    started = time.perf_counter()
    deadline = started + args.seconds
    data = json.loads(args.input.read_text(encoding="utf-8"))
    by_state, widths = inspect_table(data)
    seen: set[int] = set()
    rows = []
    checked = 0
    try:
        for k in range(1, args.max_k + 1):
            times = set()
            for left in (0, 1):
                for right in (0, 1):
                    result = run_seed(by_state, widths, k, left, right, deadline)
                    checked += 1
                    seen.update(result["rules"])
                    times.add(result["steps"])
            assert times == {expected_time(k)}
            rows.append({"k": k, "steps": expected_time(k), "exterior_cases": 4})
        payload = {
            "status": "complete_bounded_check",
            "states": len(data["states"]),
            "rules": len(data["rules"]),
            "alpha": [1, 256],
            "operator_norm_upper_bound": [111, 256],
            "seed_cases": checked,
            "k_range": [1, args.max_k],
            "all_four_exterior_bit_cases": True,
            "final_head": 0,
            "unchanged_exterior": True,
            "all_halting_times_match_closed_formula": True,
            "rules_visited_by_seed_cases": sorted(seen),
            "rules_not_visited_by_seed_cases": sorted(set(range(1, 112)) - seen),
            "per_k": rows,
            "elapsed_seconds": time.perf_counter() - started,
            "scope": "Bounded exact tape verification only; not the universal operator proof.",
        }
        code = 0
    except (AssertionError, TimeoutError) as error:
        payload = {
            "status": "incomplete" if isinstance(error, TimeoutError) else "failed",
            "seed_cases_completed": checked,
            "error": repr(error),
            "elapsed_seconds": time.perf_counter() - started,
        }
        code = 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pending = args.output.with_suffix(".pending.json")
    pending.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    pending.replace(args.output)
    print(json.dumps({key: value for key, value in payload.items() if key != "per_k"}))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
