import sys, time
from pysat.solvers import Solver
from encode import build
N, k = int(sys.argv[1]), int(sys.argv[2])
n, cls, S = build(N, k)
t = time.time()
with Solver(name="cadical195", bootstrap_with=cls) as s:
    r = s.solve()
print(f"N={N} k={k} vars={n} clauses={len(cls)} {'SAT' if r else 'UNSAT'} {time.time()-t:.1f}s")
