"""anatomy5 helpers for {0,1,2}^n, any small n: balls, holes, private counts, numba SA, and an exact
canonical form / automorphism count under the full isometry group S_3 wr S_n (order n! * 6^n), by brute force.
Words are ints 0..3^n-1, base 3, coordinate 0 least significant (same convention as anatomy/)."""
import itertools, numpy as np, numba as nb

def ballarr(N):
    W = 3 ** N
    B = np.zeros((W, 2 * N + 1), np.int32)
    for w in range(W):
        out = [w]
        for i in range(N):
            d = (w // 3 ** i) % 3
            for e in range(3):
                if e != d: out.append(w + (e - d) * 3 ** i)
        B[w] = out
    return B

def dig(w, N): return tuple((w // 3 ** i) % 3 for i in range(N))
def dist(a, b, N): return sum(x != y for x, y in zip(dig(a, N), dig(b, N)))
def counts(C, B):
    cnt = np.zeros(B.shape[0], np.int32)
    for c in C: cnt[B[c]] += 1
    return cnt
def holes(C, B):
    cnt = counts(C, B); return [int(w) for w in np.nonzero(cnt == 0)[0]]
def private(C, B):
    cnt = counts(C, B); return {c: int((cnt[B[c]] == 1).sum()) for c in C}

@nb.njit(cache=True)
def run(K, iters, T0, T1, seed, B, N):
    """SA (same moves/schedule as upper/sa.py, generalised to n): K distinct words minimising #holes; returns best state."""
    np.random.seed(seed)
    W = B.shape[0]; L = B.shape[1]
    cnt = np.zeros(W, np.int32); inC = np.zeros(W, np.bool_)
    code = np.zeros(K, np.int32)
    k = 0
    while k < K:
        w = np.random.randint(W)
        if not inC[w]:
            inC[w] = True; code[k] = w; k += 1
            for j in range(L): cnt[B[w, j]] += 1
    holes = 0
    for w in range(W):
        if cnt[w] == 0: holes += 1
    best = holes; bestcode = code.copy()
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        i = np.random.randint(K); old = code[i]
        if np.random.random() < 0.7:
            c = np.random.randint(N); p = 1
            for _ in range(c): p *= 3
            d = (old // p) % 3
            nd = (d + 1 + np.random.randint(2)) % 3
            new = old + (nd - d) * p
        else:
            new = np.random.randint(W)
        if inC[new]: continue
        delta = 0
        for j in range(L):
            x = B[old, j]; cnt[x] -= 1
            if cnt[x] == 0: delta += 1
        for j in range(L):
            x = B[new, j]
            if cnt[x] == 0: delta -= 1
            cnt[x] += 1
        if delta <= 0 or np.random.random() < np.exp(-delta / T):
            inC[old] = False; inC[new] = True; code[i] = new; holes += delta
            if holes < best:
                best = holes; bestcode = code.copy()
                if best == 0: break
        else:
            for j in range(L): cnt[B[new, j]] -= 1
            for j in range(L): cnt[B[old, j]] += 1
    return best, bestcode

# ---- canonical form under S_3 wr S_n --------------------------------------------------------------
SYM = np.array(list(itertools.permutations(range(3))), np.int64)  # 6 x 3

@nb.njit(cache=True)
def _canon(D, PERMS, SYM, N):
    """D: K x N digits. Returns (lexicographically least sorted image as int array, #automorphisms).
    The least image always contains word 0, so only group elements sending some codeword to 0 are tried
    (K * n! * 2^n of them); every automorphism-coset element is among them, so the count is exactly |Aut|."""
    K = D.shape[0]
    best = np.full(K, 1 << 40, np.int64); naut = 0
    img = np.zeros(K, np.int64)
    pw = np.ones(N, np.int64)
    for i in range(1, N): pw[i] = pw[i - 1] * 3
    TO0 = np.zeros((3, 2), np.int64)  # TO0[a] = the two symbol perms sending a to 0
    for a in range(3):
        j = 0
        for sp in range(6):
            if SYM[sp, a] == 0:
                TO0[a, j] = sp; j += 1
    sp = np.zeros(N, np.int64)
    for r0 in range(K):
        for pi in range(PERMS.shape[0]):
            for s in range(1 << N):
                for i in range(N):
                    sp[i] = TO0[D[r0, PERMS[pi, i]], (s >> i) & 1]
                for r in range(K):
                    v = 0
                    for i in range(N):
                        v += SYM[sp[i], D[r, PERMS[pi, i]]] * pw[i]
                    img[r] = v
                img.sort()
                cmp = 0
                for r in range(K):
                    if img[r] != best[r]:
                        cmp = -1 if img[r] < best[r] else 1
                        break
                if cmp < 0:
                    best[:] = img; naut = 1
                elif cmp == 0:
                    naut += 1
    return best, naut

def canon(C, N):
    """Canonical form (tuple) and |Aut(C)| (stabiliser in the full isometry group). Exact, brute force."""
    D = np.array([dig(c, N) for c in C], np.int64)
    PERMS = np.array(list(itertools.permutations(range(N))), np.int64)
    b, a = _canon(D, PERMS, SYM, N)
    return tuple(int(x) for x in b), int(a)

def groupsize(N):
    f = 1
    for i in range(2, N + 1): f *= i
    return f * 6 ** N
