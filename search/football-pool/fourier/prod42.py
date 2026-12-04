"""Signed product construction F_3^6 = F_3^2 x F_3^4, H = ternary Hamming [4,2,3] (perfect), cosets H_1..H_9.
x = sum_j a_j (x) 1_{H_j}  =>  (Bx)(p,q in H_i) = (A2 a_i)(p) + s(p),  s = sum_j a_j,  sum x = 9 sum s.
CP-SAT feasibility for sum s = S (a_i entries in [-L, L]); a found solution is expanded to F_3^6 and verified."""
import itertools, numpy as np, sys
from ortools.sat.python import cp_model
from common6 import Bmat, Q
S = int(sys.argv[1]); L = int(sys.argv[2]) if len(sys.argv) > 2 else 4
cells = [(r, c) for r in range(3) for c in range(3)]
A2 = [[1 if (p != q and (p[0] == q[0] or p[1] == q[1])) else 0 for q in cells] for p in cells]
m = cp_model.CpModel()
a = [[m.NewIntVar(-L, L, "") for p in range(9)] for i in range(9)]
s = [sum(a[i][p] for i in range(9)) for p in range(9)]
m.Add(sum(s) == S)
for i in range(9):
    for p in range(9):
        m.Add(sum(A2[p][q] * a[i][q] for q in range(9)) + s[p] >= 1)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 120; sv.parameters.num_workers = 8
r = sv.Solve(m); print("S", S, "sum x", 9 * S, sv.StatusName(r))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    av = np.array([[sv.Value(v) for v in row] for row in a])
    # Hamming [4,2,3] ternary: generator rows 1011, 0112 (coords 2..5 of F_3^6); coset index = syndrome
    Hpar = np.array([[1, 1, 2, 0], [1, 2, 0, 1]])  # parity check of the tetracode (check: G H^T = 0)
    G = np.array([[1, 0, 1, 1], [0, 1, 1, 2]]); assert not ((G @ Hpar.T) % 3).any()
    x = np.zeros(Q, int)
    for w in range(Q):
        d = [(w // 3 ** i) % 3 for i in range(6)]
        p = 3 * d[0] + d[1]; syn = (Hpar @ np.array(d[2:])) % 3; i = 3 * syn[0] + syn[1]
        x[w] = av[i][p]
    f = Bmat() @ x
    print("verify: sum x", x.sum(), "min f", f.min(), "x range", x.min(), x.max(), "#neg", (x < 0).sum())
    np.savetxt(f"prod42_sum{9*S}.txt", x, fmt="%d")
