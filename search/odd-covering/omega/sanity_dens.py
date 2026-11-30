"""Sanity test (not a proof): build the actual DLLY distortion measure (2) for greedy near-covering
families with odd moduli supported on S and exponents capped, and compare the true stage sum
sum_p mu_p(B_p) with the density bound U (dens.py) and the plain bound. Expect true <= U <= plain.
usage: python sanity_dens.py [trials]"""
import sys, itertools, random
import numpy as np
from fractions import Fraction as F
from dens import run

S = [3, 5, 7, 11]; caps = {3: 2, 5: 1, 7: 1, 11: 1}
deltas = [F(1, 4), F(1, 3), F(2, 5)]
dims = [q ** caps[q] for q in S]
mods = []
for ex in itertools.product(*[range(caps[q] + 1) for q in S]):
    m = 1
    for q, e in zip(S, ex): m *= q ** e
    if any(ex[1:]):  # exclude 1 and pure powers of 3
        mods.append((m, ex))
mods = sorted(set(mods))
grid = np.indices(dims)


def cls_mask(m, ex, r):
    mask = np.ones(dims, bool)
    for ax, (q, e) in enumerate(zip(S, ex)):
        if e: mask &= (grid[ax] % q ** e) == (r % q ** e)
    return mask


def trial(rng):
    covered = np.zeros(dims, bool); fam = []
    for m, ex in sorted(mods, key=lambda t: t[0]):
        if rng.random() < 0.15: continue
        best = None
        for r in rng.sample(range(m), min(m, 40)):
            g = (cls_mask(m, ex, r) & ~covered).sum()
            if best is None or g > best[0]: best = (g, r)
        mk = cls_mask(m, ex, best[1]); covered |= mk
        st = max(i for i, e in enumerate(ex) if e)
        fam.append((st, mk))
    # measure on the 3-coordinate: uniform (gamma_3 = 1 <= 2)
    mu = np.full(dims, 1.0 / np.prod(dims))
    total = 0.0
    for i in range(1, len(S)):
        d = float(deltas[i - 1]); c = 1 / (1 - d)
        Bm = np.zeros(dims, bool)
        for st, mk in fam:
            if st == i: Bm |= mk
        # fibre over coords < i: alpha = uniform fraction of coord i covered (B_i depends on coords <= i)
        Bi = Bm.any(axis=tuple(range(i + 1, len(S))), keepdims=True) if i + 1 < len(S) else Bm
        alpha = Bi.mean(axis=i, keepdims=True)
        prev = mu.sum(axis=i, keepdims=True)  # mu_{i-1}(x) spread uniformly
        base = prev / dims[i]
        with np.errstate(divide="ignore", invalid="ignore"):
            inB = np.where(alpha > d, (alpha - d) / (alpha * (1 - d)), 0.0)
            outB = np.minimum(1 / (1 - alpha), c)
        newmu = np.where(Bi, inB, outB) * base
        # renormalisation check: preserve marginal
        assert np.allclose(newmu.sum(axis=i, keepdims=True), prev)
        total += newmu[np.broadcast_to(Bi, dims)].sum()
        mu = newmu
    return total, covered.mean()


rng = random.Random(1)
U = float(run(S, deltas)); Up = float(run(S, deltas, plain=True))
worst = 0
for t in range(int(sys.argv[1]) if len(sys.argv) > 1 else 30):
    tot, cov = trial(rng); worst = max(worst, tot)
print("S", S, "caps", caps, "density U", U, "plain", Up, "max true stage sum", worst,
      "OK" if worst <= U + 1e-12 else "VIOLATION")
