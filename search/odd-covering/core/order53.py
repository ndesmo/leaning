"""Core value when the comparison order is (5,3) instead of (3,5), and adversary search
against min(V35, V53) (we may pick the order). Float exploration; LP cross-check of V53."""
import numpy as np, sys, random, json
from core import Core
def v53(C, cls, g3, g5):
    _, cov = C.fcost(cls, 1.0)
    u = 1 - cov.mean(axis=0)                       # uncovered fraction of each x5-fibre (over x3)
    f = np.minimum(1, np.maximum(0, 1 - g3 * u)); fs = np.sort(f); k = C.N5 / g5
    n = int(k); return g5 * (fs[:n].sum() + (k - n) * (fs[n] if n < C.N5 else 0)) / C.N5
def both(C, cls, g3, g5): return min(C.value(cls, g3, g5), v53(C, cls, g3, g5))
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2]); C = Core(a, b); rng = random.Random(3); out = {}
    for g3, g5 in [(1, 1), (1, 1.2), (1.25, 1.2), (1.5, 1.2), (1.5, 4/3), (1.8, 4/3), (2, 4/3), (1.25, 1.5), (1, 1.5), (2, 1)]:
        cls = C.random_cls(rng); v = both(C, cls, g3, g5)
        for it in range(3000):
            m = rng.choice(C.mods); i, j = m; old = cls[m]
            cls[m] = (rng.randrange(3 ** i) if i else 0, rng.randrange(5 ** j) if j else 0)
            v2 = both(C, cls, g3, g5)
            if v2 >= v: v = v2
            else: cls[m] = old
        out['%g,%g' % (g3, g5)] = dict(V=v, V35=C.value(cls, g3, g5), V53=v53(C, cls, g3, g5))
        print(g3, round(g5, 3), 'min(V35,V53) >= %.4f' % v, flush=True)
    json.dump(out, open('bulk/order53_%d_%d.json' % (a, b), 'w'), indent=0)
