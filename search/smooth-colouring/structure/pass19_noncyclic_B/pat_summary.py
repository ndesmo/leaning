#!/usr/bin/env python3
"""pat_summary.py PATJSON -- print classes of a zpat output as (#zero characters, orbit size)."""
import sys, json
from common import Group
p = json.load(open(sys.argv[1])); g = Group(tuple(p['M']))
from math import gcd
def phi(d): return sum(1 for k in range(1, d + 1) if gcd(k, d) == 1)
cl = []
for c in p['classes']:
    nz = 0
    for i in c['Z']:
        d = 1
        for x in g.kdims(g.X[i]): d *= x
        nz += phi(d)
    cl.append((nz, c['orbit']))
print("PIPE  M=%s b=%d classes=%d %s complete=%s" % (tuple(p['M'][:-1]), p['b'], len(cl), sorted(cl), p.get('complete')))
