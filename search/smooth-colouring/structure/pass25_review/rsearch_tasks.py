#!/usr/bin/env python3
"""pass-25 referee: recompute rsearch.rs's task count at n=195 from the Sigma_R definition
(SPEC sec. 2, R1 + R2'): pairs (psi(2) in {gcd-orbit reps}, psi(3) in G) for which the 3-smooth
part of [195] is injective and every fibre is C- or D-consistent with <= 15 points."""
from math import gcd
M = (9, 25, 13)
def ok(points):
    if len(set(points)) != len(points): return False
    fib = {}
    for a, b, k in points: fib.setdefault(k, []).append((a, b))
    for X in fib.values():
        if len(X) > 15: return False
        c = len({b % 5 for a, b in X}) == 1 and all(len({a % 3 for a, b2 in X if b2 == b}) == 1 for _, b in X)
        d = len({a % 3 for a, b in X}) == 1 and all(len({b % 5 for a2, b in X if a2 == a}) == 1 for a, _ in X)
        if not (c or d): return False
    return True
sm = [(i, j) for i in range(8) for j in range(5) if 2**i * 3**j <= 195]
reps = sorted({tuple(gcd(x, m) % m for x, m in zip(g, M)) for g in
               [(a, b, c) for a in range(9) for b in range(25) for c in range(13)]})
n = 0
for g2 in reps:
    for g3 in [(a, b, c) for a in range(9) for b in range(25) for c in range(13)]:
        pts = [tuple((i * x + j * y) % m for x, y, m in zip(g2, g3, M)) for i, j in sm]
        n += ok(pts)
print("reps", len(reps), "tasks", n)
