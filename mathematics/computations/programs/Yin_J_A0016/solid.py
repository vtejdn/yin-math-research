"""Exact three-dimensional assignment tests for signed axes and icosahedral vertices."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache, total_ordering
from itertools import permutations, product
from math import gcd
from pathlib import Path
import sys


@total_ordering
class Quad:
    """a + b sqrt(5), with a, b integers."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = a, b

    def __hash__(self):
        return hash((self.a, self.b)) if self.b else hash(self.a)

    def __repr__(self):
        return f"({self.a},{self.b})" if self.b else str(self.a)

    def __bool__(self):
        return bool(self.a or self.b)

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __add__(self, other):
        if isinstance(other, int):
            return Quad(self.a + other, self.b)
        return Quad(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, int):
            return Quad(self.a * other, self.b * other)
        return Quad(self.a * other.a + 5 * self.b * other.b,
                    self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __eq__(self, other):
        if isinstance(other, int):
            return self.a == other and not self.b
        return self.a == other.a and self.b == other.b

    def __lt__(self, other):
        d = self - other
        if d.a >= 0:
            return d.b < 0 and d.a * d.a < 5 * d.b * d.b
        return d.b <= 0 or d.a * d.a > 5 * d.b * d.b


def normalize(v):
    if all(isinstance(z, int) for z in v):
        d = gcd(*v)
        require(d != 0)
        return tuple(a // d for a in v)
    v = tuple(Quad(0) + z for z in v)
    p = next(z for z in v if z)
    f = Quad(p.a, -p.b)
    if f < 0:
        f = -f
    w = [z * f for z in v]
    d = gcd(*(a for z in w for a in (z.a, z.b)))
    return tuple(Quad(z.a // d, z.b // d) for z in w)


def seidel(i, j):
    if i == j:
        return 0
    return 1 if not i or not j or (i - j) % 5 in (1, 4) else -1


def model(m):
    if m == 3:
        return tuple(tuple(int(i == j) for j in range(m)) for i in range(m))
    require(m == 6)
    return tuple(tuple(Quad(seidel(i, j), int(i == j)) for j in range(m))
                 for i in range(m))


def symmetries(m):
    for p in permutations(range(m)):
        for signs in product((1, -1), repeat=m):
            if m == 6 and any(seidel(i, j) != signs[i] * signs[j] * seidel(p[i], p[j])
                              for i in range(m) for j in range(i)):
                continue
            yield tuple(p[i] + m * (s * signs[i] < 0) for s in (1, -1) for i in range(m))


def markings(m):
    """Cover the possible ordered pairs modulo symmetry and right normalization."""
    group = list(symmetries(m))
    require(len(group) == {3: 48, 6: 120}[m])
    identity = tuple(range(2 * m))
    marked = set()
    for x, y in product(group, repeat=2):
        if (x, y) in marked:
            continue
        for a, b, c in permutations((identity, x, y)):
            d, e = compose(b, inverse(a)), compose(c, inverse(a))
            for p in group:
                u = inverse(p)
                marked.add((compose(p, compose(d, u)), compose(p, compose(e, u))))
        image = generated(x, y)
        projective = {min(p, tuple((i + m) % (2 * m) for i in p)) for p in image}
        if len(projective) in ({12, 24} if m == 3 else {60}):
            yield x, y, len(image), len(projective)
    require(len(marked) == len(group) ** 2)


def basis(x, y):
    """Complement to gradients in the two copies of the Gram column space."""
    n = len(x)
    m = n // 2
    g = model(m)
    cols = [b + tuple(-z for z in b) for b in g]
    pivots = {}

    def add(v):
        for j, b in pivots.items():
            if v[j]:
                v = tuple(b[j] * s - v[j] * t for s, t in zip(v, b, strict=True))
        if not any(v):
            return False
        j = next(i for i, a in enumerate(v) if a)
        pivots[j] = normalize(v)
        return True

    for b in cols:
        add(tuple(b[p[i]] - b[i] for p in (x, y) for i in range(n)))
    require(len(pivots) == 3)
    chosen = []
    for t in (0, 1):
        for b in cols:
            v = (0,) * (t * n) + b + (0,) * ((1 - t) * n)
            if add(v):
                chosen.append(v)
    require(len(chosen) == 3)
    return list(zip(*chosen, strict=True))


def orbit(x, y, seed, coeff):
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
            w = ((0,) * 3 if not t else
                 tuple(sum(z[i] * coeff[(t - 1) * n + i][j] for i in range(n) if z[i])
                       for j in range(3)))
            incident.append((pos[target], w))
        graph.append(incident)
    return graph


def split(rays, normal):
    val = [dot(v, normal) for v in rays]
    if min(val) >= 0 or max(val) <= 0:
        yield rays
        return
    j, k = val.index(max(val)), val.index(min(val))
    u = normalize(tuple(val[j] * b - val[k] * a
                        for a, b in zip(rays[j], rays[k], strict=True)))
    rest = tuple(v for i, v in enumerate(rays) if i not in (j, k)) + (u,)
    for extra in ((), (rays[j],), (rays[k],)):
        yield from split(rest + extra, normal)


def oracle(x, y, graph):
    @lru_cache(1024)
    def optimize(direction):
        weights = [[dot(w, direction) for _, w in edges] for edges in graph]
        solution = maximize(graph, weights)
        chosen = solution[0]
        form = tuple(sum(v) for v in zip(*(graph[j][t][1] for j, t in enumerate(chosen)),
                                        strict=True))
        good = certified(x, y, chosen, union(graph, weights, solution), True)
        return form, good

    def check(rays):
        point = tuple(map(sum, zip(*rays, strict=True)))
        form, good = optimize(point)
        if len(rays) > 1:
            for v in rays:
                other, _ = optimize(v)
                if dot(other, v) > dot(form, v):
                    return minus(other, form)
        return good

    return check


def refine(x, y, pending, seeds):
    coeff = basis(x, y)
    count = Counter()
    checks = []
    remaining = []
    pending = list(pending)
    while pending:
        rays = pending.pop()
        for i, seed in enumerate(seeds):
            if i == len(checks):
                checks.append(oracle(x, y, orbit(x, y, seed, coeff)))
            ans = checks[i](rays)
            if ans is True:
                count[i] += 1
                break
            if ans is not False:
                val = [dot(v, ans) for v in rays]
                require(min(val) < 0 < max(val))
                pending.extend(split(rays, ans))
                break
        else:
            remaining.append(rays)
    return tuple(count[i] for i in range(len(checks))), remaining


def rational_check(x, y, v):
    """For a ray defined over Q(sqrt(5)), take the rational coordinate of a score."""
    values = [Quad(0) + dot(b, v) for b in basis(x, y)]
    coeff = [(z.a, 0, 0) for z in values]
    for seed in [(1,), (1, 2, 4, 8, -2, 6)]:
        graph = orbit(x, y, seed + (0,) * (len(x) - len(seed)), coeff)
        if oracle(x, y, graph)(((1, 0, 0),)) is True:
            return True
    return False


def run(m):
    if m == 3:
        choices = [(1,), (1, 1, 1), (-1, -1, -1), (1, 1), (2, 1), (1, 2, 4)]
        expected = {5: [(0, 1, 0)], 6: [(1, 2, 1)], 8: [(1, 0, 0)],
                    10: [(1, -1, 0), (0, 1, -1)]}
    else:
        choices = [(1,), (1, 1, 1), (1, 1), (1, 2), (2, 2, 1), (1, -1, 2), (1, 3, 5, 7)]
        expected = {i: [(1, -1, 0)] for i in [7, 9, 10]}
    seeds = [p + (0,) * (2 * m - len(p)) for p in choices]
    counts = Counter()
    seen = set()
    for i, (x, y, order, proj) in enumerate(markings(m)):
        counts[proj, order] += 1
        passed, rest = refine(x, y, signed_orthants(3), seeds)
        require(all(len(rays) == 1 for rays in rest))
        bad = [v for (v,) in rest if m == 3 or not rational_check(x, y, v)]
        print(m, i, x[:m], y[:m], order, proj, sum(passed), len(rest), len(bad), flush=True)
        for v in bad:
            w = tuple(dot(b, v) for b in basis(x, y))
            print("  remaining", v, w[:m], w[2*m:3*m], flush=True)
        require(set(bad) == {tuple(a * t for t in v) for v in expected.get(i, [])
                             for a in (1, -1)})
        if bad:
            seen.add(i)
    require(seen == set(expected))
    require(counts == ({(12, 12): 2, (12, 24): 3, (24, 24): 4, (24, 48): 3} if m == 3
                       else {(60, 60): 10, (60, 120): 22}))
    print("order counts", sorted(counts.items()), "exceptional markings", sorted(seen))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("support", type=Path, help="directory containing covers.py and lifts.py")
    parser.add_argument("--model", type=int, choices=[3, 6])
    args = parser.parse_args()
    sys.path.insert(0, str(args.support.resolve(strict=True)))
    from covers import compose, dot, generated, inverse, minus, require, signed_orthants
    from lifts import certified, maximize, union
    for m in ([args.model] if args.model else [3, 6]):
        run(m)
