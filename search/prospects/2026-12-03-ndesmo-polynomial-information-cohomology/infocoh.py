"""Information cohomology (Baudot-Bennequin / Vigneaux) with homogeneous polynomial coefficients.

Structure: all joint variables X_I, I a subset of [n], of n variables with given cardinalities.
F(I) = homogeneous polynomials of degree alpha in the unnormalised law of X_I (one variable per
value of X_I).  X_J (J in I) acts by keeping the monomials whose points all agree on J, which is
f(P) -> sum_y f(P restricted to {X_J = y}), the Tsallis action P(y)^alpha f(P | y) written for
homogeneous f.  Normalised non-homogeneous bar cochains f[I1|...|Ik] in F(I1 u ... u Ik).
Ranks are computed modulo the prime P (a rank mod p is a lower bound for the rational rank, so the
printed dim H is an upper bound unless confirmed with a second prime).

Usage: python infocoh.py alpha kmax card1 card2 ...     e.g.  python infocoh.py 2 3 2 2
"""
import sys, itertools, os, random
import numpy as np
P = int(os.environ.get("PRIME", "32003"))

def run(alpha, kmax, cards, p=P):
    n = len(cards)
    subsets = [frozenset(s) for r in range(1, n + 1) for s in itertools.combinations(range(n), r)]
    pts = {I: list(itertools.product(*[range(cards[i]) for i in sorted(I)])) for I in subsets}
    mons = {I: list(itertools.combinations_with_replacement(range(len(pts[I])), alpha)) for I in subsets}
    def union(t):
        return frozenset().union(*t)
    def pull(J, I, m):  # monomial m of F(J) as a polynomial in F(I), J subset of I
        if J == I:
            return {m: 1}
        sI = sorted(I); pos = [sI.index(j) for j in sorted(J)]
        fibre = {}
        for a, x in enumerate(pts[I]):
            fibre.setdefault(tuple(x[q] for q in pos), []).append(a)
        idx = {y: b for b, y in enumerate(pts[J])}
        inv = {idx[y]: v for y, v in fibre.items()}
        out = {}
        for choice in itertools.product(*[inv[b] for b in m]):
            key = tuple(sorted(choice)); out[key] = out.get(key, 0) + 1
        return out
    def act(J, I, poly):  # X_J acting on F(I)
        sI = sorted(I); pos = [sI.index(j) for j in sorted(J)]
        def ok(m):
            return len({tuple(pts[I][a][q] for q in pos) for a in m}) == 1
        return {m: c for m, c in poly.items() if ok(m)}
    def basis(k):
        b = []
        for t in itertools.product(subsets, repeat=k):
            U = union(t) if k else None
            b += [(t, m) for m in mons[U]] if k else []
        return b
    # degree 0: one element of F(empty) = constants times (total mass)^alpha; handle as 1-dim
    B = {0: [((), ())]}
    for k in range(1, kmax + 2):
        B[k] = basis(k)
    # SUB=<count>: keep only that many random columns of the last differential.  A column
    # submatrix has rank <= the full rank, so the printed dim H^kmax is then an UPPER bound.
    sub = int(os.environ.get("SUB", "0"))
    if sub and len(B[kmax + 1]) > sub:
        random.seed(1); B[kmax + 1] = random.sample(B[kmax + 1], sub)
    class Idx(dict):
        def __missing__(self, key): return -1
    index = {k: Idx({e: i for i, e in enumerate(B[k])}) for k in B}
    ranks = {}; prev = None
    for k in range(0, kmax + 1):
        M = np.zeros((len(B[k]), len(B[k + 1]) + 1), dtype=np.int64)  # last column: dropped entries
        for r, (t, m) in enumerate(B[k]):
            if k == 0:
                # f = c * (sum p)^alpha ; (df)[J] = X_J.f - f
                for J in subsets:
                    full = {}
                    for ch in itertools.product(range(len(pts[J])), repeat=alpha):
                        key = tuple(sorted(ch)); full[key] = full.get(key, 0) + 1
                    a = act(J, J, full)
                    for mm, c in full.items():
                        M[r, index[1][((J,), mm)]] += a.get(mm, 0) - c
                continue
            U = union(t)
            for J in subsets:                      # first term  X_J . f[t]
                V = U | J
                for mm, c in act(J, V, pull(U, V, m)).items():
                    M[r, index[k + 1][((J,) + t, mm)]] += c
            for j in range(k):                     # middle terms: (.., A, B, ..) with A u B = t[j]
                for A in subsets:
                    for Bq in subsets:
                        if A | Bq == t[j]:
                            M[r, index[k + 1][(t[:j] + (A, Bq) + t[j + 1:], m)]] += (-1) ** (j + 1)
            for J in subsets:                      # last term
                V = U | J
                for mm, c in pull(U, V, m).items():
                    M[r, index[k + 1][(t + (J,), mm)]] += (-1) ** (k + 1) * c
        M = M[:, :-1]
        if prev is not None and not sub:
            assert not ((prev % p) @ (M % p) % p).any(), 'd d != 0'
        prev = M if M.size < 3e7 else None
        ranks[k] = rank_mod(M % p, p)
        print(f"  d{k}: {M.shape[0]} x {M.shape[1]}, rank {ranks[k]}", flush=True)
    dims = {}
    for k in range(0, kmax + 1):
        dims[k] = len(B[k]) - ranks[k] - (ranks[k - 1] if k else 0)
    return dims

def rank_mod(M, p):
    M = M.copy(); rk = 0; rows, cols = M.shape
    for c in range(cols):
        if rk == rows: break
        nz = np.nonzero(M[rk:, c])[0]
        if len(nz) == 0: continue
        i = rk + nz[0]
        if i != rk: M[[rk, i]] = M[[i, rk]]
        M[rk] = (M[rk] * pow(int(M[rk, c]), p - 2, p)) % p
        nzr = np.nonzero(M[:, c])[0]; nzr = nzr[nzr != rk]
        if len(nzr):
            M[nzr] = (M[nzr] - np.outer(M[nzr, c], M[rk])) % p
        rk += 1
    return rk

if __name__ == "__main__":
    alpha, kmax = int(sys.argv[1]), int(sys.argv[2]); cards = [int(x) for x in sys.argv[3:]]
    p = P
    print(f"alpha={alpha} cards={cards} prime={p}")
    d = run(alpha, kmax, cards, p)
    print("  dim H^k:", d)
