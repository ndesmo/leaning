#!/usr/bin/env python3
"""lemma_d2.py -- Lemma D check by case split into purely linear CP-SAT models (no reified '!=').
Z_d = Z_a x Z_b via CRT (t -> (t mod a, t mod b)), a = 3^i, b = 5^j.
Non-vanishing of c at the order-a character class <=> the push-forward to Z_a is not invariant
under the order-3 subgroup (b/a-coset counts not constant on cosets of (a/3)Z_a), similarly for b.
Case split: by translation (t -> t + b*s shifts the Z_a part freely and fixes the Z_b part, and vice
versa), the witness pair for each prime can be taken to start at 0: n_0 vs n_{k a/3} (k = 1, 2) for the
3-side and N_0 vs N_{k b/5} (k = 1..4) for the 5-side, with either strict inequality.  Each case is a
pure ILP: sum c = 15, Phi_d | c (linear), the two strict inequalities.  Expect all INFEASIBLE;
control s = 8 must give FEASIBLE cases."""
import sys, itertools
from ortools.sat.python import cp_model
from nc20 import phi_poly, polymod

def run(a, b, s, tl=300):
    d = a * b; P = phi_poly(d); deg = len(P) - 1
    rows = [[0] * d for _ in range(deg)]
    for t in range(d):
        r = polymod([0] * t + [1], P); r = r + [0] * (deg - len(r))
        for k in range(deg): rows[k][t] = r[k]
    feas = 0; unk = 0; ncase = 0
    for k3, k5, s3, s5 in itertools.product([1, 2], [1, 2, 3, 4], [1, -1], [1, -1]):
        m = cp_model.CpModel(); c = [m.NewIntVar(0, s, "") for _ in range(d)]
        m.Add(sum(c) == s)
        for row in rows: m.Add(sum(row[t] * c[t] for t in range(d) if row[t]) == 0)
        n = lambda u: sum(c[t] for t in range(d) if t % a == u)   # push-forward to Z_a
        N = lambda u: sum(c[t] for t in range(d) if t % b == u)   # push-forward to Z_b
        m.Add(s3 * (n(0) - n(k3 * a // 3)) >= 1)
        m.Add(s5 * (N(0) - N(k5 * b // 5)) >= 1)
        sv = cp_model.CpSolver(); sv.parameters.num_workers = 2; sv.parameters.max_time_in_seconds = tl
        r = sv.Solve(m); ncase += 1
        if r in (cp_model.OPTIMAL, cp_model.FEASIBLE): feas += 1
        elif r != cp_model.INFEASIBLE: unk += 1
    print("a=%d b=%d d=%d s=%d: %d cases, FEASIBLE %d, UNKNOWN %d, INFEASIBLE %d" % (a, b, d, s, ncase, feas, unk, ncase - feas - unk), flush=True)

PAIRS = [tuple(int(x) for x in sys.argv[1].split(","))] if len(sys.argv) > 1 else [(3, 5), (9, 5), (3, 25)]
TL = int(sys.argv[2]) if len(sys.argv) > 2 else 300
for a, b in PAIRS:
    for s in (15, 8):
        run(a, b, s, TL)
