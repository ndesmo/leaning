"""gen30b.py seed k : derive a (usually different) 30-pt witness: keep k random points of the base witness at random
positions (signs fixed), solve for the rest with random phases. Saves bulk/w30_<seed>.json. Run under timeout."""
import sys, os, json, random, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'upper'))
from menc2 import build2
from pysat.solvers import Solver
seed, k = int(sys.argv[1]), int(sys.argv[2]); N = 30
rnd = random.Random(seed)
w = json.load(open(os.path.join(HERE, '..', 'upper', 'certs', 'M_n7_a6_b6_N30.json')))
T = list(itertools.combinations(range(N), 3)); sg = {t: w['sig'][i] == '1' for i, t in enumerate(T)}
if rnd.random() < .5:  # reflection
    sg = {t: sg[(N-1-t[2], N-1-t[1], N-1-t[0])] for t in T}
if rnd.random() < .5:  # cup/cap swap
    sg = {t: not v for t, v in sg.items()}
keep = sorted(rnd.sample(range(N), k)); pos = sorted(rnd.sample(range(N), k))
nv, cls, S = build2(N, 7, 6, 6, 'M', True, 0)
assum = [S[tuple(pos[keep.index(x)] for x in t)] * (1 if sg[t] else -1) for t in itertools.combinations(keep, 3)]
with Solver(name='cadical195', bootstrap_with=cls) as s:
    s.set_phases([rnd.choice([-1, 1]) * v for v in range(1, nv + 1)])
    r = s.solve(assumptions=assum)
    print('seed', seed, 'k', k, r, flush=True)
    if r:
        ms = set(x for x in s.get_model() if x > 0)
        bits = ''.join('1' if S[t] in ms else '0' for t in T)
        json.dump({'N': N, 'n': 7, 'a': 6, 'b': 6, 'mode': 'M', 'sig': bits}, open(os.path.join(HERE, 'bulk', f'w30_{seed}.json'), 'w'))
