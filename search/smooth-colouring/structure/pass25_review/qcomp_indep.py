#!/usr/bin/env python3
"""pass-25 referee: independent re-enumeration of all complements X of Q = {0,1,2}x{0..4} in
H = Z9 x Z25 (X (+) Q = H), written without reading qcomp.py's search.  Bitmask exact cover,
cells taken in column-major order (Z25 coordinate first).  Then classifies every complement
directly by the C/D definitions of pass16_R/SPEC.md sec. 1 (no translate enumeration):
  C-shape translate: Z25-coords all congruent mod 5, 5 distinct rows, each row a full coset of 3Z9;
  D-shape translate: Z9-coords all congruent mod 3, 3 distinct columns, each a full coset of 5Z25.
"""
import sys
idx = lambda a, b: b * 9 + a              # column-major index
FULL = (1 << 225) - 1
tmask = {}
for a in range(9):
    for b in range(25):
        m = 0
        for i in range(3):
            for j in range(5):
                m |= 1 << idx((a + i) % 9, (b + j) % 25)
        tmask[(a, b)] = m
cov = {}
for x, m in tmask.items():
    mm = m
    while mm:
        low = mm & -mm; c = low.bit_length() - 1; mm ^= low
        cov.setdefault(c, []).append(x)
sols = []
def rec(covered, chosen):
    if covered == FULL:
        sols.append(frozenset(chosen)); return
    free = ~covered & FULL
    c = (free & -free).bit_length() - 1
    for x in cov[c]:
        m = tmask[x]
        if m & covered == 0:
            chosen.append(x); rec(covered | m, chosen); chosen.pop()
rec(0, [])
def isC(X):
    if len({b % 5 for a, b in X}) != 1: return False
    rows = {}
    for a, b in X: rows.setdefault(b, set()).add(a)
    return len(rows) == 5 and all(len(s) == 3 and len({v % 3 for v in s}) == 1 for s in rows.values())
def isD(X):
    if len({a % 3 for a, b in X}) != 1: return False
    cols = {}
    for a, b in X: cols.setdefault(a, set()).add(b)
    return len(cols) == 3 and all(len(s) == 5 and len({v % 5 for v in s}) == 1 for s in cols.values())
nC = sum(isC(X) for X in sols); nD = sum(isD(X) for X in sols)
nboth = sum(isC(X) and isD(X) for X in sols); nnone = sum(not isC(X) and not isD(X) for X in sols)
print(f"complements={len(sols)} distinct={len(set(sols))} C={nC} D={nD} both={nboth} neither={nnone}")
