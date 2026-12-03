"""Shared helpers for the pivot (several-split-variants) experiment.
A set is an abstract signotope: N points in x-order, sig[(i,j,k)] True = cup (ccw) for i<j<k.
Split variants on a Q7-type set S (no 6-cap, no 7-gon):
  variant 1 (Schroeder, min-slope neighbour p):  U1 = {x: p(x) > x}, L1 = {x: p(x) < x}
  variant 2 (mirror x -> -x, max-slope neighbour p'): U2 = {x: p'(x) < x}, L2 = {x: p'(x) > x}
Orientation characterisations (z < x < y):
  x in U1 <=> exists y>x, all z<x: (z,x,y) cap     x in L1 <=> exists z<x, all y>x: (z,x,y) cup
  x in U2 <=> exists z<x, all y>x: (z,x,y) cap     x in L2 <=> exists y>x, all z<x: (z,x,y) cup
"""
import itertools, json
from fractions import Fraction as F


def load(path):
    d = json.load(open(path))
    N = d['N']; bits = d['sig']
    trip = list(itertools.combinations(range(N), 3))
    assert len(bits) == len(trip)
    return N, {t: bits[k] == '1' for k, t in enumerate(trip)}


def sig_from_points(P):
    P = sorted(P); N = len(P)
    s = {}
    for i, j, k in itertools.combinations(range(N), 3):
        (x1, y1), (x2, y2), (x3, y3) = P[i], P[j], P[k]
        d = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        assert d != 0
        s[(i, j, k)] = d > 0
    return N, s


def restrict(sig, idx):
    idx = sorted(idx)
    return len(idx), {(a, b, c): sig[(idx[a], idx[b], idx[c])]
                      for a, b, c in itertools.combinations(range(len(idx)), 3)}


def chain_tables(sig, N, cup):
    """best[s][t] = longest cup (cup=True) or cap from s to t (>=2 for s<t)."""
    want = cup
    # E[(i,j)][s] = longest chain starting at s ending with edge i->j
    best = [[0] * N for _ in range(N)]
    E = {}
    for j in range(N):
        for i in range(j):
            d = {i: 2}
            for k in range(i):
                if sig[(k, i, j)] == want:
                    for s0, v in E[(k, i)].items():
                        if v + 1 > d.get(s0, 0):
                            d[s0] = v + 1
            E[(i, j)] = d
            for s0, v in d.items():
                if v > best[s0][j]:
                    best[s0][j] = v
    return best


def stats(sig, N):
    """longest cup, longest cap, largest convex polygon."""
    if N < 3:
        return N, N, N
    cu = chain_tables(sig, N, True); ca = chain_tables(sig, N, False)
    mcup = max(max(r) for r in cu); mcap = max(max(r) for r in ca)
    poly = max(cu[s][t] + ca[s][t] - 2 for s in range(N) for t in range(s + 1, N))
    return mcup, mcap, poly


def splits(sig, N):
    U1, L1, U2, L2 = set(), set(), set(), set()
    for x in range(N):
        left = range(x); right = range(x + 1, N)
        if any(all(not sig[(z, x, y)] for z in left) for y in right): U1.add(x)
        if any(all(sig[(z, x, y)] for y in right) for z in left): L1.add(x)
        if any(all(not sig[(z, x, y)] for y in right) for z in left): U2.add(x)
        if any(all(sig[(z, x, y)] for z in left) for y in right): L2.add(x)
    assert U1 | L1 == set(range(N)) and not (U1 & L1), (U1, L1)
    assert U2 | L2 == set(range(N)) and not (U2 & L2), (U2, L2)
    return U1, L1, U2, L2


def cells(sig, N):
    U1, L1, U2, L2 = splits(sig, N)
    out = {}
    for name, A in [('U1', U1), ('L1', L1), ('U2', U2), ('L2', L2),
                    ('a=U1&U2', U1 & U2), ('b=U1&L2', U1 & L2),
                    ('c=L1&U2', L1 & U2), ('d=L1&L2', L1 & L2)]:
        n, s = restrict(sig, A)
        out[name] = (len(A),) + stats(s, n)
    return out


def check_real(P):
    """Cross-check the orientation characterisation against real slopes."""
    P = sorted(P); N = len(P)
    def m(a, b):
        return F(P[b][1] - P[a][1], P[b][0] - P[a][0])
    pmin = [min((y for y in range(N) if y != x), key=lambda y: m(min(x, y), max(x, y))) for x in range(N)]
    pmax = [max((y for y in range(N) if y != x), key=lambda y: m(min(x, y), max(x, y))) for x in range(N)]
    U1 = {x for x in range(N) if pmin[x] > x}; U2 = {x for x in range(N) if pmax[x] < x}
    n, s = sig_from_points(P)
    u1, l1, u2, l2 = splits(s, n)
    return U1 == u1 and U2 == u2
