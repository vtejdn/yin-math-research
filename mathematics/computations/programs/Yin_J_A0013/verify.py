"""Rebuild the selected Sym^5 certificate without importing the search code.

This is a separate exact implementation by the proof developer, not an
independent mathematical review.  It needs only the retained JSON input.
"""

import argparse
import json
from math import comb
from pathlib import Path
import time


HERE = Path(__file__).resolve().parent
DEFAULT_OUTPUT = HERE.parent.parent / "outputs" / HERE.name / "verification_standalone.json"
DEADLINE = 0


def tick():
    if time.monotonic() > DEADLINE:
        raise TimeoutError("120-second cooperative verifier limit")


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def product(a, b):
    n = len(a)
    c = []
    for row in a:
        tick()
        c.append([sum(row[k] * b[k][j] for k in range(n)) for j in range(n)])
    return c


def inverse_pair_commutator(a, ai, b, bi):
    return product(product(product(a, b), ai), bi)


def run(data):
    assert data["degree"] == 5
    def word_inverse(word):
        return word.swapcase()[::-1]

    def word_commutator(left, right):
        return left + right + word_inverse(left) + word_inverse(right)

    raw_word = word_commutator(word_commutator("x", "y"), word_commutator("xx", "y"))
    reduced = []
    for letter in raw_word:
        if reduced and reduced[-1] == letter.swapcase():
            reduced.pop()
        else:
            reduced.append(letter)
    assert "".join(reduced) == data["word"] == "xyXYxxyXYXyxxYXX"
    k = 5
    monomials = [(i, j, k - i - j)
                 for i in range(k, -1, -1) for j in range(k - i, -1, -1)]
    where = {m: index for index, m in enumerate(monomials)}
    n = len(monomials)

    def substitution(coordinate, scalar):
        result = [[0] * n for _ in range(n)]
        for column, m in enumerate(monomials):
            for h in range(m[coordinate] + 1):
                target = list(m)
                target[coordinate] -= h
                target[0] += h
                result[where[tuple(target)]][column] += comb(m[coordinate], h) * scalar ** h
        return result

    a, ai, b = substitution(2, 9), substitution(2, -9), substitution(1, 3)
    u = [[0] * n for _ in range(n)]
    for column, (i, j, l) in enumerate(monomials):
        if l == 0 and j:
            u[where[(i, j - 1, 1)]][column] = j
    zero = [[0] * n for _ in range(n)]
    assert product(u, u) == zero
    assert product(u, b) == product(b, u)
    t = [[int(i == j) + 3 * u[i][j] for j in range(n)] for i in range(n)]
    ti = [[int(i == j) - 3 * u[i][j] for j in range(n)] for i in range(n)]
    assert t == data["T"]
    assert [[v % 3 for v in row] for row in t] == eye(n)
    assert product(t, ti) == product(ti, t) == eye(n)
    assert product(a, ai) == product(ai, a) == eye(n)
    y = product(product(t, a), ti)
    yi = product(product(t, ai), ti)
    assert product(y, yi) == eye(n)
    c = inverse_pair_commutator(a, ai, y, yi)
    ci = inverse_pair_commutator(y, yi, a, ai)
    a2, ai2 = product(a, a), product(ai, ai)
    d = inverse_pair_commutator(a2, ai2, y, yi)
    di = inverse_pair_commutator(y, yi, a2, ai2)
    value = inverse_pair_commutator(c, ci, d, di)

    letters = {"x": a, "X": ai, "y": y, "Y": yi}
    from_word = eye(n)
    for letter in data["word"]:
        from_word = product(from_word, letters[letter])
    assert from_word == value

    actual = [[i, j, v - int(i == j)]
              for i, row in enumerate(value) for j, v in enumerate(row) if v != int(i == j)]
    expected = [[0, 16, -459165024], [0, 17, 57395628], [0, 18, 12754584]]
    assert actual == expected == data["exact_word_minus_identity"]
    assert actual == [[0, 16, 9 ** 5 * (-96) * 3 ** 4],
                      [0, 17, 9 ** 5 * 36 * 3 ** 3],
                      [0, 18, 9 ** 5 * 24 * 3 ** 2]]
    i, j, residue = data["modular_witness"]
    assert value[i][j] % data["prime"] == residue != int(i == j)
    return {"status": "exact_certificate_verified", "degree": k, "dimension": n,
            "commutes_with_edge": True, "T_congruent_identity_mod_3": True,
            "word_nonidentity_entries": actual,
            "selected_input_monomials": [monomials[j] for _, j, _ in actual],
            "output_monomial": monomials[0]}


def main():
    global DEADLINE
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=HERE / "inputs" / "word_w1.json")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    DEADLINE = time.monotonic() + 120
    result = run(json.loads(args.input.read_text(encoding="utf-8")))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".writing")
    temporary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
