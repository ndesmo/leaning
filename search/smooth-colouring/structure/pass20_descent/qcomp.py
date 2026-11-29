#!/usr/bin/env python3
"""qcomp.py -- [numerical] every 15-subset X of H = Z9 x Z25 with X (+) Q = H, Q = {0,1,2} x {0..4},
is a translate of some C_s or D_t (pass16_R SPEC section 1), and conversely.
Exact-cover enumeration of all complements of Q (no symmetry), compared with the explicit C/D sets.
Usage: python qcomp.py
"""
import itertools, sys
H = [(a, b) for a in range(9) for b in range(25)]
Q = [(i, j) for i in range(3) for j in range(5)]
def tr(x): return frozenset(((x[0] + q[0]) % 9, (x[1] + q[1]) % 25) for q in Q)
T = {x: tr(x) for x in H}
cover = {h: [x for x in H if h in T[x]] for h in H}
sols = []
def rec(covered, chosen):
    if len(covered) == 225:
        sols.append(frozenset(chosen)); return
    h = next(h for h in H if h not in covered)
    for x in cover[h]:
        if T[x].isdisjoint(covered):
            chosen.append(x); rec(covered | T[x], chosen); chosen.pop()
sys.setrecursionlimit(10000)
rec(frozenset(), [])
S = set(sols)
# explicit C_s, D_t translates
CD = set()
for s in itertools.product(range(3), repeat=5):
    for x in range(9):
        for y in range(25):
            CD.add(frozenset(((3*i + s[j] + x) % 9, (5*j + y) % 25) for i in range(3) for j in range(5)))
for t in itertools.product(range(5), repeat=3):
    for x in range(9):
        for y in range(25):
            CD.add(frozenset(((3*i + x) % 9, (5*j + t[i] + y) % 25) for i in range(3) for j in range(5)))
print("complements of Q:", len(S), " C/D translates:", len(CD), " equal:", S == CD)
