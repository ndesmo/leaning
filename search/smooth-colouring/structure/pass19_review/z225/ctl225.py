"""Z225 sanity: s1/s2 with the aperiodicity of one factor dropped must be SAT (non-vacuous)."""
import sys, time
from pysat.solvers import Solver
import goodcheck as g
for mode, drop in (("s1", "C"), ("s2", "A"), ("s2", "C")):
    t0 = time.time()
    f, a, c = g.build(225, 15, 15, mode)
    ev = {f.pool.obj2id[k] for k in f.pool.obj2id if isinstance(k, tuple) and k[0] == "e" and k[1] == drop}
    cls = [cl for cl in f.cls if not any(abs(l) in ev for l in cl)]
    with Solver(name="cadical153", bootstrap_with=cls) as s:
        r = s.solve()
        if r:
            m = set(l for l in s.get_model() if l > 0)
            A = [x for x in range(225) if a[x] in m]; C = [x for x in range(225) if c[x] in m]
            ok = sorted((x + y) % 225 for x in A for y in C) == list(range(225))
            print(f"Z225 {mode} aperiodicity of {drop} dropped: SAT ({time.time()-t0:.1f}s) factorization={ok} A={A} C={C}", flush=True)
        else:
            print(f"Z225 {mode} aperiodicity of {drop} dropped: UNSAT ({time.time()-t0:.1f}s)", flush=True)
