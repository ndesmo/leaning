"""Sample distance bijections d: E(K_m) -> {1..n} (perfect case n = C(m,2)) satisfying the
parity split, triangle inequalities and the antipodal/geodesic constraint, then test
(i) LP cut-cone membership (cuts separating the antipodal pair x=0, y=1), (ii) the integer version.
usage: python sample_lp.py m nsamples seed [extra]   (m = 9 or 11)
extra: 'pent' adds pentagonal (5-point hypermetric) inequalities to the sampler (m=9 only sensible)
"""
import sys, itertools, random, time
import numpy as np
from ortools.sat.python import cp_model
from scipy.optimize import linprog, milp, LinearConstraint, Bounds

m = int(sys.argv[1]); NS = int(sys.argv[2]); seed = int(sys.argv[3])
extra = sys.argv[4] if len(sys.argv) > 4 else ''
n = m * (m - 1) // 2
import math
# perfect sets: (a-b)^2 = m (n even) or m-2 (n odd); a = big class
k = math.isqrt(m) if n % 2 == 0 else math.isqrt(m - 2)
assert k * k == (m if n % 2 == 0 else m - 2), 'no perfect set possible'
a = (m + k) // 2; b = m - a
where = extra if extra in ('big', 'small') else 'big'
if n % 2 == 1:   # antipodal pair is cross: 0 in big class, 1 in small class
    A = [0] + list(range(2, a + 1)); B = [1] + list(range(a + 1, m))
elif where == 'big':
    A = list(range(a)); B = list(range(a, m))
else:            # antipodal pair in the small class
    B = list(range(b)); A = list(range(b, m))
print('classes', A, B)
cls = {i: (0 if i in A else 1) for i in range(m)}
E = list(itertools.combinations(range(m), 2))
eidx = {e: k for k, e in enumerate(E)}
others = list(range(2, m))
# cuts separating 0 and 1: S = {0} u T, T subset of others
cuts = []
for mask in range(2 ** (m - 2)):
    S = {0} | {others[k] for k in range(m - 2) if mask >> k & 1}
    cuts.append(S)
Amat = np.zeros((len(E), len(cuts)))
for j, S in enumerate(cuts):
    for k, (u, v) in enumerate(E):
        Amat[k, j] = (u in S) != (v in S)

def sample(rng):
    M = cp_model.CpModel()
    d = {}
    for (i, j) in E:
        if cls[i] == cls[j]:
            h = M.NewIntVar(1, n // 2, '')
            d[i, j] = 2 * h
        else:
            h = M.NewIntVar(0, (n - 1) // 2, '')
            d[i, j] = 2 * h + 1
        d[j, i] = d[i, j]
    dv = [M.NewIntVar(1, n, '') for _ in E]
    for k, e in enumerate(E):
        M.Add(dv[k] == d[e])
    M.AddAllDifferent(dv)
    M.Add(d[0, 1] == n)
    for z in others:
        M.Add(d[0, z] + d[1, z] == n)
    for i, j, k in itertools.combinations(range(m), 3):
        M.Add(d[i, j] <= d[i, k] + d[j, k]); M.Add(d[i, k] <= d[i, j] + d[j, k]); M.Add(d[j, k] <= d[i, j] + d[i, k])
        M.Add(d[i, j] + d[i, k] + d[j, k] <= 2 * n)
    if extra == 'pent':
        # pentagonal: b = (1,1,1,-1,-1): sum_{pos pairs} + sum_{neg pairs} <= sum_{pos-neg}
        for P5 in itertools.combinations(range(m), 5):
            for pos in itertools.combinations(P5, 3):
                neg = [p for p in P5 if p not in pos]
                M.Add(sum(d[a, b] for a, b in itertools.combinations(pos, 2)) + d[neg[0], neg[1]]
                      <= sum(d[a, b] for a in pos for b in neg))
    # randomisation: fix a few random edges to random admissible values
    for (i, j) in rng.sample([e for e in E if e != (0, 1)], 2):
        par = 0 if cls[i] == cls[j] else 1
        vals = [v for v in range(1, n) if v % 2 == par]
        M.Add(d[i, j] == rng.choice(vals))
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = TL
    S.parameters.num_workers = 4
    S.parameters.random_seed = rng.randrange(10**6)
    S.parameters.randomize_search = True
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return np.array([S.Value(d[e]) for e in E])

def lp_ok(dvec):
    r = linprog(np.zeros(len(cuts)), A_eq=Amat, b_eq=dvec, bounds=(0, None), method='highs')
    return r.status == 0

def ilp_ok(dvec, tl=60):
    r = milp(np.zeros(len(cuts)), constraints=LinearConstraint(Amat, dvec, dvec),
             integrality=np.ones(len(cuts)), bounds=Bounds(0, n), options={'time_limit': tl if m <= 11 else 300})
    return {0: True, 2: False}.get(r.status, None), r

TL = 20 if m <= 11 else 120
rng = random.Random(seed)
stats = dict(samples=0, nosample=0, lp=0, ilp=0, ilp_unknown=0)
t0 = time.time()
found = []
for s in range(NS):
    dvec = sample(rng)
    if dvec is None:
        stats['nosample'] += 1; continue
    stats['samples'] += 1
    if lp_ok(dvec):
        stats['lp'] += 1
        ok, r = ilp_ok(dvec)
        if ok: stats['ilp'] += 1; found.append((dvec, np.round(r.x).astype(int)))
        elif ok is None: stats['ilp_unknown'] += 1
print(m, n, extra, stats, 'time %.1fs' % (time.time() - t0))
for dvec, c in found[:3]:
    print('FOUND d=', list(dvec), 'cuts=', {tuple(sorted(cuts[j])): int(c[j]) for j in range(len(cuts)) if c[j]})
# write found sets as bit strings (points as rows), one blank line between sets
if found:
    with open(f'found_perfect_{m}_{n}_seed{seed}.txt', 'w') as f:
        for dvec, c in found:
            cols = []
            for j in range(len(cuts)):
                cols += [[1 if i in cuts[j] else 0 for i in range(m)]] * int(c[j])
            assert len(cols) == n
            for i in range(m):
                # point i: coordinate = 1 iff i is NOT on the side of point 0 (so point 0 = 0^n)
                f.write(''.join(str(1 - col[i] if True else 0) if False else str(int(col[i] != col[0])) for col in cols) + '\n')
            f.write('\n')
