"""ext.py witness.json [budget] : for each insertion position p in 0..30, fix the 30-point witness on the other
31 indices and ask SAT (glucose4, conflict budget) for the signs of triples through the new point.
Prints per-position result: SAT / UNSAT / UNKNOWN(budget). Saves any SAT model to certs/."""
import sys, os, json, itertools, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'upper'))
from menc2 import build2
from pysat.solvers import Solver
w = json.load(open(sys.argv[1])); n0 = w['N']; budget = int(sys.argv[2]) if len(sys.argv) > 2 else 300000
N = n0 + 1
trip0 = list(itertools.combinations(range(n0), 3)); sg = {t: w['sig'][i] == '1' for i, t in enumerate(trip0)}
nv, cls, S = build2(N, 7, 6, 6, 'M', True, 0)
res = []
with Solver(name='glucose4', bootstrap_with=cls) as s:
    for p in range(N):
        idx = [i for i in range(N) if i != p]
        assum = [S[tuple(idx[x] for x in t)] * (1 if v else -1) for t, v in sg.items()]
        s.conf_budget(budget)
        r = s.solve_limited(assumptions=assum)
        res.append(r)
        print(os.path.basename(sys.argv[1]), 'pos', p, {True: 'SAT', False: 'UNSAT', None: 'UNKNOWN'}[r], flush=True)
        if r:
            ms = set(x for x in s.get_model() if x > 0)
            bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
            json.dump({'N': N, 'n': 7, 'a': 6, 'b': 6, 'mode': 'M', 'sig': bits}, open(os.path.join(HERE, 'certs', f'M_N31_ext_{os.path.basename(sys.argv[1])}_p{p}.json'), 'w'))
print('SUMMARY', os.path.basename(sys.argv[1]), 'SAT' if any(r for r in res) else ('all UNSAT' if all(r is False for r in res) else 'some UNKNOWN'))
