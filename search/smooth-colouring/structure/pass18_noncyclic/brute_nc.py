#!/usr/bin/env python3
"""brute_nc.py n G [fix2] [fix3] -- naive independent counter for Sigma_H (no SAT, no symmetry).

Counts assignments psi: primes <= n -> G (G = H x K, last factor K) such that psi is injective on
[n] and some B subset of H with 0 in B, |B| = |G|/n, has psi([n]) + (B x {0}) = G (all sums
distinct and covering G).  Shares no code with ncsat.py.
"""
import sys, itertools


def main():
    n = int(sys.argv[1]); M = [int(x) for x in sys.argv[2].split(',')]
    fix = {}
    if len(sys.argv) > 3: fix[2] = tuple(int(x) for x in sys.argv[3].split(','))
    if len(sys.argv) > 4: fix[3] = tuple(int(x) for x in sys.argv[4].split(','))
    k = len(M); Gord = 1
    for m in M: Gord *= m
    b = Gord // n
    G = list(itertools.product(*[range(m) for m in M]))
    H = [g for g in G if g[-1] == 0]
    pr = [p for p in range(2, n + 1) if all(p % d for d in range(2, p))]
    fac = {}
    for m in range(1, n + 1):
        f = []; x = m
        for p in pr:
            while x % p == 0: f.append(p); x //= p
        fac[m] = f
    add = lambda u, v: tuple((u[i] + v[i]) % M[i] for i in range(k))

    def has_B(vals):
        # find B (0 in B, |B| = b, B in H x 0) with vals + B a tiling of G, by direct search
        S = set(vals)
        def rec(B, start):
            if len(B) == b:
                sums = set(add(v, x) for v in vals for x in B)
                return len(sums) == Gord
            for i in range(start, len(H)):
                h = H[i]
                # partial check: new translate disjoint from the old ones
                new = set(add(v, h) for v in vals)
                if len(new) < len(vals): continue
                if any(add(v, x) in new for x in B for v in vals): continue
                if rec(B + [h], i + 1): return True
            return False
        return rec([H[0]], 1)

    count = 0
    free = [p for p in pr if p not in fix]
    for choice in itertools.product(G, repeat=len(free)):
        val = dict(fix); val.update(zip(free, choice))
        vals = []
        for m in range(1, n + 1):
            s = tuple([0] * k)
            for p in fac[m]: s = add(s, val[p])
            vals.append(s)
        if len(set(vals)) != n: continue
        if has_B(vals): count += 1
    print("brute n=%d G=%s fix=%s count=%d" % (n, M, fix, count))


if __name__ == '__main__':
    main()
