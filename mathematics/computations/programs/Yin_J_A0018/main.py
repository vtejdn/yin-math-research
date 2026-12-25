"""Upper bounds on orders from short relations in the (3,2) free product."""
from itertools import product


def representatives(n):
    for digits in product("12", repeat=n):
        word = "".join(digits)
        flip = word.translate(str.maketrans("12", "21"))
        if word == min(w[i:] + w[:i]
                       for w in (word, flip, word[::-1], flip[::-1])
                       for i in range(n)):
            yield word


def append(w, letter):
    if not w or (w[-1] == "b") != (letter == "b"):
        return w + letter
    if letter == "b" or w[-1] != letter:
        return w[:-1]
    return w[:-1] + str(3 - int(letter))


def bound(digits, radius):
    names = [""]
    for w in names:
        if len(w) < radius:
            names.extend(w + c for c in "12b"
                         if not w or (w[-1] == "b") != (c == "b"))
    index = {w: i for i, w in enumerate(names)}
    edges = [tuple(index.get(append(t, c)[::s])
                   for s, t in ((1, w), (-1, w[::-1])) for c in "12b")
             for w in names]
    parent = list(range(len(names)))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    n = len(digits)
    word = "b".join(digits) + "b"
    todo = []
    for i in range(2 * n):
        w = word[i:] + word[:i]
        inverse = w[n:][::-1].translate(str.maketrans("12", "21"))
        todo.append((index[w[:n]], index[inverse]))
    for i, j in todo:
        a, b = sorted((root(i), root(j)))
        if a == b:
            continue
        parent[b] = a
        for u, v in zip(edges[a], edges[b]):
            if u is not None and v is not None and u != v:
                todo.append((u, v))
        edges[a] = tuple(u if u is not None else v
                         for u, v in zip(edges[a], edges[b]))
    roots = [i for i in range(len(names)) if parent[i] == i]
    if all(None not in edges[i][:3] for i in roots):
        return len(roots)
    return None


def main():
    exceptions = {"111111", "121212", "1111111",
                  "11111111", "11221122", "12121212"}
    counts = []
    for n in range(1, 9):
        words = list(representatives(n))
        counts.append(len(words))
        row = {}
        for word in words:
            if word in exceptions:
                exceptions.remove(word)
                continue
            row[word] = bound(word, 13)
            assert row[word] is not None, word
        print(n, row)
    assert not exceptions
    print("class counts", counts)


if __name__ == "__main__":
    main()
