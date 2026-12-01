# Hill-climb class assignments to maximise (covered mass - V), and separately the per-stage and comparison gaps.
# python adversary.py seed iters
import sys, random
from falsify import *
rng = random.Random(int(sys.argv[1])); iters = int(sys.argv[2])
cases = [([(3,2),(5,1),(7,1)], ['cond',(2,),(4,)]), ([(3,2),(5,1),(7,1)], [(1,1),(2,),(3,)]),
         ([(3,3),(5,1)], ['cond',(3,)]), ([(3,1),(5,1),(7,1),(11,1)], ['cond',(2,),(3,),(6,)]),
         ([(3,2),(5,2),(7,1)], ['cond',(2,3),(4,)]), ([(3,2),(5,1),(7,2)], [(1,1),(2,),(3,3)]),
         ([(2,2),(3,1)], [(1,1),(2,)]), ([(2,3),(3,1)], [(1,1,1),(2,)]), ([(2,2),(3,2)], ['cond',(2,2)]),
         ([(3,2),(5,1),(7,1),(11,1)], ['cond',(2,),(3,),(5,)])]
nv = 0
for fac, schs in cases:
    V = Vbound(fac, schs)[0]
    def score(cls):
        r = random.Random(0)
        cov, V_, viol, sh, st = test(fac, cls, schs, r, 'fewest')
        stg = max((sh[i] - sum(st[i])) for i in range(len(fac)))
        return cov - V, stg, viol, cov
    cls = rand_classes(fac, rng); s = score(cls)
    keys = list(cls)
    for it in range(iters):
        c2 = dict(cls); 
        for _ in range(rng.randint(1, 3)):
            ex = rng.choice(keys); d = 1
            for (p,_), x in zip(fac, ex): d *= p**x
            c2[ex] = rng.randrange(d)
        s2 = score(c2)
        if s2[2]: nv += 1; print('VIOL', fac, schs, s2[2][:3]); break
        if (s2[0], s2[1]) >= (s[0], s[1]): cls, s = c2, s2
    print(fac, schs, 'V=%.4f best cov=%.4f cov-V=%.4f max stage gap=%.4f' % (float(V), float(s[3]), float(s[0]), float(s[1])), flush=True)
print('violations', nv)
