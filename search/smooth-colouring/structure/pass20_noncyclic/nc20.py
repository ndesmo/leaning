#!/usr/bin/env python3
"""nc20.py -- small self-contained utilities for pass 20 (no code shared with pass 18/19).
Groups are lists of p-components, each a tuple of moduli (all powers of one prime p).
A character of a component is a vector w; chi_w(x) = exp(2 pi i sum_c w_c x_c / m_c).
Vanishing is tested exactly: push the multiset forward to Z_d (d = order of the character)
and reduce the count polynomial modulo the cyclotomic polynomial Phi_d over Z."""
import itertools
from math import gcd

def lcm(a, b): return a * b // gcd(a, b)

_cyc = {}
def phi_poly(d):
    """Phi_d as integer coefficient list, low degree first (x^d - 1 = prod_{e|d} Phi_e)."""
    if d in _cyc: return _cyc[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            num = polydiv_exact(num, phi_poly(e))
    _cyc[d] = num; return num

def polydiv_exact(a, b):
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for s in range(len(a) - len(b), -1, -1):
        c = a[s + len(b) - 1] // b[-1]; q[s] = c
        for i, x in enumerate(b): a[s + i] -= c * x
    assert not any(a), "not exact"
    return q

def polymod(a, b):
    a = a[:]
    while len(a) >= len(b):
        c = a[-1] // b[-1]; s = len(a) - len(b)
        if c:
            for i, x in enumerate(b): a[s + i] -= c * x
        a.pop()
    return a

def vanishes_counts(counts, d):
    """counts: list of length d (multiset on Z_d). True iff sum counts[t] zeta_d^t == 0."""
    if d == 1: return sum(counts) == 0
    return not any(polymod(list(counts), phi_poly(d)))

def comp_elements(Ms): return list(itertools.product(*[range(m) for m in Ms]))

def char_order(Ms, w):
    o = 1
    for m, x in zip(Ms, w): o = lcm(o, m // gcd(m, x))
    return o

def char_exp(Ms, w, x, d):
    return sum((wc * d // m) * xc for wc, xc, m in zip(w, x, Ms)) % d

def comp_char_classes(Ms):
    """one representative w per Galois class (= cyclic subgroup of the dual) of nontrivial chars."""
    seen = set(); reps = []
    for w in comp_elements(Ms):
        d = char_order(Ms, w)
        if d == 1: continue
        sub = frozenset(tuple((t * wc) % m for wc, m in zip(w, Ms)) for t in range(d))
        if sub in seen: continue
        seen.add(sub); reps.append((d, w))
    return sorted(reps)

def mixed_exp(comps, chars, h):
    """exponent in Z_D of prod_p chi_p(h_p), D = prod d_p (coprime orders); chars = [(d,w) or None]."""
    D = 1
    for c in chars:
        if c: D *= c[0]
    e = 0
    for (Ms, hp, c) in zip(comps, h, chars):
        if not c: continue
        d, w = c
        e += char_exp(Ms, w, hp, d) * (D // d)
    return e % D, D

def vanishes(comps, chars, S):
    """does the multiset S (list of tuples of per-component tuples) vanish at the character prod chars?"""
    D = 1
    for c in chars:
        if c: D *= c[0]
    counts = [0] * D
    for h in S:
        e, _ = mixed_exp(comps, chars, h); counts[e] += 1
    return vanishes_counts(counts, D)
