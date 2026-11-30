"""Three 'pedal simplex' maps on shapes of n-simplices, and their dynamics.

intouch : vertices -> tangency points of the inscribed sphere
feet    : vertices -> feet of the altitudes
circ    : vertices -> circumcentres of the facets (pedal simplex of the circumcentre)

Usage: python simplex_maps.py            (prints everything; seed fixed)
"""
import itertools, sys
import numpy as np

def planes(V):
    """a[i], b[i] with a[i].x + b[i] = 1 at vertex i and 0 on facet i."""
    n = V.shape[1]
    M = np.hstack([V, np.ones((n + 1, 1))])
    Minv = np.linalg.inv(M)
    return Minv[:n, :].T, Minv[n, :]

def intouch(V):
    a, b = planes(V)
    return -a / np.linalg.norm(a, axis=1, keepdims=True)   # unit outer normals = touch points (unit insphere, centre 0)

def feet(V):
    a, b = planes(V)
    return V - a / (a * a).sum(1, keepdims=True)

def circ(V):
    a, b = planes(V)
    A = 2 * (V[1:] - V[0]); rhs = (V[1:] ** 2).sum(1) - (V[0] ** 2).sum()
    O = np.linalg.solve(A, rhs)
    h = a @ O + b
    return O - h[:, None] * a / (a * a).sum(1, keepdims=True)

MAPS = {"intouch": intouch, "feet": feet, "circ": circ}

def edges2(V):
    n1 = V.shape[0]
    return np.array([((V[i] - V[j]) ** 2).sum() for i, j in itertools.combinations(range(n1), 2)])

def from_edges2(D, n):
    """vertices from squared edge lengths (vertex 0 at origin)."""
    idx = {p: k for k, p in enumerate(itertools.combinations(range(n + 1), 2))}
    d = lambda i, j: 0.0 if i == j else D[idx[(min(i, j), max(i, j))]]
    G = np.array([[(d(0, i) + d(0, j) - d(i, j)) / 2 for j in range(1, n + 1)] for i in range(1, n + 1)])
    L = np.linalg.cholesky(G)
    return np.vstack([np.zeros(n), L])

def shape_map(f, D, n):
    E = edges2(f(from_edges2(D, n)))
    return E / E.sum() * len(E)

def dev(V):
    E = np.sqrt(edges2(V)); return E.std() / E.mean()

def jac_eigs(f, n, h=1e-6):
    m = n * (n + 1) // 2
    D0 = np.ones(m)
    J = np.zeros((m, m))
    for k in range(m):
        e = np.zeros(m); e[k] = h
        J[:, k] = (shape_map(f, D0 + e, n) - shape_map(f, D0 - e, n)) / (2 * h)
    ev = np.linalg.eigvals(J)
    return sorted(np.round(ev.real, 5)), float(np.abs(ev.imag).max())

if __name__ == "__main__":
    rng = np.random.default_rng(20261129)
    print("== eigenvalues of the shape map at the regular simplex (one 0 is the scaling direction) ==")
    for name, f in MAPS.items():
        for n in range(2, 8):
            ev, im = jac_eigs(f, n)
            vals = sorted(set(ev))
            print(f"{name:8s} n={n}: " + ", ".join(f"{v:+.5f} x{ev.count(v)}" for v in vals))
    print("\n== global behaviour: random simplices (Gaussian vertices), 300 iterations ==")
    for name, f in MAPS.items():
        for n in (3, 4, 5):
            N = 100; conv = 0; blow = 0; finals = []
            for _ in range(N):
                V = rng.standard_normal((n + 1, n))
                try:
                    for it in range(300):
                        V = f(V)
                        V = V - V.mean(0); V /= np.sqrt((V ** 2).sum())
                        if not np.isfinite(V).all(): raise FloatingPointError
                    d = dev(V); finals.append(d)
                    if d < 1e-9: conv += 1
                except (np.linalg.LinAlgError, FloatingPointError):
                    blow += 1
            finals = np.array(finals)
            print(f"{name:8s} n={n}: converged to regular {conv}/{N}, numerical breakdown {blow}, "
                  f"median final dev {np.median(finals):.3g}, max {finals.max():.3g}")
