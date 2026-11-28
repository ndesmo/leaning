"""brute_r.py -- naive independent count for the case-R system (pass 16 count control).

Written from SPEC.md §2 directly; shares no code with rsearch.rs.  Counts maps psi: primes <= n -> G =
Z_{p^2} x Z_{q^2} x Z_r (ALL primes enumerated, large ones included) such that psi (extended to T =
{1..n} through the factorisation) is injective on T and every Z_r-fibre, projected to H, is one of the
explicitly listed sets "translate of C_s" or "translate of D_t".
Pruning: injectivity, and every partial fibre must be a subset of at least one listed shape (tested
by set inclusion against the explicit list).  Optional filters: onlyC / onlyD (every fibre must be a C
(resp. D) shape).
Usage: python brute_r.py n p q r [onlyC|onlyD] [fix2=a,b,c]   (fix2: psi(2) forced, for shorter controls)
"""
import sys
from itertools import product
from sympy import factorint, primerange

n, p, q, r = map(int, sys.argv[1:5])
rest = sys.argv[5:]
mode = next((a for a in rest if a in ("onlyC", "onlyD")), "")
fix2 = next((tuple(map(int, a[5:].split(","))) for a in rest if a.startswith("fix2=")), None)
MP, MQ = p * p, q * q
H = list(product(range(MP), range(MQ)))


def tr(S, u):
    return frozenset(((a + u[0]) % MP, (b + u[1]) % MQ) for a, b in S)


shapes = set()
if mode != "onlyD":
    for s in product(range(MP), repeat=q):
        C = [((p * i + s[j]) % MP, q * j) for i in range(p) for j in range(q)]
        for u in H:
            shapes.add(tr(C, u))
if mode != "onlyC":
    for t in product(range(MQ), repeat=p):
        D = [(p * i, (q * j + t[i]) % MQ) for i in range(p) for j in range(q)]
        for u in H:
            shapes.add(tr(D, u))
shapes = [S for S in shapes if len(S) == p * q]
by_pt = {h: [S for S in shapes if h in S] for h in H}
print(f"# {len(shapes)} shapes", file=sys.stderr)

primes = list(primerange(2, n + 1))
fac = {a: factorint(a) for a in range(1, n + 1)}
by_last = {l: [a for a in range(2, n + 1) if max(fac[a]) == l] for l in primes}
G = list(product(range(MP), range(MQ), range(r)))
psi = {}
used = set([(0, 0, 0)])
fib = {k: [] for k in range(r)}
fib[0].append((0, 0))
cand = {k: None for k in range(r)}   # list of shapes still containing the fibre (None = unconstrained)
count = 0


def value(a):
    s = [0, 0, 0]
    for l, e in fac[a].items():
        for i in range(3):
            s[i] += e * psi[l][i]
    return (s[0] % MP, s[1] % MQ, s[2] % r)


def rec(i):
    global count
    if i == len(primes):
        if all(len(fib[k]) == p * q and any(frozenset(fib[k]) == S for S in by_pt[fib[k][0]]) for k in range(r)):
            count += 1
        return
    l = primes[i]
    for g in (G if (l != 2 or fix2 is None) else [fix2]):
        psi[l] = g
        added = []
        ok = True
        for a in by_last[l]:
            v = value(a)
            h = (v[0], v[1])
            if v in used:
                ok = False; break
            k = v[2]
            pts = fib[k] + [h]
            if not any(all(x in S for x in pts) for S in by_pt[h]):
                ok = False; break
            used.add(v); fib[k].append(h); added.append(v)
        if ok:
            rec(i + 1)
        for v in reversed(added):
            used.discard(v); fib[v[2]].pop()
    del psi[l]


rec(0)
print(f"BRUTE_R n={n} p={p} q={q} r={r} mode={mode or 'CD'} fix2={fix2} count={count}")
