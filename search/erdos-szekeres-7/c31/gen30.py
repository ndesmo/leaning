"""gen30.py seed -> bulk/w30_<seed>.json : 30-point witness via SAT with random phases (run under timeout)."""
import sys, os, json, random, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upper'))
from menc2 import build2
from pysat.solvers import Solver
seed = int(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 30
nv, cls, S = build2(N, 7, 6, 6, 'M', True, 0)
rnd = random.Random(seed)
with Solver(name='cadical195', bootstrap_with=cls) as s:
    s.set_phases([rnd.choice([-1, 1]) * v for v in range(1, nv + 1)])
    # random assumptions: fix a few random triple signs (may be UNSAT -> fall back to no assumptions)
    ts = list(itertools.combinations(range(N), 3)); rnd.shuffle(ts)
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    assum = [S[t] * rnd.choice([-1, 1]) for t in ts[:k]]
    r = s.solve(assumptions=assum)
    print('seed', seed, 'res', r, flush=True)
    if r:
        ms = set(x for x in s.get_model() if x > 0)
        bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
        json.dump({'N': N, 'n': 7, 'a': 6, 'b': 6, 'mode': 'M', 'sig': bits}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bulk', f'w{N}_{seed}.json'), 'w'))
