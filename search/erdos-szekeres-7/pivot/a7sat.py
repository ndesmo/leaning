"""M7(4,7): no 4-cap, no 7-cup, no convex 7-gon (cell a = U1&U2). Usage: python a7sat.py N timeout"""
import sys, os, threading, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upper'))
import menc
from pysat.solvers import Glucose4
N, to = int(sys.argv[1]), float(sys.argv[2])
nv, cls, S = menc.build(N, 7, 4, 7)
s = Glucose4(bootstrap_with=cls); tm = threading.Timer(to, s.interrupt); tm.start(); t0 = time.time()
r = s.solve_limited(expect_interrupt=True); tm.cancel()
print(f"M7(4,7) N={N} -> {dict([(True,'SAT'),(False,'UNSAT'),(None,'UNKNOWN')])[r]} {time.time()-t0:.1f}s", flush=True)
