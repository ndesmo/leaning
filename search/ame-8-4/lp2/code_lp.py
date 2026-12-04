"""Pair-refined (2 qubits per ququart) shadow LP for ((N,K,d))_4 codes, pure or not.

P = rank-K projector on (C^4)^N viewed as 2N qubits. Ar[f,h] = sum |tr(E P)|^2, Br[f,h] = sum
tr(E P E P) over qubit Paulis E of pair-type (f full pairs, h half pairs); symmetrised over the
hyperoctahedral group (all constraints invariant).  Constraints:
  Ar_0 = K^2, Br_0 = K, Ar, Br >= 0, K Br >= Ar (Cauchy-Schwarz, per E);
  Knill-Laflamme: K Br = Ar for ququart weight 1..d-1;  pure: Ar = 0 there;
  MacWilliams: 2^-|S| sum_{supp E in S} Br = 2^-|S^c| sum_{supp E in S^c} Ar  (both = tr (tr_S P)^2);
  shadow  tr[(P(x)P) X_T] >= 0, X_T = (x)_{q in T} (I-F) (x)_{q not in T} (I+F)   (Rains);
  projector: tr[((1-P)(x)P) X_T] >= 0 and tr[((1-P)(x)(1-P)) X_T] >= 0  (since 0 <= P <= 1).
Usage: python code_lp.py N K d [--impure] [--no-proj]
"""
import sys
from fractions import Fraction as Fr
from math import factorial
import numpy as np
from scipy.optimize import linprog

SH = {0: (Fr(9, 4), Fr(9, 2), Fr(9, 4)), 1: (Fr(3, 4), Fr(-3, 2), Fr(-9, 4)), 2: (Fr(1, 4), Fr(-3, 2), Fr(9, 4))}
PU = {0: (Fr(1), Fr(0), Fr(0)), 1: (Fr(1, 2), Fr(3, 2), Fr(0)), 2: (Fr(1, 4), Fr(3, 2), Fr(9, 4))}


def build(NP, K, d, pure=True, proj=True):
    types = [(f, h) for f in range(NP + 1) for h in range(NP + 1 - f)]
    nt = len(types); idx = {t: i for i, t in enumerate(types)}
    Nc = lambda f, h: factorial(NP) // (factorial(f) * factorial(h) * factorial(NP - f - h)) * 9**f * 6**h

    def row(table, t0, t1, t2):
        cur = {(0, 0): Fr(1)}
        for G in [table[0]] * t0 + [table[1]] * t1 + [table[2]] * t2:
            nxt = {}
            for (f, h), v in cur.items():
                for (df, dh, g) in ((0, 0, G[0]), (0, 1, G[1]), (1, 0, G[2])):
                    k = (f + df, h + dh); nxt[k] = nxt.get(k, 0) + v * g
            cur = nxt
        r = [Fr(0)] * nt
        for (f, h), v in cur.items():
            r[idx[(f, h)]] += v / Nc(f, h)
        return r
    Z = [Fr(0)] * nt
    # variables x = [Ar (nt), Br (nt)]; rows (coeffs, rhs) meaning coeffs.x == rhs or coeffs.x >= rhs
    eq, ge = [], []
    e = lambda i: [Fr(int(j == i)) for j in range(nt)]
    eq.append((e(0) + Z, Fr(K * K))); eq.append((Z + e(0), Fr(K)))
    for t, (f, h) in enumerate(types):
        if t:
            ge.append(([-x for x in e(t)] + [K * x for x in e(t)], Fr(0)))
        if 1 <= f + h <= d - 1:
            eq.append(([-x for x in e(t)] + [K * x for x in e(t)], Fr(0)))
            if pure:
                eq.append((e(t) + Z, Fr(0)))
    for t0 in range(NP + 1):
        for t1 in range(NP + 1 - t0):
            t2 = NP - t0 - t1
            eq.append(([-x for x in row(PU, t2, t1, t0)] + row(PU, t0, t1, t2), Fr(0)))
            sh = row(SH, t0, t1, t2)
            ge.append((sh + Z, Fr(0)))
            if proj:
                nc, nT = 2 * t0 + t1, t1 + 2 * t2   # qubits outside / inside T
                ge.append(([-x for x in sh] + Z, -Fr(K * 3**nc)))
                ge.append((sh + Z, Fr(2 * K * 3**nc - 6**nc * 2**nT)))
    return types, eq, ge


def solve(NP, K, d, pure=True, proj=True):
    types, eq, ge = build(NP, K, d, pure, proj)
    fl = lambda rows: np.array([[float(x) for x in r] for r, _ in rows])
    res = linprog(np.zeros(2 * len(types)), A_ub=-fl(ge), b_ub=[-float(b) for _, b in ge],
                  A_eq=fl(eq), b_eq=[float(b) for _, b in eq], bounds=[(0, None)] * (2 * len(types)),
                  method='highs')
    return res, types, eq, ge


if __name__ == '__main__':
    NP, K, d = map(int, sys.argv[1:4])
    res, *_ = solve(NP, K, d, '--impure' not in sys.argv, '--no-proj' not in sys.argv)
    print(f'(({NP},{K},{d}))_4 pure={"--impure" not in sys.argv} proj={"--no-proj" not in sys.argv}:',
          res.status, res.message)
