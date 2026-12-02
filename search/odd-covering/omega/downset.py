"""Float (NOT rigorous) enumeration of the k-sets S containing 3 and 5 whose optimised plain
distortion bound is >= 1. By the dominance lemma (SUMMARY.md) the failing sets form a down-set
in the componentwise order on sorted tuples, so a DFS that stops at passing sets is complete
(up to optimiser quality). usage: python downset.py k dmax"""
import numpy as np, sys
from opt import total_order
from explore import sieve
PR = [p for p in sieve(3000) if p > 2]

def bnd(order, dmax, a0=None):
    H = 2 * max(order) + 2
    a = list(a0) if a0 else [min(dmax, 0.4) * (p - 1) for p in order]
    a = [min(x, min(dmax, 1 - 1 / p) * (p - 1) - 1e-9) for x, p in zip(a, order)]
    f = lambda a: total_order(order, [ai / (p - 1) for ai, p in zip(a, order)], H)
    best = f(a)
    for step in (1.0, 0.25, 0.05):
        for sweep in range(8):
            imp = False
            for i, p in enumerate(order):
                top = min(dmax, 1 - 1 / p - 1e-9) * (p - 1)
                for ai in np.arange(0, top + 1e-12, step):
                    b = list(a); b[i] = ai; v = f(b)
                    if v < best - 1e-12: best, a, imp = v, b, True
            if not imp: break
    return best, a

k = int(sys.argv[1]); dmax = float(sys.argv[2])
fails = []; seen = set()
def dfs(S):
    t = tuple(S)
    if t in seen: return
    seen.add(t)
    v, a = bnd(S[1:], dmax)
    print("%s %.5f %s" % (t, v, "FAIL" if v >= 1 else "ok"), flush=True)
    if v < 1: return
    fails.append(t)
    for i in range(2, k):  # bump the i-th prime to the next prime, keep sorted & distinct
        j = PR.index(S[i]) + 1
        T = list(S); T[i] = PR[j]
        if i + 1 < k and T[i] >= T[i + 1]: continue
        dfs(T)
dfs(PR[:k])
print("FAILING SETS:", len(fails)); [print(f) for f in fails]
