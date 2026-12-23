"""Exact finite tests for three shifts on small transitive permutation sets."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import gcd


def require(condition):
    if not condition:
        raise ArithmeticError("failed internal verification")


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def generated(x, y):
    elements = [tuple(range(len(x)))]
    seen = set(elements)
    for p in elements:
        for t in (x, y):
            a = compose(t, p)
            if a not in seen:
                seen.add(a)
                elements.append(a)
    return elements


def representatives(n):
    """Use only conjugacy and simultaneous normalization of the three labels."""
    identity = tuple(range(n))
    all_perm = list(permutations(identity))
    marked = set()
    for x, y in product(all_perm, repeat=2):
        if (x, y) in marked:
            continue
        group = generated(x, y)
        if len({p[0] for p in group}) < n:
            continue
        for a, b, c in permutations((identity, x, y)):
            d, e = compose(b, inverse(a)), compose(c, inverse(a))
            for p in all_perm:
                u = inverse(p)
                marked.add((compose(p, compose(d, u)), compose(p, compose(e, u))))
        yield x, y, len(group)


def dot(a, b):
    return sum(i * j for i, j in zip(a, b, strict=True))


def minus(a, b):
    return tuple(i - j for i, j in zip(a, b, strict=True))


def primitive(v):
    d = gcd(*v)
    require(d != 0)
    return tuple(j // d for j in v)


def basis(x, y):
    """Complement to gradient weights among the two zero-sum lists."""
    n = len(x)
    pivots = {}

    def add(v):
        for j, b in pivots.items():
            v = tuple(b[j] * s - v[j] * t for s, t in zip(v, b, strict=True))
        if not any(v):
            return False
        j = next(i for i, a in enumerate(v) if a)
        pivots[j] = primitive(v)
        return True

    for j in range(n - 1):
        row = tuple((p[i] == j) - (i == j) for p in (x, y) for i in range(n))
        require(add(row))
    selected = []
    for t in (0, n):
        for j in range(n - 1):
            v = tuple((i == t + j) - (i == t + n - 1) for i in range(2 * n))
            if add(v):
                selected.append(v)
    require(len(selected) == n - 1)
    return list(zip(*selected, strict=True))


def orbit_graph(x, y, seed, coeff):
    """Graph on the orbit of a vector. Each edge carries a score vector."""
    n = len(x)
    identity = tuple(range(n))
    letters = (identity, x, y)
    vertices = [seed]
    pos = {seed: 0}
    graph = []
    for z in vertices:
        incident = []
        for t, p in enumerate(letters):
            target = compose(z, inverse(p))
            if target not in pos:
                pos[target] = len(vertices)
                vertices.append(target)
            if t:
                w = tuple(sum(z[i] * coeff[(t - 1) * n + i][j] for i in range(n))
                          for j in range(n - 1))
            else:
                w = (0,) * (n - 1)
            incident.append((pos[target], w))
        graph.append(incident)
    return graph


def assignments(graph):
    """Enumerate all perfect matchings and their linear score forms."""
    count = len(graph)
    dim = len(graph[0][0][1])
    path = []

    def step(j, used, total):
        if j == count:
            yield total, tuple(path)
            return
        for t, (a, v) in enumerate(graph[j]):
            if not (used >> a) & 1:
                path.append(t)
                yield from step(j + 1, used | (1 << a),
                                tuple(s + b for s, b in zip(total, v, strict=True)))
                path.pop()

    return list(step(0, 0, (0,) * dim))


def simple_union(x, y, graph, options):
    """Each component must be a single edge or have nonidentity permutation return."""
    n = len(x)
    identity = tuple(range(n))
    letters = (identity, x, y)
    back = tuple(map(inverse, letters))
    size = len(graph)
    base = options[0]
    matched = {graph[j][t][0]: j for j, t in enumerate(base)}
    require(len(matched) == size)
    successor = {}
    for j in range(size):
        other = {p[j] for p in options} - {base[j]}
        if len(other) > 1:
            return False
        if other:
            t, = other
            k = matched[graph[j][t][0]]
            successor[j] = (k, compose(back[base[k]], letters[t]))
    if set(successor) != {k for k, _ in successor.values()}:
        return False
    while successor:
        start = j = next(iter(successor))
        w = identity
        while True:
            j, a = successor.pop(j)
            w = compose(a, w)
            if j == start:
                break
        if w == identity:
            return False
    return True


def test_graph(x, y, seed, coeff):
    graph = orbit_graph(x, y, seed, coeff)
    pairs = assignments(graph)
    require(pairs)
    forms, paths = zip(*pairs, strict=True)

    @lru_cache(None)
    def values(v):
        return tuple(dot(c, v) for c in forms)

    @lru_cache(None)
    def qualifies(indices):
        return simple_union(x, y, graph, [paths[j] for j in indices])

    def check(rays):
        vals = [values(v) for v in rays]
        sums = tuple(map(sum, zip(*vals, strict=True)))
        best = max(sums)
        first = sums.index(best)
        for val in vals:
            score = max(val)
            if val[first] < score:
                return minus(forms[val.index(score)], forms[first])
        return qualifies(tuple(i for i, t in enumerate(sums) if t == best))

    return check


def cut(rays, normal):
    """Split a relatively open simplicial cone until one comparison is fixed."""
    val = [dot(v, normal) for v in rays]
    if min(val) >= 0 or max(val) <= 0:
        yield rays
        return
    j, k = val.index(max(val)), val.index(min(val))
    u = primitive(tuple(val[j] * b - val[k] * a
                        for a, b in zip(rays[j], rays[k], strict=True)))
    rest = tuple(v for i, v in enumerate(rays) if i not in (j, k)) + (u,)
    for extra in ((), (rays[j],), (rays[k],)):
        yield from cut(rest + extra, normal)


def signed_orthants(dim):
    for signs in product((0, 1, -1), repeat=dim):
        if any(signs):
            yield tuple(tuple(s if i == j else 0 for j in range(dim))
                        for i, s in enumerate(signs) if s)


def check_all(x, y, seeds):
    coeff = basis(x, y)
    checks = [test_graph(x, y, z, coeff) for z in seeds]
    pending = list(signed_orthants(len(x) - 1))
    counts = Counter()
    unresolved = []
    while pending:
        rays = pending.pop()
        for i, check in enumerate(checks):
            outcome = check(rays)
            if outcome is True:
                counts[i] += 1
                break
            if outcome is not False:
                require(min(map(lambda v: dot(v, outcome), rays)) < 0
                        < max(map(lambda v: dot(v, outcome), rays)))
                pending.extend(cut(rays, outcome))
                break
        else:
            unresolved.append(rays)
    return tuple(counts[i] for i in range(len(checks))), unresolved


def main():
    parser = ArgumentParser()
    parser.add_argument("--show", type=int, default=0)
    args = parser.parse_args()
    n = 4
    seeds = [tuple(sign * int(i < k) for i in range(n))
             for k in (1, 2) for sign in (1, -1)]
    total = Counter()
    failures = 0
    for x, y, order in representatives(n):
        total[order] += 1
        if order < 12:
            continue
        counts, rest = check_all(x, y, seeds)
        print(x, y, order, counts, len(rest), flush=True)
        for rays in rest[:args.show]:
            print("  unresolved", rays)
        failures += len(rest)
    print("order counts", sorted(total.items()), "unresolved", failures)
    require(total == {4: 3, 8: 1, 12: 2, 24: 2})
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
