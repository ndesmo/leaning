# Soundness test of Lemma B: for even L that DO admit a distinct covering, every scheme choice and every
# prime order must give V >= 1. (Evidence only.) Coverings exist for L = 12, 24, 36, 48, 60, 72, 120, 144, ...
import itertools, sys
from crit import V, options
def run(fac):
    worst = 9e9; arg = None
    for perm in itertools.permutations(fac):
        opts = [options(p, e, i == 0, dgrid=[k/20 for k in range(1, 20)]) for i, (p, e) in enumerate(perm)]
        for combo in itertools.product(*opts):
            v = V(list(perm), list(combo))
            if v < worst: worst, arg = v, (perm, combo)
    return worst, arg
for fac in [[(2,2),(3,1)], [(2,3),(3,1)], [(2,2),(3,2)], [(2,4),(3,1)], [(2,2),(3,1),(5,1)], [(2,3),(3,2)], [(2,4),(3,2)]]:
    w, a = run(fac); print(fac, 'min V = %.6f' % w, 'OK' if w >= 1 - 1e-12 else 'VIOLATION', a, flush=True)
