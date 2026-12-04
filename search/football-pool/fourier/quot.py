"""Signed relaxation restricted to x periodic under T = span of given generator vectors (heuristic: gives
upper bounds on the signed optimum, never lower bounds). Works on the quotient F_3^6 / T."""
import argparse, itertools, numpy as np
from ortools.sat.python import cp_model
from common6 import ball, digits, Q, N
ap = argparse.ArgumentParser()
ap.add_argument("--gens", default="111111")
ap.add_argument("--lo", type=int, default=-2); ap.add_argument("--hi", type=int, default=2)
ap.add_argument("--t", type=float, default=60); ap.add_argument("--M", type=int, default=None)
ap.add_argument("--out", default=None)
a = ap.parse_args()
gens = [[int(c) for c in g] for g in a.gens.split(",") if g]
def toint(d): return sum(di * 3 ** i for i, di in enumerate(d))
T = set()
for coef in itertools.product(range(3), repeat=len(gens)):
    T.add(toint([sum(c * g[i] for c, g in zip(coef, gens)) % 3 for i in range(N)]))
T = sorted(T)
def add(a_, b_): return toint([(x + y) % 3 for x, y in zip(digits(a_), digits(b_))])
rep = {}; reps = []
for w in range(Q):
    if w in rep: continue
    k = len(reps); reps.append(w)
    for t in T: rep[add(w, t)] = k
n = len(reps)
m = cp_model.CpModel()
y = [m.NewIntVar(a.lo, a.hi, f"y{k}") for k in range(n)]
for k in range(n):
    v = reps[k]
    # f(v) = sum_{u in ball(v)} x(u) = sum y[rep[u]]
    m.Add(sum(y[rep[u]] for u in ball(v)) >= 1)
obj = len(T) * sum(y)
if a.M is not None: m.Add(obj == a.M)
else: m.Minimize(obj)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = a.t; sv.parameters.num_workers = 4
r = sv.Solve(m)
print(a.gens, "|T|", len(T), "quotient", n, sv.StatusName(r), "obj", sv.ObjectiveValue() if a.M is None else a.M, "bound", sv.BestObjectiveBound() if a.M is None else "")
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) and a.out:
    x = [sv.Value(y[rep[w]]) for w in range(Q)]
    open(a.out, "w").write(" ".join(map(str, x)) + "\n")
