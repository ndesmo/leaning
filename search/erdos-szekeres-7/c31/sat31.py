"""Child process: sat31.py N states sym solver seed [fixjson]. Prints SAT/UNSAT and saves model to certs/ if SAT.
Run under a hard timeout by the caller (e.g. `timeout 1500 python sat31.py ...`)."""
import sys, os, json, random, itertools, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upper'))
from menc2 import build2
from pysat.solvers import Solver
N, states, sym, solver, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
nv, cls, S = build2(N, 7, 6, 6, 'M', bool(states), sym)
rnd = random.Random(seed)
if seed:
    # random phase hints
    pass
t0 = time.time()
with Solver(name=solver, bootstrap_with=cls) as s:
    if seed:
        try: s.set_phases([rnd.choice([-1, 1]) * v for v in range(1, nv + 1)])
        except Exception as e: print('phases n/a', e)
    r = s.solve()
    m = s.get_model() if r else None
print('RESULT', N, states, sym, solver, seed, r, round(time.time() - t0, 1), flush=True)
if m:
    ms = set(x for x in m if x > 0)
    bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'certs', f'M_n7_a6_b6_N{N}_s{seed}.json')
    json.dump({'N': N, 'n': 7, 'a': 6, 'b': 6, 'mode': 'M', 'sig': bits}, open(out, 'w'))
    print('SAVED', out)
