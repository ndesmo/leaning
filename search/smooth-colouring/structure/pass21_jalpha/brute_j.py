#!/usr/bin/env python3
"""brute_j.py N p1:a1 p2:a2 [p3:a3] [--fix2 v] -- count solutions of (J_alpha) by brute force,
independent of jsat.py.  Works in the cyclic group Z_M, M = prod p_i^a_i (integers mod M, no
coordinates).  B = CRT image of prod_i [0, p_i^(a_i-1)) (the standard complement B^flat of
pass20 L1).  Counts maps psi: primes <= N -> Z_M (all primes, none eliminated) such that the
multiset A = psi({1..N}) satisfies the definition of (J_alpha):
    A^(chi) = 0 for all chi != 1 whose p_i-components have order 1 or p_i^a_i.
Search: DFS over primes in increasing order; pruning only uses the necessary condition that the
translates a + B (a in A) are pairwise disjoint (L0: the definition with |A||B| = M means A + B
tiles Z_M).  Every complete candidate is then tested by the definition (Fourier, all chars of
the allowed orders, threshold 0.5 -- rigorous by the norm argument, see check_j.py) and must pass.
--fix2 v: only count psi(2) = v (an integer mod M).
"""
import sys, cmath, math, itertools

def primes_upto(n):
    return [l for l in range(2, n + 1) if all(l % d for d in range(2, int(l ** 0.5) + 1))]

def lpf(x):
    m = 1; d = 2
    while d * d <= x:
        while x % d == 0: m = d; x //= d
        d += 1
    return max(m, x) if x > 1 else m

def factor(x):
    f = {}; d = 2
    while d * d <= x:
        while x % d == 0: f[d] = f.get(d, 0) + 1; x //= d
        d += 1
    if x > 1: f[x] = f.get(x, 0) + 1
    return f

def main():
    args = sys.argv[1:]
    n = int(args[0])
    fix2 = None
    pa = []
    i = 1
    while i < len(args):
        if args[i] == "--fix2": fix2 = int(args[i + 1]); i += 2; continue
        p, a = map(int, args[i].split(":")); pa.append((p, a)); i += 1
    M = 1
    for p, a in pa: M *= p ** a
    assert n == math.prod(p for p, a in pa)
    # CRT: integer x mod M <-> residues x mod p^a
    mods = [p ** a for p, a in pa]
    def crt(res):
        x = 0
        for r_, m in zip(res, mods):
            Mi = M // m; x += r_ * Mi * pow(Mi, -1, m)
        return x % M
    B = [crt(t) for t in itertools.product(*[range(p ** (a - 1)) for p, a in pa])]
    assert len(B) * n == M
    primes = primes_upto(n)
    newel = {l: [m for m in range(2, n + 1) if lpf(m) == l] for l in primes}
    # allowed characters: t mod M, each component t mod p^a of order 1 or p^a
    def okc(t):
        for p, a in pa:
            m = p ** a; tt = t % m
            if tt != 0 and math.gcd(tt, m) != 1: return False
        return True
    chars = [t for t in range(1, M) if okc(t)]
    W = [cmath.exp(2j * cmath.pi * k / M) for k in range(M)]
    val = {}
    cov = bytearray(M)
    cnt = [0, 0]  # [passing definition, failing definition (should stay 0)]
    def value(m):
        return sum(e * val[l] for l, e in factor(m).items()) % M
    def place(a):
        cells = [(a + b) % M for b in B]
        if any(cov[c] for c in cells): return None
        for c in cells: cov[c] = 1
        return cells
    def unplace(cells):
        for c in cells: cov[c] = 0
    def final():
        A = [value(m) for m in range(1, n + 1)]
        worst = max(abs(sum(W[(t * x) % M] for x in A)) for t in chars)
        if worst < 0.5: cnt[0] += 1
        else: cnt[1] += 1
    def dfs(i):
        if i == len(primes): final(); return
        l = primes[i]
        rng = [fix2] if (l == 2 and fix2 is not None) else range(M)
        for v in rng:
            val[l] = v
            placed = []; good = True
            for m in newel[l]:
                c = place(value(m))
                if c is None: good = False; break
                placed.append(c)
            if good: dfs(i + 1)
            for c in placed: unplace(c)
        del val[l]
    c1 = place(0)  # psi(1) = 0
    dfs(0)
    print("n=%d alpha=%s M=%d fix2=%s COUNT=%d (definition failures among packings: %d)"
          % (n, pa, M, fix2, cnt[0], cnt[1]))

main()
