#!/usr/bin/env python3
"""lemma_d.py -- numerical check of Lemma D (README section 2) with CP-SAT, own encoding.
Lemma D: d = a*b with a = 3^i > 1, b = 5^j > 1.  If c: Z_d -> Z_{>=0}, sum c = s = 15,
c(zeta_d) = 0, then c(zeta_a) = 0 or c(zeta_b) = 0  (zeta_a := zeta_d^{d/a}).
Query: exists c with sum s, Phi_d | c, Phi_a does not divide c(x^{.}) at zeta_a, same for b?
Expect INFEASIBLE for s = 15, and FEASIBLE for the control s = 8 = 3 + 5.
With --count: enumerate all solutions of {sum = s, Phi_d | c} and compare with the count predicted
by de Bruijn's structure (nonneg. combinations of cosets of the order-3 and order-5 subgroups)."""
import sys
from math import comb
from ortools.sat.python import cp_model
from nc20 import phi_poly, polymod

def residue_forms(d, e):
    """linear forms (coefficient rows) of c(x) mod Phi_e evaluated as poly in zeta_d^(d/e):
    c(zeta_e') where position t contributes zeta_e^(t mod e)."""
    P = phi_poly(e); deg = len(P) - 1
    rows = [[0] * d for _ in range(deg)]
    for t in range(d):
        r = polymod([0] * (t % e) + [1], P); r = r + [0] * (deg - len(r))
        for k in range(deg): rows[k][t] = r[k]
    return rows

def model(d, a, b, s, nonvan=True):
    m = cp_model.CpModel(); c = [m.NewIntVar(0, s, "c%d" % t) for t in range(d)]
    m.Add(sum(c) == s)
    for row in residue_forms(d, d): m.Add(sum(row[t] * c[t] for t in range(d) if row[t]) == 0)
    if nonvan:
        for e in (a, b):
            lits = []
            for row in residue_forms(d, e):
                y = m.NewBoolVar(""); lits.append(y)
                m.Add(sum(row[t] * c[t] for t in range(d) if row[t]) != 0).OnlyEnforceIf(y)
            m.AddBoolOr(lits)
    return m, c

class Cnt(cp_model.CpSolverSolutionCallback):
    def __init__(s): super().__init__(); s.n = 0
    def on_solution_callback(s): s.n += 1

def predicted(d, s):
    n3, n5 = d // 3, d // 5   # number of cosets of the order-3 / order-5 subgroup
    tot = 0; const = 0
    for x in range(0, s // 3 + 1):
        if (s - 3 * x) % 5 == 0:
            y = (s - 3 * x) // 5
            if x and y: tot = None; break      # mixed decompositions exist: formula not used
            tot += comb(n3 + x - 1, x) if x else comb(n5 + y - 1, y)
    if tot is not None and s * 1 == d: tot -= 1  # constant function 1 is counted twice
    return tot

if __name__ == "__main__":
    workers = 2
    for d, a, b in [(15, 3, 5), (45, 9, 5), (75, 3, 25), (225, 9, 25)]:
        for s in (15, 8):
            m, c = model(d, a, b, s); sv = cp_model.CpSolver(); sv.parameters.num_workers = workers
            sv.parameters.max_time_in_seconds = 600
            r = sv.Solve(m)
            print("d=%d a=%d b=%d s=%d nonvanishing at a and b: %s" % (d, a, b, s, sv.StatusName(r)), flush=True)
    if "--count" in sys.argv:
        for d in (15, 45, 75):
            m, c = model(d, 0, 0, 15, nonvan=False); sv = cp_model.CpSolver()
            sv.parameters.enumerate_all_solutions = True; sv.parameters.num_workers = 1
            cb = Cnt(); r = sv.Solve(m, cb)
            print("d=%d s=15: #solutions of Phi_d | c = %d (%s); de Bruijn prediction %s" % (d, cb.n, sv.StatusName(r), predicted(d, 15)), flush=True)
