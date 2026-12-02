"""Independent re-check of the exclusion certificates in bulk/certs_*.json.
Recomputes B_1, U_j, L_j by direct enumeration of j-subsets of divisors (no Mobius, no DP)
and re-checks p(m) = sum c_j C(m,j) >= 0 on 1..M and c0 + c1 B1 + sum max(c_j U_j, c_j L_j) < 0.
usage: python verify.py bulk/certs_200000_6.json [maxdeg]"""
import sys, json
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd, comb
certs = json.load(open(sys.argv[1])); maxdeg = int(sys.argv[2]) if len(sys.argv) > 2 else 4
good = skipped = 0
for Ns, cs in certs.items():
    N = int(Ns); c = [Fr(x) for x in cs]; k = len(c) - 1
    if k > maxdeg:
        skipped += 1; continue
    D = [d for d in range(2, N + 1) if N % d == 0]; M = len(D)
    U = [Fr(0)] * (k + 1); L = [Fr(0)] * (k + 1)
    for j in range(1, k + 1):
        for S in combinations(D, j):
            l = 1
            for d in S: l = l * d // gcd(l, d)
            U[j] += Fr(1, l)
            if all(gcd(a, b) == 1 for a, b in combinations(S, 2)): L[j] += Fr(1, l)
    assert U[1] == L[1]
    assert all(sum(c[j] * comb(m, j) for j in range(k + 1)) >= 0 for m in range(1, M + 1)), N
    val = c[0] + c[1] * U[1] + sum(max(c[j] * U[j], c[j] * L[j]) for j in range(2, k + 1))
    assert val < 0, N
    good += 1
print(f"verified {good} certificates, skipped {skipped} of degree > {maxdeg}")
