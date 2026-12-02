"""Float (non-rigorous) tail evaluator: sum_{p>=11} L_p when the factor contributed by the
coordinates before 11 is an arbitrary integer random variable Y (dict value->prob) instead of
DLLY's D3*D5*D7.  Same chain as ../distortion/explore2.py (Lemma 2.8 for p<=P1, moments, Lemma 2.10)."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'distortion'))
import explore2 as E, numpy as np

def tail(Y, d0=0.27, dm=0.4, P1=2000, dstar=12, start=11, delta_of=None):
    H = int(0.5 * P1) + 40
    qv = np.zeros(H + 1)
    M = np.ones(E.KMAX + 1)
    for v, pr in Y.items():
        assert v >= 1 and v <= H
        qv[v] += pr
    for k in range(1, E.KMAX + 1):
        M[k] = sum(pr * v ** k for v, pr in Y.items())
    U = np.arange(H + 1, dtype=float)
    tot = 0.0
    order = [int(p) for p in E.PR if start <= p <= P1]
    for p in order:
        d = delta_of(p) if delta_of else d0
        c = 1 / (1 - d); w = 1.0 / (p - 1); a = d / w
        kk = int(math.ceil(a))
        s = np.sum((a - U[1:kk]) * qv[1:kk])
        tot += c * w * (M[1] - a + s)
        qv = E.update(qv, c, p, dstar)
        for k in range(1, E.KMAX + 1): M[k] *= E.mom_mult(c, p, k)
    mid, M3 = E.mid_fast(M, P1, (), dm)
    return tot + mid + E.tail_after_1e7(M3)

def best_tail(Y, grid_d0=(0.2, 0.24, 0.27, 0.3, 0.33), grid_dm=(0.35, 0.4, 0.45)):
    return min(tail(Y, a, b) for a in grid_d0 for b in grid_dm)

def Tlaw(g, q, cap=None, emax=40):
    """law of D=1+T, P(T>=e)=g/q^e (e<=cap)"""
    P = {}
    top = cap if cap is not None else emax
    for e in range(0, top + 1):
        ge = 1.0 if e == 0 else g / q ** e
        gn = g / q ** (e + 1) if e + 1 <= top else 0.0
        P[e + 1] = ge - gn
    return P

def prod(A, B):
    C = {}
    for a, pa in A.items():
        for b, pb in B.items():
            C[a * b] = C.get(a * b, 0) + pa * pb
    return C

def tail_linear(vmax, d0=0.27, dm=0.4, P1=2000, dstar=12, ref=None):
    """Return array t[v] (v=1..vmax): an upper bound for the tail sum when Y = v, built so that
    the bound for a law Y is exactly sum_v P(Y=v) t[v] (moment order k_p fixed per prime from the
    reference law `ref`, which makes the mid-range bound linear).  Float, not rigorous."""
    H = int(0.5 * P1) + 40 + 0
    assert vmax <= int(0.5 * P1)
    order = [int(p) for p in E.PR if 11 <= p <= P1]
    # explicit part, linear: run with qv = basis vectors simultaneously (matrix H+1 x vmax)
    Q = np.zeros((H + 1, vmax + 1)); 
    for v in range(1, vmax + 1): Q[v, v] = 1.0
    Mk = np.array([[float(v) ** k for v in range(vmax + 1)] for k in range(E.KMAX + 1)])
    U = np.arange(H + 1, dtype=float)
    tot = np.zeros(vmax + 1)
    for p in order:
        c = 1 / (1 - d0); w = 1.0 / (p - 1); a = d0 / w
        kk = int(math.ceil(a))
        s = ((a - U[1:kk])[:, None] * Q[1:kk]).sum(0)
        tot += c * w * (Mk[1] - a + s)
        Q = np.stack([E.update(Q[:, j].copy(), c, p, dstar) for j in range(vmax + 1)], 1)
        for k in range(1, E.KMAX + 1): Mk[k] *= E.mom_mult(c, p, k)
    # mid range with fixed k from ref
    if ref is None: ref = {1: 1.0}
    Mref = np.array([sum(pr * v ** k for v, pr in ref.items()) for k in range(E.KMAX + 1)])
    Mref = Mref * Mk[:, 1] / 1.0  # moments after P1 for ref = Mref_init * prod mult (Mk[:,1] is 1*prod)
    pr = E.PR[(E.PR > P1) & (E.PR <= 10 ** 7)].astype(float)
    c = 1 / (1 - dm); a = dm * (pr - 1)
    coef = np.zeros((E.KMAX + 1, len(pr)))
    for k in range(2, E.KMAX + 1):
        lm = np.log1p((2 ** k - 1) * c / pr + (3 ** k - 2 ** k) * c / pr ** 2)
        cum = np.concatenate([[0], np.cumsum(lm)[:-1]])
        coef[k] = np.exp(cum) * (k - 1) ** (k - 1) / (k ** k * a ** (k - 1)) * c / (pr - 1)
        if k == 3: m3fac = np.exp(np.sum(lm))
    kbest = np.argmin(np.where(np.arange(E.KMAX + 1)[:, None] >= 2, Mref[:, None] * coef, np.inf), 0)
    S = np.array([coef[k][kbest == k].sum() for k in range(E.KMAX + 1)])
    mid = (Mk * S[:, None]).sum(0)
    tl = (32 / 27) * Mk[3] * m3fac / (664578 ** 2 * 169 * (26 - 15 + 3))
    t = tot + mid + tl
    t[0] = 0.0
    return t
