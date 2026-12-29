"""Exact finite readings at one group translation, from integer return counts."""

import argparse
from fractions import Fraction


def exact(a, b):
    value, remainder = divmod(a, b)
    if remainder:
        raise ValueError("Nonintegral rescaling. Check the normalization of the moments.")
    return value


def compressed(terms, m, size):
    """Return scaled compressed moments and the coefficients of d in C2260."""
    order = len(terms) - 1
    scale = 9 * m * m
    # Invert H(z) = F(9m z). Its constant term is one.
    inv = [1]
    for q in range(1, order + 1):
        inv.append(-sum(terms[t] * inv[q - t] for t in range(1, q + 1)))
    phi = [size] + [-(m - size) * t for t in inv[1:]]
    if any(t < 0 for t in phi):
        raise ValueError("Invalid moment input. Negative coefficient in the return series.")
    # U = z phi(U). The current row holds [z^q] U^b for 0 <= b <= q.
    previous = [1]
    moments = [1]
    escape = [0]
    for q in range(1, order + 1):
        current = [0]
        for b in range(1, q + 1):
            current.append(sum(phi[t] * previous[t + b - 1] for t in range(q - b + 1)))
        coefficient = sum(terms[b] * current[b] for b in range(1, q + 1))
        value = exact(m * coefficient, size)
        if not 0 <= value <= scale * moments[-1]:
            raise ValueError("Invalid input. Compressed moments must decrease before scaling.")
        escape.append(scale * moments[-1] - value)
        moments.append(value)
        previous = current
    return moments, escape


def two_walks(terms, m, j):
    """Store both readings as integers at degree q, with denominator (9m^2)^q."""
    N = j + 1
    p, dn = compressed(terms, m, N)
    _, dj = compressed(terms, m, j)
    a, v, renewal = [0], [0], [0]
    for q in range(1, len(terms)):
        indices = range(1, q + 1)
        a.append(exact(sum(dn[t] * (p[q - t] + N * a[q - t]) for t in indices), m))
        renewal.append(dj[q] + sum(dj[t] * renewal[q - t] for t in indices))
        v.append(exact(renewal[q] + j * sum(dj[t] * v[q - t] for t in indices), m))
    return a, v


def evaluate(counts):
    """counts[k] is the sum trace of (9I - B* B)^k, starting with n."""
    if len(counts) < 2 or counts[0] < 1:
        raise ValueError("Supply the positive size and at least one integer return count.")
    n = counts[0]
    m = 1 << (12 * n - 1).bit_length()
    j, N = 3 * n - 2, 3 * n - 1
    scale = 9 * m * m
    terms = [1]
    for q, value in enumerate(counts[1:], 1):
        if not 0 <= value <= 9 * counts[q - 1]:
            raise ValueError("The return counts must be nonnegative and grow by at most nine.")
        terms.append(m ** (q - 1) * ((m - 3 * n) * 9**q + 3 * value))
    a, v = two_walks(terms, m, j)
    denominator, cumulative = 1, 0
    for q in range(1, len(counts)):
        denominator *= scale
        cumulative = cumulative * scale + v[q]
        yield {
            "time": q - 1,
            "a": Fraction(a[q], denominator),
            "v": Fraction(v[q], denominator),
            "S": Fraction(cumulative, denominator),
            "trigger": 3 * cumulative > denominator,
            "drop": 9 * m * m * N * a[q] < denominator,
            "gap": 6 * (n * 9**q - counts[q]) > (2 * N + 1) * 9**q,
        }


def first_passages(rows):
    # The gap witness is indexed by the moment degree, one more than walk time.
    return tuple(
        next((row["time"] + int(key == "gap") for row in rows if row[key]), None)
        for key in ("trigger", "drop", "gap")
    )


def examples():
    # A two-element group is a boundary test outside the two conjectures.
    yield "full", [1] + [0] * 272
    yield "deficient", [2] + [9**k for k in range(1, 33)]
    counts = [1]
    walk = {0: 1}
    for _ in range(96):
        walk = {
            k: walk.get(k - 1, 0) + 7 * walk.get(k, 0) + walk.get(k + 1, 0)
            for k in range(min(walk) - 1, max(walk) + 2)
        }
        counts.append(walk[0])
    yield "infinite-cyclic", counts
    yield "order-two", [(9**k + 5**k) // 2 for k in range(385)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("counts", type=int, nargs="*", help="n followed by integer return counts")
    parser.add_argument("--table", action="store_true", help="show exact rational values for supplied counts")
    args = parser.parse_args()
    if args.table and not args.counts:
        parser.error("--table requires a list of counts")
    cases = [("input", args.counts)] if args.counts else examples()
    print("case  last-time  first-trigger  first-drop  first-gap-degree", flush=True)
    for name, counts in cases:
        rows = list(evaluate(counts))
        print(name, rows[-1]["time"], *first_passages(rows), flush=True)
        if args.table:
            print("time  a  v  S  trigger  drop  gap")
            for row in rows:
                print(*row.values())


if __name__ == "__main__":
    main()
