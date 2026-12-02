# Hill-climb class assignments to maximise the comparison gap max_{l,c} E(N_l-c)_+ - E(D-c)_+ (must stay <= 0).
# python adv_compare.py seed iters
import sys, random
from falsify import *
rng = random.Random(int(sys.argv[1])); iters = int(sys.argv[2])
cases = [([(3,2),(5,1),(7,1),(11,1)], ['cond',(2,),(3,),(5,)]), ([(3,3),(5,2),(7,1)], [(1,1,1),(2,2),(3,)]),
         ([(3,2),(5,2),(7,1)], ['cond',(1,1),(1,)]), ([(3,1),(5,1),(7,1),(11,1)], [(0,),(0,),(0,),(0,)])]
for fac, schs in cases:
    V, st, Ds = Vbound(fac, schs)
    def gap(cls):
        _, _, sN = build(fac, cls, schs, random.Random(0), 'fewest')
        g = -10**9
        for i, (p, e) in enumerate(fac):
            for l in range(1, e+1):
                for c in range(0, 30):
                    a = sum(m*(n-c) for n, m in sN[i][l].items() if n > c)
                    b = sum(m*(n-c) for n, m in Ds[i].items() if n > c)
                    if c > 0 or True: g = max(g, a - b) if a > 0 else g
        return g
    cls = rand_classes(fac, rng); g = gap(cls); keys = list(cls)
    for it in range(iters):
        c2 = dict(cls); ex = rng.choice(keys); d = 1
        for (p,_), x in zip(fac, ex): d *= p**x
        c2[ex] = rng.randrange(d); g2 = gap(c2)
        if g2 >= g: cls, g = c2, g2
    print(fac, schs, 'max comparison gap', g, float(g), 'VIOLATION' if g > 0 else 'ok', flush=True)
