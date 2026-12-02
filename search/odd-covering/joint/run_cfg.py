import sys, json, time, numpy as np
from solve import *
cfgs = {'mc1': {3: 2, 9: 1, 5: 0, 15: 6, 45: 4, 7: 5, 21: 9, 63: 16, 35: 13, 105: 3, 315: 18},
        'chain0': {d: 0 for d in DIV[1:]}}
name = sys.argv[1]; d7 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
S = setup(d7=d7)
C = covered(cfgs[name]); print(name, 'covered', C.sum(), flush=True)
lb, ub, mu, res = solve(C, S, iters=int(sys.argv[3]) if len(sys.argv) > 3 else 40, verbose=True)
print('RESULT', name, d7, 'LP-lower', lb, 'heur', ub, 'mu(C)', float(C @ mu))
np.save('bulk/mu_%s_%s.npy' % (name, d7), mu)
