#!/usr/bin/env python3
"""brute_j3.py N p1:a1 p2:a2 p3:a3 [--fix2 x,y,z] [--fix3 x,y,z] -- copy of ../pass21_jalpha/brute_j.py
(pass24), extended for per-task comparison with j3dfs at three nontrivial levels.
Independent of j3dfs: cyclic Z_M with integer CRT, primes in increasing order, value range(M),
pruning only by "translates a + B^flat pairwise disjoint".  Changes vs brute_j.py:
  * --fix2 / --fix3 take coordinates (x mod p1^a1, y mod p2^a2, z mod p3^a3), as in the task list;
  * primes l > N/2 (each occurs only as the element l) are not enumerated value by value: at a
    leaf of the small-prime DFS the uncovered cells are exactly covered by bricks in all possible
    ways (unordered exact covers, enumerated by first-uncovered-cell branching); each cover gives
    L! labelled assignments.  Every resulting set A is tested against the Fourier definition
    (J_alpha) (all chars of the allowed orders, threshold 0.5) and must pass.
Prints COUNT = number of psi (all primes, labelled) satisfying (J_alpha) with the fixes.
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
    args = sys.argv[1:]; n = int(args[0]); fix = {}; pa = []; i = 1
    while i < len(args):
        if args[i] in ("--fix2", "--fix3"):
            fix[int(args[i][-1])] = tuple(map(int, args[i + 1].split(","))); i += 2; continue
        p, a = map(int, args[i].split(":")); pa.append((p, a)); i += 1
    M = 1
    for p, a in pa: M *= p ** a
    assert n == math.prod(p for p, a in pa)
    mods = [p ** a for p, a in pa]
    def crt(res):
        x = 0
        for r_, m in zip(res, mods):
            Mi = M // m; x += r_ * Mi * pow(Mi, -1, m)
        return x % M
    B = [crt(t) for t in itertools.product(*[range(p ** (a - 1)) for p, a in pa])]
    assert len(B) * n == M
    primes = primes_upto(n)
    small = [l for l in primes if 2 * l <= n]; large = [l for l in primes if 2 * l > n]
    newel = {l: [m for m in range(2, n + 1) if lpf(m) == l] for l in small}
    def okc(t):
        for p, a in pa:
            m = p ** a; tt = t % m
            if tt != 0 and math.gcd(tt, m) != 1: return False
        return True
    chars = [t for t in range(1, M) if okc(t)]
    W = [cmath.exp(2j * cmath.pi * k / M) for k in range(M)]
    val = {}; cov = bytearray(M); cnt = [0, 0]
    def value(m): return sum(e * val[l] for l, e in factor(m).items()) % M
    def place(a):
        cells = [(a + b) % M for b in B]
        if any(cov[c] for c in cells): return None
        for c in cells: cov[c] = 1
        return cells
    def unplace(cells):
        for c in cells: cov[c] = 0
    def covers(k, corners):  # all unordered exact covers of the holes by k bricks
        try: h = cov.index(0)
        except ValueError:
            if k == 0: yield list(corners)
            return
        if k == 0: return
        for b in B:
            g = (h - b) % M; c = place(g)
            if c is None: continue
            corners.append(g); yield from covers(k - 1, corners); corners.pop(); unplace(c)
    def final():
        base = [value(m) for m in range(1, n + 1) if lpf(m) * 2 <= n or m == 1]
        for cs in covers(len(large), []):
            A = base + cs
            worst = max(abs(sum(W[(t * x) % M] for x in A)) for t in chars)
            if worst < 0.5: cnt[0] += math.factorial(len(large))
            else: cnt[1] += 1
    def dfs(i):
        if i == len(small): final(); return
        l = small[i]
        rng = [crt(fix[l])] if l in fix else range(M)
        for v in rng:
            val[l] = v; placed = []; good = True
            for m in newel[l]:
                c = place(value(m))
                if c is None: good = False; break
                placed.append(c)
            if good: dfs(i + 1)
            for c in placed: unplace(c)
        del val[l]
    place(0); dfs(0)
    print("n=%d alpha=%s M=%d fix=%s COUNT=%d (definition failures among packings: %d)" % (n, pa, M, fix, cnt[0], cnt[1]))
main()
