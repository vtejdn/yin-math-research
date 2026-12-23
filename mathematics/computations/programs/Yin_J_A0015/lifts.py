"""Higher orbits for the exact finite assignment calculation."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache

from covers import (basis, check_all, compose, cut, dot, inverse, minus,
                    orbit_graph, representatives, require)


def maximize(graph, weights):
    """Integer primal and dual assignment followed by direct verification."""
    n = len(graph)
    row = [0] * n
    col = [max(w) for w in weights]
    to_col = [-1] * n
    to_row = [-1] * n
    chosen = [-1] * n
    for start in range(n):
        S, T = set(), set()
        slack = {}
        j = start
        while True:
            require(j not in S)
            S.add(j)
            for t, (a, _) in enumerate(graph[j]):
                if a not in T:
                    val = col[j] + row[a] - weights[j][t]
                    u = (val, j, t)
                    if a not in slack or u < slack[a]:
                        slack[a] = u
            diff, b = min((v[0], k) for k, v in slack.items() if k not in T)
            require(diff >= 0)
            if diff:
                for k in S:
                    col[k] -= diff
                for k in T:
                    row[k] += diff
                for k, (v, i, t) in slack.items():
                    if k not in T:
                        slack[k] = (v - diff, i, t)
            if to_col[b] < 0:
                break
            T.add(b)
            j = to_col[b]
        while b != -1:
            val, j, t = slack[b]
            require(val == 0)
            to_col[b], to_row[j], chosen[j], b = j, b, t, to_row[j]

    require(sorted(to_row) == list(range(n)))
    for j in range(n):
        require(to_col[to_row[j]] == j and 0 <= chosen[j] < len(graph[j]))
        for t, (a, _) in enumerate(graph[j]):
            require(col[j] + row[a] >= weights[j][t])
            if chosen[j] == t:
                require(to_row[j] == a and col[j] + row[a] == weights[j][t])
    return chosen, to_col, col, row


def union(graph, weights, solution):
    """Tight alternating graph after contraction of the chosen edges."""
    chosen, to_col, col, row = solution
    n = len(graph)
    adjacent = [[] for _ in graph]
    reach = [1 << j for j in range(n)]
    for j in range(n):
        for t, (a, _) in enumerate(graph[j]):
            if t != chosen[j] and col[j] + row[a] == weights[j][t]:
                k = to_col[a]
                adjacent[j].append((t, k))
                reach[j] |= 1 << k
    for k in range(n):
        for j in range(n):
            if (reach[j] >> k) & 1:
                reach[j] |= reach[k]
    return [[(t, k) for t, k in edges if (reach[k] >> j) & 1]
            for j, edges in enumerate(adjacent)]


def certified(x, y, chosen, rest, roots):
    if any(len(alt) > 1 for alt in rest):
        return False
    identity = tuple(range(len(x)))
    letters = (identity, x, y)
    back = tuple(map(inverse, letters))
    pending = {j for j, alt in enumerate(rest) if alt}
    require(pending == {k for alt in rest for _, k in alt})
    while pending:
        start = j = min(pending)
        word = []
        while True:
            pending.remove(j)
            (t, k), = rest[j]
            if t:
                word.append(t)
            if chosen[k]:
                word.append(-chosen[k])
            j = k
            if j == start:
                break
        # A word in travel order acts by successive multiplication on the left.
        n = len(word)
        require(n > 0)
        for size in (range(1, n + 1) if roots else (n,)):
            if n % size or word[:size] * (n // size) != word:
                continue
            p = identity
            for t in word[:size]:
                p = compose(letters[t] if t > 0 else back[-t], p)
            if p != identity:
                break
        else:
            return False
    return True


def oracle(x, y, seed, coeff, roots):
    graph = orbit_graph(x, y, seed, coeff)

    @lru_cache(1024)
    def optimize(direction):
        weights = [[dot(w, direction) for _, w in edges] for edges in graph]
        solution = maximize(graph, weights)
        chosen = solution[0]
        form = tuple(sum(v) for v in zip(*(graph[j][t][1] for j, t in enumerate(chosen)),
                                        strict=True))
        good = certified(x, y, chosen, union(graph, weights, solution), roots)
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


def refine(x, y, pending, seeds, roots=False):
    coeff = basis(x, y)
    checks = [oracle(x, y, seed, coeff, roots) for seed in seeds]
    count = Counter()
    unresolved = []
    pending = list(pending)
    while pending:
        rays = pending.pop()
        for i, check in enumerate(checks):
            outcome = check(rays)
            if outcome is True:
                count[i] += 1
                break
            if outcome is not False:
                val = [dot(v, outcome) for v in rays]
                require(min(val) < 0 < max(val))
                pending.extend(cut(rays, outcome))
                break
        else:
            unresolved.append(rays)
    return tuple(count[i] for i in range(len(checks))), unresolved


def digits(p):
    return "".join(map(str, p))


def main():
    parser = ArgumentParser()
    parser.add_argument("--show", type=int, default=0)
    args = parser.parse_args()
    base = [tuple(sign * int(i < k) for i in range(5))
            for k in (1, 2) for sign in (1, -1)]
    seeds = [(1, -1, 0, 0, 0), (1, 1, -1, -1, 0), (1, 1, -1, 0, 0),
             (-1, -1, 1, 0, 0), (3, 1, 0, 0, 0), (-3, -1, 0, 0, 0),
             (0, 1, 3, 7, 12), (0, -1, -3, -7, -12)]
    total = Counter()
    counts = [0, 0, 0]
    residual = []
    for x, y, order in representatives(5):
        total[order] += 1
        if order < 12:
            continue
        _, remaining = check_all(x, y, base)
        _, second = refine(x, y, remaining, seeds)
        require(all(len(rays) == 1 for rays in second))
        _, rest = refine(x, y, second, base + seeds, roots=True)
        sizes = [len(remaining), len(second), len(rest)]
        counts = [s + t for s, t in zip(counts, sizes, strict=True)]
        print(digits(x), digits(y), order, sizes, flush=True)
        for rays in rest[:args.show]:
            print("  unresolved", rays)
        for (v,) in rest:
            require(order == 120)
            w = tuple(dot(b, v) for b in basis(x, y))
            residual.append((digits(x), digits(y), w))
    print("order counts", sorted(total.items()), "unresolved by stage", counts)
    require(total == {5: 2, 10: 1, 20: 3, 60: 6, 120: 12})
    expected = [
        ("02341", "10423", (1, 0, -1, 0, 0), (1, 0, 0, 0, -1)),
        ("02341", "13042", (1, 0, 0, -1, 0), (0, 0, 0, 0, 0)),
        ("02341", "13402", (1, 0, 0, 0, -1), (1, 0, 0, 0, -1)),
        ("10342", "23401", (0, 1, 0, 0, -1), (0, 0, 0, 0, 0)),
    ]
    for row in expected:
        print("remaining line", *row)
    require(sorted(residual) == sorted(
        (x, y, tuple(s * t for t in a + b))
        for x, y, a, b in expected for s in (1, -1)))


if __name__ == "__main__":
    main()
