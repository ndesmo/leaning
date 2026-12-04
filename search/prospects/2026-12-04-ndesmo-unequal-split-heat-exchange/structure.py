"""Structure of Q(h, c) for the grid protocol (see split.py), in exact rational arithmetic.

1. Is Q symmetric under permutations of h, and of c?
2. Is Q(h, c) = Q(c, h)-type duality true (heat left in hot = 1 - Q)?
3. Random search for (h, c) with Q(h, c) > Q(equal, equal)   (float).
4. Schur-concavity test: does a Robin Hood transfer (moving two pieces closer) never decrease Q?
5. Do other protocols beat the grid for unequal sizes?  Random contact sequences + local greedy.
Run:  python structure.py
"""
from fractions import Fraction as F
import itertools, random
import numpy as np
from split import Q

def Qx(h, c):
    T = [F(1)] * len(h); q = F(0)
    for cj in c:
        t = F(0)
        for i, hi in enumerate(h):
            t = T[i] = (hi * T[i] + cj * t) / (hi + cj)
        q += cj * t
    return q

random.seed(1)
def rsimp(k, den=60):
    while True:
        cuts = sorted(random.sample(range(1, den), k - 1))
        parts = [b - a for a, b in zip([0] + cuts, cuts + [den])]
        return [F(p, den) for p in parts]

print("1. symmetry (exact):")
for (m, n) in [(2, 2), (2, 3), (3, 3), (3, 4), (4, 4)]:
    h, c = rsimp(m), rsimp(n)
    vals_h = {Qx(list(p), c) for p in itertools.permutations(h)}
    vals_c = {Qx(h, list(p)) for p in itertools.permutations(c)}
    print(f"   m={m} n={n}: distinct values over perms of h: {len(vals_h)}, over perms of c: {len(vals_c)}")
h, c = [F(1, 6), F(1, 3), F(1, 2)], [F(1, 5), F(4, 5)]
print("   example Q =", Qx(h, c), " swapped roles Q(c,h) =", Qx(c, h))

print("3. random search for a split beating equal pieces:")
rng = np.random.default_rng(5)
for (m, n) in [(2, 2), (3, 3), (2, 5), (4, 6), (7, 7), (10, 10)]:
    eq = Q(np.full(m, 1 / m), np.full(n, 1 / n)); worst = -1
    for _ in range(20000):
        a = rng.choice([0.3, 1.0, 5.0])
        h = rng.dirichlet(np.full(m, a)); c = rng.dirichlet(np.full(n, a))
        worst = max(worst, Q(h, c) - eq)
    print(f"   m={m} n={n}: max of Q - Q_equal over 20000 random splits = {worst:.3e}")

print("4. Robin Hood transfers (Schur-concavity in h and in c separately):")
bad = 0; tot = 0; mx = 0
for _ in range(40000):
    m, n = rng.integers(2, 7), rng.integers(1, 7)
    h = rng.dirichlet(np.ones(m)); c = rng.dirichlet(np.ones(n))
    i, j = rng.choice(m, 2, replace=False); lam = rng.uniform(0, 0.5)
    h2 = h.copy(); h2[i] = (1 - lam) * h[i] + lam * h[j]; h2[j] = lam * h[i] + (1 - lam) * h[j]
    d1 = Q(h2, c) - Q(h, c); d2 = Q(c, h2) - Q(c, h)
    tot += 2; bad += (d1 < -1e-13) + (d2 < -1e-13); mx = min(mx, d1, d2)
print(f"   {bad} decreases in {tot} transfers; most negative change {mx:.2e}")

print("5. other protocols, unequal sizes (random hot-cold contact sequences, best of many):")
def run(h, c, seq):
    Th = np.ones(len(h)); Tc = np.zeros(len(c))
    for i, j in seq:
        Th[i] = Tc[j] = (h[i] * Th[i] + c[j] * Tc[j]) / (h[i] + c[j])
    return float(np.dot(c, Tc))
for (m, n) in [(2, 2), (2, 3), (3, 3)]:
    over = -1
    for trial in range(60):
        h = rng.dirichlet(np.ones(m)); c = rng.dirichlet(np.ones(n))
        g = max(Q(np.array(p), c) for p in itertools.permutations(h))
        best = 0
        pairs = [(i, j) for i in range(m) for j in range(n)]
        for _ in range(3000):
            L = rng.integers(1, 3 * m * n)
            seq = [pairs[k] for k in rng.integers(0, len(pairs), L)]
            best = max(best, run(h, c, seq))
        over = max(over, best - g)
    print(f"   m={m} n={n}: max over 60 splits of (best random protocol - grid) = {over:.3e}")
