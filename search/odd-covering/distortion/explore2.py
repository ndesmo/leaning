"""Float exploration v2 (not rigorous). See explore.py docstring for the model.
Stage bound for p <= P1 via truncated distribution (Lemma 2.8 / (20)); for P1 < p <= 1e7
via moment bound (x-a)_+ <= x^k (k-1)^(k-1) / (k^k a^(k-1)), best k in 2..KMAX;
for p > 1e7, delta=1/2 cubic bound + DLLY Lemma 2.10 tail (beta=15, l=13).
"""
import numpy as np, math, sys
from functools import lru_cache

def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

PR = sieve(10 ** 7)
KMAX = 8

def mult_pi(g, q, dstar):
    pi = np.zeros(dstar + 1)
    pi[1] = 1 - g / q
    for d in range(2, dstar + 1):
        pi[d] = g * (q - 1) / float(q) ** d
    return pi, g / float(q) ** dstar

def update(qv, g, q, dstar, cap=None):
    H = len(qv) - 1
    pi, rho = mult_pi(g, q, dstar)
    if cap is not None:  # exponent cap: T <= cap, so D <= cap+1 (P(T>=e)=g/q^e for e<=cap, 0 beyond)
        pi = np.zeros(cap + 2); pi[1] = 1 - g / q
        for d in range(2, cap + 1): pi[d] = g * (q - 1) / float(q) ** d
        pi[cap + 1] = g / float(q) ** cap; rho = 0.0
    new = pi[1] * qv
    for d in range(2, len(pi)):
        m = H // d
        if m >= 1:
            new[d * np.arange(1, m + 1)] += pi[d] * qv[1:m + 1]
    new[1] += rho
    return new

def mom_mult(g, q, k, cap=None):
    # E D^k = 1 + sum_{e>=1} ((e+1)^k - e^k) P(T>=e)
    s, e = 0.0, 1
    while True:
        if cap is not None and e > cap: break
        t = ((e + 1) ** k - e ** k) * g / float(q) ** e
        s += t; e += 1
        if t < 1e-18 * (1 + s): break
    return 1 + s

def evaluate(order, gamma0, delta_of, P1, H, dstar=12, caps=None, delta_mid=None, report=False):
    caps = caps or {}
    qv = np.zeros(H + 1); qv[1] = 1.0
    M = np.ones(KMAX + 1)
    for q, g in gamma0.items():
        qv = update(qv, g, q, dstar, caps.get(q))
        for k in range(1, KMAX + 1): M[k] *= mom_mult(g, q, k, caps.get(q))
    U = np.arange(H + 1, dtype=float)
    tot = 0.0; parts = {}
    for p in order:
        if p > P1: break
        d = delta_of(p); c = 1 / (1 - d); a = d * (p - 1)
        w = 1.0 / (p - 1) if p not in caps else (1 - float(p) ** -caps[p]) / (p - 1)
        a = d / w  # stage: c * E(w X - d)_+ = c w E(X - d/w)_+
        assert a <= H, (p, a, H)
        kk = int(math.ceil(a))
        s = np.sum((a - U[1:kk]) * qv[1:kk])
        L = c * w * (M[1] - a + s)
        tot += L; parts[p] = L
        qv = update(qv, c, p, dstar, caps.get(p))
        for k in range(1, KMAX + 1): M[k] *= mom_mult(c, p, k, caps.get(p))
    explicit = tot
    # mid range
    mid = 0.0
    rest = [p for p in order if p > P1] if len(order) and order[-1] > P1 else []
    for p in rest:
        d = delta_mid(p) if delta_mid else 0.5
        c = 1 / (1 - d); a = d * (p - 1)
        best = min(M[k] * (k - 1) ** (k - 1) / (k ** k * a ** (k - 1)) for k in range(2, KMAX + 1))
        L = c / (p - 1) * best
        mid += L
        # moment multipliers, approx for large p
        for k in range(1, KMAX + 1):
            M[k] *= 1 + ((2 ** k) - 1) * c / p + ((3 ** k - 2 ** k)) * c / p / p
    return explicit, mid, M, parts

def tail_after_1e7(M3):
    b = 664578; l = 13
    return (32 / 27) * M3 / (b * b * l * l * (2 * l - 15 + 3))

if __name__ == "__main__":
    pass

def mid_fast(M, P1, excl=(), dm=0.4, pmax=10**7):
    pr = PR[(PR > P1) & (PR <= pmax)].astype(float)
    pr = pr[~np.isin(pr, list(excl))]
    c = 1 / (1 - dm); a = dm * (pr - 1)
    best = np.full(len(pr), np.inf)
    M3end = None
    for k in range(2, KMAX + 1):
        lm = np.log1p((2 ** k - 1) * c / pr + (3 ** k - 2 ** k) * c / pr ** 2)
        cum = np.concatenate([[0], np.cumsum(lm)[:-1]])
        Mk = M[k] * np.exp(cum)
        if k == 3: M3end = M[3] * np.exp(np.sum(lm))
        best = np.minimum(best, Mk * (k - 1) ** (k - 1) / (k ** k * a ** (k - 1)))
    return float(np.sum(c / (pr - 1) * best)), M3end
