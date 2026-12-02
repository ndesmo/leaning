# Global (coordinate-descent) optimisation of V_adapt for growing L = prod_{q<=P} q^{e_q}.
# Shows where Lemma B stops certifying. Floats; see crit.exact for exact re-evaluation.
import sys, math
from crit import V, optimise, lemmaA, exact
from asym import primes
pats = {'A': lambda q: {3: 3, 5: 2}.get(q, 1),            # 3^3 5^2 7 11 13 ...
        'B': lambda q: {3: 4, 5: 2, 7: 2}.get(q, 1),
        'D': lambda q: {3: 8, 5: 5, 7: 4, 11: 3, 13: 3, 17: 2, 19: 2, 23: 2}.get(q, 1),
        'C': lambda q: {3: 5, 5: 3, 7: 2, 11: 2, 13: 2}.get(q, 1)}
allow = tuple(sys.argv[2].split('+'))
for name in sys.argv[3:]:
    for P in [int(x) for x in sys.argv[1].split(',')]:
        fac = [(q, pats[name](q)) for q in primes(P)]
        b, s = optimise(fac, rounds=8, allow=allow)
        print('%s P=%3d  log10 L=%.1f  sigma/L=%.3f  V_adapt=%.4f' % (name, P, sum(e*math.log10(q) for q, e in fac),
              math.prod((q**(e+1)-1)/(q**e*(q-1)) for q, e in fac), b), [x[1] if x[0] != 'cond' else 'cond' for x in s], flush=True)
