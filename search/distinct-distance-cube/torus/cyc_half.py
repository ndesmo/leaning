"""E1: least even M such that Z_M holds m points with distinct circular distances
(difference M/2 allowed, unlike strict Sidon).  cost = M/2.  Usage: python cyc_half.py mmax budget"""
import sys, numpy as np, time
from bt import search
from math import comb
def L(m):
    n = comb(m,2)
    while True:
        for a in range(m+1):
            b = m-a
            if a*b <= (n+1)//2 and comb(a,2)+comb(b,2) <= n//2: return n
        n += 1
mmax = int(sys.argv[1]); budget = int(float(sys.argv[2]))
for m in range(3, mmax+1):
    M = 2*comb(m,2)
    while True:
        x = np.arange(M)
        r = (x[None,:]-x[:,None]) % M
        D = np.minimum(r, M-r).astype(np.int64)
        t=time.time(); w, st = search(D, m, M//2, budget)
        if st == -1: print(m, "M", M, "budget exhausted"); break
        if len(w):
            print(f"m={m} C={comb(m,2)} L={L(m)} cyc_cost={M//2} set={list(w)} ({time.time()-t:.1f}s)", flush=True); break
        M += 2
