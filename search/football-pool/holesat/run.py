"""usage: python run.py n M spec solver timeout_s [enc]   solver in cadical|cpsat
Writes inst_<tag>.cnf (+ .drat on UNSAT, + .sol on SAT) and prints a result line."""
import sys, time, os, threading
from gen import *
n, M, spec, solver, tmo = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], float(sys.argv[5])
enc = sys.argv[6] if len(sys.argv) > 6 else 'seq'
tag = f'n{n}_M{M}_{spec}_{enc}'
W, idx, H, clauses, nv = build(n, M, spec, enc)
stab = None
if spec.startswith('d'):
    import math; d = int(spec[1:]); stab = math.factorial(d)*math.factorial(n-d)*2**(n-d)
res, model, proof_n = None, None, None
t0 = time.time()
if solver == 'cadical':
    from pysat.solvers import Cadical195
    cnf = f'cnf/{tag}.cnf'; os.makedirs('cnf', exist_ok=True)
    write_cnf(cnf, clauses, nv, f'n={n} M={M} holes={spec} card={enc}')
    s = Cadical195(bootstrap_with=clauses, with_proof=True)
    # no interrupt in Cadical195 -> run in a thread, give up at timeout (process exits)
    out = {}
    def go(): out['r'] = s.solve()
    th = threading.Thread(target=go, daemon=True); th.start(); th.join(tmo)
    if th.is_alive(): res = 'TIMEOUT'
    else:
        res = 'SAT' if out['r'] else 'UNSAT'
        if out['r']: model = s.get_model()
        else:
            os.makedirs('drat', exist_ok=True)
            pr = s.get_proof()
            with open(f'drat/{tag}.drat', 'w') as f: f.write('\n'.join(pr) + '\n')
            proof_n = len(pr)
else:
    from ortools.sat.python import cp_model
    m = cp_model.CpModel(); X = [m.NewBoolVar(f'x{i}') for i in range(len(W))]
    # same logical model WITHOUT the pysat counter: native linear <= M
    forced = set()
    for h in H: forced.update(ball(h))
    for w in forced: m.Add(X[idx[w]-1] == 0)
    for w in W:
        if w in set(H): continue
        m.AddBoolOr([X[idx[v]-1] for v in ball(w) if v not in forced])
    m.Add(sum(X) <= M)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tmo; sv.parameters.num_workers = 8
    st = sv.Solve(m)
    res = {cp_model.OPTIMAL: 'SAT', cp_model.FEASIBLE: 'SAT', cp_model.INFEASIBLE: 'UNSAT'}.get(st, 'TIMEOUT')
    if res == 'SAT': model = [i+1 if sv.Value(X[i]) else -(i+1) for i in range(len(W))]
t = time.time() - t0
if res == 'SAT':
    code = [''.join(map(str, W[i-1])) for i in model if 0 < i <= len(W)]
    with open(f'sol_{tag}_{solver}.txt', 'w') as f: f.write('\n'.join(code) + '\n')
    print(f'n={n} M={M} holes={spec} solver={solver} SAT size={len(code)} time={t:.1f}s')
else:
    print(f'n={n} M={M} holes={spec} solver={solver} {res} time={t:.1f}s enc={enc} proof_lines={proof_n} stab={stab}')
sys.stdout.flush(); os._exit(0)
