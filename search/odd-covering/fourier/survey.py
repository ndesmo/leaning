"""Survey: which odd N with sigma(N)/N - 1 >= 1 does the phase-free moment LP exclude?
usage: python survey.py NMAX KMAX"""
import sys
from fractions import Fraction as Fr
from moments import _divs, U_moments, L_moments, lp_dual, exact_verify
NMAX, K = int(sys.argv[1]), int(sys.argv[2])
import json
exc, tot, certs = [], 0, {}
for N in range(3, NMAX + 1, 2):
    D = _divs(N)
    B1 = sum(Fr(1, d) for d in D if d > 1)
    if B1 < 1:
        continue
    tot += 1
    U, L = U_moments(N, K), L_moments(N, K)
    best = None
    for k in range(2, K + 1):
        r = lp_dual(B1, U, L, len(D) - 1, k)
        if r.fun < -1e-9:
            x = r.x
            c = [Fr(x[0]).limit_denominator(10**6), Fr(x[1]).limit_denominator(10**6)]
            c += [Fr(x[2+2*t] - x[3+2*t]).limit_denominator(10**6) for t in range(k-1)]
            ok, val = exact_verify(c, B1, U, L, len(D) - 1)
            if ok:
                best = (k, val); certs[N] = [str(t) for t in c]; break
    print(N, float(B1), "EXCLUDED deg %d exact %s" % best if best else "-", flush=True)
    if best: exc.append(N)
json.dump(certs, open(f"bulk/certs_{NMAX}_{K}.json", "w"))
print("max B1 excluded:", max((float(sum(Fr(1,d) for d in _divs(n) if d>1)) for n in exc), default=None))
print("total with B1>=1:", tot, "excluded:", len(exc), exc)
