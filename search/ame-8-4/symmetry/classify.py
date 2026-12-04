"""Cut-spectrum test for pure leg-permutation symmetries of AME(n,d) states.

Lemma (own argument, unreviewed). Let psi be AME(n,d), n even, and g = g_T (x) g_Tc a unitary
with g psi = w psi, where T is a set of n/2 legs (g preserves T).  Write psi = sum M_ij |i>_T|j>_Tc;
M = V / d^(n/4) with V unitary (balanced marginals maximally mixed).  Then g_T M g_Tc^T = w M, so
g_Tc^T = w M^-1 g_T^-1 M and   tr(g_Tc^k) = w^k conj(tr(g_T^k))  for all k.
For a pure permutation pi with pi(T)=T: tr P^k = d^{#cycles of (pi|T)^k}, real positive, so w = 1
and c((pi|T)^k) = c((pi|Tc)^k) for every k.  Also apply to every power pi^m (psi is pi^m-invariant).
Unbalanced cuts (|T|>n/2, Tc maximally mixed): W = d^{|Tc|/2} M is an isometry and
W^dag g_T W = w conj(g_Tc)^{-1}-type relation => range(W) is g_T-invariant and the spectrum of
w*conj(g_Tc) embeds (with multiplicity) in the spectrum of g_T.  Also implemented.
"""
import itertools, sys
from fractions import Fraction
from math import gcd
import numpy as np

def partitions(n, m=None):
    if m is None: m = n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k): yield (k,) + p

def perm_from_type(ct):
    perm, s = [], 0
    for L in ct:
        perm += [s + (i + 1) % L for i in range(L)]; s += L
    return perm

def cycles(perm, legs):
    seen, cyc = set(), []
    for a in legs:
        if a in seen: continue
        c, b = [], a
        while b not in seen: seen.add(b); c.append(b); b = perm[b]
        cyc.append(c)
    return cyc

def power(perm, k):
    out = list(range(len(perm)))
    for _ in range(k): out = [perm[x] for x in out]
    return out

def order(perm):
    o = 1
    for c in cycles(perm, range(len(perm))): o = o * len(c) // gcd(o, len(c))
    return o

def eig_mult(perm, legs, d):
    """multiplicity of eigenvalue exp(2 pi i r / o) of P_{perm|legs}, o = order on legs, as dict r->mult"""
    cyc = cycles(perm, legs); o = 1
    for c in cyc: o = o * len(c) // gcd(o, len(c))
    tr = [d ** sum(gcd(len(c), k) for c in cyc) for k in range(o)]
    mult = {}
    for r in range(o):
        s = sum(tr[k] * np.exp(-2j * np.pi * r * k / o) for k in range(o)) / o
        mult[Fraction(r, o)] = int(round(s.real))
    return mult

def test(ct, n, d):
    """returns (excluded?, reason, allowed omegas as Fractions mod 1)"""
    perm = perm_from_type(ct); o = order(perm)
    omegas = {Fraction(r, o) for r in range(o)}
    reasons = []
    for m in range(1, o):
        pm = power(perm, m)
        cyc = cycles(pm, range(n))
        # invariant sets = unions of cycles
        for mask in range(1, 2 ** len(cyc) - 1):
            T = sorted(x for i, c in enumerate(cyc) if mask >> i & 1 for x in c)
            Tc = sorted(set(range(n)) - set(T))
            if len(T) < n // 2: continue
            if len(T) == n // 2:
                ok = all(sum(gcd(len(c), k) for c in cycles(pm, T)) ==
                         sum(gcd(len(c), k) for c in cycles(pm, Tc)) for k in range(1, o + 1))
                if not ok:
                    return True, f"pi^{m} cut {T}|{Tc}: cycle counts differ", set()
                # w^m = 1 forced (k=1 traces positive equal)
                omegas = {w for w in omegas if (w * m).denominator == 1}
            else:
                # spectrum of w^m * conj(P_Tc) must embed in spectrum of P_T (unbalanced cut)
                mT, mC = eig_mult(pm, T, d), eig_mult(pm, Tc, d)
                keep = set()
                for w in omegas:
                    good = True
                    for lam, mu in mC.items():
                        if mu == 0: continue
                        target = (w * m - lam) % 1
                        if mT.get(target, 0) < mu: good = False
                    if good: keep.add(w)
                if not keep:
                    return True, f"pi^{m} unbalanced cut {T}|{Tc}: spectrum does not embed", set()
                omegas = keep
    return False, "", omegas

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    d = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    for ct in partitions(n):
        if ct == (1,) * n: continue
        ex, why, om = test(ct, n, d)
        print(ct, "EXCLUDED  " + why if ex else "survives, allowed omega = " +
              str(sorted(str(w) for w in om)))
