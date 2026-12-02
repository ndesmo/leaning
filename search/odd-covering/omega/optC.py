"""Variant C (float, NOT rigorous): optional pure-power removal at each prime via DLLY Lemma 2.4:
reference nu_p = uniform on complement of the classes with modulus p^e (m=1), eta = (p-1)/(p-2).
Stage cost c * E( eta*(X - 1)/(p-1) - delta )_+, and gamma_p = c * eta (<= p required)."""
import numpy as np, math, itertools, sys
from scipy.optimize import minimize
from explore import law, conv, ED
from opt import PR

def tot(order, deltas, flags, H):
    dist = np.zeros(H + 1); dist[1] = 1.0
    dist = conv(dist, law(2.0, 3, H)); EX = ED(2.0, 3)
    U = np.arange(H + 1, dtype=float); s_all = 0.0; parts = []
    for p, d, f in zip(order, deltas, flags):
        eta = (p - 1) / (p - 2) if f else 1.0
        c = 1 / (1 - d); w = eta / (p - 1); a = f + d / w; kk = int(math.ceil(a))
        L = c * w * (EX - a + np.sum((a - U[1:kk]) * dist[1:kk]))
        s_all += L; parts.append(L)
        g = c * eta; assert g <= p
        dist = conv(dist, law(g, p, H)); EX *= ED(g, p)
    return s_all, parts

def best(order, flags, dmax=0.5):
    H = 2 * max(order) + 2
    bnds = [(0.0, min(dmax, 1 - (p - 1) / (p - 2) / p * (1 if f else (p - 2) / (p - 1)) - 1e-9)) for p, f in zip(order, flags)]
    bv = None
    for x0 in ([0.35] * len(order), [0.5] * len(order), [0.2] * len(order)):
        x0 = [min(x, b[1]) for x, b in zip(x0, bnds)]
        r = minimize(lambda x: tot(order, x, flags, H)[0], x0, method="L-BFGS-B", bounds=bnds)
        if bv is None or r.fun < bv[0]: bv = (r.fun, r.x)
    return bv

if __name__ == "__main__":
    dmax = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    for k in (6, 7, 8):
        order = PR[1:k]
        res = []
        for flags in itertools.product([0, 1], repeat=len(order)):
            v, x = best(order, flags, dmax)
            res.append((v, flags, x))
        res.sort(key=lambda t: t[0])
        for v, f, x in res[:3]:
            print("k=%d dmax=%.2f %.4f flags %s deltas %s" % (k, dmax, v, f, np.round(x, 3)), flush=True)
