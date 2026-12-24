"""Finite identifications in the path groupoid on three parallel edges."""
from functools import lru_cache


@lru_cache(None)
def path(w):
    # A capital letter leaves part zero.
    start = int(w[0].islower())
    colors = ""
    for letter in w:
        if (start + len(colors)) % 2 != int(letter.islower()):
            colors += "0"
        colors += letter.lower()
    if len(colors) % 2:
        colors += "0"
    return start, colors


class Ball:
    def __init__(self, radius):
        self.radius = radius
        self.names = [(0,""), (1,"")]
        for s,w in self.names:
            if len(w) < radius:
                self.names.extend((s,w+c) for c in "0ab" if not w.endswith(c))
        numbers = {v:i for i,v in enumerate(self.names)}
        self.numbers = numbers
        self.next = {}
        for i,(s,w) in enumerate(self.names):
            self.next[i] = tuple(
                numbers.get((1-s,w[1:] if w.startswith(c) else c+w)) for c in "0ab") + tuple(
                numbers.get((s,w[:-1] if w.endswith(c) else w+c)) for c in "0ab")

    @lru_cache(None)
    def splits(self,w):
        start,colors = path(w)
        n = len(colors)
        k = n // 2
        if k > self.radius:
            return ()
        data = []
        for i in range(n):
            word = colors[i:] + colors[:i]
            s = (start+i) % 2
            data.append((self.numbers[s,word[:k]],self.numbers[s,word[k:][::-1]]))
        return tuple(data)

    def test(self,words,girth):
        small = 6 * (2**(girth//2-1) - 1) + 2
        parent = {}
        edges = {}
        todo = [e for w in sorted(words) for e in self.splits(w)]
        for a,b in todo:
            while a in parent:
                a = parent[a]
            while b in parent:
                b = parent[b]
            if a == b:
                continue
            if a < small and b < small:
                return False
            if a > b:
                a,b = b,a
            parent[b] = a
            u = edges.get(a,self.next[a])
            v = edges.get(b,self.next[b])
            for i,j in zip(u,v):
                if i != j and i is not None and j is not None:
                    todo.append((i,j))
            if None in u:
                edges[a] = tuple(j if i is None else i for i,j in zip(u,v))
        # A visible periodic orbit for 0a contradicts girth at least four.
        a = 0
        seen = set()
        while a not in seen:
            seen.add(a)
            for i in (3,4):
                a = edges.get(a,self.next[a])[i]
                if a is None:
                    return True
                while a in parent:
                    a = parent[a]
        return False
