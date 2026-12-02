"""Joint core on Z/9 x Z/5 x Z/7 (= Z/315 via CRT) for the family v3<=2, v5<=1 (float search).
Model (joint/ARGUMENT.md): mu on Z/315; cost = mu(C) + c7 * max_A E_mu (N7_A/6 - d7)_+   (stage 7+)
 + sum_u P(T7+=u) [ t(1) + dt(1) pi_u(1) + sum_{k>=2} d2t(k) pi_u(k) ],
 pi_u(k) = max_A E_mu (Y_A(u) - k)_+,  Y_A(u)(x) = sum_{d|315} (1 + u [7|d]) 1{x = r_d mod d}."""
import numpy as np, itertools, sys, time
from scipy.optimize import linprog
N = 315
DIV = [1, 3, 9, 5, 15, 45, 7, 21, 63, 35, 105, 315]
X = np.arange(N)
MASK = {d: np.array([X % d == r for r in range(d)]) for d in DIV}   # MASK[d][r] bool over x

def covered(r):
    C = np.zeros(N, bool)
    for d, rr in r.items():
        if d > 1 and rr is not None: C |= MASK[d][rr]
    return C

def counts(A):
    """A: dict d->residue (all 12 divisors). returns (N_all, N_7) arrays"""
    Na = np.zeros(N, int); N7 = np.zeros(N, int)
    for d in DIV:
        m = MASK[d][A[d] % d]
        Na += m
        if d % 7 == 0: N7 += m
    return Na, N7

def chain(x0): return {d: x0 % d for d in DIV}

def improve(A, mu, f):
    """coordinate ascent on A for objective sum_x mu_x f(Na(x),N7(x))"""
    A = dict(A); best = val(A, mu, f)
    changed = True
    while changed:
        changed = False
        for d in DIV[1:]:
            for r in range(d):
                if r == A[d]: continue
                B = dict(A); B[d] = r
                v = val(B, mu, f)
                if v > best + 1e-12: A, best, changed = B, v, True
    return A, best

def val(A, mu, f):
    Na, N7 = counts(A)
    return float(mu @ f(Na, N7))

def best_A(mu, f, restarts=4):
    # chains at all points, then ascent from the best few
    vals = [(val(chain(x0), mu, f), x0) for x0 in range(N)]
    vals.sort(reverse=True)
    out = []
    for v, x0 in vals[:restarts]:
        out.append(improve(chain(x0), mu, f))
    return max(out, key=lambda z: z[1])
