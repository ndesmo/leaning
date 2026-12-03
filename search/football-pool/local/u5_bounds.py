"""Valid lower bounds on u_5(a) = min # uncovered words of H(5,3) by a codewords (radius 1).

For each a, CP-SAT maximises coverage with a time limit; u_lb(a) = 243 - floor(best upper bound on
coverage) is a valid lower bound (exact when status OPTIMAL).  Symmetry: word 0 in the code (H(5,3)
is vertex-transitive).  Also enforce monotonicity u_lb(a) >= u_lb(a+1) is NOT valid in that direction;
we use u(a) >= u(a+1) (adding a word never uncovers), so u_lb(a) := max(u_lb(a), u_lb(a+1)).
usage: python u5_bounds.py time_per_a  -> writes bulk/u5_lb.json
"""
import sys, os, json, time
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import ball

d = 5
N = 3 ** d
tl = float(sys.argv[1]) if len(sys.argv) > 1 else 60
amax = int(sys.argv[2]) if len(sys.argv) > 2 else 26
res = {}
for a in range(1, amax + 1):
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for w in range(N)]
    c = [m.NewBoolVar("") for w in range(N)]
    for w in range(N):
        m.AddBoolOr([x[v] for v in ball(w, d)]).OnlyEnforceIf(c[w])
    m.Add(sum(x) == a)
    m.Add(x[0] == 1)
    m.Maximize(sum(c))
    s = cp_model.CpSolver()
    s.parameters.num_workers = 20
    s.parameters.max_time_in_seconds = tl
    t = time.time()
    st = s.Solve(m)
    ub = int(s.BestObjectiveBound() + 1e-6)
    res[a] = dict(status=s.StatusName(st), best=int(s.ObjectiveValue()), cov_ub=ub, u_lb=N - ub,
                  u_ub=N - int(s.ObjectiveValue()), time=round(time.time() - t, 1))
    print(a, res[a], flush=True)
tab = [N] + [max(0, res[a]["u_lb"]) for a in range(1, amax + 1)]
for a in range(amax - 1, -1, -1):
    tab[a] = max(tab[a], tab[a + 1])
tab.append(0)  # a = 27: K_3(5,1) = 27 achieves 0 (we only need a lower bound; 0 is trivially valid)
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bulk"), exist_ok=True)
json.dump(dict(raw=res, table=tab), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bulk", "u5_lb.json"), "w"))
print("table", tab)
