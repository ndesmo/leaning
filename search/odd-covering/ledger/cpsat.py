"""CP-SAT: maximise covered cells of Z/L by one class per divisor d>1 (exact optimum / bound).
Symmetry breaking (valid: translations then CRT-componentwise unit scalings): r_L = 0,
r_{p^a} for the top prime power of each p normalised to a unit-orbit representative.
usage: python cpsat.py L seconds workers [hint.json]"""
import sys, json, numpy as np
from ortools.sat.python import cp_model
from sympy import factorint

L = int(sys.argv[1]); T = float(sys.argv[2]); W = int(sys.argv[3])
mods = sorted(d for d in range(2, L + 1) if L % d == 0)
m = cp_model.CpModel()
y = {d: [m.NewBoolVar(f"y{d}_{r}") for r in range(d)] for d in mods}
for d in mods: m.AddExactlyOne(y[d])
m.Add(y[L][0] == 1)
for p, a in factorint(L).items():
    q = p ** a
    # unit-orbit representatives on Z/q: 0 and p^j for j<a
    reps = {0} | {p ** j for j in range(a)}
    for r in range(q):
        if r not in reps: m.Add(y[q][r] == 0)
cov = [m.NewBoolVar(f"c{x}") for x in range(L)]
for x in range(L):
    m.AddBoolOr([y[d][x % d] for d in mods] + [cov[x].Not()])
m.Maximize(sum(cov))
if len(sys.argv) > 4:
    H = json.load(open(sys.argv[4]))
    # hint must respect symmetry breaking; we only hint when it does (else skip)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = T; s.parameters.num_workers = W
s.parameters.log_search_progress = False
st = s.Solve(m)
best = s.ObjectiveValue(); bd = s.BestObjectiveBound()
print("status", s.StatusName(st), "covered", best, "bound", bd,
      "min uncovered in [", L - bd, ",", L - best, "] frac [", (L - bd) / L, ",", (L - best) / L, "]")
json.dump({"L": L, "status": s.StatusName(st), "covered": best, "bound": bd,
           "res": {d: next(r for r in range(d) if s.Value(y[d][r])) for d in mods} if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None},
          open(f"bulk/cpsat_{L}.json", "w"))
