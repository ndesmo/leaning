# For even L with real distinct coverings: find a covering (random local search), then for EVERY cap scheme
# check (a) the built measure covers mass 1, (b) V >= 1 (Lemma B' must not certify). python even_cov.py seed
import sys, random, itertools
from falsify import *
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def L_of(fac):
    L = 1
    for p, e in fac: L *= p**e
    return L
def uncovered(fac, cls):
    L = L_of(fac); ps = [p for p,_ in fac]
    ds = []
    for ex, a in cls.items():
        d = 1
        for p, x in zip(ps, ex): d *= p**x
        ds.append((d, a))
    return sum(1 for x in range(L) if not any(x % d == a for d, a in ds))
def find_cov(fac):
    cls = rand_classes(fac, rng); u = uncovered(fac, cls); keys = list(cls)
    for it in range(20000):
        if u == 0: return cls
        c2 = dict(cls); ex = rng.choice(keys); d = 1
        for (p,_), x in zip(fac, ex): d *= p**x
        c2[ex] = rng.randrange(d); u2 = uncovered(fac, c2)
        if u2 <= u: cls, u = c2, u2
    return None
for fac in [[(2,2),(3,1)], [(2,3),(3,1)], [(2,2),(3,2)], [(2,4),(3,1)], [(2,2),(3,1),(5,1)], [(2,3),(3,2)]]:
    found = 0; minV = None; bad = 0
    for rep in range(4):
        cls = find_cov(fac)
        if cls is None: continue
        found += 1
        opts = []
        for i, (p, e) in enumerate(fac):
            o = list(itertools.product(range(p), repeat=e))
            if i == 0: o.append('cond')
            opts.append(o)
        for schs in itertools.product(*opts):
            V = Vbound(fac, list(schs))[0]
            cov, V2, viol, _, _ = test(fac, cls, list(schs), rng, rng.choice(['rand','fewest']))
            assert cov == 1, (fac, schs, cov)
            if viol or V < 1: bad += 1; print('BAD', fac, schs, V, viol[:2])
            minV = V if minV is None else min(minV, V)
    print(L_of(fac), fac, 'coverings tested', found, 'min V', minV, 'bad', bad, flush=True)
