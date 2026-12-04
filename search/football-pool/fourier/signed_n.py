"""Signed relaxation for general n: min sum x, x in Z^(3^n) (entries in [lo,hi]), B_n x >= 1. CP-SAT, and HiGHS as
an independent second solver.  Calibration against K_3(n,1) = 3, 5, 9, 27 for n = 2..5."""
import sys, numpy as np, itertools
from ortools.sat.python import cp_model
from scipy.optimize import milp, LinearConstraint, Bounds
n = int(sys.argv[1]); lo = int(sys.argv[2]); hi = int(sys.argv[3]); T = float(sys.argv[4]) if len(sys.argv) > 4 else 120
Q = 3 ** n
def ball(w):
    out = [w]
    for i in range(n):
        d = (w // 3 ** i) % 3
        for e in range(3):
            if e != d: out.append(w + (e - d) * 3 ** i)
    return out
B = np.zeros((Q, Q), int)
for w in range(Q): B[w, ball(w)] = 1
m = cp_model.CpModel(); x = [m.NewIntVar(lo, hi, "") for _ in range(Q)]
for v in range(Q): m.Add(sum(x[u] for u in ball(v)) >= 1)
m.Add(x[0] >= 1)  # symmetry: wlog some word has x >= 1 (translate) -- valid since sum x > 0
m.Minimize(sum(x))
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = T; sv.parameters.num_workers = 8
r = sv.Solve(m)
xs = np.array([sv.Value(v) for v in x])
print(f"n={n} [{lo},{hi}] CP-SAT {sv.StatusName(r)} obj {sv.ObjectiveValue()} bound {sv.BestObjectiveBound()} verify min f {(B@xs).min()} sum {xs.sum()} #neg {(xs<0).sum()}")
res = milp(np.ones(Q), constraints=LinearConstraint(B, 1, np.inf), integrality=np.ones(Q), bounds=Bounds(lo, hi), options={"time_limit": T})
print(f"n={n} [{lo},{hi}] HiGHS status {res.status} obj {res.fun} dual {getattr(res,'mip_dual_bound',None)}")
