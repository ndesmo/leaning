"""Simple cube-and-conquer: python cnc.py N n a b mode depth workers timeout_per_cube
Cubes = all sign patterns of `depth` chosen orientation variables (consecutive triples spread over
[N]); each cube solved under assumptions. UNSAT overall iff every cube UNSAT (cubes are exhaustive).
"""
import sys, time, itertools
from multiprocessing import Pool

N, n, a, b = map(int, sys.argv[1:5])
mode = sys.argv[5]; depth = int(sys.argv[6]); W = int(sys.argv[7]); TO = float(sys.argv[8])


def init():
    global SOLVER, S
    from pysat.solvers import Solver
    from menc import build
    nv, cls, S = build(N, n, a, b, mode)
    SOLVER = Solver(name='cadical195', bootstrap_with=cls)


def split_vars():
    # consecutive triples (i,i+1,i+2) evenly spread
    idx = [round(k * (N - 3) / max(1, depth - 1)) for k in range(depth)]
    return [(i, i + 1, i + 2) for i in sorted(set(idx))]


def work(cube):
    import threading
    lits = [S[t] if s else -S[t] for t, s in cube]
    timer = threading.Timer(TO, lambda: SOLVER.interrupt()); timer.start()
    t0 = time.time()
    r = SOLVER.solve_limited(assumptions=lits, expect_interrupt=True)
    timer.cancel(); SOLVER.clear_interrupt()
    return [s for _, s in cube], r, time.time() - t0


if __name__ == '__main__':
    tv = split_vars()
    cubes = [list(zip(tv, signs)) for signs in itertools.product([True, False], repeat=len(tv))]
    t0 = time.time()
    res = {True: 0, False: 0, None: 0}
    with Pool(W, initializer=init) as p:
        for signs, r, dt in p.imap_unordered(work, cubes):
            res[r] += 1
            print(signs, {True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[r], f"{dt:.0f}s", flush=True)
            if r:
                p.terminate(); break
    print(f"{mode} n={n} a={a} b={b} N={N} cubes={len(cubes)} result {res} total {time.time()-t0:.0f}s")
