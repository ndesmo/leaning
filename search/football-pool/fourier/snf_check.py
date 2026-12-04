"""Independent check of the elementary divisors of B (expected from characters: Z^729/BZ^729 =
(Z/2)^204 + (Z/4)^160 + (Z/5)^76 + (Z/7)^60 + Z/13).
(i) log|det B| vs the character product; (ii) p-adic elementary divisor counts by elimination over Z/p^k."""
import numpy as np, sys
from math import comb, log
from collections import Counter
from common6 import Bmat
B = Bmat()
s, ld = np.linalg.slogdet(B.astype(float))
pred = sum(comb(6, w) * 2 ** w * log(abs(13 - 3 * w)) for w in range(7))
print("log|det| numeric", ld, "predicted", pred, "sign", s)
def local(A, p, k):
    mod = p ** k; A = A.copy() % mod; n = A.shape[0]; out = []
    for t in range(n):
        S = A[t:, t:]; found = None
        for v in range(k):
            nz = np.argwhere((S % p ** (v + 1)) != 0)
            if len(nz): found = (v, nz[0]); break
        if found is None: out += [k] * (n - t); break
        v, (i, j) = found; i += t; j += t
        A[[t, i]] = A[[i, t]]; A[:, [t, j]] = A[:, [j, t]]
        u = int(A[t, t]) // p ** v; ui = pow(u, -1, mod)
        col = (A[t + 1:, t] // p ** v) * ui % mod
        A[t + 1:, t:] = (A[t + 1:, t:] - np.outer(col, A[t, t:])) % mod
        row = (A[t, t + 1:] // p ** v) * ui % mod
        A[t:, t + 1:] = (A[t:, t + 1:] - np.outer(A[t:, t], row)) % mod
        out.append(v)
    return Counter(out)
for p, k in [(13, 2), (7, 2), (5, 2), (2, 3), (11, 1), (3, 1)]:
    print(p, "v_p(d_i) counts:", dict(sorted(local(B, p, k).items())), flush=True)
