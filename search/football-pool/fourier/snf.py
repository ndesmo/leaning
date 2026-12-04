"""Local Smith normal form of B over Z/p^k (p-part of the elementary divisors), by elimination.
Independent of the character argument: plain integer row/column operations mod p^k."""
import numpy as np, sys
from collections import Counter
from common6 import Bmat, Q

def val(a, p, k):
    a = np.asarray(a) % p**k
    v = np.full(a.shape, k)
    m = a.copy(); cur = np.zeros(a.shape, bool)
    for j in range(k):
        nz = (m % p != 0) & (v == k)
        v[nz] = j
        m = m // p
    return v

def local_snf(A, p, k):
    mod = p**k
    A = A.copy() % mod
    n = A.shape[0]
    divs = []
    for t in range(n):
        sub = A[t:, t:]
        V = val(sub, p, k)
        i, j = np.unravel_index(np.argmin(V), V.shape)
        vmin = int(V[i, j]); i = int(i); j = int(j)
        if vmin == k:
            divs += [k] * (n - t); break
        i += t; j += t
        A[[t, i]] = A[[i, t]]; A[:, [t, j]] = A[:, [j, t]]
        piv = int(A[t, t]); u = piv // p**vmin
        uinv = pow(u, -1, mod)
        # eliminate column below: rows r -= (A[r,t]/p^v * uinv) * row t
        col = A[t+1:, t] // p**vmin  # exact since valuation >= vmin
        A[t+1:, t:] = (A[t+1:, t:] - np.outer(col * uinv % mod, A[t, t:])) % mod
        row = A[t, t+1:] // p**vmin
        A[t:, t+1:] = (A[t:, t+1:] - np.outer(A[t:, t], row * uinv % mod)) % mod
        divs.append(int(vmin))
    return Counter(divs)

if __name__ == "__main__":
    B = Bmat()
    for p, k in [(2, 4), (5, 3), (7, 3), (13, 3), (3, 3), (11, 2)]:
        c = local_snf(B, p, k)
        print(p, "exponent multiplicities (v_p of elementary divisor -> count):", dict(sorted(c.items())))
