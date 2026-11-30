"""N(m): least n such that {0,1}^n has m points with all C(m,2) Hamming distances distinct.

Model: a coordinate splits the m points into S | complement (S not containing point 0,
S nonempty), so a configuration is a count c_S >= 0 per split, and
d(i,j) = sum of c_S over splits separating i and j.  n = sum c_S.
CP-SAT decides, for given (m, n), whether all distances can be distinct.

usage: python nmin.py m n [time_limit_s]
"""
import sys, itertools
from ortools.sat.python import cp_model

def solve(m, n, tl=600):
    M = cp_model.CpModel()
    splits = list(range(1, 2 ** (m - 1)))          # bitmask over points 1..m-1 (point 0 on the 0 side)
    c = {S: M.NewIntVar(0, n, f"c{S}") for S in splits}
    M.Add(sum(c.values()) == n)
    side = lambda S, i: 0 if i == 0 else (S >> (i - 1)) & 1
    d = {}
    for i, j in itertools.combinations(range(m), 2):
        v = M.NewIntVar(1, n, f"d{i}_{j}")
        M.Add(v == sum(c[S] for S in splits if side(S, i) != side(S, j)))
        d[i, j] = v
    M.AddAllDifferent(list(d.values()))
    # symmetry: point 0 and 1 realise the largest distance
    for k, v in d.items():
        if k != (0, 1):
            M.Add(v < d[0, 1])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 8
    r = s.Solve(M)
    name = s.StatusName(r)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        pts = [""] * m
        for S in splits:
            for _ in range(s.Value(c[S])):
                for i in range(m):
                    pts[i] += str(side(S, i))
        return name, pts
    return name, None

def verify(pts):
    ds = [sum(a != b for a, b in zip(x, y)) for x, y in itertools.combinations(pts, 2)]
    return len(set(ds)) == len(ds), sorted(ds)

if __name__ == "__main__":
    m, n = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    name, pts = solve(m, n, tl)
    print(m, n, name)
    if pts:
        print(pts, verify(pts))
