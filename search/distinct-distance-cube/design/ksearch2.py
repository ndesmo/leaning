"""Weighted-F_2^k (k distinct cuts) search for perfect sets.

A perfect set with m points, n = C(m,2) whose coordinates take exactly k distinct
cuts (column patterns, up to complement) is the same thing as: m points in F_2^k
containing 0 and 1^k (the antipodal pair), positive integer column weights c_1..c_k
with sum n, and weighted Hamming distances sum_i c_i [x_i != y_i] exactly {1..n}.
(Necessarily the point set is Sidon in F_2^k: all pairwise XORs distinct.)
This is exhaustive over all weight vectors (sorted, by coordinate symmetry) and
all point sets, for a given (m, k). Usage: python ksearch.py m k [maxsol]
"""
import numpy as np, sys, time
from numba import njit

def partitions(n, k, maxpart=None):
    if maxpart is None: maxpart = n
    if k == 0:
        if n == 0: yield ()
        return
    lo = (n + k - 1) // k
    for first in range(min(n - (k - 1), maxpart), lo - 1, -1):
        for rest in partitions(n - first, k - 1, first):
            yield (first,) + rest

@njit
def search_one(m, n, k, c, maxsol, out, nout, EO):
    # EO[e, o] = 1 if some allowed final (E,O) has E>=e, O>=o  (parity-class pruning)
    full = (1 << k) - 1
    V = 1 << k
    w = np.zeros(V, np.int64)
    for v in range(V):
        s = 0
        for i in range(k):
            if (v >> i) & 1: s += c[i]
        w[v] = s
    pts = np.zeros(m, np.int64)
    pts[0] = 0; pts[1] = full
    masks = np.zeros(m + 1, np.uint64)
    masks[2] = np.uint64(1) << np.uint64(n)
    nxt = np.zeros(m + 1, np.int64)
    lvl = 2
    nxt[2] = 1
    par = np.zeros(m + 1, np.int64)  # number of odd-weight points among pts[0:lvl]
    par[2] = n & 1
    found = 0
    while lvl >= 2:
        if lvl == m:
            # complement-symmetry normalisation: point with smallest min(w, n-w) has w < n-w
            best = n + 1; side = 0
            for a in range(2, m):
                x = w[pts[a]]
                if x < best: best = x; side = 0
                if n - x < best: best = n - x; side = 1
            if side == 0:
                if nout[0] < out.shape[0]:
                    for a in range(m): out[nout[0], a] = pts[a]
                    for i in range(k): out[nout[0], m + i] = c[i]
                nout[0] += 1
                found += 1
                if found >= maxsol: return found
            lvl -= 1
            continue
        v = nxt[lvl]
        if v >= full:
            lvl -= 1
            continue
        nxt[lvl] = v + 1
        mk = masks[lvl]
        ok = True
        for a in range(lvl):
            d = w[v ^ pts[a]]
            b = np.uint64(1) << np.uint64(d)
            if mk & b:
                ok = False; break
            mk |= b
        if ok:
            no_ = par[lvl] + (w[v] & 1)
            ne_ = lvl + 1 - no_
            if EO[ne_, no_] == 0:
                ok = False
        if ok:
            par[lvl + 1] = no_
            pts[lvl] = v
            masks[lvl + 1] = mk
            nxt[lvl + 1] = v + 1
            lvl += 1
    return found

def make_EO(m, n):
    import math
    EO = np.zeros((m + 2, m + 2), np.int64)
    allowed = []
    for a in range(m + 1):
        b = m - a
        if a * b == (n + 1) // 2 and a*(a-1)//2 + b*(b-1)//2 == n // 2:
            allowed.append((a, b))
    for e in range(m + 2):
        for o in range(m + 2):
            EO[e, o] = any(E >= e and O >= o for E, O in allowed)
    return EO, allowed
