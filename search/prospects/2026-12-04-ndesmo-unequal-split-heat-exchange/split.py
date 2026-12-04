"""Discrete counterflow heat exchange with pieces of unequal size.

A hot body (heat capacity 1, temperature 1) is cut into m pieces of capacities h_1..h_m
(sum 1); a cold body (capacity 1, temperature 0) into n pieces c_1..c_n (sum 1).  The only
operation is to bring one hot and one cold piece into contact until both are at the
capacity-weighted mean.  Grid protocol: for j = 1..n, cold piece j meets hot pieces 1..m in order.
Q(h, c) = heat that ends in the cold pieces.  Equal pieces give 1 - C(m+n, m)-type lattice sums
(for m = n: 1 - C(2n,n)/4^n).  We maximise Q over the two simplices.

Run:  python split.py [nmax]
"""
import sys, math
import numpy as np
from scipy.optimize import minimize

def Q(h, c):
    T = np.ones(len(h)); q = 0.0
    for cj in c:
        t = 0.0
        for i, hi in enumerate(h):
            t = T[i] = (hi * T[i] + cj * t) / (hi + cj)
        q += cj * t
    return q

def soft(x):
    e = np.exp(x - x.max()); return e / e.sum()

def best(m, n, tries=12, seed=0):
    rng = np.random.default_rng(seed)
    out = None
    for k in range(tries):
        x0 = np.zeros(m + n) if k == 0 else rng.normal(0, 1.0, m + n)
        f = lambda x: -Q(soft(x[:m]), soft(x[m:]))
        r = minimize(f, x0, method="BFGS", options={"gtol": 1e-12, "maxiter": 5000})
        r = minimize(f, r.x, method="Nelder-Mead", options={"xatol": 1e-13, "fatol": 1e-15, "maxiter": 40000})
        if out is None or -r.fun > out[0]:
            out = (-r.fun, soft(r.x[:m]), soft(r.x[m:]))
    return out

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    np.set_printoptions(precision=5, suppress=True, linewidth=200)
    for n in range(1, nmax + 1):
        eq = Q(np.full(n, 1 / n), np.full(n, 1 / n))
        q, h, c = best(n, n)
        print(f"m=n={n}: equal Q={eq:.10f} (1-C(2n,n)/4^n={1-math.comb(2*n,n)/4**n:.10f})  best Q={q:.10f}  deficit eq={1-eq:.6f} best={1-q:.6f}")
        print("   h =", h); print("   c =", c)
    for (m, n) in [(1, 3), (2, 3), (2, 5), (3, 5)]:
        eq = Q(np.full(m, 1 / m), np.full(n, 1 / n)); q, h, c = best(m, n)
        print(f"m={m}, n={n}: equal Q={eq:.10f}  best Q={q:.10f}\n   h = {h}\n   c = {c}")
