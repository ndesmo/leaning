"""Projection-multiplicity relaxation. For a code C in F^2 x F^4 (two split coordinates), k_x = #{codewords
with last-4 part x}. Necessary: sum_{y~x} k_y >= f(k_x), f = 9,4,1,0,0,... (cells of the 3x3 rook grid not
rook-dominated by k_x rooks must be covered by distinct-cell contributions from neighbours y~x in H(4,3)).
Minimise sum k. Usage: python kmult.py [timelimit] [fixM]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
from ortools.sat.python import cp_model
F = [9, 4, 1, 0, 0, 0, 0, 0, 0, 0]
KMAX = 9
def solve(tl=120, fixM=None):
    md = cp_model.CpModel()
    z = [[md.NewBoolVar("") for t in range(KMAX + 1)] for x in range(81)]
    k = []
    for x in range(81):
        md.AddExactlyOne(z[x])
        k.append(sum(t * z[x][t] for t in range(KMAX + 1)))
    for x in range(81):
        nb = [y for y in ball(x, 4) if y != x]
        for t in range(3):
            md.Add(sum(k[y] for y in nb) >= F[t]).OnlyEnforceIf(z[x][t])
    tot = sum(k)
    if fixM is not None:
        md.Add(tot == fixM)
    md.Minimize(tot)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 20
    st = s.Solve(md)
    kv = [sum(t * s.Value(z[x][t]) for t in range(KMAX + 1)) for x in range(81)]
    return s.StatusName(st), s.ObjectiveValue(), s.BestObjectiveBound(), kv
if __name__ == "__main__":
    tl = float(sys.argv[1]) if len(sys.argv) > 1 else 120
    st, ub, lb, kv = solve(tl)
    print(st, ub, lb)
    from collections import Counter
    print(Counter(kv))
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bulk", "kvec.txt"), "w").write(" ".join(map(str, kv)))
