"""E4: Bose set B (q points, Sidon mod q^2-1) in Q_{(q^2-1)/2}; find the largest set of cube
coordinates whose deletion keeps all C(q,2) distances distinct (DFS, exhaustive up to budget),
for all multiplier images tB (t coprime to M) and also for q-1 point subsets.
Usage: python bose_del.py q budget"""
import sys, numpy as np, numba as nb
from math import comb, gcd
sys.path.insert(0, '../singer')
from cyc import bose
from cyc_half_L import L

@nb.njit(cache=True)
def maxdel(X, budget):
    """X: m x n 0/1. Columns deleted reduce distance of pair (i,j) by X[i,c]^X[j,c].
    DFS over column subsets in increasing order; return best count and set."""
    m, n = X.shape
    P = m*(m-1)//2
    pi = np.zeros(P, np.int64); pj = np.zeros(P, np.int64)
    k = 0
    for i in range(m):
        for j in range(i+1, m): pi[k] = i; pj[k] = j; k += 1
    d = np.zeros(P, np.int64)
    for p in range(P):
        for c in range(n): d[p] += X[pi[p], c] ^ X[pj[p], c]
    best = 0; bestset = np.zeros(n, np.int64); cur = np.zeros(n, np.int64)
    steps = 0
    cnt = np.zeros(n + 2, np.int64)
    # iterative DFS
    stack_c = np.zeros(n + 1, np.int64); depth = 0; stack_c[0] = 0
    while depth >= 0:
        c = stack_c[depth]
        if c >= n:
            depth -= 1
            if depth >= 0:
                cc = cur[depth]
                for p in range(P): d[p] += X[pi[p], cc] ^ X[pj[p], cc]
                stack_c[depth] = cc + 1
            continue
        steps += 1
        if steps > budget: break
        if depth + (n - c) <= best:   # bound
            stack_c[depth] = n; continue
        # try deleting column c
        for p in range(P): d[p] -= X[pi[p], c] ^ X[pj[p], c]
        for v in range(n + 2): cnt[v] = 0
        ok = True
        for p in range(P):
            if d[p] <= 0 or cnt[d[p]]: ok = False; break
            cnt[d[p]] = 1
        if ok:
            cur[depth] = c; depth += 1
            if depth > best:
                best = depth; bestset[:] = 0
                for t in range(depth): bestset[t] = cur[t]
            stack_c[depth] = c + 1
        else:
            for p in range(P): d[p] += X[pi[p], c] ^ X[pj[p], c]
            stack_c[depth] = c + 1
    return best, bestset[:best].copy(), steps

def cube(A, M):
    h = M // 2
    return np.array([[1 if (x - k) % M < h else 0 for k in range(h)] for x in A], np.int64)

if __name__ == '__main__':
    q = int(sys.argv[1]); budget = int(float(sys.argv[2]))
    B, M = bose(q)
    seen = set(); res = {}
    for t in range(1, M):
        if gcd(t, M) != 1: continue
        A = sorted((t*x) % M for x in B); A = tuple(sorted((x - A[0]) % M for x in A))
        if A in seen: continue
        seen.add(A)
        for S in [A] + [A[:i] + A[i+1:] for i in range(len(A))]:
            m = len(S)
            b, s, st = maxdel(cube(S, M), budget)
            cost = M//2 - b
            if cost < res.get(m, (10**9,))[0]: res[m] = (cost, t, list(S), [int(x) for x in s], st)
    for m in sorted(res):
        c = res[m]
        print(f"q={q} m={m} C={comb(m,2)} L={L(m)} cost={c[0]} exC={c[0]-comb(m,2)} exL={c[0]-L(m)} t={c[1]} A={c[2]} del={c[3]} steps={c[4]}", flush=True)
