#!/usr/bin/env python3
"""structure_test.py -- brute-force tests of the pass24 structural claims for (J_{2,2,2}) on the
small analogue G = Z_4 x Z_9 x Z_25 (primes 2,3,5; brick Q = [0,2) x [0,3) x [0,5)), and the
construction of README sec. 2.4 also in the real G = Z_9 x Z_25 x Z_169.  [numerical: this script]
  T1  (L1) Fourier definition  <=>  A (+) Q = G, on random brick tilings and perturbations.
  T2  block hierarchy (README sec. 2.2)  <=>  Fourier definition, same sets.
  T3  per-block shapes: all 0/1 h on Z_2 x Z_3 x Z_5 with h^ = 0 on full-support characters,
      and how many are NOT disjoint unions of lines (cosets of the order-p subgroups).
  T4  the explicit 'mixed' tiling (README sec. 2.4): 0 in A, in no S_c, not K_c-periodic.
  T5  (SAT) every K_c-periodic tiling with 0 in A lies in S_a for some a != c (searches for a
      counterexample; UNSAT = claim holds on this analogue), for each c.
Usage: python structure_test.py [number_of_random_tilings]
"""
import itertools, random, cmath, math, sys
PR = (2, 3, 5)


def setup(pr):
    M = tuple(p * p for p in pr)
    return M, math.prod(M)


def chars_full(M, P):  # characters with components of order p^2 on P, trivial off P
    lev = [[t for t in range(M[c]) if math.gcd(t, M[c]) == 1] if c in P else [0] for c in range(3)]
    return list(itertools.product(*lev))


def fourier_def(A, M):
    E = [[cmath.exp(2j * cmath.pi * t / M[c]) for t in range(M[c])] for c in range(3)]
    for k in range(1, 4):
        for P in itertools.combinations(range(3), k):
            for t in chars_full(M, P):
                v = sum(E[0][t[0] * a[0] % M[0]] * E[1][t[1] * a[1] % M[1]] * E[2][t[2] * a[2] % M[2]] for a in A)
                if abs(v) > 1e-6:
                    return False
    return True


def is_tiling(A, M, pr):
    cells = set()
    for a in A:
        for b in itertools.product(*[range(p) for p in pr]):
            cells.add(tuple((a[c] + b[c]) % M[c] for c in range(3)))
    return len(cells) == len(A) * math.prod(pr) == math.prod(M)


def block_hierarchy(A, pr):
    """README sec 2.2: |A| = n, and for every nonempty P and digit tuple rho_P, the multiset of high
    parts i_P(a) = (a_p // p)_{p in P} over a in A with digits rho_P (on prod_{p in P} Z_p) has
    transform 0 at every character with full support P."""
    if len(A) != math.prod(pr):
        return False
    for k in range(1, 4):
        for P in itertools.combinations(range(3), k):
            groups = {}
            for a in A:
                rho = tuple(a[c] % pr[c] for c in P)
                groups.setdefault(rho, []).append(tuple(a[c] // pr[c] for c in P))
            for H in groups.values():
                for t in itertools.product(*[range(1, pr[c]) for c in P]):
                    v = sum(cmath.exp(2j * cmath.pi * sum(t[j] * h[j] / pr[P[j]] for j in range(len(P)))) for h in H)
                    if abs(v) > 1e-6:
                        return False
    return True


def random_tiling(M, pr, rng):
    cov = set(); A = []
    allcells = list(itertools.product(*[range(m) for m in M]))
    B = list(itertools.product(*[range(p) for p in pr]))

    def rec():
        free = next((c for c in allcells if c not in cov), None)
        if free is None:
            return True
        opts = B[:]; rng.shuffle(opts)
        for b in opts:
            g = tuple((free[c] - b[c]) % M[c] for c in range(3))
            cs = [tuple((g[c] + d[c]) % M[c] for c in range(3)) for d in B]
            if any(x in cov for x in cs):
                continue
            cov.update(cs); A.append(g)
            if rec():
                return True
            A.pop(); cov.difference_update(cs)
        return False
    sys.setrecursionlimit(10000)
    assert rec()
    return A


def in_S(A, pr, c):  # all c-coordinates congruent mod p_c
    return len(set(a[c] % pr[c] for a in A)) == 1


def K_periodic(A, M, pr, c):
    S = set(A)
    return all(tuple((a[d] + (pr[c] if d == c else 0)) % M[d] for d in range(3)) in S for a in A)


def mixed_tiling(pr):
    """README sec 2.4 (sides p,q,r in directions x,y,z):
    z-column on the footprint [0,p)x[0,q), z-offsets 1 + r*k;
    slab z in [0,r): x in [p,p^2) bricks with y-offset 1; x in [0,p), y in [q,q^2) unshifted;
    slab z in [r,2r): y in [q,q^2) bricks with x-offset 1; x in [p,p^2), y in [0,q) unshifted;
    slabs k >= 2: unshifted."""
    p, q, r = pr; P, Q, R = p * p, q * q, r * r; A = []
    for k in range(r):
        A.append((0, 0, (1 + r * k) % R))
    for k in range(r):
        z = r * k
        if k == 0:
            for x in range(p, P, p):
                for y in range(0, Q, q):
                    A.append((x, (y + 1) % Q, z))
            for y in range(q, Q, q):
                A.append((0, y, z))
        elif k == 1:
            for y in range(q, Q, q):
                for x in range(0, P, p):
                    A.append(((x + 1) % P, y, z))
            for x in range(p, P, p):
                A.append((x, 0, z))
        else:
            for x in range(p, P, p):
                for y in range(0, Q, q):
                    A.append((x, y, z))
            for y in range(q, Q, q):
                A.append((0, y, z))
    return A


def t3():
    import numpy as np
    cells = list(itertools.product(range(2), range(3), range(5)))
    Ch = np.array([[cmath.exp(2j * cmath.pi * (i / 2 + u * j / 3 + v * k / 5)) for (i, j, k) in cells]
                   for u in (1, 2) for v in (1, 2, 3, 4)])
    free = [c for c in cells if 0 in c]; det = [c for c in cells if 0 not in c]
    fi = [cells.index(c) for c in free]; di = [cells.index(c) for c in det]
    Cdi = np.linalg.inv(Ch[:, di]); Cf = Ch[:, fi]
    F = np.array(list(itertools.product((0, 1), repeat=len(free))), dtype=float)
    Hd = -(Cdi @ (Cf @ F.T)).T
    ok = np.all(np.abs(Hd.imag) < 1e-7, axis=1) & np.all((np.abs(Hd.real) < 1e-7) | (np.abs(Hd.real - 1) < 1e-7), axis=1)
    sols = []
    for idx in np.nonzero(ok)[0]:
        h = {c: int(F[idx, a]) for a, c in enumerate(free)}
        for a, c in enumerate(det):
            h[c] = int(round(Hd[idx, a].real))
        sols.append(frozenset(c for c in cells if h[c]))
    lines = []
    for d, p in enumerate((2, 3, 5)):
        for base in cells:
            if base[d] == 0:
                lines.append(frozenset(tuple(base[e] if e != d else t for e in range(3)) for t in range(p)))

    def decomposable(S):
        if not S:
            return True
        c = min(S)
        return any(L <= S and decomposable(S - L) for L in lines if c in L)
    nd = [S for S in sols if not decomposable(S)]
    print("T3: 0/1 h on Z2xZ3xZ5 with h^=0 at all full-support chars: %d; NOT disjoint unions of lines: %d;"
          " smallest such: size %s %s" % (len(sols), len(nd), len(min(nd, key=len)) if nd else None,
                                          sorted(min(nd, key=len)) if nd else None))


def t5(M):
    from pysat.solvers import Glucose4
    from pysat.card import CardEnc
    Bx = list(itertools.product(*[range(p) for p in PR]))
    allc = list(itertools.product(*[range(m) for m in M])); vid = {g: i + 1 for i, g in enumerate(allc)}
    for c in range(3):
        cl = []; top = len(allc)
        cover = {x: [] for x in allc}
        for g in allc:
            for b in Bx:
                cover[tuple((g[e] + b[e]) % M[e] for e in range(3))].append(vid[g])
        for vs in cover.values():
            enc = CardEnc.equals(lits=vs, bound=1, top_id=top); top = max(top, enc.nv); cl += enc.clauses
        cl.append([vid[(0, 0, 0)]])
        for g in allc:  # K_c-periodic
            g2 = tuple((g[e] + (PR[c] if e == c else 0)) % M[e] for e in range(3)); cl.append([-vid[g], vid[g2]])
        for a in range(3):
            if a != c:  # not S_a (0 in A forces the common residue to be 0)
                cl.append([vid[g] for g in allc if g[a] % PR[a] != 0])
        s = Glucose4(bootstrap_with=cl); r_ = s.solve()
        print("T5: K_%d-periodic tiling of Z4xZ9xZ25 with 0 in A in neither other S_a: %s"
              % (PR[c], "SAT (counterexample!)" if r_ else "UNSAT (claim holds here)"))


def main():
    M, N = setup(PR); rng = random.Random(7)
    nt = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    agree = [0, 0]; nS0 = 0
    for it in range(nt):
        A = random_tiling(M, PR, rng)
        assert is_tiling(A, M, PR)
        nS0 += sum(in_S(A, PR, c) for c in range(3)) == 0
        sets = [A]
        for _ in range(3):  # perturb one corner
            B = A[:]; j = rng.randrange(len(B)); B[j] = tuple(rng.randrange(m) for m in M); sets.append(B)
        for S in sets:
            if len(set(S)) != len(S):
                continue
            f = fourier_def(S, M); t = is_tiling(S, M, PR); h = block_hierarchy(S, PR)
            agree[f == t == h] += 1
            if not (f == t == h):
                print("T1/T2 DISAGREE", f, t, h, S)
    print("T1/T2: %d random tilings + perturbations: %d sets agree (Fourier = tiling = block hierarchy), %d disagree"
          % (nt, agree[1], agree[0]))
    print("       random tilings lying in no S_c: %d of %d" % (nS0, nt))
    t3()
    for pr in (PR, (3, 5, 13)):
        Mx, _ = setup(pr); A = mixed_tiling(pr)
        z = A[0]; A0 = [tuple((a[c] - z[c]) % Mx[c] for c in range(3)) for a in A]  # translate: 0 in A
        res = dict(tiling=is_tiling(A0, Mx, pr), size=len(A0), in_S=[in_S(A0, pr, c) for c in range(3)],
                   K_periodic=[K_periodic(A0, Mx, pr, c) for c in range(3)])
        if pr == PR:
            res["fourier_def"] = fourier_def(A0, Mx)
        print("T4: mixed tiling, primes %s: %s" % (pr, res))
    t5(M)


main()
