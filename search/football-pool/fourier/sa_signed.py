"""SA for the signed relaxation at fixed M: x in [lo,hi]^729 integer, sum x = M, energy = sum_v max(0, 1 - f(v)),
f = Bx.  Move: x[a] += 1, x[b] -= 1.  Optional holes: energy at hole h is |f(h)| (want f(h) = 0 exactly) and
--negpen adds a penalty per negative unit (to push toward true codes).  Solutions verified independently."""
import argparse, numpy as np, numba
from common6 import ball, Q, Bmat
ap = argparse.ArgumentParser(); ap.add_argument("--M", type=int, default=60)
ap.add_argument("--lo", type=int, default=-1); ap.add_argument("--hi", type=int, default=2)
ap.add_argument("--iters", type=float, default=3e7); ap.add_argument("--T0", type=float, default=1.0)
ap.add_argument("--restarts", type=int, default=4); ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--hole2", type=int, default=-1, help="distance of 2nd hole from hole 0 (holes at 0 and 1..10..0)")
ap.add_argument("--save", default=None)
a = ap.parse_args()
NB = np.array([ball(w) for w in range(Q)], dtype=np.int64)  # ball(w) symmetric
ishole = np.zeros(Q, np.int64)
if a.hole2 >= 0:
    ishole[0] = 1; ishole[sum(3 ** i for i in range(a.hole2))] = 1

@numba.njit(cache=True)
def cost(fv, h):
    if h: return abs(fv)
    return max(0, 1 - fv)

@numba.njit(cache=True)
def run(M, lo, hi, iters, T0, seed, NB, ishole):
    np.random.seed(seed)
    Qn = NB.shape[0]
    x = np.zeros(Qn, np.int64)
    for k in range(M):
        while True:
            w = np.random.randint(Qn)
            if x[w] < hi: x[w] += 1; break
    f = np.zeros(Qn, np.int64)
    for w in range(Qn):
        for v in NB[w]: f[v] += x[w]
    E = 0
    for v in range(Qn): E += cost(f[v], ishole[v])
    best = E; bestx = x.copy()
    for it in range(int(iters)):
        T = T0 * (1 - it / iters) + 0.02
        p = np.random.randint(Qn); q = np.random.randint(Qn)
        if p == q or x[p] >= hi or x[q] <= lo: continue
        d = 0
        for v in NB[p]: d += cost(f[v] + 1, ishole[v]) - cost(f[v], ishole[v]); f[v] += 1
        for v in NB[q]: d += cost(f[v] - 1, ishole[v]) - cost(f[v], ishole[v]); f[v] -= 1
        if d <= 0 or np.random.random() < np.exp(-d / T):
            x[p] += 1; x[q] -= 1; E += d
            if E < best:
                best = E; bestx = x.copy()
                if best == 0: break
        else:
            for v in NB[p]: f[v] -= 1
            for v in NB[q]: f[v] += 1
    return best, bestx

B = Bmat()
overall = None
for r in range(a.restarts):
    best, x = run(a.M, a.lo, a.hi, a.iters, a.T0, a.seed * 1000 + r, NB, ishole)
    f = B @ x
    ok_cov = all((f[v] == 0) if ishole[v] else (f[v] >= 1) for v in range(Q))
    print(f"M={a.M} lo={a.lo} hi={a.hi} hole2={a.hole2} restart {r}: energy {best}; verify sum={x.sum()} feasible={ok_cov} "
          f"#neg={(x<0).sum()} range [{x.min()},{x.max()}]", flush=True)
    if best == 0:
        if a.save: np.savetxt(a.save, x, fmt="%d")
        break
