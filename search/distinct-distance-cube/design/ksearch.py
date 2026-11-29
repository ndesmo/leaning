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
def search_one(m, n, k, c, maxsol, out, nout):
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
            pts[lvl] = v
            masks[lvl + 1] = mk
            nxt[lvl + 1] = v + 1
            lvl += 1
    return found

if __name__ == "__main__":
    m = int(sys.argv[1]); k = int(sys.argv[2])
    maxsol = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    n = m * (m - 1) // 2
    out = np.zeros((1000, m + k), np.int64); nout = np.zeros(1, np.int64)
    t0 = time.time(); np_ = 0; tot = 0; wsols = []
    for p in partitions(n, k):
        c = np.array(p, np.int64)
        f = search_one(m, n, k, c, maxsol, out, nout)
        np_ += 1
        if f:
            tot += f; wsols.append((p, f))
            print("weights", p, "solutions", f, flush=True)
    print(f"m={m} k={k} n={n}: {np_} weight vectors, {tot} solutions (complement-normalised), {time.time()-t0:.1f}s")
    for r in range(min(nout[0], out.shape[0])):
        row = out[r]
        print("SOL", " ".join(format(int(x), f"0{k}b") for x in row[:m]), "weights", list(row[m:]))
