"""Count normal matrices over F_p (p an odd prime): A in M_n(F_p) with A A^T = A^T A.

Write A = S + K, S symmetric, K skew (p odd).  A is normal iff [S, K] = 0.  So
    N_n(p) = sum over skew K of p^(dim {S symmetric : [K, S] = 0}).
The script enumerates all p^(n(n-1)/2) skew K, computes the rank of S -> [K, S] modulo p in
batches, and prints N_n(p) with the histogram of commutant dimensions.

Run:  python normal.py <n> <p> [<p> ...]         e.g.  python normal.py 4 3 5 7
      python normal.py --brute <n> <p>           direct count over all p^(n^2) matrices (small cases)
"""
import itertools, sys
import numpy as np

def rank_mod_p(M, p):
    """ranks of a batch of matrices M (N, r, c) modulo the prime p."""
    M = M % p
    N, r, c = M.shape
    used = np.zeros((N, r), bool)
    inv = np.array([0] + [pow(a, p - 2, p) for a in range(1, p)])
    idx = np.arange(N)
    for j in range(c):
        cand = (M[:, :, j] != 0) & ~used
        has = cand.any(1)
        piv = cand.argmax(1)
        rows = M[idx, piv, :] * inv[M[idx, piv, j]][:, None] % p
        rows[~has] = 0
        f = M[:, :, j].copy()
        f[idx, piv] = 0
        f[~has] = 0
        M = (M - f[:, :, None] * rows[:, None, :]) % p
        used[idx[has], piv[has]] = True
    return used.sum(1)

def count(n, p, chunk=40000):
    sk = [(i, j) for i in range(n) for j in range(i + 1, n)]
    sy = [(i, j) for i in range(n) for j in range(i, n)]
    # T[a, b] = flattened [K_a, S_b] for basis elements
    T = np.zeros((len(sk), n * n, len(sy)), np.int64)
    for a, (i, j) in enumerate(sk):
        K = np.zeros((n, n), np.int64); K[i, j] = 1; K[j, i] = -1
        for b, (k, l) in enumerate(sy):
            S = np.zeros((n, n), np.int64); S[k, l] = 1; S[l, k] = 1
            T[a, :, b] = (K @ S - S @ K).ravel()
    hist = {}
    total = p ** len(sk)
    for start in range(0, total, chunk):
        ids = np.arange(start, min(total, start + chunk))
        coef = np.stack([(ids // p ** a) % p for a in range(len(sk))], 1)
        M = np.einsum('na,arc->nrc', coef, T)
        d = len(sy) - rank_mod_p(M, p)
        for v, m in zip(*np.unique(d, return_counts=True)):
            hist[int(v)] = hist.get(int(v), 0) + int(m)
    return sum(m * p ** d for d, m in hist.items()), hist

def brute(n, p):
    c = 0
    for t in itertools.product(range(p), repeat=n * n):
        A = np.array(t).reshape(n, n)
        if not ((A @ A.T - A.T @ A) % p).any(): c += 1
    return c

if __name__ == '__main__':
    if sys.argv[1] == '--brute':
        n, p = int(sys.argv[2]), int(sys.argv[3]); print(f'brute n={n} p={p}: {brute(n, p)}')
    else:
        n = int(sys.argv[1])
        for p in map(int, sys.argv[2:]):
            N, hist = count(n, p)
            print(f'n={n} p={p}: N={N}  commutant-dimension histogram {dict(sorted(hist.items()))}', flush=True)
