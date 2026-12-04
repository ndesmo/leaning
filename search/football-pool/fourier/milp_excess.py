"""Same feasibility problem as excess.py / marginal.py but as a HiGHS MILP.
k = number of coordinates (k=6: the full signed relaxation; k<6: necessary marginal conditions).
--hole2 'abc...' : holes at 0 and at this word (length k); e = e+ - holes, e+ >= 0.
--sym : (k=6 only) impose invariance of e under all coordinate permutations (gives feasible
        solutions only, i.e. upper bounds for the signed optimum)."""
import argparse, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
ap = argparse.ArgumentParser(); ap.add_argument("--k", type=int, default=6)
ap.add_argument("--M", type=int, nargs="+", default=[57]); ap.add_argument("--hole2", default=None)
ap.add_argument("--t", type=float, default=120); ap.add_argument("--save", action="store_true")
ap.add_argument("--emax", type=int, default=None)
a = ap.parse_args(); k = a.k
cells = list(itertools.product(range(3), repeat=k)); nc = len(cells)
dirs = [u for u in itertools.product(range(3), repeat=k) if any(u) and [c for c in u if c][0] == 1]
dirs = [u for u in dirs if abs(13 - 3 * sum(1 for c in u if c)) != 1]
C = np.array(cells)
hole = np.zeros(nc)
if a.hole2 is not None:
    hole[0] += 1; hole[cells.index(tuple(int(c) for c in a.hole2))] += 1
for M in a.M:
    X = 13 * M - 729
    nq = 2 * len(dirs); nv = nc + nq
    rows = []; lo = []; hi = []
    r = np.zeros(nv); r[:nc] = 1; rows.append(r); lo.append(X + hole.sum()); hi.append(X + hole.sum())
    for di, u in enumerate(dirs):
        mod = abs(13 - 3 * sum(1 for c in u if c))
        cls = (C @ np.array(u)) % 3
        for j, c in enumerate((1, 2)):
            r = np.zeros(nv)
            r[:nc] = (cls == c).astype(float) - (cls == 0).astype(float)
            r[nc + 2 * di + j] = -mod
            const = hole[cls == c].sum() - hole[cls == 0].sum()  # (E+_c - hc) - (E+_0 - h0) = mod q
            rows.append(r); lo.append(const); hi.append(const)
    A = np.array(rows)
    ub_e = (X + 2) if a.emax is None else a.emax
    lb = np.r_[np.zeros(nc), np.full(nq, -X - 10)]; ub = np.r_[np.full(nc, ub_e), np.full(nq, X + 10)]
    if a.hole2 is not None:  # holes themselves carry e+ = 0 (exactly uncovered)
        for i in np.nonzero(hole)[0]: ub[i] = 0
    res = milp(np.zeros(nv), constraints=LinearConstraint(A, lo, hi), integrality=np.ones(nv),
               bounds=Bounds(lb, ub), options={"time_limit": a.t})
    s = res.status
    tag = {0: "FEASIBLE", 1: "TIMEOUT", 2: "INFEASIBLE"}.get(s, str(s))
    extra = ""
    if res.x is not None:
        ep = np.rint(res.x[:nc]).astype(int)
        extra = f"support {np.count_nonzero(ep)}, max {ep.max()}"
        if a.save: np.savetxt(f"milp_k{k}_M{M}_h{a.hole2}.txt", ep, fmt="%d")
    print(f"k={k} M={M} X={X} hole2={a.hole2} emax={a.emax}: {tag} {extra}", flush=True)
