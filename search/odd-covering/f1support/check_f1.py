"""INDEPENDENT checker for F1 finite-support certificates (shares no code with f1dp.py / opt.py).

Recomputes, in exact rationals and from the definitions, the density-DP bound
  U = sum_d P(D3 = d) V_1(d)
where, for stage j (prime p_j, cap h_j, w_j = sum_{e=1}^{h_j} p_j^-e, c_j = 1/(1-delta_j)),
  a = x w_j,  g = c (a - delta)_+,  kappa = min(1/(1-a), c) (= c once a >= delta),
  E_rho[W](x) = E W(x (1 + T)),  P(T >= e) = rho p^-e for 1 <= e <= h,  T <= h,
  V_j(x) = g + max( E_kappa[V_{j+1}](x), E_c[V_{j+1}](x) - (c - kappa) theta ),  V_{k+1} = 0.
(max form of  W(x) + cB - Delta min(B, theta), since cB - Delta min(B,theta) = max(kB, cB - Delta theta).)
Beyond M_j = max_{i>=j} ceil(delta_i / w_i) every later stage has a >= delta, and
V_j(x) = al_j x + be_j; the coefficients are recomputed here and checked at sample points.
Also checks: primes are odd primes, sorted, first is 3; only cap is 5 -> 1 (and 3 handled by D3);
deltas in [0, 1/2]; 0 <= theta <= 1/c; D3 law equals the gamma3 = 9/5 law (computed from
gamma3 = 1/(1 - 1/3 - 1/9)) or the Lemma C1 law; U < 1.
usage: python check_f1.py cert1.json [cert2.json ...]
"""
import json, sys
from fractions import Fraction as Q
from functools import lru_cache


def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def ceil_q(r):
    return -((-r.numerator) // r.denominator)


def check(path):
    cert = json.load(open(path))
    P = cert["primes"]; dl = [Q(s) for s in cert["deltas"]]
    caps = {int(k): v for k, v in cert["caps"].items()}
    assert P[0] == 3 and all(isprime(p) and p % 2 for p in P) and all(P[i] < P[i + 1] for i in range(len(P) - 1))
    assert len(dl) == len(P) - 1 and all(0 <= d <= Q(1, 2) for d in dl)
    assert set(caps) <= {5} and all(v == 1 for v in caps.values())
    g3 = 1 / (1 - Q(1, 3) - Q(1, 9))
    law95 = {1: 1 - g3 / 3, 2: g3 / 3 - g3 / 9, 3: g3 / 9}
    lawC1 = {1: Q(1, 2), 2: Q(1, 4), 3: Q(1, 4)}
    start = {int(k): Q(v) for k, v in cert["start"].items()}
    assert start == law95 or start == lawC1, start
    tscale = Q(cert.get("theta_scale", "1")); assert 0 <= tscale <= 1
    k = len(P) - 1
    stg = []
    for j in range(k):
        p = P[j + 1]; h = caps.get(p)
        w = Q(1, p - 1) if h is None else sum((Q(1, p ** e) for e in range(1, h + 1)), Q(0))
        c = 1 / (1 - dl[j])
        stg.append((p, h, w, dl[j], c, tscale / c))
    M = [0] * (k + 1); M[k] = 1
    for j in range(k - 1, -1, -1):
        p, h, w, d, c, th = stg[j]
        M[j] = max(M[j + 1], ceil_q(d / w), 1)
    al = [Q(0)] * (k + 1); be = [Q(0)] * (k + 1)
    for j in range(k - 1, -1, -1):
        p, h, w, d, c, th = stg[j]
        ET = c * w  # E_c T  (sum_{e} P(T>=e))
        al[j] = c * w + al[j + 1] * (1 + ET)
        be[j] = -c * d + be[j + 1]

    def expect(j, rho, x):
        # E V_{j+1}(x(1+T)) with P(T>=e) = rho p^-e (e<=h)
        p, h, w, d, c, th = stg[j]
        tot = Q(0)
        if h is not None:
            pt = lambda e: Q(1) if e == 0 else (rho / Q(p) ** e if e <= h else Q(0))
            for v in range(0, h + 1):
                tot += (pt(v) - pt(v + 1)) * V(j + 1, x * (1 + v))
            return tot
        pt = lambda e: Q(1) if e == 0 else rho / Q(p) ** e
        v = 0
        while x * (1 + v) < M[j + 1]:
            tot += (pt(v) - pt(v + 1)) * V(j + 1, x * (1 + v)); v += 1
        # tail v >= v0: sum P(T=v) (al x (1+v) + be)
        v0 = v; tailP = pt(v0)
        tailEv = v0 * pt(v0) + pt(v0 + 1) * Q(p, p - 1)  # sum_{v>=v0} v P(T=v) = v0 P(T>=v0) + sum_{u>v0} P(T>=u)
        tot += al[j + 1] * x * (tailP + tailEv) + be[j + 1] * tailP
        return tot

    @lru_cache(maxsize=None)
    def V(j, x):
        if j == k:
            return Q(0)
        p, h, w, d, c, th = stg[j]
        a = x * w
        g = c * (a - d) if a > d else Q(0)
        kap = c if a >= d else min(1 / (1 - a), c)
        val = g + max(expect(j, kap, x), expect(j, c, x) - (c - kap) * th)
        return val

    # affine check at sample points beyond threshold (computed by the general recursion)
    for j in range(k):
        for x in (M[j], M[j] + 1, 2 * M[j] + 3):
            assert V(j, x) == al[j] * x + be[j], (j, x)
    U = sum((pr * V(0, d) for d, pr in start.items()), Q(0))
    ok = U < 1
    print(path, "U =", float(U), "VERIFIED <1" if ok else "NOT VERIFIED (>=1)")
    if "U" in cert:
        assert Q(cert["U"]) == U, "stored U differs"
    return ok, U


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    res = [check(f) for f in sys.argv[1:]]
    sys.exit(0 if all(r[0] for r in res) else 1)
