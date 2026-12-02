# Recompute V for certificates with this folder's own Vbound. python spot.py
import json, random, math
from fractions import Fraction as F
from falsify import Vbound
P = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]
def conv(s): return s if s == 'cond' else tuple(s)
def chk(prof, schs, claimed):
    fac = list(zip(P, prof)); V = Vbound(fac, [conv(s) for s in schs])[0]
    N = math.prod(p**e for p, e in fac); S = math.prod((p**(e+1)-1)//(p-1) for p, e in fac)
    print(prof, 'N=%d abundant=%s' % (N, S >= 2*N), 'V=%s (%.6f) claimed match=%s' % (V, float(V), V == F(claimed)))
d = json.load(open('../floor/cert_9704539845.json'))
for c in d['certs']: chk(*c)
d = json.load(open('../floor/bulk/certs_all_floor.json'))
rng = random.Random(7)
worst = max(d['certs'], key=lambda c: F(c[2]))
for c in rng.sample(d['certs'], 4) + [worst]: chk(*c)
