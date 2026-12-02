"""Test of the 'perfect l1-ruler in Z^r' family: m points in Z^r with l1 distances exactly
1..N (N = C(m,2)) and total coordinate range N. Thermometer coding maps such a set to a perfect
set in {0,1}^N, and a perfect binary set lies in Z^r iff its cuts split into r chains (chains.py).
The diametral pair is antipodal, so WLOG it is (0,..,0) and (X_1,..,X_r) with sum X_i = N and
every point in the box. CP-SAT, one model per range vector X_1 <= ... <= X_r.
Usage: python planar.py m r timelimit_per_model workers [Xlo Xhi [max_interior]]
(optional range for X_1; optional ansatz: at most max_interior points off the box boundary)"""
import sys, itertools
from ortools.sat.python import cp_model

def partitions(N, r, lo=0):
    if r == 1:
        if N >= lo: yield (N,)
        return
    for x in range(lo, N//r + 1):
        for rest in partitions(N - x, r - 1, x):
            yield (x,) + rest

def solve(m, X, tl, workers, max_interior=None):
    N = m*(m-1)//2; r = len(X)
    md = cp_model.CpModel()
    P = [[md.NewIntVar(0, X[c], f"p{i}_{c}") for c in range(r)] for i in range(m)]
    for c in range(r):
        md.Add(P[0][c] == 0); md.Add(P[1][c] == X[c])
    D = {}
    for i, j in itertools.combinations(range(m), 2):
        parts = []
        for c in range(r):
            t = md.NewIntVar(0, X[c], ""); md.AddAbsEquality(t, P[i][c] - P[j][c]); parts.append(t)
        D[i, j] = md.NewIntVar(1, N, f"d{i}{j}"); md.Add(D[i, j] == sum(parts))
    md.AddAllDifferent(list(D.values()))
    # symmetry: order the middle points by distance to point 0
    for i in range(2, m - 1):
        md.Add(D[0, i] < D[0, i+1])
    if max_interior is not None:  # ansatz: at most this many points strictly inside the box (r = 2)
        inner = []
        for i in range(2, m):
            bs = []
            for c in range(r):
                for val in (0, X[c]):
                    bb = md.NewBoolVar(""); md.Add(P[i][c] == val).OnlyEnforceIf(bb); bs.append(bb)
            ins = md.NewBoolVar(""); md.AddBoolOr(bs + [ins]); inner.append(ins)
        md.Add(sum(inner) <= max_interior)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    st = s.Solve(md)
    pts = [[s.Value(v) for v in row] for row in P] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return s.StatusName(st), pts, s.WallTime()

if __name__ == "__main__":
    m, r, tl, w = map(int, sys.argv[1:5])
    N = m*(m-1)//2
    xlo, xhi = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (1, N)
    for X in partitions(N, r, 1):
        if not xlo <= X[0] <= xhi: continue
        mi = int(sys.argv[7]) if len(sys.argv) > 7 else None
        st, pts, wt = solve(m, X, tl, w, mi)
        print(f"m={m} r={r} ranges={X}: {st} ({wt:.1f}s) {pts if pts else ''}", flush=True)
