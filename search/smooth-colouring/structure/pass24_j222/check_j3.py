#!/usr/bin/env python3
"""check_j3.py WITFILE [X] -- copy of ../pass21_jalpha/check_j.py (pass24) extended to three general
levels.  Witness line 1 "n p ea q eb r ec" (also accepts the 6-field jdfs header, ec = 1), line 2
"l=x,y,z ..." for every prime l <= n, psi(l) in Z_{p^ea} x Z_{q^eb} x Z_{r^ec}.
Checks, written from the definition (pass20_descent README sec. 3), independent of j3dfs:
 (D) A = psi({1..n}) multiset; A^(chi) = 0 for EVERY chi != 1 whose three components have order 1 or
     p^{alpha_p} (all characters of those orders enumerated, so Galois conjugates included);
     accepted if |A^(chi)| < 0.5 (rigorous up to float error by the norm argument of check_j.py);
 (I) psi injective on {1..n};
 (T) A + B = G with all |A||B| sums distinct, B = [0,p^(ea-1)) x [0,q^(eb-1)) x [0,r^(ec-1));
 (C) induced colouring chi(x) = unique t with psi(x) - psi(t) in B gives distinct colours to
     a, 2a, ..., na for all na <= X (psi(l) := 0 for primes l > n).
"""
import sys, cmath, math

def factor(x):
    f = {}; d = 2
    while d * d <= x:
        while x % d == 0: f[d] = f.get(d, 0) + 1; x //= d
        d += 1
    if x > 1: f[x] = f.get(x, 0) + 1
    return f

def main():
    L = open(sys.argv[1]).read().split("\n")
    h = list(map(int, L[0].split()))
    if len(h) == 6: h.append(1)
    n, p, ea, q, eb, r, ec = h[:7]
    X = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    pr = (p, q, r); M = (p ** ea, q ** eb, r ** ec)
    val = {}
    for tok in L[1].split():
        l, g = tok.split("="); val[int(l)] = tuple(int(t) for t in g.split(","))
    def psi(x):
        s = [0, 0, 0]
        for l, e in factor(x).items():
            if l <= n:
                for c in range(3): s[c] = (s[c] + e * val[l][c]) % M[c]
        return tuple(s)
    P = {t: psi(t) for t in range(1, n + 1)}
    ok = True
    lev = [[0] + ([t for t in range(M[c]) if math.gcd(t, M[c]) == 1] if M[c] > 1 else []) for c in range(3)]
    pts = list(P.values()); worst = 0.0; nchar = 0
    E = [[cmath.exp(2j * cmath.pi * t / M[c]) for t in range(M[c])] for c in range(3)]
    for t0 in lev[0]:
        for t1 in lev[1]:
            for t2 in lev[2]:
                if t0 == t1 == t2 == 0: continue
                v = sum(E[0][(t0 * x) % M[0]] * E[1][(t1 * y) % M[1]] * E[2][(t2 * z) % M[2]] for x, y, z in pts)
                worst = max(worst, abs(v)); nchar += 1
    print("(D) %d characters tested, max |A^(chi)| = %.3g" % (nchar, worst))
    if worst >= 0.5: print("FAIL definition"); ok = False
    if len(set(pts)) != n: print("FAIL injectivity"); ok = False
    side = [M[c] // pr[c] for c in range(3)]
    B = [(i, j, k) for i in range(side[0]) for j in range(side[1]) for k in range(side[2])]
    sums = set(tuple((g[c] + b[c]) % M[c] for c in range(3)) for g in pts for b in B)
    if len(sums) != M[0] * M[1] * M[2] or len(B) * n != len(sums):
        print("FAIL tiling: %d sums" % len(sums)); ok = False
    if ok:
        owner = {}
        for t, g in P.items():
            for b in B: owner[tuple((g[c] + b[c]) % M[c] for c in range(3))] = t
        chi = {}
        for x in range(1, X + 1):
            g = psi(x); chi[x] = owner[g]
        for a in range(1, X // n + 1):
            if len(set(chi[i * a] for i in range(1, n + 1))) != n:
                print("FAIL colouring at a=%d" % a); ok = False; break
        else:
            print("(C) colouring OK for all a <= %d (x <= %d)" % (X // n, X))
    print("RESULT", "PASS" if ok else "FAIL")
main()
