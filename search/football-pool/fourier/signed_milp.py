"""Signed lattice relaxation via HiGHS MILP (scipy.optimize.milp).
min sum x  s.t. Bx >= 1 (or holes), lo <= x <= hi, x integer."""
import argparse, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from common6 import Bmat, Q
ap = argparse.ArgumentParser()
ap.add_argument("--lo", type=int, default=-1); ap.add_argument("--hi", type=int, default=1)
ap.add_argument("--t", type=float, default=120); ap.add_argument("--M", type=int, default=None)
ap.add_argument("--holes", type=int, default=None); ap.add_argument("--out", default=None)
ap.add_argument("--fmax", type=float, default=np.inf)
a = ap.parse_args()
B = Bmat()
lb = np.ones(Q); ub = np.full(Q, a.fmax)
if a.holes is not None:
    h2 = sum(3 ** i for i in range(a.holes))
    for h in (0, h2): lb[h] = 0; ub[h] = 0
cons = [LinearConstraint(csr_matrix(B), lb, ub)]
if a.M is not None:
    cons.append(LinearConstraint(np.ones((1, Q)), a.M, a.M))
c = np.ones(Q) if a.M is None else np.zeros(Q)
res = milp(c, constraints=cons, integrality=np.ones(Q), bounds=Bounds(a.lo, a.hi),
           options={"time_limit": a.t, "disp": False})
print(vars(a), res.status, res.message, "obj", res.fun, "dual bound", getattr(res, "mip_dual_bound", None))
if res.x is not None:
    xs = np.rint(res.x).astype(int)
    f = B @ xs
    print("sum x", xs.sum(), "min f", f.min(), "max f", f.max(), "x values", dict(zip(*np.unique(xs, return_counts=True))))
    if a.out: np.savetxt(a.out, xs, fmt="%d")
