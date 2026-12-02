"""Exact search: sequences k_0 = 0, k_1, k_2, ... in Z/m (a_n = exp(2 pi i k_n / m)) with
sum_{i=0}^{n} cos(2 pi (k_i - k_{n-i}) / m) = 0 for all n >= 1   (m = 12 or 24).
Arithmetic is exact: 2cos(2 pi j/24) is stored as integer coordinates in the basis
(1, sqrt2, sqrt3, sqrt6), which is linearly independent over Q.
Prints the number of valid prefixes at each depth, and the survivors at the final depth.
Usage: python mu12.py m depth"""
import sys
m, N = int(sys.argv[1]), int(sys.argv[2])
assert m in (12, 24)
# 4*cos(2 pi j/24) for j = 0..6 in basis (1, r2, r3, r6); cos15 = (r6+r2)/4, cos75 = (r6-r2)/4
base = {0: (4, 0, 0, 0), 1: (0, 1, 0, 1), 2: (0, 0, 2, 0), 3: (0, 2, 0, 0), 4: (2, 0, 0, 0), 5: (0, -1, 0, 1), 6: (0, 0, 0, 0)}
def c4(j):
    j %= 24
    if j > 12: j = 24 - j
    if j > 6: return tuple(-x for x in base[12 - j])
    return base[j]
step = 24 // m
C = [c4(j * step) for j in range(m)]
def add(p, q): return tuple(x + y for x, y in zip(p, q))
def ext(seq):
    n = len(seq)
    s = (0, 0, 0, 0)
    for i in range(1, n):
        s = add(s, C[(seq[i] - seq[n - i]) % m])
    # need 2*C[k] + s = 0
    return [k for k in range(m) if all(2 * x + y == 0 for x, y in zip(C[k], s))]
level = [(0,)]
for n in range(1, N + 1):
    level = [s + (k,) for s in level for k in ext(s)]
    print(n, len(level), flush=True)
    if not level: break
for s in level[:40]:
    print(" ".join(map(str, s)))
