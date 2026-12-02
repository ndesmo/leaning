"""Rigorous negative: an exact distribution q on {1..M} with sum q_m C(m,j) in [L_j,U_j]
for ALL j=1..M (equality at j=1).  Then no phase-free moment polynomial of any degree
can exclude N.  usage: python primal.py N"""
import sys
from fractions import Fraction as Fr
from math import comb
import numpy as np
from scipy.optimize import linprog
from moments import _divs, U_moments, L_moments
N = int(sys.argv[1]); D = _divs(N); M = len(D) - 1
B1 = sum(Fr(1, d) for d in D if d > 1)
U, L = U_moments(N, M), L_moments(N, M)
# maximise slack t: L_j + t*s_j <= E C(f,j) <= U_j - t*s_j, scaled per j
nv = M + 1
A, b = [], []
for j in range(2, M + 1):
    s = max(float(U[j] - L[j]), 1e-300) * 1e-3
    row = [comb(m, j) for m in range(1, M + 1)]
    sc = max(row)
    A.append([x / sc for x in row] + [s / sc]); b.append(float(U[j]) / sc)
    A.append([-x / sc for x in row] + [s / sc]); b.append(-float(L[j]) / sc)
Aeq = [[1] * M + [0], list(range(1, M + 1)) + [0]]
beq = [1, float(B1)]
r = linprog([0] * M + [-1], A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq,
            bounds=[(0, None)] * M + [(0, 1)], method="highs")
print("LP status", r.status, "slack", -r.fun)
q = [Fr(max(x, 0)).limit_denominator(10**12) for x in r.x[:M]]
# repair: exact sum 1 and mean B1 using masses at m=1 and m=2
s0 = sum(q[2:]); s1 = sum((m + 1) * q[m] for m in range(2, M))
# q1 + q2 = 1 - s0 ; q1 + 2 q2 = B1 - s1
q2 = (B1 - s1) - (1 - s0); q1 = (1 - s0) - q2
q[0], q[1] = q1, q2
ok = all(x >= 0 for x in q) and sum(q) == 1 and sum((m + 1) * q[m] for m in range(M)) == B1
for j in range(2, M + 1):
    E = sum(q[m - 1] * comb(m, j) for m in range(1, M + 1))
    ok &= (L[j] <= E <= U[j])
print(f"N={N}: exact feasible witness for all degrees: {ok}")
