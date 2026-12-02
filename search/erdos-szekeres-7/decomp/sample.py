"""Sample k-gon-free signotopes on N points (random phases + blocking) and test decomposability.
Usage: python sample.py N k M seed [timeout_per_model_s]
Prints one line per model and a summary; saves models to models_N_k.txt (one 0/1 string per line,
triples in itertools.combinations order)."""
import sys, os, random, itertools, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from encode import build
from pysat.solvers import Solver
from decomp import make_checker, check_signotope, max_convex, chi_fn, top_partitions

N, k, M, seed = map(int, sys.argv[1:5])
rng = random.Random(seed)
nv, cls, S = build(N, k)
s = Solver(name='cadical195', bootstrap_with=cls)
trip = list(itertools.combinations(range(N), 3))
res = {'dec': 0, 'nondec': 0, 'notop': 0}
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'models_{N}_{k}_{seed}.txt'), 'w')
t0 = time.time()
for it in range(M):
    s.set_phases([S[t] if rng.random() < 0.5 else -S[t] for t in trip])
    if not s.solve():
        print('UNSAT/exhausted after', it); break
    m = set(l for l in s.get_model() if l > 0)
    sig = {t: (S[t] in m) for t in trip}
    assert check_signotope(sig, N)
    assert not max_convex(sig, N, k), 'k-gon found by brute force!'
    dec, tree, chi = make_checker(sig)
    P = tuple(range(N))
    ntop = sum(1 for _ in top_partitions(chi, P))
    d = dec(P)
    key = 'dec' if d else ('notop' if ntop == 0 else 'nondec')
    res[key] += 1
    bits = ''.join('1' if sig[t] else '0' for t in trip)
    out.write(f'{key} {ntop} {bits}\n'); out.flush()
    s.add_clause([-S[t] if sig[t] else S[t] for t in trip])
print(N, k, 'models', sum(res.values()), res, 'time %.1f' % (time.time() - t0))
