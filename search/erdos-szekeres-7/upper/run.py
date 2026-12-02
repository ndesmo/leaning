"""python run.py N n a b [mode M|D] [timeout_s] [symbreak 0|1]
SAT -> writes certs/<mode>_n{n}_a{a}_b{b}_N{N}.json (witness signotope) ; prints status and time.
"""
import sys, time, json, itertools, threading, os
from pysat.solvers import Solver
from menc import build

N, n, a, b = map(int, sys.argv[1:5])
mode = sys.argv[5] if len(sys.argv) > 5 else 'M'
to = float(sys.argv[6]) if len(sys.argv) > 6 else 3600
sb = len(sys.argv) > 7 and sys.argv[7] == '1'
t0 = time.time()
nv, cls, S = build(N, n, a, b, mode, sb)
with Solver(name='cadical195', bootstrap_with=cls) as s:
    timer = threading.Timer(to, lambda: s.interrupt())
    timer.start()
    r = s.solve_limited(expect_interrupt=True)
    timer.cancel()
    m = s.get_model() if r else None
dt = time.time() - t0
st = {True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[r]
print(f"{mode} n={n} a={a} b={b} N={N}: {st} vars={nv} clauses={len(cls)} time={dt:.1f}s", flush=True)
if r:
    ms = set(x for x in m if x > 0)
    bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
    os.makedirs('certs', exist_ok=True)
    fn = f"certs/{mode}_n{n}_a{a}_b{b}_N{N}.json"
    json.dump({'N': N, 'n': n, 'a': a, 'b': b, 'mode': mode, 'sig': bits}, open(fn, 'w'))
    print('witness', fn)
