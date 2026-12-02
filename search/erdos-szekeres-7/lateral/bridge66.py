"""Is the C7-analogue of Schroeder's three-chain bridge contradictory?
Find N points, no 6-cup, no 6-cap, no 7-gon, with: 4-cup F ending at s=3 (points 0..3),
5-cup P starting at s, 5-cap J starting at s, second points of P and J distinct."""
import sys, itertools
sys.path.insert(0, r'C:\w\explorer\search\erdos-szekeres-7\upper')
from menc import build
from pysat.solvers import Solver
N = 12
nv, cls, S = build(N, 7, 6, 6, 'M'); nv = [nv]
def new():
    nv[0] += 1; return nv[0]
cls.append([S[(0,1,2)]]); cls.append([S[(1,2,3)]])
s = 3
Pc = []; Jc = []
for I in itertools.combinations(range(4, N), 4):
    for kind, lst in ((1, Pc), (-1, Jc)):
        y = new(); lst.append((y, I)); seq = (s,) + I
        for r in range(3):
            cls.append([-y, kind * S[seq[r:r+3]]])
pairs = []
for (y, I) in Pc:
    for (z, K) in Jc:
        if I[0] != K[0]:
            w = new(); pairs.append(w); cls += [[-w, y], [-w, z]]
cls.append(pairs)
with Solver(name='cadical195', bootstrap_with=cls) as so:
    r = so.solve(); print('SAT (bridge analogue NOT contradictory)' if r else 'UNSAT')
    if r:
        m = set(x for x in so.get_model() if x > 0)
        print(''.join('1' if S[t] in m else '0' for t in itertools.combinations(range(N), 3)))
