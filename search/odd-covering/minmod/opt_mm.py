"""Float coordinate-descent over (order of first primes, delta_p, reference mode) - exploration only.
usage: python opt_mm.py HYPNAME P1 H  -> prints best and writes bulk/<HYP>_opt.json"""
import sys, json, itertools, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explore_mm as X, dlly_table as T
name = sys.argv[1]; P1 = int(sys.argv[2]); H = int(sys.argv[3])
excl = {'H7': {3, 5, 7}, 'H5': {3, 5}, 'H3': {3}, 'none': set()}[name]
base = {p: float(T.delta(p)) for p in X.E.PR if 5 <= p <= 10 ** 5}
def hyp(modes):
    return {p: (((1,) if p in excl else ()), modes.get(p, 'sub')) for p in (3, 5, 7, 11, 13)}
def total(order, d, modes):
    return X.evaluate(hyp(modes), d, P1=P1, H=H, dm=0.41323, dstar=10, first=order)[0]
best = None
small = [3, 5, 7, 11, 13]
for perm in itertools.permutations([5, 7, 11, 13]):
    order = (3,) + perm
    d = dict(base); d[3] = 0.0
    modes = {3: 'cond'}
    v = total(order, d, modes)
    if best is None or v < best[0]: best = (v, order)
print('best order (table deltas)', best, flush=True)
order = best[1]
d = dict(base); d[3] = 0.0; modes = {3: 'cond'}
cur = total(order, d, modes)
for sweep in range(3):
    for p in list(order) + [17, 19, 23, 29, 31, 37, 41, 43]:
        for m in ('sub', 'cond'):
            if p > 13 and m == 'cond': continue
            old = (d.get(p), modes.get(p, 'sub'))
            modes[p] = m
            for cand in np.clip(d.get(p, .3) + np.array([-.08, -.04, -.02, -.01, 0, .01, .02, .04, .08]), 0, .5):
                d[p] = float(cand); v = total(order, d, modes)
                if v < cur - 1e-9: cur, old = v, (float(cand), m)
            d[p], modes[p] = old
    print(name, 'sweep', sweep, cur, flush=True)
json.dump(dict(name=name, order=order, modes=modes, deltas={p: d[p] for p in list(order) + [17, 19, 23, 29, 31, 37, 41, 43]}, est=cur),
          open('bulk/%s_opt.json' % name, 'w'), indent=0)
v = X.evaluate(hyp(modes), d, P1=100000, H=36000, dm=0.41323, dstar=10, first=order, verbose=True)[0]
print(name, 'FINAL at P1=1e5', v)
