"""lns.py witness.json r rounds seed budget : large-neighbourhood search. Repeatedly delete r random points of the 30-pt
witness (keep 30-r points, signs fixed), re-insert r+1 free points at random positions among N=31 indices, and ask
glucose4 (conflict budget) for a 31-point signotope. Prints UNSAT/UNKNOWN counts; saves any SAT model to certs/."""
import sys, os, json, random, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'upper'))
from menc2 import build2
from pysat.solvers import Solver
w = json.load(open(sys.argv[1])); r = int(sys.argv[2]); rounds = int(sys.argv[3]); seed = int(sys.argv[4]); budget = int(sys.argv[5])
rnd = random.Random(seed); n0 = w['N']; N = n0 + 1
T0 = list(itertools.combinations(range(n0), 3)); sg = {t: w['sig'][i] == '1' for i, t in enumerate(T0)}
nv, cls, S = build2(N, 7, 6, 6, 'M', True, 0)
cnt = {True: 0, False: 0, None: 0}
with Solver(name='glucose4', bootstrap_with=cls) as s:
    for it in range(rounds):
        keep = sorted(rnd.sample(range(n0), n0 - r)); pos = sorted(rnd.sample(range(N), n0 - r))
        assum = [S[tuple(pos[keep.index(x)] for x in t)] * (1 if sg[t] else -1) for t in itertools.combinations(keep, 3)]
        s.conf_budget(budget); res = s.solve_limited(assumptions=assum); cnt[res] += 1
        if it % 10 == 9: print("progress", it + 1, dict(cnt), flush=True)
        if res:
            ms = set(x for x in s.get_model() if x > 0)
            bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
            json.dump({'N': N, 'n': 7, 'a': 6, 'b': 6, 'mode': 'M', 'sig': bits}, open(os.path.join(HERE, 'certs', f'M_N31_lns_{os.path.basename(sys.argv[1])}_{seed}_{it}.json'), 'w'))
            print('FOUND SAT', flush=True)
    print('LNS', os.path.basename(sys.argv[1]), 'r', r, 'sat', cnt[True], 'unsat', cnt[False], 'unknown', cnt[None], flush=True)
