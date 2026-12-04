"""Brute-force sanity check of Lemma B (flat blocks) and Lemma PM (measure-valued product capacity)
on Z/L for small odd L.  For each trial: pick k, pick the classes a_{q^j} (random, or a 'chain'
making the masses as large as possible), build the product measure mu exactly (integer weights),
pick the other classes a_d at random or greedily (each d in turn takes the class of largest
still-uncovered mu-mass), then check on every sub-product X of the prime powers:
  (1) actual uncovered mass u(X) >= nu(X) (the recursive bound of blocklib.nu_tree);
  (2) for every split X = A|N: u(X) >= u(A)u(N) - G_A(u(A)) G_N(u(N))  (core step with actual masses);
  (3) for every set partition of the primes: mu(union of pure-block classes) <= 1 - prod(1-min(1,s_b)).
Evidence only, not a proof.  Usage: python brute_check.py"""
import random, itertools
from fractions import Fraction
import numpy as np
from blocklib import Mlist, nu_tree, set_partitions, factor

def measure(q, e, k, fixed):
    w = {0: Fraction(1)}
    for j in range(1, e + 1):
        nw = {}
        for b, m in w.items():
            kids = [b + i * q ** (j - 1) for i in range(q)]
            if j <= k and fixed[j] in kids:
                for c in kids: nw[c] = Fraction(0) if c == fixed[j] else m / (q - 1)
            else:
                for c in kids: nw[c] = m / q
        w = nw
    return [w[r] for r in range(q ** e)]

def run(L, ks, trial, rng, mode):
    fac = factor(L); w = len(fac); x = np.arange(L)
    fixed = []
    for (q, e), k in zip(fac, ks):
        fx = {}
        for j in range(1, k + 1):
            if mode == 'chain':  # a_{q^j} a child of the heaviest node: residue 1+q+..+q^{j-2} (prev heavy) ; pick child 0-shift
                fx[j] = (fx[j - 1] + q ** (j - 2) if j > 1 else 0) % q ** j if j > 1 else 0
            else:
                fx[j] = rng.randrange(q ** j)
        fixed.append(fx)
    mus = [measure(q, e, k, fx) for (q, e), k, fx in zip(fac, ks, fixed)]
    mu = np.ones(L, dtype=object)
    for (q, e), m in zip(fac, mus):
        mu = mu * np.array(m, dtype=object)[x % q ** e]
    assert sum(mu) == 1
    divs = [d for d in range(2, L + 1) if L % d == 0]
    cls = {}
    for i, ((q, e), fx) in enumerate(zip(fac, fixed)):
        for j, a in fx.items(): cls[q ** j] = a
    covered = np.zeros(L, dtype=bool)
    order = sorted([d for d in divs if d not in cls], key=lambda d: -d if mode == 'rand' else d)
    if mode == 'rand':
        for d in order: cls[d] = rng.randrange(d)
    else:  # greedy, small moduli first
        for d in sorted(cls): covered |= (x % d == cls[d])
        for d in order:
            um = np.where(covered, 0, mu)
            best = max(range(d), key=lambda a: sum(um[x % d == a]))
            cls[d] = best; covered |= (x % d == best)
    def LX(X): return int(np.prod([fac[i][0] ** fac[i][1] for i in range(w) if X >> i & 1])) if X else 1
    def unc(X):
        n = LX(X); c = np.zeros(L, dtype=bool)
        for d in divs:
            if n % d == 0: c |= (x % d == cls[d])
        return sum(mu[~c]), c
    # nu bounds (float) from the search library
    import blocklib
    full = (1 << w) - 1
    nus = {}
    for X in range(1, full + 1):
        sub = [fac[i] for i in range(w) if X >> i & 1]; sk = [ks[i] for i in range(w) if X >> i & 1]
        nus[X] = blocklib.nu_tree(sub, sk)[0]
    u = {X: unc(X)[0] for X in range(1, full + 1)}
    for X in range(1, full + 1):
        assert float(u[X]) >= nus[X] - 1e-12, ("nu", L, ks, X, u[X], nus[X])
    # core step with actual masses
    Mq = [[Fraction(1, (q - 1) ** j) if j <= k else Fraction(1, (q - 1) ** k * q ** (j - k)) for j in range(e + 1)]
          for (q, e), k in zip(fac, ks)]
    def Gcap(A, a):
        tot = Fraction(0)
        idx = [i for i in range(w) if A >> i & 1]
        for js in itertools.product(*[range(fac[i][1] + 1) for i in idx]):
            if all(j == 0 for j in js): continue
            m = Fraction(1)
            for i, j in zip(idx, js): m *= Mq[i][j]
            tot += min(a, m)
        return tot
    checks = 0
    for X in range(1, full + 1):
        low = X & -X; rest = X & ~low; sub = rest
        while True:
            A = sub | low; N = X & ~A
            if N:
                assert u[X] >= u[A] * u[N] - Gcap(A, u[A]) * Gcap(N, u[N]), ("core", L, X, A)
                checks += 1
            if sub == 0: break
            sub = (sub - 1) & rest
    # flat block lemma
    T = [sum(m) for m in Mq]; F = [sum(m[1:k + 1]) for m, k in zip(Mq, ks)]
    for p in set_partitions(list(range(w))):
        c = np.zeros(L, dtype=bool)
        for b in p:
            Xb = sum(1 << i for i in b); c |= unc(Xb)[1]
        lhs = sum(mu[c])
        rhs = 1
        for b in p:
            s = np.prod([T[i] for i in b]) - 1 - sum(F[i] for i in b); rhs *= 1 - min(1, s)
        assert lhs <= 1 - rhs, ("flat", L, p, lhs, 1 - rhs)
        checks += 1
    return u[full], nus[full], checks

rng = random.Random(7)
for L, klist in [(945, [(1, 0, 0), (2, 1, 1), (3, 1, 1), (3, 1, 0)]),
                 (1575, [(2, 2, 1), (1, 1, 1), (2, 1, 0)]),
                 (3465, [(2, 1, 1, 1), (1, 1, 0, 0), (2, 1, 1, 0)]),
                 (2835, [(4, 1, 1), (2, 1, 1)]), (4725, [(3, 2, 1), (2, 1, 0)]), (10395, [(3, 1, 1, 1), (2, 1, 0, 1)])]:
    tot = 0; worst = None
    for ks in klist:
        for trial, mode in enumerate(['chain', 'greedy', 'rand', 'rand', 'greedy', 'rand', 'greedy', 'rand']):
            uf, nf, c = run(L, ks, trial, rng, mode); tot += c
            gap = float(uf) - nf
            worst = gap if worst is None else min(worst, gap)
    print(L, "k-vectors", klist, "inequalities checked", tot, "min (u - nu) at top", round(worst, 5), "OK", flush=True)
