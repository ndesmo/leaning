"""local search for core configurations (one class per d|315, d>1) with large covered set"""
import numpy as np, random
from core315 import *
def search(seed):
    rng = random.Random(seed)
    r = {d: rng.randrange(d) for d in DIV[1:]}
    best = covered(r).sum(); ch = True
    while ch:
        ch = False
        for d in DIV[1:]:
            for x in range(d):
                s = dict(r); s[d] = x; v = covered(s).sum()
                if v > best: r, best, ch = s, v, True
    return best, r
res = sorted((search(s) for s in range(60)), key=lambda z: -z[0])
for b, r in res[:5]: print(b, b / 315, r)
