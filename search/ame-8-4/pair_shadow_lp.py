"""Pair-refined qubit shadow LP for AME(8,4).

View a pure state on (C^4)^8 as a pure 16-qubit state (pair i = qubits a_i, b_i).
Variables: A[f,h] = sum of a_P = tr(P rho)^2 over 16-qubit Paulis P whose support meets
f pairs in both qubits and h pairs in exactly one qubit. Symmetrised over the hyperoctahedral
group (permute pairs, swap inside a pair), which is valid because every constraint set below
is invariant under it, so any solution can be averaged.

Constraints:
  A[0,0] = 1; A[f,h] >= 0; A[f,h] = 0 for 1 <= f+h <= 4 (AME: rho on any 4 ququarts is I/4^4).
  Purity symmetry p(S) = p(S^c) for every S (pure state), averaged over S of each type.
  Generalised shadow inequality sum_S (-1)^{|S cap T|} tr(rho_S^2) >= 0 (Rains), for every
  qubit subset T, averaged over T of each type.
Usage: python pair_shadow_lp.py
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import numpy as np
from scipy.optimize import linprog

NP = 8
types = [(f, h) for f in range(NP + 1) for h in range(NP + 1 - f)]
idx = {t: i for i, t in enumerate(types)}


def N(f, h):
    # number of 16-qubit Paulis of type (f,h)
    return factorial(NP) // (factorial(f) * factorial(h) * factorial(NP - f - h)) * 9**f * 6**h


def poly_coeffs(cfg):
    """cfg: list of per-pair (G0,G1,G2). Return dict (f,h)->sum over Paulis of prod."""
    # dynamic programming over pairs: state (f,h)
    cur = {(0, 0): F(1)}
    for G0, G1, G2 in cfg:
        nxt = {}
        for (f, h), v in cur.items():
            for (df, dh, g) in ((0, 0, G0), (0, 1, G1), (1, 0, G2)):
                k = (f + df, h + dh)
                nxt[k] = nxt.get(k, F(0)) + v * g
        cur = nxt
    return cur


# per-pair factors for the shadow, by T cap pair: none, one qubit, both
SH = {0: (F(9, 4), F(9, 2), F(9, 4)), 1: (F(3, 4), F(-3, 2), F(-9, 4)), 2: (F(1, 4), F(-3, 2), F(9, 4))}
# per-pair factors for purity 2^{-|S|} sum_{supp P in S} a_P, by S cap pair
PU = {0: (F(1), F(0), F(0)), 1: (F(1, 2), F(3, 2), F(0)), 2: (F(1, 4), F(3, 2), F(9, 4))}


def row(table, t0, t1, t2):
    cfg = [table[0]] * t0 + [table[1]] * t1 + [table[2]] * t2
    c = poly_coeffs(cfg)
    r = [F(0)] * len(types)
    for (f, h), v in c.items():
        r[idx[(f, h)]] += v / N(f, h)
    return r


def build():
    A_eq, b_eq, A_ub, b_ub = [], [], [], []
    r = [F(0)] * len(types); r[idx[(0, 0)]] = F(1); A_eq.append(r); b_eq.append(F(1))
    for (f, h) in types:
        if 1 <= f + h <= 4:
            r = [F(0)] * len(types); r[idx[(f, h)]] = F(1); A_eq.append(r); b_eq.append(F(0))
    for t0 in range(NP + 1):
        for t1 in range(NP + 1 - t0):
            t2 = NP - t0 - t1
            # purity symmetry: S has t2 full pairs, t1 half pairs; S^c has t0 full, t1 half
            r1 = row(PU, t0, t1, t2); r2 = row(PU, t2, t1, t0)
            A_eq.append([x - y for x, y in zip(r1, r2)]); b_eq.append(F(0))
            # shadow >= 0  ->  -row <= 0
            A_ub.append([-x for x in row(SH, t0, t1, t2)]); b_ub.append(F(0))
    return A_eq, b_eq, A_ub, b_ub


if __name__ == "__main__":
    A_eq, b_eq, A_ub, b_ub = build()
    fl = lambda M: np.array([[float(x) for x in r] for r in M])
    res = linprog(np.zeros(len(types)), A_ub=fl(A_ub), b_ub=[float(x) for x in b_ub],
                  A_eq=fl(A_eq), b_eq=[float(x) for x in b_eq], bounds=[(0, None)] * len(types),
                  method="highs")
    print("status:", res.status, res.message)
    if res.status == 0:
        for t, v in zip(types, res.x):
            if abs(v) > 1e-9:
                print(t, v)
        # ququart enumerator check
        Aj = [sum(res.x[idx[(f, h)]] for (f, h) in types if f + h == j) for j in range(NP + 1)]
        print("ququart A_j:", [round(x, 6) for x in Aj])
