# Sanity: for even L that DO have distinct coverings, the criterion must never give V<1.
# Uses check.value with the prime list starting at 2 (slot primes = actual primes), exhaustive tree caps + cond.
import itertools
from check import value
from fractions import Fraction
for fac in [[(2,2),(3,1)], [(2,3),(3,1)], [(2,2),(3,2)], [(2,4),(3,1)], [(2,3),(3,1),(5,1)], [(2,4),(3,2)], [(2,3),(3,2)], [(2,2),(3,1),(5,1)]]:
    ps = [p for p, e in fac]; prof = [e for p, e in fac]
    opts = []
    for i, (p, e) in enumerate(fac):
        o = [list(c) for c in itertools.product(range(p), repeat=e)]
        if i == 0: o.append("cond")
        opts.append(o)
    best = min(value(prof, list(s), ps) for s in itertools.product(*opts))
    L = 1
    for p, e in fac: L *= p**e
    print(L, fac, 'min V =', best, float(best), 'OK' if best >= 1 else 'UNSOUND')
