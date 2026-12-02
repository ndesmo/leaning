"""Rigorous (directed-rounding integer) evaluation of the distortion bound for a family of
hypothetical odd distinct coverings, producing a certificate JSON.

Chain (see METHOD.md):  sum_p L_p < 1  contradicts a covering of S (DLLY Cor 2.13 analogue).
All quantities are nonnegative and are kept as integers N meaning N/SC >= true value.

usage: python cert_gen.py family.json  -> writes certs/<name>.cert.json
"""
import json, sys, math, time
from fractions import Fraction as F

SC = 1 << 64
TEN7 = 10 ** 7

def ceil_div(a, b):
    return -((-a) // b)

def up(fr):  # Fraction -> scaled int upper bound
    return ceil_div(fr.numerator * SC, fr.denominator)

def sieve(n):
    b = bytearray([1]) * (n + 1); b[0] = b[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if b[i]: b[i * i::i] = bytearray(len(b[i * i::i]))
    return [i for i in range(n + 1) if b[i]]

def eulerian(j):
    # coefficients of Eulerian polynomial A_j(x), sum_{e>=1} e^j x^e = x A_j(x)/(1-x)^{j+1}, j>=1
    A = [1]
    for n in range(2, j + 1):
        B = [0] * n
        for m in range(n):
            B[m] = (m + 1) * (A[m] if m < len(A) else 0) + (n - m) * (A[m - 1] if 0 <= m - 1 < len(A) else 0)
        A = B
    return A

EUL = {j: eulerian(j) for j in range(1, 12)}

def S_j(q, j):  # sum_{e>=1} e^j q^{-e}, exact Fraction
    if j == 0:
        return F(1, q - 1)
    A = EUL[j]
    num = q * sum(a * q ** i for i, a in enumerate(A))  # q * A_j(q)  (A_j palindromic)
    return F(num, (q - 1) ** (j + 1))

def mom_mult(g, q, k, cap):
    """E D^k, D = T+1, P(T>=e) = g q^-e for 1<=e<=cap (cap=None: all e)."""
    if cap is None:
        return 1 + g * sum(math.comb(k, j) * S_j(q, j) for j in range(k))
    return 1 + sum(((e + 1) ** k - e ** k) * g * F(1, q ** e) for e in range(1, cap + 1))

def mult_up_int(gn, gd, q, k):
    """scaled upper bound of E D^k for uncapped D with gamma=gn/gd, integer arithmetic."""
    N = (q - 1) ** (k - 1)  # j = 0 term
    for j in range(1, k):
        A = EUL[j]
        N += math.comb(k, j) * q * sum(a * q ** i for i, a in enumerate(A)) * (q - 1) ** (k - 1 - j)
    return SC + ceil_div(gn * N * SC, gd * (q - 1) ** k)

def dist_D(g, q, dstar, cap):
    """returns (pi dict d->Fraction for 1<=d<=dstar, rho = P(D>dstar))."""
    if cap is None:
        pi = {1: 1 - g / q}
        for d in range(2, dstar + 1):
            pi[d] = g * (q - 1) / F(q ** d)
        return pi, g / F(q ** dstar)
    assert cap + 1 <= dstar
    pi = {1: 1 - g / q}
    for d in range(2, cap + 1):
        pi[d] = g * (q - 1) / F(q ** d)
    pi[cap + 1] = g / F(q ** cap)
    return pi, F(0)

def upd_dist(Q, g, q, dstar, cap, H):
    pi, rho = dist_D(g, q, dstar, cap)
    assert all(v >= 0 for v in pi.values())
    piu = {d: up(v) for d, v in pi.items()}
    new = {}
    for u, qu in Q.items():
        for d, pd in piu.items():
            v = u * d
            if v <= H:
                new[v] = new.get(v, 0) + ceil_div(pd * qu, SC)
    new[1] = new.get(1, 0) + up(rho)
    return new

def run(fam, verbose=True):
    t0 = time.time()
    excl = set(fam["excluded"]); caps = {int(k): v for k, v in fam.get("caps", {}).items()}
    H = fam["H"]; dstar = fam["dstar"]; P1 = fam["P1"]; KM = fam["kmax"]
    g3 = F(fam["gamma3"])
    deltas = {int(k): F(v) for k, v in fam["delta"].items()}
    dmid = F(fam["delta_mid"])
    primes = sieve(TEN7)
    # initial 3-coordinate
    Q = {1: SC}
    Q = upd_dist(Q, g3, 3, dstar, caps.get(3), H)
    M = {k: up(mom_mult(g3, 3, k, caps.get(3))) for k in range(1, KM + 1)}
    explicit = F(0); stages = []
    for p in primes:
        if p < 5 or p in excl or p > P1:
            continue
        d = deltas[p]; assert 0 <= d <= F(1, 2)
        c = 1 / (1 - d)
        cap = caps.get(p)
        w = F(1, p - 1) if cap is None else sum(F(1, p ** e) for e in range(1, cap + 1))
        a = d / w
        assert a <= H
        s = F(M[1], SC) - a + sum((a - u) * F(qu, SC) for u, qu in Q.items() if u < a)
        L = c * w * s
        Lu = up(L)
        explicit += F(Lu, SC); stages.append([p, str(d), Lu / SC])
        Q = upd_dist(Q, c, p, dstar, cap, H)
        for k in range(1, KM + 1):
            M[k] = ceil_div(M[k] * up(mom_mult(c, p, k, cap)), SC)
    if verbose: print("explicit", float(explicit), round(time.time() - t0, 1), flush=True)
    # mid range P1 < p <= 1e7 with constant delta_mid, moment bound
    n, dd = dmid.numerator, dmid.denominator
    cm = F(dd, dd - n)
    midsum = 0  # scaled ints
    coef = {k: (k - 1) ** (k - 1) for k in range(2, KM + 1)}
    for p in primes:
        if p <= P1 or p in excl:
            continue
        best = None
        for k in range(2, KM + 1):
            num = M[k] * coef[k] * dd ** k
            den = (dd - n) * k ** k * n ** (k - 1) * (p - 1) ** k
            v = ceil_div(num, den)
            if best is None or v < best: best = v
        midsum += best
        for k in range(1, KM + 1):
            M[k] = ceil_div(M[k] * mult_up_int(cm.numerator, cm.denominator, p, k), SC)
    mid = F(midsum, SC)
    if verbose: print("mid", float(mid), round(time.time() - t0, 1), flush=True)
    # tail p > 1e7 : DLLY Lemma 2.10 with delta=1/2, C=32/27, beta=15, b=664578, l=13
    b, l = 664578, 13
    assert primes[-1] < TEN7 and len(primes) == 664579
    assert 11 ** 13 < b * 4 ** 13  # e^13 < (11/4)^13 < b, e < 11/4
    tail = F(32, 27) * F(M[3], SC) / (b * b * l * l * (2 * l - 15 + 3))
    total = explicit + mid + tail
    res = dict(explicit=float(explicit), mid=float(mid), tail=float(tail), total=float(total),
               total_exact_upper=str(F(up(total), SC)), M3_at_1e7=M[3] / SC, stages=stages[:40])
    return res

if __name__ == "__main__":
    fam = json.load(open(sys.argv[1]))
    r = run(fam)
    out = dict(family=fam, result=r)
    import os
    os.makedirs("certs", exist_ok=True)
    json.dump(out, open("certs/%s.cert.json" % fam["name"], "w"), indent=1)
    print(fam["name"], "TOTAL", r["total"], "<1" if r["total"] < 1 else ">=1 FAIL")
