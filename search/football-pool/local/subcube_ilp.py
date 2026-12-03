"""Model C: subcube-aggregation ILP lower bound for K_3(n,1).

Partition H(n,3) into 3^(n-k) subcubes Q_y (y in H(n-k,3) = values of the last n-k coordinates).
a_y = #codewords in Q_y.  Lemma C (ARGUMENT.md): for every covering code,
    sum_{y' ~ y} a_{y'} >= u_k(a_y)   for all y,
where u_k(a) = min # words of H(k,3) left uncovered by a words of H(k,3).
So K_3(n,1) >= min sum a_y over integer a satisfying these. Computed exactly with CP-SAT.

usage: python subcube_ilp.py n k [time_limit]
"""
import sys, time
from ortools.sat.python import cp_model
sys.path.insert(0, __file__.rsplit('\\', 2)[0].rsplit('/', 2)[0] if False else '..')
sys.path.insert(0, '.')
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import ball


def umin_table(k):
    """u_k(a) for a = 0.. until 0, by CP-SAT max coverage (exact)."""
    N = 3 ** k
    tab = []
    a = 0
    while True:
        if k == 0:
            tab = [1, 0]
            return tab
        m = cp_model.CpModel()
        x = [m.NewBoolVar(f"x{w}") for w in range(N)]
        c = [m.NewBoolVar(f"c{w}") for w in range(N)]
        for w in range(N):
            m.AddBoolOr([x[v] for v in ball(w, k)]).OnlyEnforceIf(c[w])
        m.Add(sum(x) == a)
        m.Maximize(sum(c))
        s = cp_model.CpSolver()
        s.parameters.num_workers = 8
        s.parameters.max_time_in_seconds = 600
        st = s.Solve(m)
        assert st == cp_model.OPTIMAL, (k, a, s.StatusName(st))
        u = N - int(s.ObjectiveValue())
        tab.append(u)
        if u == 0:
            return tab
        a += 1


def neighbours(y, m):
    return [v for v in ball(y, m) if v != y]


def solve(n, k, tl=600):
    u = umin_table(k)
    K = len(u) - 1  # u[K] == 0
    m_ = n - k
    Y = 3 ** m_
    md = cp_model.CpModel()
    a = [md.NewIntVar(0, 3 ** k, f"a{y}") for y in range(Y)]
    for y in range(Y):
        z = [md.NewBoolVar(f"z{y}_{v}") for v in range(K)]  # z_v <=> a_y == v
        # a_y >= K or exactly one z
        big = md.NewBoolVar(f"big{y}")
        md.AddExactlyOne(z + [big])
        for v in range(K):
            md.Add(a[y] == v).OnlyEnforceIf(z[v])
        md.Add(a[y] >= K).OnlyEnforceIf(big)
        nb = sum(a[v] for v in neighbours(y, m_)) if m_ > 0 else 0
        md.Add(nb >= sum(u[v] * z[v] for v in range(K)))
    md.Minimize(sum(a))
    s = cp_model.CpSolver()
    s.parameters.num_workers = 20
    s.parameters.max_time_in_seconds = tl
    t = time.time()
    st = s.Solve(md)
    return u, s.StatusName(st), s.ObjectiveValue(), s.BestObjectiveBound(), time.time() - t, [s.Value(v) for v in a]


if __name__ == "__main__":
    n, k = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    u, st, obj, bd, dt, sol = solve(n, k, tl)
    print(f"n={n} k={k} u_k={u} status={st} obj={obj} bound={bd} time={dt:.1f}s")
    print("a =", sol)
