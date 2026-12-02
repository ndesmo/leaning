"""Closed-form two-class Delsarte check at the uniform fractional point x_d = lambda for every
even d (lambda = C(a,2)/floor(N/2)). With alpha = sum_k K_t(k)/C(N,t) = (N+1)/(t+1)[t even] and
beta = sum_k (-1)^k K_t(k)/C(N,t) = (N+1)/(N+1-t)[N-t even] (both exact, see notes):
  s_EE = a + lambda(alpha+beta-2), s_OO = b + mu(alpha+beta-2), s_EO = (alpha-beta)/2,
and PSD <=> s_EE >= 0, s_OO >= 0, s_EE*s_OO >= s_EO^2. Exact rational arithmetic, all t.
Also re-checks alpha, beta against explicit Krawtchouk sums for small N.
Usage: python uniform.py KMAX"""
import sys
from fractions import Fraction as F
from math import comb
from delsarte import kraw_table

def alpha_beta(N, t):
    al = F(N+1, t+1) if t % 2 == 0 else F(0)
    be = F(N+1, N+1-t) if (N-t) % 2 == 0 else F(0)
    return al, be

# verify the closed forms on explicit tables
for N in range(1, 60):
    K = kraw_table(N, N)
    for t in range(N+1):
        C = comb(N, t)
        al, be = alpha_beta(N, t)
        assert F(sum(K[t]), C) == al and F(sum((-1)**k*K[t][k] for k in range(N+1)), C) == be, (N, t)
print("closed forms for alpha, beta verified for N < 60")

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
for k in range(1, KMAX+1):
    for m in (k*k, k*k+2):
        if m < 3: continue
        N = m*(m-1)//2
        ab = [(a, m-a) for a in range(m+1) if (2*a-m)**2 == (m if N % 2 == 0 else m-2) and a >= m-a][0]
        a, b = ab
        half = N//2
        lam, mu = F(a*(a-1)//2, half), F(b*(b-1)//2, half)
        worst = None
        for t in range(N+1):
            al, be = alpha_beta(N, t)
            g = al + be - 2
            see, soo, seo = a + lam*g, b + mu*g, (al-be)/2
            slack = see*soo - seo*seo
            ok = see >= 0 and soo >= 0 and slack >= 0
            if not ok:
                print(f"m={m}: uniform point FAILS at t={t}"); break
            if t > 0 and (worst is None or slack < worst[1]):
                worst = (t, slack)
        else:
            print(f"m={m} (k={k}) split {ab}: uniform point feasible for all t; min slack (t>0) at t={worst[0]}: {float(worst[1]):.4g}")
