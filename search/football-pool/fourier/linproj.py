"""Lower bounds for the signed relaxation (hence for K) from linear projections phi: F_3^6 -> F_3^k, v -> G v,
G a k x 6 matrix of rank k with columns g_1..g_6.  If x is integer with Bx >= 1 then y = phi_*(x) is integer,
sum y = sum x, and (B_G y)(c) >= 3^(6-k) where B_G = delta_0 + sum_i (delta_{g_i} + delta_{2 g_i}) (convolution on F_3^k).
This captures exactly the Fourier/mod-p congruences for directions u in the row space of G.
Enumerates multisets of 6 columns up to column scaling (all of them, full rank), min sum y by MILP, signed or y>=0."""
import itertools, sys, argparse, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
ap = argparse.ArgumentParser(); ap.add_argument("--k", type=int, default=2)
ap.add_argument("--lo", type=float, default=-np.inf); ap.add_argument("--t", type=float, default=30)
ap.add_argument("--sample", type=int, default=0); ap.add_argument("--chunk", default="0/1"); ap.add_argument("--seed", type=int, default=0)
a = ap.parse_args(); k = a.k
pts = list(itertools.product(range(3), repeat=k)); idx = {p: i for i, p in enumerate(pts)}; n = len(pts)
proj = [p for p in pts if any(p) and [c for c in p if c][0] == 1]   # projective points
types = [tuple([0] * k)] + proj
def rank3(cols):
    M = [list(c) for c in cols]; M = [list(r) for r in zip(*M)]  # k x 6
    r = 0; ncol = len(M[0])
    for c in range(ncol):
        piv = next((i for i in range(r, k) if M[i][c] % 3), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = 1 if M[r][c] == 1 else 2
        M[r] = [(v * inv) % 3 for v in M[r]]
        for i in range(k):
            if i != r and M[i][c]: M[i] = [(vi - M[i][c] * vr) % 3 for vi, vr in zip(M[i], M[r])]
        r += 1
    return r
def solve(cols):
    A = np.zeros((n, n))
    for c in pts:
        for b in [tuple([0] * k)] + [tuple((s * gi) % 3 for gi in g) for g in cols for s in (1, 2)]:
            src = tuple((ci - bi) % 3 for ci, bi in zip(c, b)); A[idx[c], idx[src]] += 1
    res = milp(np.ones(n), constraints=LinearConstraint(A, 3.0 ** (6 - k), np.inf), integrality=np.ones(n),
               bounds=Bounds(a.lo, np.inf), options={"time_limit": a.t})
    return res
combos = [c for c in itertools.combinations_with_replacement(range(len(types)), 6) if rank3([types[i] for i in c]) == k]
if a.sample:
    rng = np.random.default_rng(a.seed); combos = [combos[i] for i in rng.choice(len(combos), a.sample, replace=False)]
ci, cn = map(int, a.chunk.split("/")); combos = combos[ci::cn]
best = None; results = {}
for c in combos:
    cols = [types[i] for i in c]
    res = solve(cols)
    val = None if res.x is None else int(round(res.fun)); db = getattr(res, "mip_dual_bound", None)
    lb = int(np.ceil(db - 1e-6)) if db is not None else None
    results[c] = (res.status, val, lb)
    if best is None or (lb is not None and lb > best[0]): best = (lb, cols, res.status, val)
vals = {}
for c, (s, v, lb) in results.items(): vals[lb] = vals.get(lb, 0) + 1
print(f"chunk {a.chunk} k={k} lo={a.lo}: {len(combos)} column multisets; distribution of proven lower bound: {dict(sorted(vals.items(), key=lambda z: (z[0] is None, z[0])))}")
print("best:", best)
nopt = sum(1 for s, v, lb in results.values() if s != 0); print("not solved to optimality:", nopt)
