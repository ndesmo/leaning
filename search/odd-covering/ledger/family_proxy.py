"""Family-level ceiling on what removing the Thm 2.6 nesting loss could buy (float, NOT rigorous).

For a coordinate q, the one-coordinate comparison replaces E_nu Phi(base + f(x_q)) by the nested
T_q value. For ANY placement, Jensen gives E_nu Phi(base + f) >= Phi(base + E_nu f), and
E_nu f <= (cap) = E[sum_{e<=T_q} S_e]. So replacing the multiplier D_q = 1 + T_q by its mean
E D_q is a floor for every possible sharpening of the coordinate-q comparison ("perfect
spreading"). This script recomputes a family bound (the explore2 chain: Lemma 2.8 for p <= P1,
moment bounds to 1e7, DLLY Lemma 2.10 beyond) with D_q -> E D_q for q in a set A, and also
reports the 'overfull' part c E(wX - 1)_+ (mass the bound charges beyond alpha = 1) for p <= 1000.
usage: python family_proxy.py family.json [A e.g. 3,5]"""
import sys, os, json, math, numpy as np
from fractions import Fraction as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'distortion'))
import explore2 as E


def run(fam, A=()):
    caps = {int(k): v for k, v in fam['caps'].items()}
    excl = set(fam['excluded'])
    g3 = float(F(fam['gamma3'])); P1 = fam['P1']; dstar = fam['dstar']; H = fam['H'] + 400
    dl = {int(k): float(F(v)) for k, v in fam['delta'].items()}; dm = float(F(fam['delta_mid']))
    qv = np.zeros(H + 1); qv[1] = 1.0; M = np.ones(E.KMAX + 1); s = 1.0
    def absorb(g, q):
        nonlocal qv, s
        cap = caps.get(q)
        if q in A:
            m = E.mom_mult(g, q, 1, cap); s *= m
            for k in range(1, E.KMAX + 1): M[k] *= m ** k
        else:
            qv = E.update(qv, g, q, dstar, cap)
            for k in range(1, E.KMAX + 1): M[k] *= E.mom_mult(g, q, k, cap)
    absorb(g3, 3)
    U = np.arange(H + 1, dtype=float)
    tot = 0.0; over = 0.0; parts = {}
    for p in [int(x) for x in E.PR if 5 <= x <= P1 and x not in excl]:
        d = dl[p]; c = 1 / (1 - d)
        w = 1.0 / (p - 1) if p not in caps else (1 - float(p) ** -caps[p]) / (p - 1)
        def Eplus(a):  # E(X - a)_+ for X = s * X', Lemma 2.8 form, X' integer law qv (M[1] = E X)
            a2 = a / s; kk = int(math.ceil(a2))
            assert kk <= H
            return M[1] - a + s * float(np.sum((a2 - U[1:kk]) * qv[1:kk]))
        Lp = c * w * Eplus(d / w)
        tot += Lp; parts[p] = Lp
        if p <= 1000: over += c * w * Eplus(1 / w)
        absorb(c, p)
    mid, M3 = E.mid_fast(M, P1, excl, dm)
    return tot + mid + E.tail_after_1e7(M3), parts, over


if __name__ == "__main__":
    fam = json.load(open(sys.argv[1]))
    A = tuple(int(x) for x in sys.argv[2].split(',')) if len(sys.argv) > 2 and sys.argv[2] else ()
    B, parts, over = run(fam, A)
    small = sum(v for p, v in parts.items() if p <= 13)
    print(f"{fam['name']}: A={A} bound={B:.4f}  stages<=13: {small:.4f}  overfull(p<=1000)={over:.4f}")
