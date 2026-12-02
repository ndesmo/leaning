"""Float: scalar DLLY bound for the family v3<=2, v5<=1 (7 and everything else allowed)."""
from tailf import *
import itertools
def stage(Y, p, d, w):
    c = 1 / (1 - d); a = d / w
    return c * w * sum(pr * max(v - a, 0) for v, pr in Y.items())
best = None
g3 = 9 / 5
Y3 = Tlaw(g3, 3, 2)
for d5 in [0.15, 0.2, 0.25, 0.3, 1/3]:
    L5 = stage(Y3, 5, d5, 1 / 5)
    Y35 = prod(Y3, Tlaw(1 / (1 - d5), 5, 1))
    for d7 in [0.2, 0.25, 0.3, 1/3, 0.36, 0.4]:
        L7 = stage(Y35, 7, d7, 1 / 6)
        Y357 = prod(Y35, Tlaw(1 / (1 - d7), 7, None))
        F = best_tail(Y357)
        tot = L5 + L7 + F
        print('d5=%.3f d7=%.3f L5=%.4f L7=%.4f F=%.4f tot=%.4f' % (d5, d7, L5, L7, F, tot), flush=True)
        if best is None or tot < best[0]: best = (tot, d5, d7, L5, L7, F)
print('BEST', best)
# floor: 3,5,7 uniform (gamma=1), no stage cost at 5,7
Yu = prod(prod(Tlaw(1, 3, 2), Tlaw(1, 5, 1)), Tlaw(1, 7, None))
print('FLOOR tail with 3,5,7 uniform caps (gamma=1):', best_tail(Yu))
