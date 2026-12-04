"""Signed code lattice relaxation: min sum x, x in Z^729, x_w in [lo,hi], (Bx)(v) >= 1 for all v.
Optional: --holes d  -> fix sum x = M and require (Bx)(h1)=(Bx)(h2)=0 for h1=0, h2 at distance d,
(Bx)>=1 elsewhere (the lattice version of 'M-set with exactly these two holes').
Optional --fmax c: (Bx)(v) <= c."""
import argparse, sys
from ortools.sat.python import cp_model
from common6 import ball, Q
ap = argparse.ArgumentParser()
ap.add_argument("--lo", type=int, default=-1); ap.add_argument("--hi", type=int, default=1)
ap.add_argument("--M", type=int, default=None); ap.add_argument("--holes", type=int, default=None)
ap.add_argument("--fmax", type=int, default=None); ap.add_argument("--t", type=float, default=60)
ap.add_argument("--out", default=None)
a = ap.parse_args()
m = cp_model.CpModel()
x = [m.NewIntVar(a.lo, a.hi, f"x{w}") for w in range(Q)]
holes = set()
if a.holes is not None:
    h2 = sum(3 ** i for i in range(a.holes))  # word 11..100..0, distance d from 0
    holes = {0, h2}
for v in range(Q):
    s = sum(x[u] for u in ball(v))
    if v in holes: m.Add(s == 0)
    else: m.Add(s >= 1)
    if a.fmax is not None: m.Add(s <= a.fmax)
if a.M is not None: m.Add(sum(x) == a.M)
else: m.Minimize(sum(x))
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = a.t; sv.parameters.num_workers = 16
r = sv.Solve(m)
print(vars(a), sv.StatusName(r), "obj", sv.ObjectiveValue() if a.M is None else a.M, "bound", sv.BestObjectiveBound() if a.M is None else "-")
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    xs = [sv.Value(v) for v in x]
    from collections import Counter
    print("value counts", sorted(Counter(xs).items()))
    if a.out:
        open(a.out, "w").write(" ".join(map(str, xs)) + "\n")
