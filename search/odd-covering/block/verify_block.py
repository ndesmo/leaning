"""INDEPENDENT verifier for bulk/certs_pm_<N>.json (shares no code with blocklib.py, sweep.py or ../lp).
Checks, with exact rational arithmetic:
  (1) completeness: every odd n <= R with sigma(n) >= 2n (own segmented sigma sieve) has a certificate,
      where R = N, or (smallest survivor - 1) if there are survivors, or the optional 2nd argument;
  (2) each "A" entry [L, [[q,e,k],..]]: the list is the factorisation of L and Lemma A's value < 1;
  (3) each "PM" entry [L, [[q,e,k],..], tree]: the tree is a binary split tree whose leaves partition
      the primes of L, and the Lemma PM recursion evaluated exactly gives every node a value > 0:
        leaf X:   nu = 1 - ( prod_{q in X} T_q - 1 - sum_{q in X} F_q )
        node A|N: nu = nu_A nu_N - G_A(nu_A) G_N(nu_N),  G_X(a) = sum_{d | L_X, d > 1} min(a, m(d)),
        m(d) = prod_q Mq(v_q(d)),  Mq(j) = (q-1)^-j (j <= k), (q-1)^-k q^-(j-k) (j > k).
Usage: python verify_block.py bulk/certs_pm_1e8.json [R]"""
import sys, json, math
import numpy as np
from fractions import Fraction as Fr

def is_prime(p):
    if p < 2: return False
    i = 2
    while i * i <= p:
        if p % i == 0: return False
        i += 1
    return True

def check_fac(L, fac):
    prod = 1; seen = set()
    for q, e, k in fac:
        assert q % 2 == 1 and is_prime(q) and q not in seen and e >= 1 and 0 <= k <= e, (L, fac)
        seen.add(q); prod *= q ** e
    assert prod == L, (L, fac)

def mq(q, e, k):
    return [Fr(1, (q - 1) ** j) if j <= k else Fr(1, (q - 1) ** k * q ** (j - k)) for j in range(e + 1)]

def lemmaA(fac):
    P = Fr(1); S = Fr(0)
    for q, e, k in fac:
        m = mq(q, e, k); P *= sum(m); S += sum(m[1:k + 1])
    return P - 1 - S

def leaves(t):
    if all(isinstance(x, int) for x in t): return [list(t)]
    assert len(t) == 2, t
    return leaves(t[0]) + leaves(t[1])

def pm_value(fac, tree):
    info = {q: (e, k) for q, e, k in fac}
    lv = [q for leaf in leaves(tree) for q in leaf]
    assert sorted(lv) == sorted(info) and len(lv) == len(set(lv)), (fac, tree)
    def primes(t): return [q for leaf in leaves(t) for q in leaf]
    def G(ps, a):
        lists = [mq(q, *info[q]) for q in ps]
        vals = [Fr(1)]
        for m in lists: vals = [v * x for v in vals for x in m]
        return sum((min(a, v) for v in vals[1:]), Fr(0))  # vals[0] is d = 1
    def nu(t):
        if all(isinstance(x, int) for x in t):
            P = Fr(1); S = Fr(0)
            for q in t:
                m = mq(q, *info[q]); P *= sum(m); S += sum(m[1:info[q][1] + 1])
            v = 1 - (P - 1 - S)
        else:
            a = nu(t[0]); b = nu(t[1])
            v = a * b - G(primes(t[0]), a) * G(primes(t[1]), b)
        assert v > 0, ("non-positive node", fac, t, float(v))
        return v
    return nu(tree)

def abundant_odd(R, seg=10_000_000):
    """odd n <= R, n > 1, sigma(n) >= 2n.  sigma via divisor pairs (d, n/d), d odd, d*d <= n."""
    out = []
    lo = 1
    while lo <= R:
        hi = min(R, lo + seg - 1)          # odd n in [lo, hi]; lo odd
        n = np.arange(lo, hi + 1, 2, dtype=np.int64)
        sig = np.zeros(n.size, dtype=np.int64)
        dmax = math.isqrt(hi)
        for d in range(1, dmax + 1, 2):
            start = max(d * d, ((lo + d - 1) // d) * d)
            if start % 2 == 0: start += d       # odd multiple
            if start > hi: continue
            i0 = (start - lo) // 2
            sl = slice(i0, None, d)              # consecutive odd multiples differ by 2d -> index step d
            co = n[sl] // d
            sig[sl] += d + np.where(co == d, 0, co)
        out.extend(int(v) for v in n[sig >= 2 * n] if v > 1)
        lo = hi + 2 if hi % 2 == 1 else hi + 1
    return out

cert = json.load(open(sys.argv[1]))
N = cert["N"]; surv = cert["survivors"]
R = int(float(sys.argv[2])) if len(sys.argv) > 2 else (min(surv) - 1 if surv else N)
assert R <= N
A = {c[0]: c[1] for c in cert["A"]}; PM = {c[0]: (c[1], c[2]) for c in cert["PM"]}
assert not set(A) & set(PM)
need = abundant_odd(R)
SV = set(surv)
missing = [L for L in need if L not in A and L not in PM and L not in SV]
uncert = [L for L in need if L in SV]
print("odd n <= %d with sigma(n) >= 2n: %d; missing: %d; listed survivors in range: %d %s"
      % (R, len(need), len(missing), len(uncert), uncert[:12]), flush=True)
assert not missing, missing[:10]
worstA = Fr(0); nA = 0
for L, fac in A.items():
    if L > R: continue
    check_fac(L, fac); v = lemmaA(fac); assert v < 1, (L, v); worstA = max(worstA, v); nA += 1
minPM = None; nP = 0
for L, (fac, tree) in sorted(PM.items()):
    if L > R: continue
    check_fac(L, fac); v = pm_value(fac, tree); nP += 1
    minPM = v if minPM is None else min(minPM, v)
print("Lemma A certificates OK: %d (max value %.6f); Lemma PM certificates OK: %d (min nu %s)"
      % (nA, float(worstA), nP, None if minPM is None else "%.6f" % float(minPM)))
print("OK: no odd L <= %d admits a covering of Z/L by distinct moduli d > 1, d | L (given Lemmas A, PM)%s"
      % (R, "" if not uncert else ", except possibly the %d listed survivors" % len(uncert)))
