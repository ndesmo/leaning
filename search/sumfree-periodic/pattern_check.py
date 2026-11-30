"""Check, for 6 <= d <= D, the explicit description (conjectured from data, d <= 60):
  z in S_{1,d-1,2d-1}  <=>  z in {1, d-1, 3d-2, 4d-1}, or z >= 2d-1 and
                            z mod (8d-3) in {2d-2, ..., 3d-3}.
The computed sequence is certified ultimately periodic by Lemma 7 (sumfree.certify), and the
description is compared with C exactly on [1, K + m] (beyond which both are m-periodic).
Also records (k, p, m) and whether (k, p, m) = (d+3, d, 8d-3)."""
import sys
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sumfree import analyse
D = int(sys.argv[1]) if len(sys.argv) > 1 else 200
bad = []
for d in range(6, D + 1):
    r = analyse((1, d - 1, 2 * d - 1))
    m, K, C = r["m"], r["K"], r["C"]
    M = 8 * d - 3
    desc = lambda z: z in (1, d - 1, 3 * d - 2, 4 * d - 1) or (z >= 2 * d - 1 and 2 * d - 2 <= z % M <= 3 * d - 3)
    ok = r["certified"] and m == M and (r["k"], r["p"]) == (d + 3, d) and \
        all(bool(C[z]) == desc(z) for z in range(1, K + m + 1)) and K == 4 * d - 1
    if not ok:
        bad.append(d)
print(f"d = 6..{D}: description and (k,p,m) = (d+3, d, 8d-3), K = 4d-1 hold, Lemma-7-certified; failures: {bad}")
