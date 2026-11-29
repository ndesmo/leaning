#!/usr/bin/env python3
"""nc_descent.py WITFILE... -- [numerical] for a witness tiling psi([n]) (+) (B x 0) = G (format of
../pass18_noncyclic/check_nc.py), test
 (1) GT2, the per-character analogue of Coven-Meyerowitz (T2) in a non-cyclic group: for Sylow
     characters chi_p (nontrivial on G_p, trivial elsewhere) with Xhat(chi_p) = 0 for all p in P,
     |P| >= 2, is Xhat(prod chi_p) = 0 ?  Tested for X = A = psi([n]) and X = B.
 (2) DESCENT: is there a subgroup K != 0 of G with |K| dividing |B|, pi: G -> G/K injective on A,
     and some B0 in G/K with pi(A) (+) B0 = G/K ?  (all subgroups; B0 by exact cover, no symmetry.)
Vanishing is tested numerically (|value| < 1e-7); sizes here are <= 2925 characters.
"""
import sys, itertools, cmath, math

def spf(x):
    p = 2
    while x % p: p += 1
    return p

def load(fn):
    L = open(fn).read().split("\n")
    hd = dict(t.split("=") for t in L[0].split())
    n = int(hd['n']); M = [int(x) for x in hd['G'].split(',')]
    val = {}
    for t in L[1].split():
        l, v = t.split("="); val[int(l)] = tuple(int(x) for x in v.split(','))
    B = [tuple(int(x) for x in h.split(',')) + (0,) for h in L[2][2:].split(';')]
    k = len(M)
    def psi(x):
        r = [0] * k; y = x
        while y > 1:
            p = spf(y); y //= p
            r = [(r[c] + val[p][c]) % M[c] for c in range(k)]
        return tuple(r)
    A = [psi(m) for m in range(1, n + 1)]
    return n, M, A, B

def fhat(X, u, M):
    return sum(cmath.exp(2j * math.pi * sum(u[c] * x[c] / M[c] for c in range(len(M)))) for x in X)

def gt2(X, M, name):
    primes = sorted(set(spf(m) for m in M))
    comp = {p: [c for c in range(len(M)) if M[c] % p == 0] for p in primes}
    chars = {}
    for p in primes:
        lst = []
        for vals in itertools.product(*[range(M[c]) for c in comp[p]]):
            if any(vals):
                u = [0] * len(M)
                for c, v in zip(comp[p], vals): u[c] = v
                lst.append(tuple(u))
        chars[p] = [u for u in lst if abs(fhat(X, u, M)) < 1e-7]
    bad = 0; tested = 0
    for r in range(2, len(primes) + 1):
        for P in itertools.combinations(primes, r):
            for combo in itertools.product(*[chars[p] for p in P]):
                u = tuple(sum(c[i] for c in combo) % M[i] for i in range(len(M)))
                tested += 1
                if abs(fhat(X, u, M)) > 1e-7:
                    bad += 1
                    if bad <= 3: print("   GT2 violation for", name, "P=", P, "chars", combo)
    print("  GT2[%s]: %d product characters tested, %d violations" % (name, tested, bad))

def subgroups(M):
    G = list(itertools.product(*[range(m) for m in M]))
    def add(a, b): return tuple((a[i] + b[i]) % M[i] for i in range(len(M)))
    def gen(S):
        H = {tuple([0] * len(M))}; fr = list(H)
        while fr:
            x = fr.pop(); 
            for s in S:
                y = add(x, s)
                if y not in H: H.add(y); fr.append(y)
        return frozenset(H)
    subs = set(); cyc = set(gen([g]) for g in G)
    subs |= cyc; frontier = set(cyc)
    while frontier:
        new = set()
        for Hs in frontier:
            for C in cyc:
                if not C <= Hs:
                    J = gen(list(Hs) + list(C))
                    if J not in subs: new.add(J)
        subs |= new; frontier = new
    return G, subs

def tiles_quotient(A, K, M, b0):
    def red(x):  # canonical coset representative
        return min(tuple((x[i] + k[i]) % M[i] for i in range(len(M))) for k in K)
    piA = [red(a) for a in A]
    if len(set(piA)) != len(piA): return None   # pi not injective on A
    Gq = sorted(set(red(g) for g in itertools.product(*[range(m) for m in M])))
    def add(a, b): return red(tuple((a[i] + b[i]) % M[i] for i in range(len(M))))
    T = {x: frozenset(add(a, x) for a in piA) for x in Gq}
    T = {x: t for x, t in T.items() if len(t) == len(piA)}
    cover = {h: [x for x in T if h in T[x]] for h in Gq}
    def rec(cov, cnt):
        if len(cov) == len(Gq): return True
        h = next(h for h in Gq if h not in cov)
        for x in cover[h]:
            if T[x].isdisjoint(cov) and rec(cov | T[x], cnt + 1): return True
        return False
    return rec(frozenset(), 0)

for fn in sys.argv[1:]:
    n, M, A, B = load(fn)
    print(fn, "n=%d G=%s |B|=%d" % (n, M, len(B)))
    gt2(A, M, "A"); gt2(B, M, "B")
    if math.prod(M) <= 400:
        G, subs = subgroups(M)
        res = []
        for K in subs:
            if 1 < len(K) and len(B) % len(K) == 0:
                r = tiles_quotient(A, K, M, len(B) // len(K))
                res.append((len(K), r))
        print("  DESCENT: subgroups K tried (|K|, result: None = pi not injective on A, True/False = tiles):",
              sorted(res, key=lambda t: (t[0], str(t[1]))))
        print("  DESCENT possible:", any(r for _, r in res))
