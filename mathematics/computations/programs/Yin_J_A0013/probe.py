"""Bounded exact search and certificate checking for a mixed congruence word.

Standard library only.  Search arithmetic is modulo an explicitly selected prime;
the successful rational matrix identity is checked separately over Q.
No unsuccessful finite search is a universal nonexistence certificate.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import reduce
from itertools import combinations
import json
from math import comb, factorial, gcd
from pathlib import Path
import random
import time


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent.parent / "outputs" / HERE.name
WORD = "xyXYxxyXYXyxxYXX"
DEADLINE = float("inf")


def tick():
    if time.monotonic() > DEADLINE:
        raise TimeoutError("cooperative computation limit")


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mul(a, b, prime=None):
    n = len(a)
    c = [[0 for _ in range(n)] for _ in range(n)]
    for i, row in enumerate(a):
        tick()
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(b[k]):
                    if y:
                        c[i][j] += x * y
        if prime:
            c[i] = [x % prime for x in c[i]]
    return c


def inverse(a, prime=None):
    n = len(a)
    c = [list(row) + eye for row, eye in zip(a, ident(n))]
    if prime:
        c = [[x % prime for x in row] for row in c]
    else:
        c = [[Fraction(x) for x in row] for row in c]
    for j in range(n):
        tick()
        pivot = next((i for i in range(j, n) if c[i][j]), None)
        if pivot is None:
            raise ValueError("singular matrix in selected field")
        c[j], c[pivot] = c[pivot], c[j]
        scale = pow(c[j][j], -1, prime) if prime else 1 / c[j][j]
        c[j] = [x * scale for x in c[j]]
        if prime:
            c[j] = [x % prime for x in c[j]]
        for i in range(n):
            if i != j and c[i][j]:
                scale = c[i][j]
                c[i] = [x - scale * y for x, y in zip(c[i], c[j])]
                if prime:
                    c[i] = [x % prime for x in c[i]]
    answer = [row[n:] for row in c]
    assert mul(a, answer, prime) == ident(n)
    assert mul(answer, a, prime) == ident(n)
    return answer


def monomials(degree):
    return [(i, j, degree - i - j)
            for i in range(degree, -1, -1)
            for j in range(degree - i, -1, -1)]


def transvection(basis, source_coordinate, amount):
    """Sym^degree of e_source -> e_source + amount * e_1."""
    where = {m: i for i, m in enumerate(basis)}
    n = len(basis)
    out = [[0 for _ in range(n)] for _ in range(n)]
    for j, monomial in enumerate(basis):
        exponent = monomial[source_coordinate]
        for k in range(exponent + 1):
            target = list(monomial)
            target[0] += k
            target[source_coordinate] -= k
            out[where[tuple(target)]][j] += comb(exponent, k) * amount ** k
    return out


def centralizer_basis(degree, basis):
    """Primitive integral bases of Hom between all N=x*d/dy chains.

    Source chain length s and target chain length t have min(s,t) maps.
    In factorial-scaled Jordan bases f_j=e_j/j!, choose the image of f_(s-1)
    to be f_q, 0 <= q < min(s,t), and commute with N.  Convert back to
    monomials and divide the common integer factor of each nonzero map.
    """
    where = {m: i for i, m in enumerate(basis)}
    n = len(basis)
    maps = []
    labels = []
    for source_z in range(degree + 1):
        s = degree - source_z + 1
        for target_z in range(degree + 1):
            t = degree - target_z + 1
            for q in range(min(s, t)):
                u = [[0 for _ in range(n)] for _ in range(n)]
                for j in range(s):
                    target_j = q - (s - 1 - j)
                    if target_j >= 0:
                        source = (degree - source_z - j, j, source_z)
                        target = (degree - target_z - target_j, target_j, target_z)
                        u[where[target]][where[source]] = factorial(j) // factorial(target_j)
                factor = reduce(gcd, (abs(x) for row in u for x in row if x))
                u = [[x // factor for x in row] for row in u]
                maps.append(u)
                labels.append([source_z, target_z, q])
    assert len(maps) == sum(i * i for i in range(1, degree + 2))
    return labels, maps


def setup(degree):
    basis = monomials(degree)
    a = transvection(basis, 2, 9)
    ai = transvection(basis, 2, -9)
    b = transvection(basis, 1, 3)
    labels, maps = centralizer_basis(degree, basis)
    assert mul(a, ai) == ident(len(basis))
    assert all(mul(u, b) == mul(b, u) for u in maps)
    return basis, a, ai, b, labels, maps


def combine(maps, coefficients):
    n = len(maps[0])
    return [[sum(c * u[i][j] for c, u in zip(coefficients, maps))
             for j in range(n)] for i in range(n)]


def evaluate(a, ai, t, prime=None):
    ti = inverse(t, prime)
    y = mul(mul(t, a, prime), ti, prime)
    yi = mul(mul(t, ai, prime), ti, prime)
    letters = {"x": a, "X": ai, "y": y, "Y": yi}
    value = ident(len(a))
    for letter in WORD:
        value = mul(value, letters[letter], prime)
    return value


def first_nonidentity(a):
    return next(([i, j, a[i][j]] for i in range(len(a))
                 for j in range(len(a)) if a[i][j] != int(i == j)), None)


def exact_check(certificate):
    degree = certificate["degree"]
    basis, a, ai, b, labels, maps = setup(degree)
    coefficients = certificate["centralizer_coefficients"]
    assert len(coefficients) == len(maps)
    u = combine(maps, coefficients)
    n = len(basis)
    t = [[int(i == j) + 3 * u[i][j] for j in range(n)] for i in range(n)]
    assert t == certificate["T"]
    assert mul(t, b) == mul(b, t)
    assert [[x % 3 for x in row] for row in t] == ident(n)
    exact = evaluate(a, ai, t)
    witness = first_nonidentity(exact)
    assert witness is not None
    i, j, value = witness
    value = Fraction(value)
    modular = evaluate(a, ai, t, certificate["prime"])
    for r in range(n):
        for c in range(n):
            v = Fraction(exact[r][c])
            assert v.numerator * pow(v.denominator, -1, certificate["prime"]) % certificate["prime"] == modular[r][c]
    assert first_nonidentity(modular) == certificate["modular_witness"]
    return {"status": "exact_nonidentity", "degree": degree, "dimension": n,
            "word": WORD, "monomial_basis": basis,
            "witness": {"row_zero_based": i, "column_zero_based": j,
                        "numerator": value.numerator, "denominator": value.denominator,
                        "identity_entry": int(i == j)}}


def trials(size, random_count, seed):
    yield "zero", [0] * size
    for i in range(size):
        c = [0] * size
        c[i] = 1
        yield f"basis_{i}", c
    # Pair sums test interactions before the dense deterministic trials.
    for i, j in combinations(range(size), 2):
        c = [0] * size
        c[i] = c[j] = 1
        yield f"pair_{i}_{j}", c
    rng = random.Random(seed)
    for i in range(random_count):
        yield f"dense_{i}", [rng.randrange(-2, 3) for _ in range(size)]


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".writing")
    temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def search(args):
    start = time.monotonic()
    deadline = start + args.seconds
    records = []
    for degree in args.degrees:
        basis, a, ai, b, labels, maps = setup(degree)
        n = len(basis)
        record = {"degree": degree, "dimension": n,
                  "centralizer_dimension": len(maps), "tested": 0,
                  "singular_mod_prime": 0, "status": "in_progress"}
        records.append(record)
        for name, coefficients in trials(len(maps), args.random, args.seed + degree):
            if time.monotonic() >= deadline:
                record["status"] = "time_limit"
                result = {"status": "time_limit", "records": records,
                          "elapsed_seconds": time.monotonic() - start}
                save(args.output, result)
                print(json.dumps(result))
                return
            u = combine(maps, coefficients)
            t = [[int(i == j) + 3 * u[i][j] for j in range(n)] for i in range(n)]
            record["tested"] += 1
            try:
                value = evaluate(a, ai, t, args.prime)
            except ValueError:
                record["singular_mod_prime"] += 1
                continue
            witness = first_nonidentity(value)
            if witness is not None:
                certificate = {"degree": degree, "prime": args.prime,
                               "trial": name, "word": WORD,
                               "centralizer_coefficients": coefficients,
                               "T": t, "modular_witness": witness}
                # The finite modular observation is promoted only after a Q check.
                verification = exact_check(certificate)
                record["status"] = "found"
                result = {"status": "found_exact_certificate", "records": records,
                          "certificate": certificate, "verification": verification,
                          "elapsed_seconds": time.monotonic() - start}
                save(args.output, result)
                print(json.dumps({k: v for k, v in result.items() if k != "certificate"}))
                return
        record["status"] = "finite_trials_exhausted"
    result = {"status": "finite_trials_exhausted", "records": records,
              "elapsed_seconds": time.monotonic() - start}
    save(args.output, result)
    print(json.dumps(result))


def main():
    global DEADLINE
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("search", "verify"))
    parser.add_argument("--degrees", type=int, nargs="+", default=[5])
    parser.add_argument("--seconds", type=float, default=120)
    parser.add_argument("--prime", type=int, default=101)
    parser.add_argument("--random", type=int, default=128)
    parser.add_argument("--seed", type=int, default=193374)
    parser.add_argument("--input", type=Path, default=HERE / "inputs" / "word_w1.json")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 0 < args.seconds <= 120:
        parser.error("seconds must lie in (0, 120]")
    if args.prime < 5 or any(args.prime % d == 0 for d in range(2, int(args.prime ** 0.5) + 1)):
        parser.error("the finite filter requires an actual prime at least five")
    if not all(1 <= k <= 6 for k in args.degrees):
        parser.error("this bounded probe permits degrees one through six")
    if args.output is None:
        args.output = OUTPUT / ("search.json" if args.mode == "search" else "verification.json")
    DEADLINE = time.monotonic() + args.seconds
    try:
        if args.mode == "search":
            search(args)
        else:
            certificate = json.loads(args.input.read_text(encoding="utf-8"))
            assert certificate["word"] == WORD
            result = exact_check(certificate)
            save(args.output, result)
            print(json.dumps(result))
    except TimeoutError:
        result = {"status": "time_limit", "mode": args.mode,
                  "limit_seconds": args.seconds, "complete_certificate": False}
        save(args.output, result)
        print(json.dumps(result))


if __name__ == "__main__":
    main()
