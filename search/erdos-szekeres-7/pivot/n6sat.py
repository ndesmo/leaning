"""n = 6 analogue: Q6 sets (abstract signotopes, no 5-cap, no 6-gon) on N points with the two
split variants encoded exactly; queries cardinality targets on U1, L1, cells.
Usage: python n6sat.py N 'expr' timeout
  expr: comma-separated constraints like U1>=7,L1>=6 or a>=3 (cells a,b,c,d as in lib.py)
Prints SAT/UNSAT/UNKNOWN and, if SAT, the model's cell sizes (recomputed by lib.py)."""
import sys, os, itertools, threading, time, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'upper'))
import menc
from pysat.card import CardEnc, EncType
from pysat.solvers import Glucose4
from lib import cells, stats


def build(N, n=6, capmax=5):
    nv, cls, S = menc.build(N, n, capmax, n)   # no capmax-cap, no n-cup, no n-gon
    top = [nv]
    def new():
        top[0] += 1; return top[0]
    u1 = {}; u2 = {}
    for x in range(N):
        ws = []
        for y in range(x + 1, N):
            w = new(); ws.append(w)
            lits = [-S[(z, x, y)] for z in range(x)]
            for l in lits: cls.append([-w, l])
            cls.append([w] + [-l for l in lits])
        u1[x] = new()
        cls.append([-u1[x]] + ws)
        for w in ws: cls.append([u1[x], -w])
        vs = []
        for z in range(x):
            v = new(); vs.append(v)
            lits = [-S[(z, x, y)] for y in range(x + 1, N)]
            for l in lits: cls.append([-v, l])
            cls.append([v] + [-l for l in lits])
        u2[x] = new()
        cls.append([-u2[x]] + vs)
        for v in vs: cls.append([u2[x], -v])
    # cell indicator vars
    cell = {k: {} for k in 'abcd'}
    for x in range(N):
        for k, (s1, s2) in zip('abcd', [(1, 1), (1, -1), (-1, 1), (-1, -1)]):
            c = new(); cell[k][x] = c
            A = s1 * u1[x]; B = s2 * u2[x]
            cls += [[-c, A], [-c, B], [c, -A, -B]]
    lits = {'U1': [u1[x] for x in range(N)], 'L1': [-u1[x] for x in range(N)],
            'U2': [u2[x] for x in range(N)], 'L2': [-u2[x] for x in range(N)]}
    for k in 'abcd': lits[k] = [cell[k][x] for x in range(N)]
    return top, cls, S, lits


def query(N, cons, timeout, n=6, capmax=5, extra=None):
    top, cls, S, lits = build(N, n, capmax)
    for name, op, val in cons:
        L = lits[name] if isinstance(name, str) else [l for nm in name for l in lits[nm]]
        enc = (CardEnc.atleast if op == '>=' else CardEnc.atmost)(lits=L, bound=val, top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], enc.nv); cls += enc.clauses
    s = Glucose4(bootstrap_with=cls)
    timer = threading.Timer(timeout, s.interrupt); timer.start()
    t0 = time.time()
    r = s.solve_limited(expect_interrupt=True)
    timer.cancel()
    sig = None
    if r:
        m = set(l for l in s.get_model() if l > 0)
        sig = {t: (v in m) for t, v in S.items()}
    s.delete()
    return r, sig, time.time() - t0


def parse(expr):
    out = []
    for c in expr.split(','):
        for op in ('>=', '<='):
            if op in c:
                a, b = c.split(op); out.append((a.strip(), op, int(b)))
    return out

if __name__ == '__main__':
    N = int(sys.argv[1]); cons = parse(sys.argv[2]); to = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    r, sig, dt = query(N, cons, to)
    tag = {True: 'SAT', False: 'UNSAT', None: 'UNKNOWN'}[r]
    extra = ''
    if sig:
        c = cells(sig, N); extra = ' '.join(f"{k}:{v[0]}({v[1]},{v[2]})" for k, v in c.items())
        extra += ' stats=%s' % (stats(sig, N),)
    print(f"N={N} {sys.argv[2]} -> {tag} {dt:.1f}s {extra}", flush=True)
