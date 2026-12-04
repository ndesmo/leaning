"""For each slice A (coordinate i, symbol a) of the 73-codes: least number of words to add to A
so that A becomes a covering code of F_3^5 (CP-SAT, 1 worker, 20 s). |A|+added = 27 means A is a subset of an optimal (5,27) code."""
import sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sym import ball, num, W
from ortools.sat.python import cp_model
def ext(A):
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(W)]
    for u in A: m.Add(x[u] == 1)
    for v in range(W): m.AddBoolOr([x[u] for u in ball(v)])
    m.Minimize(sum(x)); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 20; s.parameters.num_workers = 2
    st = s.Solve(m); return int(s.ObjectiveValue()) - len(A), int(s.BestObjectiveBound()) - len(A), s.StatusName(st)
for f in [os.path.join(HERE, '..', 'upper', 'code73.txt')] + sorted(glob.glob(os.path.join(HERE, 'bulk', 'sa73_*.txt')))[:3]:
    code = [l.strip() for l in open(f) if l.strip()]
    for i in (0, 5):
        row = []
        for a in '012':
            A = [num([int(c) for c in w[:i] + w[i + 1:]]) for w in code if w[i] == a]
            add, lb, st = ext(A); row.append(f'{len(A)}+{add}' + ('' if st == 'OPTIMAL' else f'(lb{lb})'))
        print(os.path.basename(f), 'coord', i, row, flush=True)
