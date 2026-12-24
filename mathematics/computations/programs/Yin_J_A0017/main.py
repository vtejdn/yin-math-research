"""Short cycle classes in the absence of an infinite metabelian quotient."""
from collections import Counter

from pairs import closure, inverse, orbit, perimeter, proper_power, representative, table
from ball import Ball


def power_words():
    result = set()
    for k in range(-4, 3):
        x = "b" + ("a" * k if k >= 0 else "A" * (-k))
        for m in range(1, 7):
            for j in range(-6, 7):
                if j == 0 or abs(j) == m > 1:
                    continue
                y = x * j if j > 0 else inverse(x) * (-j)
                u = representative("a" + x * m + "A" + y)
                if perimeter(u) <= 20:
                    result.update(orbit(u))
    return {w for w in result if not proper_power(w)}


POWERS = power_words()
CUBES = {representative(u*3 + v + inverse(u)*3 + inverse(v))
         for u, v in (("a","b"), ("b","a"), ("Ab","a"))}
BALLS = {k: Ball(k//2 + 1) for k in (12, 14, 16)}
WORDS = {n: table(n) for n in (8, 10, 12)}


def test(words, girth, limits=(12, 14, 16)):
    f = frozenset(words)
    for k in limits:
        f = closure(f, girth, k, 100)
        if f is None or f & POWERS or CUBES <= f or not BALLS[k].test(f, girth):
            return None
    return f


def small_girth(n):
    pool = set.union(*(t for k, t in WORDS.items() if k >= n)) - POWERS
    for r in sorted(WORDS[n] - POWERS):
        if r != min(orbit(r)) or not test([r], n):
            continue
        terms = sorted(s for s in pool if (perimeter(s) > n or s > r) and test([r, s], n))

        def extend(f, i):
            g = test(f, n)
            if not g:
                return
            if (g & pool) == set(f):
                yield tuple(f)
            for j in range(i, len(terms)):
                yield from extend(f + [terms[j]], j + 1)

        yield from extend([r], 0)


def girth_twelve():
    # Bound size by trying subsets of size four and possible larger fifth words.
    pool = sorted(WORDS[12] - POWERS)
    def preliminary(words):
        g = test(words, 12, (12,))
        return g and BALLS[14].test(g, 12) and BALLS[16].test(g, 12)

    for r in pool:
        if r != min(orbit(r)) or not test([r], 12):
            continue
        terms = [s for s in pool if s > r and preliminary([r, s])]
        for i, s in enumerate(terms):
            for j, t in enumerate(terms[i+1:], i+1):
                if not preliminary([r, s, t]):
                    continue
                for l, v in enumerate(terms[j+1:], j+1):
                    f = (r, s, t, v)
                    if not preliminary(f) or not test(f, 12):
                        continue
                    yield f
                    for y in terms[l+1:]:
                        if test((*f, y), 12):
                            yield (*f, y)


def signed_counts(f, minus):
    return tuple(sum((-1)**sum(w.lower().count(c) for c in minus)
                     for w in f if perimeter(w) == k) for k in (8, 10, 12))


def run():
    if not __debug__:
        raise ValueError("Run without optimization so all checks are active.")
    print("Nonpowers", {k: len(v) for k, v in WORDS.items()})
    print("Power words", len(POWERS), "cubes", sorted(CUBES))
    for n in (8, 10, 12):
        rows = list(small_girth(n) if n < 12 else girth_twelve())
        unsigned = Counter(signed_counts(f, "") for f in rows)
        signed = {signed_counts(f, sign) for f in rows for sign in ("", "a", "b", "ab")}
        print("Girth", n, "passing lists", len(rows), flush=True)
        print("Unsigned", sorted(unsigned.items()), flush=True)
        print("Signed", sorted(signed), flush=True)
        if n == 8:
            print("Initial words", sorted({f[0] for f in rows}))
            assert all(y == 1 and x <= 3 and z <= 6 for y, x, z in unsigned)
            assert all(x >= 0 for y, x, z in signed if y == -1)
        if n == 10:
            assert all(x <= 3 and z <= 3 for y, x, z in unsigned)
            assert all(x >= -1 and (x != -1 or z <= 1) for y, x, z in signed)
        if n == 12:
            for f in rows:
                print(*f)
            assert all(len(f) == 4 for f in rows)


if __name__ == "__main__":
    run()
