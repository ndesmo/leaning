"""Model B: Delsarte LP + radius-1 local configuration LP, coupled by pair-count identities.

Variables (all real, >= 0):
  A_d, d=0..n      : number of ordered pairs (c,c') of codewords with d(c,c') = d  (A_0 = M)
  p_t              : number of words x whose radius-1 local type is t
Local type of x: t = (c0, n0, n1, n2): c0 = [x in C], n_j = # coordinates i in which exactly j of
the two neighbours of x in direction i are codewords.  Covering: c0 + n1 + 2 n2 >= 1.
Constraints (Lemmas B1-B3 in ARGUMENT.md):
  sum_t p_t = 3^n ; sum_t p_t c0 = M
  for each (i,j,d) with i,j <= 1: sum_t p_t N_ij^d(t) = A_d * p^d_ij
     (N_ij^d(t) = # ordered codeword pairs (c,c') with d(x,c)=i, d(x,c')=j, d(c,c')=d)
  Delsarte: sum_d A_d K_k(d) >= 0 for k = 0..n.
Minimise M.  usage: python delsarte_local.py n [--no-delsarte]
"""
import sys
from itertools import product
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from math import comb


def kraw(n, q, k, x):
    return sum((-1) ** j * (q - 1) ** (k - j) * comb(x, j) * comb(n - x, k - j) for j in range(k + 1))


def pij(n, q, d, i, j):
    """Intersection number of H(n,q): # z with d(0,z)=i, d(z,y)=j for fixed y, d(0,y)=d."""
    # z: choose on the d support positions: a agree with 0 (z=0), b agree with y, c other; outside: e nonzero
    tot = 0
    for a in range(d + 1):
        for b in range(d + 1 - a):
            c = d - a - b
            for e in range(n - d + 1):
                if b + c + e == i and a + c + e == j:
                    tot += comb(d, a) * comb(d - a, b) * (q - 2) ** c * comb(n - d, e) * (q - 1) ** e
    return tot


def types(n):
    out = []
    for c0 in (0, 1):
        for n1 in range(n + 1):
            for n2 in range(n + 1 - n1):
                if c0 + n1 + 2 * n2 >= 1:
                    out.append((c0, n - n1 - n2, n1, n2))
    return out


def stats(t):
    c0, n0, n1, n2 = t
    k = n1 + 2 * n2
    # keys (i,j,d)
    return {
        (0, 0, 0): c0,
        (0, 1, 1): c0 * k,
        (1, 0, 1): c0 * k,
        (1, 1, 0): k,
        (1, 1, 1): 2 * n2,
        (1, 1, 2): k * k - k - 2 * n2,
    }


def solve(n, delsarte=True, verbose=True, Mfix=None):
    q = 3
    T = types(n)
    nA = n + 1
    nv = nA + len(T)  # x = [A_0..A_n, p_t...]
    Aeq, beq, Aub, bub = [], [], [], []
    row = np.zeros(nv); row[nA:] = 1; Aeq.append(row); beq.append(q ** n)
    row = np.zeros(nv); row[0] = -1
    for ti, t in enumerate(T):
        row[nA + ti] = t[0]
    Aeq.append(row); beq.append(0)
    for key in [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1), (1, 1, 2)]:
        i, j, d = key
        row = np.zeros(nv)
        for ti, t in enumerate(T):
            row[nA + ti] = stats(t)[key]
        row[d] -= pij(n, q, d, i, j)
        Aeq.append(row); beq.append(0)
    if Mfix is not None:
        row = np.zeros(nv); row[0] = 1; Aeq.append(row); beq.append(Mfix)
        row = np.zeros(nv); row[:nA] = 1; Aeq.append(row); beq.append(Mfix * Mfix)
    if delsarte:
        for k in range(n + 1):
            row = np.zeros(nv)
            for d in range(n + 1):
                row[d] = -kraw(n, q, k, d)
            Aub.append(row); bub.append(0)
    c = np.zeros(nv); c[0] = 1
    res = linprog(c, A_ub=np.array(Aub) if Aub else None, b_ub=bub if bub else None,
                  A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, None)] * nv, method="highs")
    if verbose:
        print(f"n={n} delsarte={delsarte} status={res.status} M_LP={res.fun:.6f}")
        x = res.x
        print("  A =", [round(v, 4) for v in x[:nA]])
        for ti, t in enumerate(T):
            if x[nA + ti] > 1e-7:
                print("  type", t, round(x[nA + ti], 4))
    return res


def min_feasible_M(n, delsarte=True):
    """Least integer M for which the LP with A_0 = M, sum_d A_d = M^2 is feasible."""
    lo = 1
    while True:
        r = solve(n, delsarte, verbose=False, Mfix=lo)
        if r.status == 0:
            return lo
        lo += 1


if __name__ == "__main__":
    n = int(sys.argv[1])
    dl = "--no-delsarte" not in sys.argv
    solve(n, delsarte=dl)
    M = min_feasible_M(n, dl)
    print(f"least integer M with feasible LP (A_0=M, sum A=M^2): {M}")
    solve(n, delsarte=dl, Mfix=M)
