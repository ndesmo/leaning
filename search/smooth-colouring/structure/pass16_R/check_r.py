"""check_r.py -- independent checker for a case-R witness (pass 16). Shares no code with rsearch.rs.

Input file: line 1 "n p q r"; then tokens "l=a,b,c" (psi(l) in Z_{p^2} x Z_{q^2} x Z_r) for every
prime l <= n (other tokens ignored).  Checks from the definitions in SPEC.md:
 (1) psi injective on T = {1..n}, and each Z_r-fibre projected to H = Z_{p^2} x Z_{q^2} equals, as a
     set, a translate u + C_s or u + D_t (explicit construction of the candidate shape from the fibre,
     then set equality);
 (2) the tiling A (+) B = G, B = {0..p-1} x {0..q-1} x {0}: all |A||B| sums distinct, |A||B| = |G|;
 (3) the colouring itself up to X (default 5000): primes > n get pseudo-random values, colour(m) =
     unique a in T with psi(m) + psi(a) in B, and a, 2a, ..., na get distinct colours for a <= X/n.
Reports the type of each fibre: P (P-coset), C (C-shape, not P), D (D-shape, not P).
Usage: python check_r.py WITFILE [X] [--notiling-colouring]
"""
import sys, random
from sympy import factorint, primerange

lines = open(sys.argv[1]).read().split("\n")
n, p, q, r = map(int, lines[0].split()[:4])
X = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 5000
MP, MQ = p * p, q * q
psi = {}
for line in lines[1:]:
    for tok in line.split():
        if "=" in tok:
            l, v = tok.split("=")
            if l.isdigit() and "," in v:
                psi[int(l)] = tuple(int(t) for t in v.split(","))
assert set(psi) == set(primerange(2, n + 1)), "witness must give every prime <= n"


def ev(m):
    s = [0, 0, 0]
    for l, e in factorint(m).items():
        for i in range(3):
            s[i] += e * psi[l][i]
    return (s[0] % MP, s[1] % MQ, s[2] % r)


def is_C(F):
    # u + C_s: choose u = some point; rows are q-coords u_q + q j; row j must be {u_p + s_j + p i}
    u = F[0]
    target = set()
    for j in range(q):
        row = [a for (a, b) in F if b == (u[1] + q * j) % MQ]
        if not row:
            return False
        s = row[0]
        target |= {((s + p * i) % MP, (u[1] + q * j) % MQ) for i in range(p)}
    return target == set(F)


def is_D(F):
    u = F[0]
    target = set()
    for i in range(p):
        col = [b for (a, b) in F if a == (u[0] + p * i) % MP]
        if not col:
            return False
        t = col[0]
        target |= {((u[0] + p * i) % MP, (t + q * j) % MQ) for j in range(q)}
    return target == set(F)


A = {a: ev(a) for a in range(1, n + 1)}
assert len(set(A.values())) == n, "not injective on T"
types = []
for k in range(r):
    F = [(v[0], v[1]) for v in A.values() if v[2] == k]
    assert len(F) == p * q, f"fibre {k} has size {len(F)}"
    c, d = is_C(F), is_D(F)
    assert c or d, f"fibre {k} is neither a C- nor a D-shape: {sorted(F)}"
    types.append("P" if (c and d) else ("C" if c else "D"))
print("(1) injective, every fibre a C/D shape; types:", "".join(types))
if "--notiling-colouring" in sys.argv:
    print("CHECK PASSED (shape only)")
    sys.exit(0)
B = [(i, j, 0) for i in range(p) for j in range(q)]
sums = {((a[0] + b[0]) % MP, (a[1] + b[1]) % MQ, (a[2] + b[2]) % r) for a in A.values() for b in B}
assert len(sums) == n * len(B) == MP * MQ * r, "not a tiling"
print("(2) tiling A+B=G OK, |B| =", len(B))
rng = random.Random(12345)
for l in primerange(n + 1, X + 1):
    psi[l] = (rng.randrange(MP), rng.randrange(MQ), rng.randrange(r))
Bset = set(B)
colour = {}
for m in range(1, X + 1):
    g = ev(m)
    cands = [a for a, v in A.items() if ((g[0] + v[0]) % MP, (g[1] + v[1]) % MQ, (g[2] + v[2]) % r) in Bset]
    assert len(cands) == 1, f"colour of {m} not unique: {cands}"
    colour[m] = cands[0]
for a in range(1, X // n + 1):
    cs = [colour[a * i] for i in range(1, n + 1)]
    assert len(set(cs)) == n, f"a={a}: colours not distinct"
print(f"(3) colouring OK for a <= {X // n} (all x <= {X} coloured)")
print("CHECK PASSED")
