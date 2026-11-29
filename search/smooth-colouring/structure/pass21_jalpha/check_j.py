#!/usr/bin/env python3
"""check_j.py WITFILE [X] -- witness checker for (J_alpha), written from the definition
(pass20_descent/README.md sec. 3), independent of jsat.py's encoding.

Witness: line 1 "n p ea q eb r" (alpha_p = ea, alpha_q = eb, alpha_r = 1), line 2
"l=x,y,z ..." for every prime l <= n, psi(l) in Z_{p^ea} x Z_{q^eb} x Z_r (= Z_{M_alpha} by CRT).

Checks:
 (D) the definition: A = psi({1..n}) as a multiset; A^(chi) = 0 for every chi != 1 whose
     three components have order 1 or p^{alpha_p}.  Evaluated in floating point; a value is
     accepted as 0 if |A^(chi)| < 0.5 for chi AND all its Galois conjugates (all chars of the
     same order).  This is rigorous up to float error (~1e-10 here): A^(chi) is an algebraic
     integer whose norm is the product of its conjugates' absolute values, so if it were
     nonzero some conjugate would have absolute value >= 1.  All chars of each order are tested.
 (I) psi injective on {1..n};
 (T) A + B = G with all |A||B| sums distinct, B = [0,p^(ea-1)) x [0,q^(eb-1)) x {0};
 (C) the induced colouring chi(x) = unique t with psi(x)+psi(t) in B gives distinct colours to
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
    n, p, ea, q, eb, r = map(int, L[0].split()[:6])
    X = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    M = (p ** ea, q ** eb, r)
    val = {}
    for tok in L[1].split():
        l, g = tok.split("="); val[int(l)] = tuple(int(t) for t in g.split(","))
    def psi(x):
        s = [0, 0, 0]
        for l, e in factor(x).items():
            if l <= n:
                g = val[l]
                for c in range(3): s[c] = (s[c] + e * g[c]) % M[c]
        return tuple(s)
    P = {t: psi(t) for t in range(1, n + 1)}
    ok = True
    # (D)
    def chars_of_order(m, o):  # t in Z_m with order of x -> t*x/m equal to o
        return [t for t in range(m) if m // math.gcd(t, m) == o]
    lev = [[0] + chars_of_order(M[0], M[0]), [0] + chars_of_order(M[1], M[1]),
           [0] + chars_of_order(M[2], M[2]) if M[2] > 1 else [0]]
    if M[0] == 1: lev[0] = [0]
    if M[1] == 1: lev[1] = [0]
    pts = list(P.values()); worst = 0.0; nchar = 0
    E = [[cmath.exp(2j * cmath.pi * t / M[c]) for t in range(M[c])] for c in range(3)]
    for t0 in lev[0]:
        for t1 in lev[1]:
            for t2 in lev[2]:
                if t0 == t1 == t2 == 0: continue
                v = sum(E[0][(t0 * x) % M[0]] * E[1][(t1 * y) % M[1]] * E[2][(t2 * z) % M[2]]
                        for x, y, z in pts)
                worst = max(worst, abs(v)); nchar += 1
    print("(D) %d characters tested, max |A^(chi)| = %.3g" % (nchar, worst))
    if worst >= 0.5: print("FAIL definition"); ok = False
    # (I)
    if len(set(pts)) != n: print("FAIL injectivity"); ok = False
    # (T)
    B = [(i, j, 0) for i in range(M[0] // p) for j in range(M[1] // q)]
    sums = set(tuple((g[c] + b[c]) % M[c] for c in range(3)) for g in pts for b in B)
    if len(sums) != M[0] * M[1] * M[2] or len(B) * n != len(sums):
        print("FAIL tiling: %d sums" % len(sums)); ok = False
    # (C)
    if ok:
        Bs = set(B); inv = {}
        for g in sums:
            cs = [t for t in P if tuple((g[c] - b) % M[c] for c, b in enumerate(P[t])) in Bs]
            assert len(cs) == 1; inv[g] = cs[0]
        chi = {x: inv[psi(x)] for x in range(1, X + 1)}
        for a in range(1, X // n + 1):
            if len(set(chi[i * a] for i in range(1, n + 1))) != n:
                print("FAIL colouring at a=%d" % a); ok = False; break
        else:
            print("(C) colouring OK for all a <= %d (x <= %d)" % (X // n, X))
    print("RESULT", "PASS" if ok else "FAIL")

main()
