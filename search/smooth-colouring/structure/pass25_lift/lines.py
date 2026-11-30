#!/usr/bin/env python3
"""lines.py -- pass25 checks for LIFT.md (independent of j3dfs).

Usage:  python lines.py WIT [WIT ...]     check witnesses (format of ../pass24_j222/check_j3.py)
        python lines.py --random K        K random brick tilings (by random greedy + backtrack) of
                                          Z_{p^2} x Z_{q^2} x Z_{r^2}, (p,q,r) = (2,3,5), + mixed_tiling

Checks (LIFT.md):
 L1 packing form: A (+) Q = G  <=>  |A| = pqr and psi(a) - psi(b) notin Delta for a != b.
 L2 line residues: for every line in direction c, all corners of bricks meeting it agree mod p_c
    (functions s(y,z) in Z_p, u(x,z) in Z_q, t(x,y) in Z_r are well defined).
 L3 wall rules R1..R6 (LIFT.md sec. 2).
 Also prints which coordinates are lifts (S_c: all corners = 0 mod p_c).
"""
import sys, random, itertools

def factor(x):
    f = {}; d = 2
    while d * d <= x:
        while x % d == 0: f[d] = f.get(d, 0) + 1; x //= d
        d += 1
    if x > 1: f[x] = f.get(x, 0) + 1
    return f

def load(fn):
    L = open(fn).read().split("\n")
    n, p, ea, q, eb, r, ec = list(map(int, L[0].split()))[:7]
    assert (ea, eb, ec) == (2, 2, 2)
    val = {}
    for tok in L[1].split():
        l, g = tok.split("="); val[int(l)] = tuple(int(t) for t in g.split(","))
    M = (p * p, q * q, r * r)
    def psi(x):
        s = [0, 0, 0]
        for l, e in factor(x).items():
            for c in range(3): s[c] = (s[c] + e * val[l][c]) % M[c]
        return tuple(s)
    return (p, q, r), [psi(m) for m in range(1, n + 1)]

def centred(v, m):
    v %= m
    return v - m if v > m // 2 else v

def check(pr, A, label):
    p, q, r = pr; M = (p * p, q * q, r * r); P = pr
    ok = True
    # L1 both directions: tiling by cell cover vs packing
    cov = {}
    for a in A:
        for d in itertools.product(range(p), range(q), range(r)):
            c = tuple((a[i] + d[i]) % M[i] for i in range(3)); cov[c] = cov.get(c, 0) + 1
    tiling = len(cov) == M[0] * M[1] * M[2] and all(v == 1 for v in cov.values())
    pack = len(A) == p * q * r and all(any(abs(centred(a[i] - b[i], M[i])) >= P[i] for i in range(3))
                                       for a, b in itertools.combinations(A, 2))
    if tiling != pack: print(label, "L1 FAIL"); ok = False
    if not tiling: print(label, "not a tiling"); return False
    # owner of each cell
    own = {}
    for a in A:
        for d in itertools.product(range(p), range(q), range(r)):
            own[tuple((a[i] + d[i]) % M[i] for i in range(3))] = a
    # L2: residue functions; line in direction c is indexed by the other two coordinates
    res = [dict(), dict(), dict()]
    for c in range(3):
        o = [i for i in range(3) if i != c]
        for k1 in range(M[o[0]]):
            for k2 in range(M[o[1]]):
                vals = set()
                for z in range(M[c]):
                    cell = [0, 0, 0]; cell[o[0]] = k1; cell[o[1]] = k2; cell[c] = z
                    vals.add(own[tuple(cell)][c] % P[c])
                if len(vals) != 1: print(label, "L2 FAIL", c, k1, k2, vals); ok = False
                res[c][(k1, k2)] = vals.pop()
    # L3: wall rules.  For direction c (function res[c] on the other two coords o0<o1):
    # a change of res[c] when coordinate o_j steps from k to k+1 forces res[o_j] to be constant
    # = k+1 mod P[o_j] on the whole line-family obtained by fixing the remaining coordinate.
    nrules = 0
    for c in range(3):
        o = [i for i in range(3) if i != c]
        for (k1, k2), v in res[c].items():
            for j in range(2):
                kk = [k1, k2]; kk[j] = (kk[j] + 1) % M[o[j]]
                if res[c][tuple(kk)] == v: continue
                step = o[j]; fixed = o[1 - j]; fixedval = (k2 if j == 0 else k1)
                # res[step] is indexed by the two coords != step, i.e. (c, fixed) in increasing order
                oo = [i for i in range(3) if i != step]
                want = ((k1, k2)[j] + 1) % P[step]
                for w in range(M[c]):
                    key = [0, 0, 0]; key[c] = w; key[fixed] = fixedval
                    kkey = tuple(key[i] for i in oo)
                    nrules += 1
                    if res[step][kkey] != want: print(label, "L3 FAIL", c, j, k1, k2); ok = False; break
    # L4: ch(c,d) = res[c] changes along direction d.  If all res nonconstant, the set of true
    # ch(c,d) is a nonempty union of the two cyclic orientations
    # O1 = {(2,0),(0,1),(1,2)} and O2 = {(2,1),(1,0),(0,2)}.
    ch = set()
    for c in range(3):
        o = [i for i in range(3) if i != c]
        for (k1, k2), v in res[c].items():
            for j in range(2):
                kk = [k1, k2]; kk[j] = (kk[j] + 1) % M[o[j]]
                if res[c][tuple(kk)] != v: ch.add((c, o[j]))
    O1 = {(2, 0), (0, 1), (1, 2)}; O2 = {(2, 1), (1, 0), (0, 2)}
    allnc = all(len(set(res[c].values())) > 1 for c in range(3))
    if allnc and not (ch in (O1, O2, O1 | O2)): print(label, "L4 FAIL", sorted(ch)); ok = False
    print(f"   changes ch(c,d) = {sorted(ch)}  (O1 subset: {O1 <= ch}, O2 subset: {O2 <= ch})")
    # L5: overlap graph Gamma_c on corners: a ~ b iff their projections along c overlap
    # (|a_d - b_d| < p_d centred, both d != c).  a_c mod p_c is constant on components, and
    # every component has size divisible by p_c.
    comps = []
    for c in range(3):
        o = [i for i in range(3) if i != c]
        idx = list(range(len(A))); par = idx[:]
        def f(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        for i in range(len(A)):
            for j in range(i + 1, len(A)):
                if all(abs(centred(A[i][d] - A[j][d], M[d])) < P[d] for d in o): par[f(i)] = f(j)
        cl = {}
        for i in idx: cl.setdefault(f(i), []).append(i)
        for comp in cl.values():
            if len({A[i][c] % P[c] for i in comp}) != 1 or len(comp) % P[c]: print(label, "L5 FAIL", c); ok = False
        comps.append(sorted(len(v) for v in cl.values()))
    print(f"   overlap-graph component sizes per c: {comps}")
    lift = [all(a[c] % P[c] == 0 for a in A) for c in range(3)]
    nonconst = [len(set(res[c].values())) > 1 for c in range(3)]
    print(f"{label}: tiling ok, L1 ok={ok}, L2/L3 instances {nrules}, lift S_c={lift}, residue fn nonconstant={nonconst}")
    return ok

def random_tiling(pr, rng):
    p, q, r = pr; M = (p * p, q * q, r * r)
    cells = [(x, y, z) for x in range(M[0]) for y in range(M[1]) for z in range(M[2])]
    filled = set(); A = []
    def fits(a):
        return all(((a[0] + i) % M[0], (a[1] + j) % M[1], (a[2] + k) % M[2]) not in filled
                   for i in range(p) for j in range(q) for k in range(r))
    def rec():
        for c in cells:
            if c not in filled: break
        else: return True
        offs = list(itertools.product(range(p), range(q), range(r))); rng.shuffle(offs)
        for d in offs:
            a = tuple((c[i] - d[i]) % M[i] for i in range(3))
            if fits(a):
                bl = [((a[0] + i) % M[0], (a[1] + j) % M[1], (a[2] + k) % M[2]) for i in range(p) for j in range(q) for k in range(r)]
                filled.update(bl); A.append(a)
                if rec(): return True
                A.pop(); filled.difference_update(bl)
        return False
    sys.setrecursionlimit(10000)
    assert rec()
    a0 = A[0]
    return [tuple((a[i] - a0[i]) % M[i] for i in range(3)) for a in A]

if __name__ == "__main__":
    if sys.argv[1] == "--random":
        src = open("../pass24_j222/structure_test.py").read()
        i = src.index("def mixed_tiling"); j = src.index("\ndef ", i + 1)
        exec(src[i:j], globals())
        for pr in [(2, 3, 5), (3, 5, 13)]:
            A = mixed_tiling(pr); a0 = A[0]
            A = [tuple((a[i] - a0[i]) % (pr[i] ** 2) for i in range(3)) for a in A]
            check(pr, A, f"mixed{pr}")
        rng = random.Random(1)
        for k in range(int(sys.argv[2])):
            check((2, 3, 5), random_tiling((2, 3, 5), rng), f"random{k}")
    else:
        for fn in sys.argv[1:]:
            pr, A = load(fn); check(pr, A, fn)
