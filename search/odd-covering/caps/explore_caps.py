"""Float exploration (NOT rigorous): DLLY distortion bound with a general starting
3-adic profile (P(T3>=1), P(T3>=2)) = (p1, p2), T3 <= 2 (v3(Q) <= 2).
usage: python explore_caps.py family.json      (deltas/caps from the family file; gamma3 ignored)
"""
import sys, json, math, numpy as np
sys.path.insert(0, '../distortion')
import explore2 as E
from fractions import Fraction as F

def total(fam, p1, p2, dl=None, dm=None):
    caps = {int(k): v for k, v in fam['caps'].items()}; excl = fam['excluded']
    P1 = fam['P1']; H = fam['H']; dstar = 12
    dl = dl or {int(k): float(F(v)) for k, v in fam['delta'].items()}
    dm = dm if dm is not None else float(F(fam['delta_mid']))
    order = [int(p) for p in E.PR if p >= 5 and p not in excl and p <= P1]
    qv = np.zeros(H + 1); qv[1] = 1 - p1; qv[2] = p1 - p2; qv[3] = p2
    M = np.array([1.0] + [(1 - p1) + (p1 - p2) * 2 ** k + p2 * 3 ** k for k in range(1, E.KMAX + 1)])
    U = np.arange(H + 1, dtype=float); ex = 0.0; parts = {}
    for p in order:
        d = dl[p]; c = 1 / (1 - d)
        w = 1.0 / (p - 1) if p not in caps else (1 - float(p) ** -caps[p]) / (p - 1)
        a = d / w; kk = int(math.ceil(a))
        L = c * w * (M[1] - a + np.sum((a - U[1:kk]) * qv[1:kk]))
        ex += L; parts[p] = L
        qv = E.update(qv, c, p, dstar, caps.get(p))
        for k in range(1, E.KMAX + 1): M[k] *= E.mom_mult(c, p, k, caps.get(p))
    mid, M3 = E.mid_fast(M, P1, excl, dm)
    return ex + mid + E.tail_after_1e7(M3), parts

if __name__ == '__main__':
    fam = json.load(open(sys.argv[1]))
    for m in [0.5, 0.52, 0.54, 0.56, 0.58, 0.6]:
        p1, p2 = m, (1 - m) / 2
        print('m=%.2f p1=%.3f p2=%.3f total=%.5f' % (m, p1, p2, total(fam, p1, p2)[0]), flush=True)
    print('nested (1/2,1/6)', total(fam, .5, 1 / 6)[0])
