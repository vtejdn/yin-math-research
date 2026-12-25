"""Floating point suggestions only. All mathematical checks use integer arithmetic."""
import numpy as np
from scipy.optimize import minimize


def coefficients(t, words):
    om = np.exp(2j*np.pi*np.arange(3)/3)
    p = (1 - (np.exp(5j*t/6)*om).real/np.cos(t/2))/3
    u = np.sqrt(p)
    v = u * (1 + om*np.exp(1j*t/3)) * np.exp(-1j*t/2)
    rho = 1/(2*np.cos(t/2))
    C = (np.outer(u+v, (u+v).conj())/(2*(1+rho))
         - np.outer(u-v, (u-v).conj())/(2*(1-rho)))
    R = np.eye(3) - C@C
    f = {}
    for j, s in enumerate(words):
        if not s:
            M = np.zeros((1+len(words), 3, 3), dtype=complex)
            M[0] = C
        else:
            M = ((C * om**s[0]) @ f[s[1:]]
                 + R @ (f[s[:-1]] * om**s[-1]) @ C)
        M[j+1] = R
        f[s] = M
    return np.stack(list(f.values()))


def suggest(k, n, words, scale):
    F = coefficients(np.pi*(2*k+1)/(4*n), words)
    G = np.einsum("lbij,lcij->ijbc", F.conj(), F)*9
    G[:,:,0,0] += 3*np.eye(3)
    ix = np.triu_indices(3)
    e = np.eye(len(words)+1)[0]

    def solve(w):
        a = np.zeros((3,3))
        a[ix] = w
        a = (a+a.T)/2
        y = np.linalg.solve(np.einsum("ij,ijbc->bc", a, G), e)
        return a, y

    def objective(w):
        _, y = solve(w)
        g = np.einsum("ijbc,b,c->ij", G, y.conj(), y).real
        return y[0].real, -(g+g.T)[ix]/2

    z = minimize(objective, [1/6]*6, jac=True, method="SLSQP",
                 constraints={"type":"eq", "fun":lambda w: w.sum()-1},
                 bounds=[(1e-5,1)]*6, tol=1e-9)
    W, y = solve(z.x)
    L = np.einsum("lbij,b->lij", F, y/y[0])
    weights = [[round(float(w)*scale) for w in row] for row in W]
    weights[1][1] += scale - sum(map(sum, weights))
    tests = {s: [[(round(float(v.real)*scale), round(float(v.imag)*scale))
                  for v in row] for row in M] for s,M in zip(words,L)}
    return weights, tests
