"""Check the two bounds used in the probe (exact integer arithmetic plus one numpy check).

Lower: for the Kneser (disjointness) matrix K(m,k) on k-subsets of [m],
  gamma_2 >= trace norm / N = sum_i (C(m,i)-C(m,i-1)) * C(m-k-i,k-i) / C(m,k).
Upper: gamma_2(C_n) <= max_{i<=n} 2^omega(i), from C[i,j] = sum_{d | i, d | j} mu(d).
Run: python bounds.py
"""
from fractions import Fraction
from itertools import combinations
from math import comb, log
import numpy as np


def kneser_bound(m, k):
    s = sum((comb(m, i) - (comb(m, i - 1) if i else 0)) * comb(m - k - i, k - i) for i in range(k + 1))
    return Fraction(s, comb(m, k))


def primes(m):
    ps, c = [], 2
    while len(ps) < m:
        if all(c % p for p in ps):
            ps.append(c)
        c += 1
    return ps


if __name__ == "__main__":
    # numerical check of the eigenvalue formula on a small case
    m, k = 7, 3
    S = list(combinations(range(m), k))
    K = np.array([[1.0 if not set(a) & set(b) else 0.0 for b in S] for a in S])
    print("K(7,3): trace norm / N =", np.abs(np.linalg.eigvalsh(K)).sum() / len(S),
          " formula =", float(kneser_bound(m, k)))
    print("m k  n=p_m^k-bound  lower=tr/N  2^k  log(lower)*loglog(n)/log(n)")
    for k in (2, 3, 5, 8, 12, 20, 40):
        best = None
        for m in range(2 * k, 40 * k):
            ps = primes(m) if m < 400 else None
            # n needed: product of the k largest of the first m primes
            if ps is None:
                break
            n = 1
            for p in ps[-k:]:
                n *= p
            lb = kneser_bound(m, k)
            score = log(lb) * log(log(n)) / log(n)
            if best is None or score > best[0]:
                best = (score, m, n, lb)
        score, m, n, lb = best
        print(m, k, f"{float(n):.3e}", f"{float(lb):.4e}", f"{2.0**k:.3e}", f"{score:.4f}")
    print("ln 2 =", log(2))
