"""h(a0,a1,a2) = min uncovered points of F_3^5 by a set with exactly a_j words having last coordinate j.
Usage: python hprof.py a0 a1 a2 [timelimit]   prints a0 a1 a2 ub lb status"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
from ortools.sat.python import cp_model

def h(prof, tl=60.0, W=2):
    n, N = 5, 243
    md = cp_model.CpModel()
    x = [md.NewBoolVar("") for _ in range(N)]
    c = [md.NewBoolVar("") for _ in range(N)]
    for w in range(N):
        md.AddBoolOr([x[v] for v in ball(w, n)]).OnlyEnforceIf(c[w])
    for j in range(3):
        md.Add(sum(x[w] for w in range(81 * j, 81 * j + 81)) == prof[j])
    # symmetry: within a nonempty block, translations of F^4 act; fix one word of the largest block
    jmax = max(range(3), key=lambda j: prof[j])
    if prof[jmax] > 0:
        md.Add(x[81 * jmax] == 1)
    md.Minimize(N - sum(c))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = W
    st = s.Solve(md)
    return int(s.ObjectiveValue()), int(s.BestObjectiveBound()), s.StatusName(st)

if __name__ == "__main__":
    a = list(map(int, sys.argv[1:4]))
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0
    print(*a, *h(a, tl, int(os.environ.get("W", "2"))), flush=True)
