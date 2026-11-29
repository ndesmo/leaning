#!/usr/bin/env python3
"""check_nc.py WITFILE [X] -- witness checker written from the definition of a satisfactory colouring.

Witness: line 1 "n=<n> G=m1,...,mk" (last factor = K), line 2 "l=v1,..,vk" for every prime l <= n,
line 3 "B=h;h;..." with h in H = Z_m1 x ... x Z_m(k-1).
Checks (1) the colouring itself: chi(x) := the unique m in [n] with psi(x) - psi(m) in B x {0};
for every a <= X the colours chi(a), chi(2a), ..., chi(na) are pairwise distinct.  psi(l) for
primes l > n is set pseudo-randomly (any value is allowed).  chi is a well-defined map only if
psi([n]) + B is a tiling, which is checked (2) explicitly by counting all sums.
Also reports (3) fibre sizes and whether B is periodic (information only).
"""
import sys, random


def main():
    L = open(sys.argv[1]).read().split("\n")
    X = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    hd = dict(t.split("=") for t in L[0].split())
    n = int(hd['n']); M = [int(x) for x in hd['G'].split(',')]
    k = len(M)
    val = {}
    for t in L[1].split():
        l, v = t.split("="); val[int(l)] = tuple(int(x) for x in v.split(','))
    B = [tuple(int(x) for x in h.split(',')) + (0,) for h in L[2][2:].split(';')]
    N = n * X
    # smallest prime factor sieve
    sp = list(range(N + 1))
    i = 2
    while i * i <= N:
        if sp[i] == i:
            for j in range(i * i, N + 1, i):
                if sp[j] == j: sp[j] = i
        i += 1
    rnd = random.Random(12345)
    for p in range(2, n + 1):
        if sp[p] == p: assert p in val, "missing prime %d" % p
    def pv(p):
        if p not in val: val[p] = tuple(rnd.randrange(m) for m in M)
        return val[p]
    cache = {1: tuple([0] * k)}
    def psi(x):
        if x in cache: return cache[x]
        p = sp[x]; a = psi(x // p); g = pv(p)
        r = tuple((a[c] + g[c]) % M[c] for c in range(k)); cache[x] = r; return r
    ok = True
    P = {m: psi(m) for m in range(1, n + 1)}
    if len(set(P.values())) != n: print("FAIL: psi not injective on [n]"); ok = False
    Gord = 1
    for m in M: Gord *= m
    if len(B) * n != Gord: print("FAIL: |B| * n != |G|"); ok = False
    inv = {}
    for m, g in P.items():
        for b in B:
            s = tuple((g[c] + b[c]) % M[c] for c in range(k))
            if s in inv: ok = False
            inv[s] = m
    if len(inv) != Gord: print("FAIL: psi([n]) + B is not a tiling (%d distinct sums)" % len(inv)); ok = False
    if not ok: print("REJECT"); return 1
    # colouring check, straight from the definition
    for a in range(1, X + 1):
        cols = [inv[psi(i * a)] for i in range(1, n + 1)]
        if len(set(cols)) != n:
            print("FAIL colouring at a=%d" % a); print("REJECT"); return 1
    sizes = {}
    for g in P.values(): sizes[g[-1]] = sizes.get(g[-1], 0) + 1
    Hs = set(b[:-1] for b in B)
    HM = M[:-1]
    import itertools
    per = [g for g in itertools.product(*[range(m) for m in HM]) if any(g) and
           all(tuple((h[c] + g[c]) % HM[c] for c in range(len(HM))) in Hs for h in Hs)]
    print("fibre sizes", sorted(sizes.values()), "; B periodic:", bool(per), (per[:3] if per else ""))
    print("ACCEPT: tiling OK; colouring OK for a <= %d (x <= %d)" % (X, N))
    return 0


if __name__ == '__main__':
    sys.exit(main())
