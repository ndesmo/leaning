# Focus on informative cases: V < 1.5; report max cov/V and the cases where it is tight. python run2.py seed trials
import sys, random
from falsify import *
rng = random.Random(int(sys.argv[1])); trials = int(sys.argv[2])
facs = [[(3,2),(5,1),(7,1)], [(3,3),(5,1)], [(3,2),(5,2),(7,1)], [(3,1),(5,1),(7,1),(11,1)],
        [(3,2),(5,1),(7,1),(11,1)], [(2,2),(3,1)], [(2,3),(3,1)], [(2,2),(3,2)], [(2,2),(3,1),(5,1)], [(3,2),(5,1),(7,2)]]
tot = 0; nv = 0
for fac in facs:
    best = (0, None); cnt = 0
    for t in range(trials):
        schs = rand_sch(fac, rng, True)
        if Vbound(fac, schs)[0] > 1.5: continue
        cls = rand_classes(fac, rng)
        cov, V, viol, sh, st = test(fac, cls, schs, rng, mode=rng.choice(['rand','fewest']))
        cnt += 1
        if viol: nv += 1; print('VIOL', fac, schs, viol[:3])
        r = float(cov/V) if V else 0
        if r > best[0]: best = (r, (schs, float(cov), float(V)))
    print(fac, 'tested', cnt, 'max cov/V %.4f' % best[0], best[1], flush=True)
print('violations', nv)
