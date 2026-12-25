"""Linear enclosures on -1 <= h <= 1, with integer error in the complex 1-norm."""
from math import isqrt


S = 10**20


class Jet:
    # S*z = a + i*b + (c + i*d)*h + error, |Re error| + |Im error| <= e.
    __slots__ = ("a", "b", "c", "d", "e")

    def __init__(self, a, b=0, c=0, d=0, e=0):
        self.a, self.b, self.c, self.d, self.e = a, b, c, d, e

    def conj(self):
        return Jet(self.a, -self.b, self.c, -self.d, self.e)

    def real(self):
        return Jet(self.a, 0, self.c, 0, self.e)

    def lower(self):
        return self.a - abs(self.c) - self.e

    def size(self):
        return abs(self.a) + abs(self.b) + abs(self.c) + abs(self.d) + self.e

    def __add__(x, y):
        return Jet(x.a+y.a, x.b+y.b, x.c+y.c, x.d+y.d, x.e+y.e)

    def __sub__(x, y):
        return Jet(x.a-y.a, x.b-y.b, x.c-y.c, x.d-y.d, x.e+y.e)

    def __mul__(x, y):
        a,b,c,d = x.a,x.b,x.c,x.d
        A,B,C,D = y.a,y.b,y.c,y.d
        rest = ((abs(c)+abs(d)) * (abs(C)+abs(D))
                + x.e * y.size() + y.e * (x.size()-x.e))
        return Jet((a*A-b*B)//S, (a*B+b*A)//S,
                   (a*C-b*D+c*A-d*B)//S, (a*D+b*C+c*B+d*A)//S,
                   (rest+S-1)//S + 4)

    def divide(self, n):
        assert type(n) is int and n > 0
        return Jet(self.a//n, self.b//n, self.c//n, self.d//n,
                   (self.e+n-1)//n + 4)

    def inverse(self):
        # Only called for real quantities.
        m = self.lower()
        assert m > 0
        y = Jet(S*S//self.a, 0, -(self.c*S*S)//(self.a**2))
        y.e = ((ONE-self*y).size()*S + m-1)//m
        return y

    def sqrt(self):
        # Only called for nonnegative reals.
        a = isqrt(S*self.a)
        y = Jet(a, 0, (self.c*S)//(2*a))
        m = y.lower()
        assert m > 0
        y.e = ((self-y*y).size()*S + m-1)//m
        return y


ZERO, ONE, I = Jet(0), Jet(S), Jet(0, S)
PI = Jet(314159265358979323846, e=1)


def phase(k, n):
    t = (I*PI*Jet((2*k+1)*S, 0, S)).divide(24*n)
    v = ONE
    for j in range(18, 0, -1):
        v = ONE + (v*t).divide(j)
    v.e += 1
    return v


def matrix(entry):
    return [[entry(i, j) for j in range(3)] for i in range(3)]


def plus(M, N):
    return matrix(lambda i, j: M[i][j] + N[i][j])


def times(M, N):
    return matrix(lambda i, j: sum((M[i][k]*N[k][j] for k in range(3)), ZERO))


def pair(M, N):
    return sum((M[i][j]*N[i][j] for i in range(3) for j in range(3)), ZERO)


def data(k, n):
    r = phase(k, n)
    r2 = r*r
    r3 = r2*r
    r5 = r3*r2
    omega = (I*Jet(3*S).sqrt()-ONE).divide(2)
    roots = [ONE, omega, omega.conj()]
    sec = r3.real().inverse()
    rho = sec.divide(2)
    u = [(ONE - sec*(r5*w).real()).divide(3).sqrt() for w in roots]
    v = [x*(r3.conj()+w*r.conj()) for x,w in zip(u, roots)]

    def outer(t, scale):
        return matrix(lambda i, j: t[i] * t[j].conj() * scale)

    p = outer([x+y for x,y in zip(u,v)], (ONE+rho).inverse().divide(2))
    q = outer([x-y for x,y in zip(u,v)], (ONE-rho).inverse().divide(2))
    C = matrix(lambda i,j: p[i][j]-q[i][j])
    R = matrix(lambda i,j: (ONE if i == j else ZERO)-p[i][j]-q[i][j])
    return C, R, roots


def verify(k, n, words, weights, tests):
    C, R, roots = data(k, n)
    assert all(type(w) is int and w >= 0 for row in weights for w in row)
    assert sum(map(sum, weights)) == S
    base = 3 * sum(weights[i][i] for i in range(3))
    M = {}
    loss = 0
    for s in words:
        def entry(i, j):
            nonlocal loss
            a, b = tests[s][i][j]
            assert type(a) is int and type(b) is int
            w = weights[i][j]
            loss += w * (a*a + b*b)
            return Jet(w) * Jet(a, -b)
        M[s] = matrix(entry)
    base -= (9*loss + S*S-1)//(S*S)

    A = {a: matrix(lambda i,j: roots[a*i % 3]*C[j][i]) for a in (1, 2)}
    D = {a: matrix(lambda i,j: C[j][i]*roots[a*j % 3]) for a in (1, 2)}
    Rt = matrix(lambda i,j: R[j][i])
    penalty = 0
    for s in reversed(words):
        m = M[s]
        penalty += pair(m, R).size()
        if s:
            M[s[1:]] = plus(M[s[1:]], times(A[s[0]], m))
            M[s[:-1]] = plus(M[s[:-1]], times(times(Rt, m), D[s[-1]]))
    return base + 18*(pair(M[()], C).lower() - penalty)
