"""Exact simple witness: q = (1-t) delta_1 + t delta_m with mean B1, checked against
L_j <= E C(f,j) <= U_j for all j.  If found, no moment polynomial (any degree) excludes N.
usage: python witness.py N"""
import sys
from fractions import Fraction as Fr
from math import comb
from moments import _divs, U_moments, L_moments, factor
N = int(sys.argv[1]); D = _divs(N); M = len(D) - 1
B1 = sum(Fr(1, d) for d in D if d > 1)
K = min(M, len(factor(N)) + 8)  # for j > omega(N), L_j = 0, so E C(f,j)=0 is allowed when j > m
U, L = U_moments(N, K), L_moments(N, K)
assert all(x == 0 for x in L[len(factor(N)) + 1:])
for m in range(2, K + 1):
    t = (B1 - 1) / (m - 1)
    if not (0 <= t <= 1):
        continue
    if all(L[j] <= t * comb(m, j) <= U[j] for j in range(2, K + 1)):
        print(f"N={N}: witness q = (1-t)d_1 + t d_{m}, t={t}: valid for all degrees (checked j<=K={K}; j>K: E=0, L_j=0)")
        break
else:
    print(f"N={N}: no two-point witness")
