"""Exhaustive enumeration of all perfect sets for m=6 (n=15), in the cut model.

A perfect set has an antipodal pair (distance n): label it points 0,1. Every coordinate
separates 0 from 1, so a coordinate = a cut S = {0} u T, T subset of {2,3,4,5}
(16 possible cuts). The set is determined (up to coordinate permutation and
translation) by multiplicities c_T >= 0 with sum c_T = 15, and
d(i,j) = sum_T c_T [S_T separates i,j]. Perfect <=> {d(i,j)} = {1..15}.
We enumerate all C(30,15) ~ 1.55e8 compositions by DFS.
"""
import numpy as np, itertools, sys, json
from numba import njit

M = 6; N = 15
pairs = list(itertools.combinations(range(M), 2))
NP = len(pairs)
# sep[t, p] = 1 if cut t separates pair p
sep = np.zeros((16, NP), dtype=np.int64)
for t in range(16):
    S = {0} | {2 + b for b in range(4) if t >> b & 1}
    for p, (i, j) in enumerate(pairs):
        sep[t, p] = (i in S) != (j in S)

@njit
def dfs(t, rem, c, d, sep, NP, out):
    if t == 15:
        c[15] = rem
        ok = True
        mask = 0
        for p in range(NP):
            v = d[p] + rem * sep[15, p]
            if v == 0:
                ok = False; break
            b = 1 << v
            if mask & b:
                ok = False; break
            mask |= b
        if ok:
            out.append(c.copy())
        c[15] = 0
        return
    for x in range(rem + 1):
        c[t] = x
        if x > 0:
            for p in range(NP):
                d[p] += sep[t, p]
        dfs(t + 1, rem - x, c, d, sep, NP, out)
    # undo
    x = rem
    for p in range(NP):
        d[p] -= x * sep[t, p]
    c[t] = 0

@njit
def go(sep, N, NP):
    out = [np.zeros(16, np.int64)]
    out.pop()
    c = np.zeros(16, np.int64); d = np.zeros(NP, np.int64)
    dfs(0, N, c, d, sep, NP, out)
    return out

if __name__ == "__main__":
    sols = go(sep, N, NP)
    print("raw solutions (labelled, antipodal pair = points 0,1):", len(sols))
    # distance matrices, canonical under S_6
    def dmat(c):
        D = {}
        for p, (i, j) in enumerate(pairs):
            D[(i, j)] = D[(j, i)] = int(sum(c[t] * sep[t, p] for t in range(16)))
        return D
    def canon_D(D):
        best = None
        for perm in itertools.permutations(range(M)):
            key = tuple(D[(perm[i], perm[j])] for i, j in pairs)
            if best is None or key < best: best = key
        return best
    def canon_cuts(c):
        # multiset of cuts as frozensets (normalized to contain point 0) under perms fixing {0,1}
        cuts = []
        for t in range(16):
            if c[t]:
                S = frozenset({0} | {2 + b for b in range(4) if t >> b & 1})
                cuts.append((S, int(c[t])))
        best = None
        for sw in (False, True):
            for pr in itertools.permutations([2, 3, 4, 5]):
                mp = {0: 1 if sw else 0, 1: 0 if sw else 1}
                for a, b in zip([2, 3, 4, 5], pr): mp[a] = b
                key = []
                for S, w in cuts:
                    S2 = frozenset(mp[x] for x in S)
                    if 0 not in S2: S2 = frozenset(range(M)) - S2
                    key.append((tuple(sorted(S2)), w))
                key = tuple(sorted(key))
                if best is None or key < best: best = key
        return best
    Ds = {}; Cs = {}
    for c in sols:
        D = dmat(c); kD = canon_D(D); kC = canon_cuts(c)
        Ds.setdefault(kD, set()).add(kC); Cs[kC] = c
    print("distinct distance matrices up to S_6:", len(Ds))
    print("distinct cut decompositions up to symmetry:", len(Cs))
    from collections import Counter
    kc = Counter(); wc = Counter()
    res = []
    for kC, c in Cs.items():
        k = sum(1 for x in c if x)
        ws = tuple(sorted((int(x) for x in c if x), reverse=True))
        kc[k] += 1; wc[ws] += 1
        res.append({"cuts": [[list(S), w] for S, w in kC], "k": k, "weights": ws})
    print("number of distinct cuts k:", dict(kc))
    print("weight multisets:", dict(wc))
    for kD, cs in Ds.items():
        print("matrix", kD, "-> #decompositions", len(cs))
    json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else "m6_all.json", "w"), indent=1)
