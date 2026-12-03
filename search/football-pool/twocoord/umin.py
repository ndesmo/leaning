"""u_n(m) = min |F_3^n minus B1(S)| over |S|=m, by CP-SAT. Usage: python umin.py n m_lo m_hi [timelimit]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
from ortools.sat.python import cp_model

def umin(n, m, tl=60.0):
    N = 3 ** n
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{i}") for i in range(N)]
    c = [md.NewBoolVar(f"c{i}") for i in range(N)]
    for w in range(N):
        md.AddBoolOr([x[v] for v in ball(w, n)]).OnlyEnforceIf(c[w])
        md.Add(c[w] <= sum(x[v] for v in ball(w, n)))  # redundant, gives LP bound N-(2n+1)m
    md.Add(sum(x) == m)
    if m > 0:
        md.Add(x[0] == 1)  # vertex-transitive
    md.Minimize(N - sum(c))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = int(os.environ.get("W", "20"))
    st = s.Solve(md)
    return int(s.ObjectiveValue()), int(s.BestObjectiveBound()), s.StatusName(st)

if __name__ == "__main__":
    n, lo, hi = map(int, sys.argv[1:4])
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0
    for m in range(lo, hi + 1):
        ub, lb, st = umin(n, m, tl)
        print(n, m, ub, lb, st, flush=True)
