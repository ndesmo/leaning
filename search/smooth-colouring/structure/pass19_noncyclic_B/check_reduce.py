#!/usr/bin/env python3
"""check_reduce.py WIT -- numerical check of the quotient-reduction lemma (README section 4) on a witness.
Computes W = X minus Z(B') exactly, K = common kernel of W, projects psi([n]) to (H/K) x Z_r (cosets of
K), checks the projection is injective, and searches (DFS) a set B0 in H/K, 0 in B0, with
proj(psi([n])) + B0 = (H/K) x Z_r."""
import sys, itertools
from common import Group
L = open(sys.argv[1]).read().split("\n"); hd = dict(t.split("=") for t in L[0].split())
n = int(hd['n']); M = tuple(int(x) for x in hd['G'].split(',')); g = Group(M); r = M[-1]
val = {int(t.split('=')[0]): tuple(int(x) for x in t.split('=')[1].split(',')) for t in L[1].split()}
B = [tuple(int(x) for x in h.split(',')) for h in L[2][2:].split(';')]
ZB = set(i for i, kt in enumerate(g.X) if g.vanishes(B, kt)); W = [g.X[i] for i in range(len(g.X)) if i not in ZB]
K = set(g.Hel)
for kt in W:
    parts = [g.comps[q].kers[kt[q]][2] for q in range(len(kt))]
    K &= set(h for h in g.Hel if all(tuple(pp) in parts[q] for q, pp in enumerate(g.split(h))))
add = lambda u, v: tuple((u[i] + v[i]) % M[i] for i in range(len(u)))
coset = {}; reps = []
for h in g.Hel:
    if h in coset: continue
    for k in K: coset[add(h, k)] = len(reps)
    reps.append(h)
def psi(a):
    v = tuple([0] * len(M)); p = 2
    while a > 1:
        while a % p == 0: v = add(v, val[p]); a //= p
        p += 1
    return v
P = [(coset[psi(a)[:-1]], psi(a)[-1]) for a in range(1, n + 1)]
print("W =", W, "|K| =", len(K), "|Q| =", len(reps), "projection injective:", len(set(P)) == n)
Qadd = lambda i, j: coset[add(reps[i], reps[j])]
need = len(reps) // (n // r) if n % r == 0 else None
size = len(reps) * r // n
best = None
def dfs(B0, cover):
    global best
    if best: return
    if len(B0) == size:
        if len(cover) == len(reps) * r: best = list(B0)
        return
    for q in range(B0[-1] + 1, len(reps)):
        new = set((Qadd(p, q), k) for p, k in P)
        if new & cover: continue
        dfs(B0 + [q], cover | new)
dfs([0], set(P))
print("B0 size", size, "found:", best is not None, [reps[i] for i in best] if best else '')
