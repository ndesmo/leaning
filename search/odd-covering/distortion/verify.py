"""INDEPENDENT verifier of distortion-method certificates (does not import cert_gen/explore*).

Written directly from the inequalities quoted in METHOD.md:
  stage p (explicit, DLLY (4),(12), Thm 2.6, Lemma 2.8 (20)):
      L_p <= c_p * w_p * ( E X - a + sum_{u < a} (a-u) P(Y = u) ),  a = delta_p / w_p,
      c_p = 1/(1-delta_p),  w_p = sum_{e=1}^{cap_p} p^-e  (cap = infinity -> 1/(p-1)),
      X = prod of D_q over processed q, Y <= X its truncation (multipliers > dstar -> 1).
  stage p (mid range): (x-a)_+ <= x^k (k-1)^(k-1) / (k^k a^(k-1))  =>
      L_p <= c * min_k E X^k (k-1)^(k-1) / (k^k a^(k-1)) / (p-1),  a = delta_mid (p-1).
  p > 1e7: delta = 1/2, DLLY Lemma 2.10 with C = 32/27, beta = 15, l = 13, b = 664578.
Arithmetic: integers at decimal scale W = 10^30, every rounding upward (all terms >= 0
except the single exact subtraction of a, done in exact rationals).

usage: python verify.py families/<name>.json
"""
import json, sys
from fractions import Fraction

W = 10 ** 30

def cdiv(a, b):
    q, r = divmod(a, b)
    return q + (1 if r else 0)

def scale_up(x):  # Fraction -> int >= x*W
    return cdiv(x.numerator * W, x.denominator)

def primes_upto(n):
    flags = bytearray(b"\x01") * (n + 1)
    flags[0:2] = b"\x00\x00"
    p = 2
    while p * p <= n:
        if flags[p]:
            flags[p * p::p] = bytes(len(range(p * p, n + 1, p)))
        p += 1
    return [i for i, f in enumerate(flags) if f]

def moment_upper(g, q, k, cap):
    """upper bound (Fraction) for E (T+1)^k with P(T >= e) = g / q^e, 1 <= e <= cap.
    E D^k = 1 + sum_{e>=1} ((e+1)^k - e^k) P(T >= e)."""
    if cap is not None:
        return 1 + sum(Fraction((e + 1) ** k - e ** k, q ** e) * g for e in range(1, cap + 1))
    E = 4 if q > 1000 else 60
    s = sum(Fraction((e + 1) ** k - e ** k, q ** e) for e in range(1, E + 1))
    # tail e > E: ((e+1)^k - e^k) <= k (e+1)^(k-1); successive ratio <= ((E+3)/(E+2))^(k-1)/q
    first = Fraction(k * (E + 2) ** (k - 1), q ** (E + 1))
    r = Fraction((E + 3) ** (k - 1), (E + 2) ** (k - 1) * q)
    assert r < 1
    return 1 + g * (s + first / (1 - r))

def law(g, q, dstar, cap):
    """P(D = d) for d = 1..dstar (or cap+1), and leftover mass P(D > dstar)."""
    probs = {}
    top = dstar if cap is None else cap + 1
    for d in range(1, top + 1):
        ge = lambda e: Fraction(1) if e == 0 else (g / q ** e if (cap is None or e <= cap) else Fraction(0))
        probs[d] = ge(d - 1) - ge(d)  # P(T = d-1)
    left = Fraction(0) if cap is not None else g / q ** dstar
    assert sum(probs.values()) + left == 1 and min(probs.values()) >= 0
    return probs, left

def push(dist, g, q, dstar, cap, H):
    probs, left = law(g, q, dstar, cap)
    pw = [(d, scale_up(pr)) for d, pr in probs.items()]
    out = [0] * (H + 1)
    for u in range(1, H + 1):
        x = dist[u]
        if x == 0:
            continue
        for d, pr in pw:
            if u * d > H:
                break
            out[u * d] += cdiv(x * pr, W)
    out[1] += scale_up(left)
    return out

def main(path):
    fam = json.load(open(path))
    excluded = set(fam["excluded"])
    caps = {int(a): b for a, b in fam.get("caps", {}).items()}
    H, dstar, P1, kmax = fam["H"], fam["dstar"], fam["P1"], fam["kmax"]
    g3 = Fraction(fam["gamma3"])
    # gamma3 must be justified: 2 (uncapped 3-exponent) or 1/(1 - sum_{e<=h} 3^-e)
    if 3 in caps:
        assert g3 >= 1 / (1 - sum(Fraction(1, 3 ** e) for e in range(1, caps[3] + 1)))
    else:
        assert g3 >= 2
    assert g3 <= 3
    PR = primes_upto(10 ** 7)
    assert len(PR) == 664579
    dist = [0] * (H + 1); dist[1] = W
    dist = push(dist, g3, 3, dstar, caps.get(3), H)
    mom = {k: scale_up(moment_upper(g3, 3, k, caps.get(3))) for k in range(1, kmax + 1)}
    total = Fraction(0)
    for p in PR:
        if p < 5 or p in excluded or p > P1:
            continue
        d = Fraction(fam["delta"][str(p)])
        assert 0 <= d <= Fraction(1, 2)
        c = 1 / (1 - d)
        cap = caps.get(p)
        w = Fraction(1, p - 1) if cap is None else sum(Fraction(1, p ** e) for e in range(1, cap + 1))
        a = d / w
        assert a <= H
        acc = Fraction(mom[1], W) - a
        for u in range(1, H + 1):
            if u >= a:
                break
            if dist[u]:
                acc += (a - u) * Fraction(dist[u], W)
        total += Fraction(scale_up(c * w * acc), W)
        dist = push(dist, c, p, dstar, cap, H)
        for k in mom:
            mom[k] = cdiv(mom[k] * scale_up(moment_upper(c, p, k, cap)), W)
    explicit = total
    dm = Fraction(fam["delta_mid"]); assert 0 < dm <= Fraction(1, 2)
    cm = 1 / (1 - dm)
    for p in PR:
        if p <= P1 or p in excluded:
            continue
        a = dm * (p - 1)
        best = min(Fraction(mom[k], W) * Fraction((k - 1) ** (k - 1), k ** k) / a ** (k - 1)
                   for k in range(2, kmax + 1)) if p < 20000 else None
        if best is None:  # fast integer path, same formula
            n, dd = dm.numerator, dm.denominator
            best_i = min(cdiv(mom[k] * (k - 1) ** (k - 1) * dd ** (k - 1),
                              k ** k * (n * (p - 1)) ** (k - 1)) for k in range(2, kmax + 1))
            best = Fraction(best_i, W)
        total += Fraction(cdiv((cm * best / (p - 1)).numerator * W, (cm * best / (p - 1)).denominator), W) \
            if p < 20000 else Fraction(cdiv(best_i * cm.numerator, cm.denominator * (p - 1)), W)
        for k in mom:
            mom[k] = cdiv(mom[k] * scale_up(moment_upper(cm, p, k, None)), W)
    mid = total - explicit
    # tail beyond 1e7 (DLLY Lemma 2.10)
    b, l, beta = 664578, 13, 15
    assert 11 ** 13 < b * 4 ** 13          # e < 11/4 and (11/4)^13 < b  =>  log b > 13 = l
    assert l > Fraction(beta - 3, 2)
    # beta valid: 2(7p^2-2p+1)/(p-1)^3 <= 15/(p-1)  <=>  p^2 - 26 p + 13 >= 0, true for p >= 26
    tail = Fraction(32, 27) * Fraction(mom[3], W) / (b * b * l * l * (2 * l - beta + 3))
    total += tail
    print("%s explicit<=%.9f mid<=%.9f tail<=%.3e TOTAL<=%.9f  %s" % (
        fam["name"], float(explicit), float(mid), float(tail), float(total),
        "VERIFIED (<1)" if total < 1 else "NOT VERIFIED"))
    return total < 1

if __name__ == "__main__":
    ok = all(main(p) for p in sys.argv[1:])
    sys.exit(0 if ok else 1)
