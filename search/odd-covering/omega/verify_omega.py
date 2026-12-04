"""INDEPENDENT checker (shares no code with gen.py / explore.py / opt.py).

Recomputes, in exact rationals, the finite-support distortion bound
   B(S, delta) = sum_{i=2}^{k} c_i/(p_i - 1) * E( X_i - delta_i (p_i - 1) )_+
for S = (p_1 = 3 < p_2 < ... < p_k), c_i = 1/(1 - delta_i), 0 <= delta_i <= 1/2,
X_i = prod_{j<i} (1 + T_j), T_j independent, P(T_j >= e) = g_j / p_j^e for every e >= 1,
g_1 = 2 (DLLY Lemma 2.12), g_j = c_j (DLLY Lemma 2.1).
Method (different from gen.py): E(X - b)_+ = E X - E min(X, b),
   E X = prod_j E(1+T_j) = prod_j (1 + sum_{e>=1} P(T_j >= e)) = prod_j (1 + g_j/(p_j - 1)),
   E min(X, b) = int_0^b P(X > s) ds = sum_{t=0}^{ceil(b)-1} (min(t+1, b) - t) (1 - P(X <= t)),
   P(X <= t) by recursion over the factors: P(prod_{j>=r} D_j <= t) = sum_{d<=t} P(D_r=d) P(prod_{j>r} <= t//d).
Only the cert's params are read (primes, deltas); flags must be 0.
usage: python verify_omega.py params/<name>.json ...
"""
import json, sys
from fractions import Fraction
from functools import lru_cache

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

def check(path):
    P = json.load(open(path))
    S = P["primes"]
    assert S[0] == 3 and all(is_prime(p) and p % 2 for p in S)
    assert all(S[i] < S[i + 1] for i in range(len(S) - 1))
    deltas = []
    for d, flag in P["stages"]:
        assert flag == 0
        d = Fraction(d); assert 0 <= d <= Fraction(1, 2); deltas.append(d)
    assert len(deltas) == len(S) - 1
    g = [Fraction(2)] + [1 / (1 - d) for d in deltas]
    assert all(1 <= gj <= p for gj, p in zip(g, S))

    def pD(j, dval):  # P(1 + T_j = dval)
        p, gj = S[j], g[j]
        ge = lambda e: Fraction(1) if e == 0 else gj / Fraction(p) ** e
        return ge(dval - 1) - ge(dval)

    total = Fraction(0)
    for i in range(1, len(S)):
        n = i  # X_i uses factors 0..i-1
        @lru_cache(maxsize=None)
        def cdf(r, t):  # P(prod_{j=r}^{n-1} D_j <= t)
            if t < 1: return Fraction(0)
            if r == n: return Fraction(1)
            return sum(pD(r, dv) * cdf(r + 1, t // dv) for dv in range(1, t + 1))
        EX = Fraction(1)
        for j in range(n):
            EX *= 1 + g[j] / (S[j] - 1)
        p = S[i]; c = 1 / (1 - deltas[i - 1]); b = deltas[i - 1] * (p - 1)
        Emin = Fraction(0); t = 0
        while t < b:
            Emin += (min(Fraction(t + 1), b) - t) * (1 - cdf(0, t)); t += 1
        L = c / (p - 1) * (EX - Emin)
        assert L >= 0
        total += L
    ok = total < 1
    print("%s S=%s  bound = %.12f  (exact %s)  %s" % (P["name"], S, float(total),
          "<1" if ok else ">=1", "VERIFIED" if ok else "NOT VERIFIED"))
    return ok, total

if __name__ == "__main__":
    res = [check(a) for a in sys.argv[1:]]
    sys.exit(0 if all(r[0] for r in res) else 1)
