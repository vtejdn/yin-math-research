"""Integer tests on the two one-relator groups in C2904.

A normal form is (word, height), representing word times t^height.
Free letters use lower case for generators and upper case for inverses.
The four right steps, in order, are a, a^-1, b, b^-1.
"""

from itertools import accumulate

RADIUS = 8
CENTER = 100_000
RUNS = 250
CLIP_FROM = 160
CLIP = 1_800

# Each entry gives the height of b, the images under conjugation by t
# and the images under conjugation by its inverse.
RULES = {
    2: (-1, ("y", "xY"), ("yx", "x")),
    3: (3, ("y", "z", "Xz"), ("yZ", "x", "y")),
}


def inverse(w):
    return w[::-1].swapcase()


def concatenate(w, z):
    """Cancel across the join between two freely reduced words."""
    i = 0
    while i < min(len(w), len(z)) and w[-1-i] == z[i].swapcase():
        i += 1
    return w[:len(w)-i] + z[i:]


def substitute(w, rule):
    ans = ""
    for c in w:
        image = rule["xyz".index(c.lower())]
        ans = concatenate(ans, image if c.islower() else inverse(image))
    return ans


def graph(rank):
    step, forward, backward = RULES[rank]
    for x in "xyz"[:rank]:
        assert substitute(substitute(x, forward), backward) == x
        assert substitute(substitute(x, backward), forward) == x
    orbit = {0: "x"}
    for i in range(1, (RADIUS + 1) * abs(step) + 1):
        orbit[i] = substitute(orbit[i-1], forward)
        orbit[-i] = substitute(orbit[1-i], backward)
    sites = [("", 0)]
    index = {sites[0]: 0}
    steps = []
    sizes = [1]
    # Expand only centers through radius eight.  The edge list at each
    # such center knows all four neighbors, including the outer sphere.
    for _ in range(RADIUS + 1):
        for i in range(len(steps), len(sites)):
            w, h = sites[i]
            neighbors = (
                (w, h + 1), (w, h - 1),
                (concatenate(w, orbit[h]), h + step),
                (concatenate(w, inverse(orbit[h-step])), h - step),
            )
            for pair in neighbors:
                if pair not in index:
                    index[pair] = len(sites)
                    sites.append(pair)
            steps.append(tuple(index[pair] for pair in neighbors))
        sizes.append(len(sites))
    return sites, steps, sizes


def extend(x, n, steps):
    """Apply the signed adjacency to the zero extension into the full ball."""
    y = [0] * n
    for value, (a, aa, b, bb) in zip(x, steps, strict=True):
        y[a] += value
        y[aa] += value
        y[b] -= value
        y[bb] -= value
    return y


def witness(steps, n):
    """Generate a finite integer vector.  No convergence test is used."""
    m = len(steps)
    x = [CENTER] + [0] * (m-1)
    for i in range(RUNS):
        y = extend(x, n, steps)
        z = [28 * t for t in y]
        if i >= CLIP_FROM:
            for j in range(m, n):
                clipped = max(-CLIP, min(CLIP, y[j]))
                z[j] -= 49 * (y[j] - clipped)
        raw = [56 * x[j] + 13 * y[j] + z[a] + z[aa] - z[b] - z[bb]
               for j, (a, aa, b, bb) in enumerate(steps)]
        if raw[0] <= 0:
            raise ArithmeticError("nonpositive center")
        x = [(CENTER * t + raw[0] // 2) // raw[0] for t in raw]
    return x


def certificate(x, y):
    """Return exact inner products and the minimum required collision count."""
    norm = sum(t*t for t in x)
    product = sum(t * y[i] for i, t in enumerate(x))
    output = sum(t*t for t in y)
    delta = 13 * product + 28 * output - 291 * norm
    if delta <= 0:
        raise ArithmeticError("the vector does not contradict positivity")
    tail = sorted((t*t for t in y[len(x):]), reverse=True)
    total = [0, *accumulate(tail)]
    count = next(i for i, value in enumerate(total) if 28 * value >= delta)
    return norm, product, output, delta, count, 28*total[count-1], 28*total[count]


def main():
    for rank in RULES:
        sites, steps, sizes = graph(rank)
        x = witness(steps, len(sites))
        y = extend(x, len(sites), steps)
        print(rank, sizes)
        print(certificate(x, y))


if __name__ == "__main__":
    main()
