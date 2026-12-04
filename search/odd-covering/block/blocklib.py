"""Search-side library for the block / measure-valued product lemmas (see ARGUMENT.md).
Floats only; certificates are re-checked exactly by verify_block.py (independent code).

For L = prod q^e and a k-vector, per prime q:
  M_q(j) = (q-1)^-j (j<=k), (q-1)^-k q^-(j-k) (j>k);  F_q = sum_{j<=k} M_q(j);  T_q = sum_{j=0..e} M_q(j).
For a set X of primes (bitmask):
  s_X   = prod_{q in X} T_q - 1 - sum_{q in X} F_q          (pure-X mass bound, zeroed classes removed)
  base  = max(0, 1 - s_X)                                   (Lemma B0)
  G_X(a)= sum_{d | L_X, d>1} min(a, prod M_q(v_q(d)))       (cap function)
  nu(X) = max(base, max_{X = A u N} nu(A) nu(N) - G_A(nu(A)) G_N(nu(N)))   (Lemma PM)
L is excluded iff nu(all) > 0.
"""
import itertools, math
import numpy as np

def Mlist(q, e, k):
    return [((q - 1.0) ** -j if j <= k else (q - 1.0) ** -k * float(q) ** -(j - k)) for j in range(e + 1)]

def lemmaA(fac, ks):
    P = 1.0; S = 0.0
    for (q, e), k in zip(fac, ks):
        m = Mlist(q, e, k); P *= sum(m); S += sum(m[1:k + 1])
    return P - 1 - S

def nu_tree(fac, ks, want_tree=False):
    """Return (nu(full), tree) where tree is a nested description of the optimal decomposition."""
    w = len(fac)
    Ms = [np.array(Mlist(q, e, k)) for (q, e), k in zip(fac, ks)]
    T = [m.sum() for m in Ms]
    F = [m[1:k + 1].sum() for m, k in zip(Ms, ks)]
    full = (1 << w) - 1
    nu = [0.0] * (full + 1); G = [0.0] * (full + 1); how = [None] * (full + 1)
    divm = [None] * (full + 1)
    divm[0] = np.array([1.0])
    for X in range(1, full + 1):
        low = (X & -X).bit_length() - 1
        divm[X] = np.multiply.outer(divm[X & ~(1 << low)], Ms[low]).ravel()
        P = 1.0; S = 0.0
        for i in range(w):
            if X >> i & 1: P *= T[i]; S += F[i]
        best = 1 - (P - 1 - S); bh = 'B0'
        # splits A|N with A containing lowest bit of X
        rest = X & ~(1 << low)
        sub = rest
        while True:
            A = sub | (1 << low); N = X & ~A
            if N:
                v = nu[A] * nu[N] - G[A] * G[N]
                if v > best: best = v; bh = (A, N)
            if sub == 0: break
            sub = (sub - 1) & rest
        best = max(best, 0.0)
        nu[X] = best; how[X] = bh
        if best > 0:
            dm = divm[X][1:]
            G[X] = float(np.minimum(dm, best).sum())
        else:
            G[X] = float(divm[X][1:].sum())
    tree = None
    if want_tree:
        def mk(X):
            ps = [fac[i][0] for i in range(w) if X >> i & 1]
            if how[X] == 'B0' or nu[X] <= 0: return ps
            A, N = how[X]; return [mk(A), mk(N)]
        tree = mk(full)
    return nu[full], tree

def kvecs(fac):
    return itertools.product(*[range(e + 1) for _, e in fac])

def best_nu(fac, want_tree=True):
    bv = -1.0; bk = None
    for ks in kvecs(fac):
        v, _ = nu_tree(fac, ks)
        if v > bv: bv = v; bk = ks
    v, tree = nu_tree(fac, bk, want_tree=want_tree)
    return v, bk, tree

def flat_block_best(fac):
    """Flat r-block lemma (Lemma B), optimised over all set partitions and k: returns margin
    prod(1-min(1,s_b)) - cross (positive => excluded)."""
    w = len(fac); best = -9e9; arg = None
    parts = list(set_partitions(list(range(w))))
    for ks in kvecs(fac):
        Ms = [Mlist(q, e, k) for (q, e), k in zip(fac, ks)]
        T = [sum(m) for m in Ms]; F = [sum(m[1:k + 1]) for m, k in zip(Ms, ks)]
        for p in parts:
            Pb = [math.prod(T[i] for i in b) for b in p]
            sb = [Pb[j] - 1 - sum(F[i] for i in b) for j, b in enumerate(p)]
            cross = math.prod(Pb) - 1 - sum(x - 1 for x in Pb)
            marg = math.prod(1 - min(1, s) for s in sb) - cross
            if marg > best: best = marg; arg = (ks, p)
    return best, arg

def set_partitions(s):
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]

def nu_multi(fac, ks, want_tree=False):
    """Lemma PM with multiway splits: nu(X) = max(base, max over set partitions {X_1..X_r}, r>=2, of
    prod nu_b * (1 - [prod(1+g_b) - 1 - sum g_b])), g_b = G_b(nu_b)/nu_b."""
    w = len(fac)
    Ms = [np.array(Mlist(q, e, k)) for (q, e), k in zip(fac, ks)]
    T = [m.sum() for m in Ms]; F = [m[1:k + 1].sum() for m, k in zip(Ms, ks)]
    full = (1 << w) - 1
    nu = [0.0] * (full + 1); g = [0.0] * (full + 1); how = [None] * (full + 1)
    divm = [None] * (full + 1); divm[0] = np.array([1.0])
    def parts(X):  # set partitions of mask X into submasks (yield lists)
        if X == 0: yield []; return
        low = X & -X; rest = X & ~low; sub = rest
        while True:
            B = sub | low
            for p in parts(X & ~B): yield [B] + p
            if sub == 0: break
            sub = (sub - 1) & rest
    for X in range(1, full + 1):
        low = (X & -X).bit_length() - 1
        divm[X] = np.multiply.outer(divm[X & ~(1 << low)], Ms[low]).ravel()
        P = 1.0; S = 0.0
        for i in range(w):
            if X >> i & 1: P *= T[i]; S += F[i]
        best = 1 - (P - 1 - S); bh = 'B0'
        for p in parts(X):
            if len(p) < 2: continue
            if any(nu[b] <= 0 for b in p): continue
            pr = 1.0; pg = 1.0; sg = 0.0
            for b in p: pr *= nu[b]; pg *= 1 + g[b]; sg += g[b]
            v = pr * (1 - (pg - 1 - sg))
            if v > best: best = v; bh = p
        best = max(best, 0.0); nu[X] = best; how[X] = bh
        if best > 0: g[X] = float(np.minimum(divm[X][1:], best).sum()) / best
    tree = None
    if want_tree:
        def mk(X):
            ps = [fac[i][0] for i in range(w) if X >> i & 1]
            if how[X] == 'B0' or nu[X] <= 0: return ps
            return [mk(b) for b in how[X]]
        tree = mk(full)
    return nu[full], tree

def factor(n):
    f = []; p = 3
    while n > 1:
        if p * p > n: f.append((n, 1)); break
        e = 0
        while n % p == 0: n //= p; e += 1
        if e: f.append((p, e))
        p += 2
    return f

def theta_lists(q, e, th):
    """Generalised splitting rule: at level j the parent of a_{q^j} gives that child th_j/q of its mass and
    each sibling (1-th_j/q)/(q-1).  th_j=0 is the Lemma A zeroing, th_j=1 is uniform.  Returns
    (M, Z): M[j] caps every class mod q^j, Z[j] caps the pure class a_{q^j}."""
    M = [1.0]; Z = [1.0]
    for j in range(1, e + 1):
        t = th[j - 1]
        M.append(M[-1] * (1 - t / q) / (q - 1)); Z.append(M[j - 1] * t / q)
    return M, Z

def nu_general(MZ, raw_top=False):
    w = len(MZ)
    Ms = [np.array(m) for m, z in MZ]
    T = [m.sum() for m in Ms]
    F = [sum(m[j] - z[j] for j in range(1, len(m))) for m, z in MZ]
    full = (1 << w) - 1
    nu = [0.0] * (full + 1); G = [0.0] * (full + 1)
    divm = [None] * (full + 1); divm[0] = np.array([1.0])
    for X in range(1, full + 1):
        low = (X & -X).bit_length() - 1
        divm[X] = np.multiply.outer(divm[X & ~(1 << low)], Ms[low]).ravel()
        P = 1.0; S = 0.0
        for i in range(w):
            if X >> i & 1: P *= T[i]; S += F[i]
        best = 1 - (P - 1 - S)
        rest = X & ~(1 << low); sub = rest
        while True:
            A = sub | (1 << low); N = X & ~A
            if N:
                v = nu[A] * nu[N] - G[A] * G[N]
                if v > best: best = v
            if sub == 0: break
            sub = (sub - 1) & rest
        raw = best
        best = max(best, 0.0); nu[X] = best
        G[X] = float(np.minimum(divm[X][1:], best).sum()) if best > 0 else float(divm[X][1:].sum())
    return raw if raw_top else nu[full]
