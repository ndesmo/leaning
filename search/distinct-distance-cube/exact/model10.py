"""Structured CP-SAT model for distinct-distance sets in {0,1}^n.
Cases: (8,29), (8,30), (9,36).  See README in report for the symmetry argument.
Points: index 0 = origin.  Class A (contains origin), class B.
Point 1 = far endpoint (d(0,1) = dmax given).
usage: python model.py m n time_limit workers [seed]
"""
import sys, itertools
from ortools.sat.python import cp_model

def build(m, n):
    M = cp_model.CpModel()
    if (m, n) == (9, 36):
        # even class (size 6) = {0,1,2,3,4,5}, odd class = {6,7,8}; 0=origin, 1=all ones
        A = [0, 1, 2, 3, 4, 5]; B = [6, 7, 8]
        d01 = 36; far_in_A = True
    elif m == 8 and n in (29, 30):
        # class A (size 3, contains origin) = {0,2,3}; class B (size 5) = {1,4,5,6,7}
        A = [0, 2, 3]; B = [1, 4, 5, 6, 7]
        d01 = 29; far_in_A = False
    elif (m, n) == (10, 47):
        # classes 4 (with origin) and 6; cross = all 24 odd values 1..47, so d=47 cross antipodal
        A = [0, 2, 3, 4]; B = [1, 5, 6, 7, 8, 9]
        d01 = 47; far_in_A = False
    else:
        raise ValueError
    cls = {i: (0 if i in A else 1) for i in range(m)}
    pts = list(range(1, m))
    cuts = list(range(1, 2 ** (m - 1)))            # bit i-1 = side of point i
    side = lambda S, i: 0 if i == 0 else (S >> (i - 1)) & 1
    c = {S: M.NewIntVar(0, n, f"c{S}") for S in cuts}
    M.Add(sum(c.values()) == n)
    d = {}
    for i, j in itertools.combinations(range(m), 2):
        v = M.NewIntVar(1, n, f"d{i}_{j}")
        M.Add(v == sum(c[S] for S in cuts if side(S, i) != side(S, j)))
        d[i, j] = v
        if cls[i] != cls[j]:
            u = M.NewIntVar(0, n, f"u{i}_{j}"); M.Add(v == 2 * u + 1)
        else:
            u = M.NewIntVar(1, n, f"u{i}_{j}"); M.Add(v == 2 * u)
    M.AddAllDifferent(list(d.values()))
    M.Add(d[0, 1] == d01)
    # cross distances: in all three cases they are exactly the odd numbers 1..(2*#cross-1)
    cross = [d[k] for k in d if cls[k[0]] != cls[k[1]]]
    odd = list(range(1, 2 * len(cross), 2))
    for val in odd:
        bs = []
        for v in cross:
            b = M.NewBoolVar(""); M.Add(v == val).OnlyEnforceIf(b); M.Add(v != val).OnlyEnforceIf(b.Not()); bs.append(b)
        M.AddExactlyOne(bs)
    within = [d[k] for k in d if cls[k[0]] == cls[k[1]]]
    if (m, n) == (9, 36):
        for val in range(2, 37, 2):
            bs = []
            for v in within:
                b = M.NewBoolVar(""); M.Add(v == val).OnlyEnforceIf(b); M.Add(v != val).OnlyEnforceIf(b.Not()); bs.append(b)
            M.AddExactlyOne(bs)
    # weight ordering inside classes (point 0 and 1 excluded: fixed roles)
    w = {i: d[0, i] for i in pts}
    for grp in (A, B):
        free = [i for i in grp if i not in (0, 1)]
        for x, y in zip(free, free[1:]):
            M.Add(w[x] < w[y])
    if (m, n) == (9, 36):
        # global complement: sorted odd weights o1<o2<o3 -> WLOG o1+o3 < 36
        M.Add(w[6] + w[8] < 36)
    return M, c, cuts, side

def main():
    m, n = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]); nw = int(sys.argv[4]); seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    M, c, cuts, side = build(m, n)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = nw
    s.parameters.random_seed = seed
    s.parameters.log_search_progress = True
    r = s.Solve(M)
    print("RESULT", m, n, s.StatusName(r), s.WallTime(), flush=True)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        P = [""] * m
        for S in cuts:
            for _ in range(s.Value(c[S])):
                for i in range(m):
                    P[i] += str(side(S, i))
        with open(f"found_{m}_{n}.txt", "w") as f:
            f.write("\n".join(P) + "\n")
        print("\n".join(P))

if __name__ == "__main__":
    main()
