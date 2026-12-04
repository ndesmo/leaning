"""Exhaustive search for GF(4)-linear graph states AME(8,4).

A GF(4) graph state on 8 ququarts with symmetric adjacency Gamma (zero diagonal) is AME iff
every 4|4 off-diagonal block Gamma[A, A^c] is invertible over GF(4).

Normalisation (each step maps AME graphs to AME graphs, so it loses no solution class):
 - Row 0 has at most 3 zeros (the block with A = {0} u 3 vertices of the zero set needs row 0
   nonzero on the other 4 columns); permute so its zeros are at columns 8-z..7.
 - Scale vertices j (Gamma -> D Gamma D) so Gamma[0,j] = 1 for the nonzero entries.
 - The remaining scaling (d_j = d_0^{-1} on the nonzero part) multiplies every Gamma[i,j],
   i,j>=1 with both Gamma[0,i],Gamma[0,j] nonzero, by d_0^{-2}; it is not used (no loss).
Pruning: with known vertices K = {0..k}, every split K = A' u B' with |A'|,|B'| <= 4 must have
rank Gamma[A',B'] >= |K| - 4 (a 4x4 invertible matrix has every r x c submatrix of rank
>= r + c - 4).

Usage: python gf4_graph_search.py   (prints solution count per zero pattern; writes found
matrices to bulk/gf4_solutions.txt)
"""
import os, sys, time
import numpy as np
from numba import njit, prange

MUL = np.array([[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]], dtype=np.int64)
INV = np.array([0, 1, 3, 2], dtype=np.int64)


@njit(cache=True)
def rank_sub(G, rows, nr, cols, nc):
    M = np.zeros((4, 4), dtype=np.int64)
    for a in range(nr):
        for b in range(nc):
            M[a, b] = G[rows[a], cols[b]]
    r = 0
    for c in range(nc):
        piv = -1
        for a in range(r, nr):
            if M[a, c] != 0:
                piv = a
                break
        if piv < 0:
            continue
        for b in range(nc):
            t = M[r, b]; M[r, b] = M[piv, b]; M[piv, b] = t
        iv = INV[M[r, c]]
        for b in range(nc):
            M[r, b] = MUL[M[r, b], iv]
        for a in range(nr):
            if a != r and M[a, c] != 0:
                f = M[a, c]
                for b in range(nc):
                    M[a, b] ^= MUL[f, M[r, b]]
        r += 1
    return r


@njit(cache=True)
def ok_prefix(G, k):
    """Check all splits of K={0..k} with parts <= 4 have rank >= |K|-4. Vertex k is new, so
    only splits are checked (all; cheap enough)."""
    n = k + 1
    need = n - 4
    if need <= 0:
        return True
    rows = np.zeros(4, dtype=np.int64); cols = np.zeros(4, dtype=np.int64)
    for mask in range(1 << n):
        if mask & 1 == 0:
            continue  # put vertex 0 in A' (block rank symmetric under transpose)
        na = 0; nb = 0
        for v in range(n):
            if (mask >> v) & 1:
                na += 1
            else:
                nb += 1
        if na > 4 or nb > 4:
            continue
        ia = 0; ib = 0
        for v in range(n):
            if (mask >> v) & 1:
                rows[ia] = v; ia += 1
            else:
                cols[ib] = v; ib += 1
        if na <= nb:
            if rank_sub(G, rows, na, cols, nb) < need:
                return False
        else:
            if rank_sub(G, cols, nb, rows, na) < need:
                return False
    return True


@njit(cache=True)
def dfs(G, k, out, nout):
    # assign column k entries G[i,k], 1 <= i < k
    m = k - 1
    total = 1
    for _ in range(m):
        total *= 4
    cnt = 0
    for code in range(total):
        c = code
        for i in range(1, k):
            G[i, k] = c & 3; G[k, i] = c & 3; c >>= 2
        if ok_prefix(G, k):
            if k == 7:
                if nout[0] < out.shape[0]:
                    out[nout[0]] = G.copy()
                nout[0] += 1
                cnt += 1
            else:
                cnt += dfs(G, k + 1, out, nout)
    for i in range(1, k):
        G[i, k] = 0; G[k, i] = 0
    return cnt


@njit(parallel=True, cache=True)
def run(z):
    # parallelise over (G[1,2], G[1,3], G[2,3], G[1,4], G[2,4], G[3,4]) = 4^6 seeds
    nseed = 4 ** 6
    counts = np.zeros(nseed, dtype=np.int64)
    outs = np.zeros((nseed, 4, 8, 8), dtype=np.int64)
    for s in prange(nseed):
        G = np.zeros((8, 8), dtype=np.int64)
        for j in range(1, 8):
            G[0, j] = 1 if j < 8 - z else 0
            G[j, 0] = G[0, j]
        c = s
        for (i, j) in ((1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4)):
            G[i, j] = c & 3; G[j, i] = c & 3; c >>= 2
        good = ok_prefix(G, 2) and ok_prefix(G, 3) and ok_prefix(G, 4)
        if good:
            nout = np.zeros(1, dtype=np.int64)
            counts[s] = dfs(G, 5, outs[s], nout)
    return counts, outs


if __name__ == "__main__":
    os.makedirs("bulk", exist_ok=True)
    zs = [int(a) for a in sys.argv[1:]] or [0, 1, 2, 3]
    with open("bulk/gf4_solutions.txt", "a") as f:
        for z in zs:
            t = time.time()
            counts, outs = run(z)
            tot = int(counts.sum())
            print(f"zeros in row 0: {z}  solutions: {tot}  time {time.time()-t:.1f}s", flush=True)
            for s in np.nonzero(counts)[0]:
                for q in range(min(4, counts[s])):
                    f.write(f"z={z} " + " ".join(map(str, outs[s, q].ravel())) + "\n")
