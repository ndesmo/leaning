"""E2: m points with distinct l1/Lee distances in products of two factors, each a path
P[0..a] (cost a) or an even cycle Z_M (cost M/2).  For each total cost n (from L(m) up) try every
split and every factor type; report the least n found (exhaustive per space within budget).
Usage: python prod.py m nmax budget"""
import sys, numpy as np, time, itertools
from bt import search
from cyc_half_L import L
from math import comb

def factor(kind, c):
    if kind == 'P':
        x = np.arange(c+1); return np.abs(x[:,None]-x[None,:])
    M = 2*c; x = np.arange(M); r = (x[None,:]-x[:,None]) % M; return np.minimum(r, M-r)

def space(k1, c1, k2, c2):
    D1, D2 = factor(k1, c1), factor(k2, c2)
    n1, n2 = len(D1), len(D2)
    D = (D1[:,None,:,None] + D2[None,:,None,:]).reshape(n1*n2, n1*n2).astype(np.int64)
    return D, n1, n2

def try_space(m, k1, c1, k2, c2, budget):
    D, n1, n2 = space(k1, c1, k2, c2)
    n = c1 + c2
    # first point in x-major order: x = 0 WLOG (rotate a cycle / shift a path); its y can be
    # rotated to 0 when factor 2 is a cycle, otherwise it is free
    starts = [0] if k2 == 'C' else list(range(n2))
    for s in starts:
        sub = D[s:, s:]
        w, st = search(np.ascontiguousarray(sub), m, n, budget)
        if st == -1: return 'budget'
        if len(w):
            idx = [int(i)+s for i in w]
            return [(i//n2, i % n2) for i in idx]
    return None

if __name__ == '__main__':
    m = int(sys.argv[1]); nmax = int(sys.argv[2]); budget = int(float(sys.argv[3])); C1MAX = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    n = L(m)
    while n <= nmax:
        hit = False
        for c1 in range(1, min(n, C1MAX+1)):
            c2 = n - c1
            for k1, k2 in [('P','P'), ('C','P'), ('P','C'), ('C','C')]:
                if k1 == k2 and c1 > c2: continue
                r = try_space(m, k1, c1, k2, c2, budget)
                if r == 'budget': print(f"  m={m} n={n} {k1}{c1}x{k2}{c2}: budget", flush=True)
                elif r:
                    print(f"m={m} C={comb(m,2)} L={L(m)} n={n} {k1}{c1}x{k2}{c2} pts={r}", flush=True)
                    hit = True; break
            if hit: break
        if hit: break
        print(f"  m={m} n={n}: none (within budget)", flush=True)
        n += 1
