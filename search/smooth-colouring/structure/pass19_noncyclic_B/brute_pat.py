#!/usr/bin/env python3
"""brute_pat.py M b -- independent brute-force count of maximal zero-set classes (shares no code with
common.py / zpat*.py).  M = H factors only (e.g. 3,3,5).  Enumerates every b-subset B of H with 0 in B,
computes Z(B) = {nontrivial characters w : sum_{x in B} exp(2 pi i <w,x>) = 0} numerically (numpy FFT),
keeps the inclusion-maximal zero sets, and counts their classes under Aut(H) (brute-force
automorphisms; Z ~ Z' iff Z' = Z(sigma B) for a realizer B of Z).  Prints classes as
(#zero characters, orbit size), sorted."""
import sys, itertools
import numpy as np
M = tuple(int(x) for x in sys.argv[1].split(',')); b = int(sys.argv[2])
els = list(itertools.product(*[range(m) for m in M])); N = len(els)
zero = tuple([0] * len(M))
def zset(B):
    A = np.zeros(M)
    for x in B: A[x] = 1
    F = np.fft.fftn(A)
    return frozenset(w for w in els if w != zero and abs(F[w]) < 1e-7)
def order(g):
    o, s = 1, g
    while s != zero: s = tuple((s[i] + g[i]) % M[i] for i in range(len(M))); o += 1
    return o
cand = [[g for g in els if M[i] % order(g) == 0] for i in range(len(M))]
auts = []
for imgs in itertools.product(*cand):
    f = {x: tuple(sum(x[i] * imgs[i][j] for i in range(len(M))) % M[j] for j in range(len(M))) for x in els}
    if len(set(f.values())) == N: auts.append(f)
best = {}
rest = [x for x in els if x != zero]
for T in itertools.combinations(rest, b - 1):
    B = (zero,) + T; Z = zset(B)
    if Z not in best: best[Z] = B
maxi = [Z for Z in best if not any(Z < Z2 for Z2 in best)]
seen = set(); classes = []
for Z in maxi:
    if Z in seen: continue
    orb = set(zset([f[x] for x in best[Z]]) for f in auts)
    seen |= orb; classes.append((len(Z), len(orb)))
print("BRUTE M=%s b=%d |Aut|=%d distinct zero sets=%d maximal=%d classes=%d %s" % (M, b, len(auts), len(best), len(maxi), len(classes), sorted(classes)))
