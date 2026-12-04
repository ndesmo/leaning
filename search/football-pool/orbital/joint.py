"""Joint coordinate-quotient model: for every k-subset S of coordinates, y_S = counts of the code on
the projection to S (= orbit vector for the translation group L_S = {x : x_S = 0}); each satisfies its
covering system; all are linked by equal marginals on every (k-1)-subset. Valid relaxation of K_3(n,1)
(a code induces all of them consistently).  Usage: python joint.py n k timelimit workers [M]"""
import sys, itertools, json, time
from ortools.sat.python import cp_model
n, k, tl, W = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
M = int(sys.argv[5]) if len(sys.argv) > 5 else None
cap = 3 ** (n - k)
m = cp_model.CpModel()
pts = list(itertools.product(range(3), repeat=k))
y = {}
for S in itertools.combinations(range(n), k):
    for a in pts:
        y[S, a] = m.NewIntVar(0, cap, "")
    for a in pts:
        nb = [b for b in pts if sum(p != q for p, q in zip(a, b)) == 1]
        m.Add((1 + 2 * (n - k)) * y[S, a] + sum(y[S, b] for b in nb) >= cap)
tot = m.NewIntVar(0, 3 ** n, "tot")
for S in itertools.combinations(range(n), k):
    m.Add(sum(y[S, a] for a in pts) == tot)
if k >= 2:
    for T in itertools.combinations(range(n), k - 1):
        mp = {c: m.NewIntVar(0, 3 * cap, "") for c in itertools.product(range(3), repeat=k - 1)}
        for S in itertools.combinations(range(n), k):
            if not set(T) <= set(S): continue
            pos = [S.index(t) for t in T]
            for c in mp:
                m.Add(sum(y[S, a] for a in pts if tuple(a[p] for p in pos) == c) == mp[c])
if M is not None: m.Add(tot <= M)
m.Minimize(tot)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = W
t = time.time(); st = s.Solve(m)
print(json.dumps(dict(n=n, k=k, status=s.StatusName(st), bound=s.BestObjectiveBound(),
      obj=s.ObjectiveValue() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None, time=round(time.time()-t, 1))))
