"""Quick triage of two sibling questions.  Run:  python siblings.py
Q2: P a centrally symmetric convex lattice polygon; N_k = number of lattice points of P on the
    line x = k.  Does sum_k N_k t^k have all its zeros on the unit circle?
Q3: P a convex lattice polygon, s in R^2.  Is sum_{m in P cap Z^2} exp(<s,m>) >= int_P exp(<s,x>) dx ?
"""
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(3)

def lattice_points(V):
    hull = ConvexHull(V); A, b = hull.equations[:, :2], hull.equations[:, 2]
    xs = np.arange(V[:, 0].min(), V[:, 0].max() + 1); ys = np.arange(V[:, 1].min(), V[:, 1].max() + 1)
    X, Y = np.meshgrid(xs, ys); P = np.stack([X.ravel(), Y.ravel()], 1)
    return P[(P @ A.T + b <= 1e-9).all(1)], V[hull.vertices]

# Q2
fails = 0; first = None; N = 3000
for _ in range(N):
    W = rng.integers(-6, 7, size=(rng.integers(2, 6), 2)); V = np.vstack([W, -W])
    if np.linalg.matrix_rank(V) < 2: continue
    P, _v = lattice_points(V)
    ks, cnt = np.unique(P[:, 0], return_counts=True)
    full = np.zeros(int(ks.max() - ks.min()) + 1); full[(ks - ks.min()).astype(int)] = cnt
    r = np.roots(full)
    if np.abs(np.abs(r) - 1).max() > 1e-6:
        fails += 1
        if first is None or len(full) < len(first[1]): first = (sorted(map(tuple, _v.tolist())), full.astype(int).tolist(), np.abs(r).max())
print(f'Q2: {fails} of {N} random symmetric lattice polygons have a zero off the unit circle; smallest found:', first)

# Q3
def dd_exp(a):   # divided difference of exp at 3 nodes, stable by Hermite-Genocchi quadrature
    n = 60; x, w = np.polynomial.legendre.leggauss(n); x = (x + 1) / 2; w = w / 2
    tot = 0.0
    for xi, wi in zip(x, w):
        yy = x * (1 - xi); ww = w * (1 - xi)
        tot += wi * (ww * np.exp(a[0] * (1 - xi - yy) + a[1] * xi + a[2] * yy)).sum()
    return tot
worst = np.inf; arg = None
for _ in range(1500):
    W = rng.integers(-5, 6, size=(rng.integers(3, 7), 2))
    if np.linalg.matrix_rank(W - W[0]) < 2: continue
    P, v = lattice_points(W)
    s = rng.normal(size=2) * rng.choice([0.3, 1, 3, 8])
    S = np.exp(P @ s).sum()
    I = 0.0
    for i in range(1, len(v) - 1):
        T = np.array([v[0], v[i], v[i + 1]]); area2 = abs(np.linalg.det(T[1:] - T[0]))
        I += area2 * dd_exp(T @ s)
    if S / I < worst: worst = S / I; arg = (v.tolist(), s.tolist())
print('Q3: smallest ratio sum/integral over 1500 random (polygon, s):', worst, arg)
