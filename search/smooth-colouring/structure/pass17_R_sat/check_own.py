#!/usr/bin/env python3
"""check_own.py WITFILE [X] -- tiny witness checker written from the definitions.

Witness format (same as pass16_R): line 1 "n p q r", line 2 "l=a,b,c ..." for every prime l <= n.
Checks: (1) psi injective on {1..n};  (2) every Z_r-fibre has p*q points and is C- or
D-consistent (SPEC R2');  (3) psi(T) + (Q x {0}) = G with all |T||Q| sums distinct, Q = grid;
(4) the induced colouring chi(x) = the unique t in T with psi(x) + psi(t) in B (B = Q x {0})
gives distinct colours to a, 2a, ..., na for all a with n*a <= X (psi(l) := 0 for primes l > n).
"""
import sys

def factor(x):
    f = {}; d = 2
    while d * d <= x:
        while x % d == 0: f[d] = f.get(d, 0) + 1; x //= d
        d += 1
    if x > 1: f[x] = f.get(x, 0) + 1
    return f

def main():
    L = open(sys.argv[1]).read().split("\n")
    n, p, q, r = map(int, L[0].split()[:4])
    X = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    M = (p * p, q * q, r)
    val = {}
    for tok in L[1].split():
        if tok.startswith("#"): break
        l, g = tok.split("="); val[int(l)] = tuple(int(t) for t in g.split(","))
    def psi(x):
        s = [0, 0, 0]
        for l, e in factor(x).items():
            g = val.get(l, (0, 0, 0)) if l <= n else (0, 0, 0)
            if l <= n: assert l in val, "missing prime %d" % l
            for c in range(3): s[c] = (s[c] + e * g[c]) % M[c]
        return tuple(s)
    ok = True
    T = list(range(1, n + 1)); P = {t: psi(t) for t in T}
    if len(set(P.values())) != n: print("FAIL injectivity"); ok = False
    for k in range(r):
        F = [(g[0], g[1]) for g in P.values() if g[2] == k]
        Cc = len(set(y % q for x, y in F)) <= 1 and all(
            len(set(x % p for x, y in F if y == y0)) <= 1 for y0 in set(y for x, y in F))
        Dc = len(set(x % p for x, y in F)) <= 1 and all(
            len(set(y % q for x, y in F if x == x0)) <= 1 for x0 in set(x for x, y in F))
        typ = "P" if Cc and Dc else "C" if Cc else "D" if Dc else "-"
        print("fibre %d: size %d type %s" % (k, len(F), typ))
        if len(F) != p * q or typ == "-": ok = False
    B = [(i, j, 0) for i in range(p) for j in range(q)]
    sums = set(tuple((g[c] + b[c]) % M[c] for c in range(3)) for g in P.values() for b in B)
    if len(sums) != M[0] * M[1] * M[2]: print("FAIL tiling: %d sums" % len(sums)); ok = False
    if ok:
        Bs = set(B); inv = {}
        for g in [(x, y, z) for x in range(M[0]) for y in range(M[1]) for z in range(M[2])]:
            cs = [t for t in T if tuple((g[c] + P[t][c]) % M[c] for c in range(3)) in Bs]
            assert len(cs) == 1; inv[g] = cs[0]
        chi = {x: inv[psi(x)] for x in range(1, X + 1)}
        for a in range(1, X // n + 1):
            if len(set(chi[i * a] for i in range(1, n + 1))) != n:
                print("FAIL colouring at a=%d" % a); ok = False; break
        else:
            print("colouring OK for all a <= %d (x <= %d)" % (X // n, X))
    print("RESULT", "PASS" if ok else "FAIL")

main()
