"""Sanity check of delsarte.py part 2 on the known perfect sets: their actual D_E must satisfy
the per-t interval constraints (it does iff the constraints are implemented correctly)."""
from itertools import combinations
from fractions import Fraction
from math import comb, isqrt
from load import perfect_sets, dist
from delsarte import kraw_table

for m, ss in perfect_sets().items():
    N = m*(m-1)//2
    K = kraw_table(N, N)
    bad = 0
    for s in ss:
        par = [p.count('1') % 2 for p in s]
        E = [p for p, e in zip(s, par) if e == par[0]]; O = [p for p, e in zip(s, par) if e != par[0]]
        if len(E) < len(O): E, O = O, E
        DE = [dist(x, y) for x, y in combinations(E, 2)]
        for t in range(N+1):
            C = comb(N, t)
            St = m*C + 2*(sum(K[t]) - K[t][0])
            SEO = sum(K[t][k] for k in range(1, N+1, 2))
            SEE = len(E)*C + 2*sum(K[t][d] for d in DE)
            SOO = St - 2*SEO - SEE
            if not (SEE >= 0 and SOO >= 0 and SEE*SOO >= SEO*SEO): bad += 1
    print(f"m={m}: {len(ss)} sets, constraint violations = {bad}")
