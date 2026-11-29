#!/usr/bin/env python3
"""reduce20.py WIT [WIT ...] -- check Lemma P and the reduction of README section 3 on witnesses.
Self-contained (uses only nc20.py).  WIT format (pass 18): 'n=.. G=m1,..,mk,r' / 'q=v1,..,vk,vr ...' / 'B=h;h;..'.
H = product of the first k factors (two primes p < q), r = last factor (prime, coprime to |H|).
Steps: (0) check psi([n]) + (B' x 0) = G directly from the definition.  (1) Lemma P: for every pair
(lambda, mu) of nontrivial pure-p / pure-q character classes with B'^(lambda) != 0 != B'^(mu),
check B'^(lambda mu) != 0 (only claimed when |B'| = p q).  (2) choose such lambda, mu of least order,
project h -> (j_lambda(h_p), j_mu(h_q)) in Q = Z_dl x Z_dm, B0 = {0..dl/p-1} x {0..dm/q-1}, and check
proj psi([n]) + (B0 x 0) = Q x Z_r directly; (3) report which finite problem the reduced object is, and
check its fibre condition directly."""
import sys
from nc20 import comp_char_classes, vanishes, char_exp

def spf(a):
    d = 2
    while a % d: d += 1
    return d

def run(path):
    L = open(path).read().split("\n"); hd = dict(t.split("=") for t in L[0].split())
    n = int(hd['n']); M = [int(x) for x in hd['G'].split(',')]; r = M[-1]; HM = M[:-1]
    val = {int(t.split('=')[0]): [int(x) for x in t.split('=')[1].split(',')] for t in L[1].split()}
    Bf = [[int(x) for x in h.split(',')] for h in L[2][2:].split(';')]
    primes = []
    for m in HM:
        if spf(m) not in primes: primes.append(spf(m))
    assert len(primes) == 2; p, q = primes
    sl = {pr: [i for i, m in enumerate(HM) if spf(m) == pr] for pr in primes}
    comps = [tuple(HM[i] for i in sl[pr]) for pr in primes]
    split = lambda h: [tuple(h[i] for i in sl[pr]) for pr in primes]
    def psi(a):
        v = [0] * len(M); x = 2
        while a > 1:
            while a % x == 0:
                v = [(s + t) % mm for s, t, mm in zip(v, val[x], M)]; a //= x
            x += 1
        return tuple(v)
    P = [psi(a) for a in range(1, n + 1)]
    # (0) the original tiling
    sums = set(tuple((u[i] + (b[i] if i < len(HM) else 0)) % M[i] for i in range(len(M))) for u in P for b in Bf)
    size = 1
    for m in M: size *= m
    ok0 = len(sums) == len(P) * len(Bf) == size
    print("%s: n=%d G=%s |B'|=%d  original tiling: %s" % (path, n, M, len(Bf), ok0))
    if not ok0: return
    S = [split(b) for b in Bf]
    nv = []
    for ci in range(2):
        cl = comp_char_classes(comps[ci])
        nv.append([c for c in cl if not vanishes(comps, [c if k == ci else None for k in range(2)], S)])
    print("  nonvanishing pure classes: p=%d orders %s; q=%d orders %s" % (p, [c[0] for c in nv[0]], q, [c[0] for c in nv[1]]))
    bad = [(l, m_) for l in nv[0] for m_ in nv[1] if vanishes(comps, [l, m_], S)]
    print("  Lemma P (all %d pairs, |B'|=pq: %s): pairs with B'^(lambda mu)=0: %d" % (len(nv[0]) * len(nv[1]), len(Bf) == p * q, len(bad)))
    l = min(nv[0]); mu = min(nv[1]); dl, dm = l[0], mu[0]
    proj = lambda h: (char_exp(comps[0], l[1], split(h)[0], dl), char_exp(comps[1], mu[1], split(h)[1], dm))
    PP = [proj(u[:-1]) + (u[-1],) for u in P]
    B0 = [(x, y) for x in range(dl // p) for y in range(dm // q)]
    cov = set(((u[0] + b[0]) % dl, (u[1] + b[1]) % dm, u[2]) for u in PP for b in B0)
    okr = len(cov) == len(PP) * len(B0) == dl * dm * r
    kind = {(True, True): "(a) multiplicative: bijection onto Z_%d" % (dl * dm * r),
            (False, True): "(b_1^%d) in Z_%d x Z_%d" % (p, dl, dm * r),
            (True, False): "(b_1^%d) in Z_%d x Z_%d" % (q, dm, dl * r),
            (False, False): "no reduction (d = |H|-type, both orders > prime)"}[(dl == p, dm == q)]
    print("  chosen orders (%d,%d), Q = Z%d x Z%d, |B0|=%d; reduced tiling holds: %s; reduced object: %s" % (dl, dm, dl, dm, len(B0), okr, kind))
    # fibre condition of (b_1^p): fibres over the other coordinates are cosets of p Z_{p^2}
    if dl == p * p and dm == q:
        fib = {}
        for u in PP: fib.setdefault((u[1], u[2]), set()).add(u[0])
        print("  fibre check: all %d fibres are cosets of %dZ_%d: %s" % (len(fib), p, dl, all(len(F) == p and len(set(x % p for x in F)) == 1 for F in fib.values())))
    if dm == q * q and dl == p:
        fib = {}
        for u in PP: fib.setdefault((u[0], u[2]), set()).add(u[1])
        print("  fibre check: all %d fibres are cosets of %dZ_%d: %s" % (len(fib), q, dm, all(len(F) == q and len(set(x % q for x in F)) == 1 for F in fib.values())))
    if dl == p and dm == q:
        print("  injective onto Q x Z_r: %s" % (len(set(PP)) == len(PP) == dl * dm * r))

for f in sys.argv[1:]: run(f)
