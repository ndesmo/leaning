import sys, numpy as np
from solve2 import *
name, d7, d0 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
S = setup(d7=d7, d0=d0)
C = covered(CFGS[name])
lb, ub, mu = solve(C, S, iters=int(sys.argv[4]))
print('RESULT', name, 'd7', d7, 'd0', d0, 'LP-lower %.5f heur-value %.5f mu(C) %.4f' % (lb, ub, float(C @ mu)), flush=True)
