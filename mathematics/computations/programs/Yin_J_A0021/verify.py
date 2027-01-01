"""Verify the finite certificate, with a second derivation of the ball.

Normal form here is t^height times a reduced word in signed integers.
Only the supplied test vector is needed from the witness construction.
"""

from words import certificate, extend, graph, witness


def reduce_word(entries):
    stack = []
    for value in entries:
        if stack and stack[-1] == -value:
            stack.pop()
        else:
            stack.append(value)
    return tuple(stack)


def letter(letter_id, images):
    image = images[abs(letter_id)-1]
    return image if letter_id > 0 else tuple(-i for i in reversed(image))


def shift(rank, w, power):
    if rank == 2:
        images = ((2,), (1, -2)) if power > 0 else ((2, 1), (1,))
    else:
        images = ((2,), (3,), (-1, 3)) if power > 0 else ((2, -3), (1,), (2,))
    for _ in range(abs(power)):
        w = reduce_word(j for i in w for j in letter(i, images))
    return w


def multiply(rank, site, symbol):
    h, w = site
    k = -1 if rank == 2 else 3
    if symbol in "aA":
        step = 1 if symbol == "a" else -1
        return h + step, shift(rank, w, -step)
    if symbol == "b":
        return h + k, shift(rank, reduce_word((*w, 1)), -k)
    if symbol == "B":
        return h - k, reduce_word((*shift(rank, w, k), -1))
    raise ValueError(symbol)


def verify(rank):
    sites, steps, sizes = graph(rank)
    expected_sizes = [1, 5, 17, 47, 119, 287, 677, 1577, 3653, 8435]
    assert sizes == expected_sizes and (len(steps), len(sites)) == (3653, 8435)
    origin = (0, ())
    check = origin
    for symbol in ("aabbAB" if rank == 2 else "aabaBB"):
        check = multiply(rank, check, symbol)
    assert check == origin
    # Propagate the second coordinates to every endpoint on every step,
    # including those for which the first calculation combined two paths.
    labels = [None] * len(sites)
    labels[0] = origin
    incoming = [[] for _ in sites]
    for j, adj in enumerate(steps):
        assert labels[j] is not None
        for symbol, index in zip("aAbB", adj, strict=True):
            endpoint = multiply(rank, labels[j], symbol)
            if labels[index] is None:
                labels[index] = endpoint
            assert labels[index] == endpoint
            incoming[index].append((j, 1 if symbol in "aA" else -1))
    assert None not in labels and len(set(labels)) == len(sites)
    assert all((h - site[1]) == 0 for (h, _), site in zip(labels, sites, strict=True))
    x = witness(steps, len(sites))
    expected = {
        2: (109610320976, 327788294512, 987291545960, 8807711520,
            48, 8717330720, 8876734608),
        3: (111729994580, 334212791824, 1007093532836, 29956790340,
            255, 29900077088, 29976677136),
    }[rank]
    for sign in (1, -1):
        twisted = [t * sign**(labels[j][0] % 2) for j, t in enumerate(x)]
        action = [sum(twisted[j]*s*sign for j, s in row) for row in incoming]
        direct = extend(x, len(sites), steps)
        assert action == [t * sign**(labels[j][0] % 2) for j, t in enumerate(direct)]
        assert certificate(twisted, action) == expected
        # Independently sum the quadratic inequality on vertices.
        padded = twisted + [0]*(len(sites)-len(steps))
        energy = sum((3*t-u)*(97*t+28*u) for t, u in zip(padded, action, strict=True))
        assert -energy == expected[3]
        tail = sorted(action[len(steps):], key=abs, reverse=True)
        for i in (0, 1):
            value = 28*sum(t*t for t in tail[:expected[4]-1+i])
            assert value == expected[5+i]
        assert expected[5] < -energy <= expected[6]
    print(rank, "both signs", len(labels), "distinct vertices", "deficit", -energy)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    verify(2)
    verify(3)
