"""Pass 4: write a family JSON for cert_gen.py / verify.py with DLLY-Table-2-shaped deltas.

delta_p = min(1/2, scale * A_p/(p-1)) for 5 <= p <= 7993 (A_p from DLLY Table 2, see pass4_tab.py),
delta_p = dmid for 7993 < p <= P1, overrides for listed primes, delta_mid for P1 < p <= 1e7.
usage: python pass4_make.py NAME EXCL CAPS SCALE DMID [OVERRIDES]
  EXCL '7,17' ; CAPS '3:2,5:1' ; SCALE '6/5' ; DMID '71/200' ; OVERRIDES '5:0.3,7:0.25'
"""
import json, sys
from fractions import Fraction as F
import pass4_tab as T
def primes(n):
    b = bytearray([1]) * (n + 1); b[0] = b[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if b[i]: b[i * i::i] = bytearray(len(b[i * i::i]))
    return [i for i in range(n + 1) if b[i]]
name, excl, caps, scale, dmid = sys.argv[1:6]
over = {int(a): F(b).limit_denominator(1000) for a, b in (s.split(':') for s in (sys.argv[6] if len(sys.argv) > 6 else '').split(',') if s)}
excl = [int(x) for x in excl.split(',') if x]
caps = {int(a): int(b) for a, b in (s.split(':') for s in caps.split(',') if s)}
scale, dmid = F(scale), F(dmid)
P1, H = 20000, 10100
g3 = F(2) if 3 not in caps else 1 / (1 - sum(F(1, 3 ** e) for e in range(1, caps[3] + 1)))
delta = {}
for p in primes(P1):
    if p < 5 or p in excl: continue
    d = over[p] if p in over else (min(F(1, 2), scale * F(T.A(p), p - 1)) if p <= 7993 else dmid)
    delta[str(p)] = str(d)
fam = dict(name=name, excluded=excl, caps={str(k): v for k, v in caps.items()}, gamma3=str(g3), H=H, dstar=12,
           P1=P1, kmax=6, delta=delta, delta_mid="1/2")
json.dump(fam, open("families/%s.json" % name, "w"), indent=0)
print("wrote families/%s.json" % name)
