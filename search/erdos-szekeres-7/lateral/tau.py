"""Search signotopes (menc encoding) of given type with 6-cup transversal number >= k.
usage: python tau.py N mode(M|D) a b k [timeout] [L]   (L = cup length to hit, default 6)
tau>=k encoded exactly: for every (k-1)-set T some L-subset disjoint from T is a cup (selector vars)."""
import sys, itertools, time, threading, json
sys.path.insert(0, r'C:\w\explorer\search\erdos-szekeres-7\upper')
from menc import build
from pysat.solvers import Solver
N, mode, a, b, k = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
to = float(sys.argv[6]) if len(sys.argv) > 6 else 600
L = int(sys.argv[7]) if len(sys.argv) > 7 else 6
nv, cls, S = build(N, 7, a, b, mode)
nv = [nv]
def new():
    nv[0] += 1; return nv[0]
Y = {}
for I in itertools.combinations(range(N), L):
    y = new(); Y[I] = y
    for r in range(L - 2):
        cls.append([-y, S[I[r:r+3]]])
for T in itertools.combinations(range(N), k - 1):
    Ts = set(T)
    cls.append([Y[I] for I in Y if not Ts & set(I)])
t0 = time.time()
with Solver(name='cadical195', bootstrap_with=cls) as s:
    tm = threading.Timer(to, lambda: s.interrupt()); tm.start()
    r = s.solve_limited(expect_interrupt=True); tm.cancel()
    m = s.get_model() if r else None
print(f"tau>={k} {mode} a={a} b={b} N={N} L={L}: {({True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r])} {time.time()-t0:.1f}s", flush=True)
if r:
    ms = set(x for x in m if x > 0)
    bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
    fn = rf"C:\w\explorer\search\erdos-szekeres-7\lateral\tau_{mode}_a{a}_b{b}_N{N}_k{k}_L{L}.json"
    json.dump({'N': N, 'n': 7, 'a': a, 'b': b, 'mode': mode, 'sig': bits}, open(fn, 'w'))
    print('witness', fn)
