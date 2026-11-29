"""mycheck.py -- short (c_{x,y}) witness checker for pass 16 (own; independent of cpsat_c.py's model).
Recomputes psi on T = {1..n} by trial division from the prime values, then checks:
injectivity on T, and that each Z_r-fibre equals u + P (P = p^{x-1}Z x q^{y-1}Z) as a set.
Prints whether labels with nonzero p-part / q-part occur, among all of T and among non-large a.
Usage: python mycheck.py WITFILE"""
import sys
L0, L1 = open(sys.argv[1]).read().split("\n")[:2]
n, p, x, q, y, r, cap = map(int, L0.split())
psi = {int(t.split("=")[0]): tuple(map(int, t.split("=")[1].split(","))) for t in L1.split()}
M = (p ** x, q ** y, r)
pr = [a for a in range(2, n + 1) if all(a % d for d in range(2, a))]
assert sorted(psi) == pr
def ev(a):
    s, d = [0, 0, 0], 2
    while a > 1:
        if a % d == 0:
            a //= d; s = [s[j] + psi[d][j] for j in range(3)]
        else:
            d += 1
    return tuple(s[j] % M[j] for j in range(3))
val = {a: ev(a) for a in range(1, n + 1)}
assert len(set(val.values())) == n, "not injective"
P = {(i * p ** (x - 1) % M[0], j * q ** (y - 1) % M[1]) for i in range(M[0]) for j in range(M[1])}
assert len(P) == p * q
lab = {}
for k in range(r):
    fib = [val[a] for a in val if val[a][2] == k]
    u = fib[0]
    assert {((g[0] - u[0]) % M[0], (g[1] - u[1]) % M[1]) for g in fib} == P and len(fib) == p * q, f"fibre {k}"
for a, g in val.items():
    lab[a] = (g[0] % p ** (x - 1), g[1] % q ** (y - 1))
small = [a for a in val if not (a in psi and 2 * a > n)]
print("nonzero p-label/q-label in T:", any(lab[a][0] for a in val), any(lab[a][1] for a in val),
      " in non-large:", any(lab[a][0] for a in small), any(lab[a][1] for a in small))
print("MYCHECK PASSED")
