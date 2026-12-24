"""Short relations forced by pairs of cyclic words in a torsion-free group."""
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "Yin_J_A0001"))
from cycles import cycle_table, inverse, proper_power, representative
from ten_cycle_orbits import substitute


@lru_cache(120000)
def perimeter(w):
    return len(w) + sum(a.islower() == b.islower() for a, b in zip(w, w[1:] + w[:1]))


@lru_cache(80000)
def root(w):
    v = representative(w)
    power = proper_power(v)
    return power["root"] if power else v


@lru_cache(None)
def readings(w):
    return tuple(sorted({v[i:] + v[:i] for v in (w, inverse(w)) for i in range(len(v))}))


@lru_cache(120000)
def consequences(a, b, limit):
    out = set()
    for x in readings(a):
        z = inverse(x)
        for y in readings(b):
            if z[0] != y[0] or z[-1] == y[-1]:
                continue
            k = 1
            while k < min(len(z), len(y)) and z[k] == y[k]:
                k += 1
            w = x[:-k] + y[k:]
            if k < min(len(x), len(y)) and perimeter(w) > limit and (w + w).find(w, 1) == len(w):
                continue
            c = root(w)
            if c and perimeter(c) <= limit:
                out.add(c)
    return tuple(sorted(out, key=lambda v: (perimeter(v), v)))


def closure(relations, minimum=10, limit=12, cap=100):
    todo = list(sorted(relations))
    seen = set(todo)
    for i, a in enumerate(todo):
        if perimeter(a) < minimum:
            return None
        for b in todo[:i+1]:
            for c in consequences(*sorted((a, b)), limit):
                if perimeter(c) < minimum:
                    return None
                if c not in seen and len(todo) < cap:
                    todo.append(c)
                    seen.add(c)
    return frozenset(seen)


def table(n):
    rows = cycle_table(n)["rows"]
    assert all(perimeter(v["word"]) == n for v in rows)
    assert all(v["unsigned_multiplicity"] == n for v in rows if not v["proper_power"])
    return {v["word"] for v in rows if not v["proper_power"]}


def orbit(w):
    seen={w}
    todo=[w]
    for v in todo:
        for sigma in [("A","Ab"),("A","B"),("b","a")]:
            x = substitute(v,sigma)
            if x not in seen:
                todo.append(x)
                seen.add(x)
    return sorted(seen)
