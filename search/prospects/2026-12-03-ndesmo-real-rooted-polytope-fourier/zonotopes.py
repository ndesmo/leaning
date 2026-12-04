"""Same test as probe.py on random zonotopes (Minkowski sums of segments) in R^3, and on
random centrally symmetric non-zonotopes.  Run:  python zonotopes.py"""
import itertools, sys
import numpy as np
from scipy.spatial import ConvexHull
import probe

def zonotope(G):
    V = np.array([np.array(s) @ G for s in itertools.product([1, -1], repeat=len(G))])
    return V[ConvexHull(V).vertices]

def test(V, dirs, rng, R=40.0, Hh=6.0):
    bad = 0; ex = None
    for u in dirs:
        u = u / np.abs(V @ u).max()
        H, C = probe.expsum(V, u)
        total = probe.count_box(H, C, R, Hh, n=100000) - 3
        real = probe.real_zeros(H, C, R, n=400001)
        if total != real:
            bad += 1
            if ex is None: ex = (total, real, [f'{w:.4f}' for w in probe.newton_nonreal(H, C, R, Hh, rng)[:2]])
    return bad, ex

if __name__ == '__main__':
    rng = np.random.default_rng(7)
    for m in (4, 5, 6, 8, 12):
        for trial in range(4):
            G = rng.normal(size=(m, 3))
            V = zonotope(G)
            dirs = [rng.normal(size=3) for _ in range(5)]
            bad, ex = test(V, dirs, rng)
            print(f'zonotope, {m:2d} generators, trial {trial}: vertices {len(V):3d}, bad directions {bad}/5', ex or ''); sys.stdout.flush()
    for trial in range(6):
        W = rng.normal(size=(5 + trial, 3)); V = np.vstack([W, -W]); V = V[ConvexHull(V).vertices]
        dirs = [rng.normal(size=3) for _ in range(5)]
        bad, ex = test(V, dirs, rng)
        print(f'random symmetric polytope, trial {trial}: vertices {len(V):3d}, bad directions {bad}/5', ex or ''); sys.stdout.flush()
