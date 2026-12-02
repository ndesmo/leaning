"""python cnc2.py N n a b depth workers timeout_per_cube states sym
Cubes = all 2^depth sign patterns of `depth` orientation vars S(i,i+1,i+2) spread over [N]: exhaustive since
every orientation assignment satisfies exactly one cube. Each cube solved under assumptions with menc2.build2.
Overall UNSAT iff every cube UNSAT; any TIMEOUT cube => inconclusive."""
import sys, time, itertools, threading
from multiprocessing import Pool
N, n, a, b = map(int, sys.argv[1:5]); depth = int(sys.argv[5]); W = int(sys.argv[6]); TO = float(sys.argv[7])
ST = int(sys.argv[8]); SY = int(sys.argv[9])
def init():
    global SOLVER, S
    from pysat.solvers import Solver
    from menc2 import build2
    nv, cls, S = build2(N, n, a, b, 'M', bool(ST), SY)
    SOLVER = Solver(name='cadical195', bootstrap_with=cls)
def split_vars():
    idx = [round(k * (N - 3) / max(1, depth - 1)) for k in range(depth)]
    return [(i, i + 1, i + 2) for i in sorted(set(idx))]
def work(cube):
    lits = [S[t] if s else -S[t] for t, s in cube]
    tm = threading.Timer(TO, lambda: SOLVER.interrupt()); tm.start(); t0 = time.time()
    r = SOLVER.solve_limited(assumptions=lits, expect_interrupt=True)
    tm.cancel(); SOLVER.clear_interrupt()
    return [int(s) for _, s in cube], r, time.time() - t0
if __name__ == '__main__':
    tv = split_vars()
    cubes = [list(zip(tv, sg)) for sg in itertools.product([True, False], repeat=len(tv))]
    t0 = time.time(); res = {True: 0, False: 0, None: 0}
    with Pool(W, initializer=init) as p:
        for sg, r, dt in p.imap_unordered(work, cubes):
            res[r] += 1
            print(''.join(map(str, sg)), {True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r], f"{dt:.0f}s", flush=True)
            if r: p.terminate(); break
    print(f"N={N} n={n} a={a} b={b} depth={depth} cubes={len(cubes)} result SAT/UNSAT/TIMEOUT={res[True]}/{res[False]}/{res[None]} total {time.time()-t0:.0f}s")
