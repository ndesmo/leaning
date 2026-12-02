"""Sample k-gon-free signotopes on N points and test decomposability in the x-direction and in
every abstract direction (cut). Usage: python sample2.py N k M seed
Output lines: x-dec(0/1) #good-cuts #cuts bits"""
import sys, os, random, itertools, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from encode import build
from pysat.solvers import Solver
from decomp import make_checker, check_signotope, max_convex
from directions import decomposable_any_direction

N, k, M, seed = map(int, sys.argv[1:5])
rng = random.Random(seed)
nv, cls, S = build(N, k)
s = Solver(name='cadical195', bootstrap_with=cls)
trip = list(itertools.combinations(range(N), 3))
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'dir_{N}_{k}_{seed}.txt'), 'w')
cnt = {'xdec': 0, 'anydir': 0, 'none': 0}
t0 = time.time(); n = 0
for it in range(M):
    s.set_phases([S[t] if rng.random() < 0.5 else -S[t] for t in trip])
    if not s.solve():
        print('exhausted after', it); break
    m = set(l for l in s.get_model() if l > 0)
    sig = {t: (S[t] in m) for t in trip}
    assert check_signotope(sig, N)
    assert not max_convex(sig, N, k)
    dec, _, _ = make_checker(sig)
    x = dec(tuple(range(N)))
    good, tot = decomposable_any_direction(sig, N)
    n += 1
    cnt['xdec'] += x; cnt['anydir'] += (good or 0) > 0; cnt['none'] += good == 0
    out.write(f'{int(x)} {good} {tot} ' + ''.join('1' if sig[t] else '0' for t in trip) + '\n'); out.flush()
    s.add_clause([-S[t] if sig[t] else S[t] for t in trip])
print(N, k, 'models', n, cnt, 'time %.1f' % (time.time() - t0), flush=True)
