"""python run2.py N n a b timeout states(0|1) sym(0..k) [base]   (base=1 -> plain menc.build)
Prints SAT/UNSAT/TIMEOUT and time. SAT -> certs/m2_n{n}_a{a}_b{b}_N{N}.json"""
import sys, time, json, itertools, threading, os
from pysat.solvers import Solver
N, n, a, b = map(int, sys.argv[1:5]); to = float(sys.argv[5]); st = int(sys.argv[6]); sy = int(sys.argv[7])
base = len(sys.argv) > 8 and sys.argv[8] == '1'
t0 = time.time()
if base:
    from menc import build; nv, cls, S = build(N, n, a, b)
else:
    from menc2 import build2; nv, cls, S = build2(N, n, a, b, 'M', bool(st), sy)
with Solver(name='cadical195', bootstrap_with=cls) as s:
    tm = threading.Timer(to, lambda: s.interrupt()); tm.start()
    r = s.solve_limited(expect_interrupt=True); tm.cancel()
    m = s.get_model() if r else None
print(f"N={N} n={n} a={a} b={b} states={st} sym={sy} base={base}: {({True:'SAT',False:'UNSAT',None:'TIMEOUT'})[r]} vars={nv} cls={len(cls)} t={time.time()-t0:.1f}s", flush=True)
if r:
    ms = set(x for x in m if x > 0)
    bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
    json.dump({'N':N,'n':n,'a':a,'b':b,'sig':bits}, open(f"certs/m2_n{n}_a{a}_b{b}_N{N}.json",'w'))
