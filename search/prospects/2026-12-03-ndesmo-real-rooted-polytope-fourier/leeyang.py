"""First attack: is the vertex exponential sum of a zonotope a restriction of a Lee-Yang polynomial?

Z = sum_i [-g_i, g_i] in R^3, vertices v_s = sum s_i g_i for some sign vectors s.  For fixed u,
(iz)^3 FT(1_Z)(zu) = sum_s c_s(u) exp(i z <u, v_s>) = w^(-1/2) P_u(w),  w_i = exp(2 i z <u,g_i>),
P_u(w) = sum_s c_s prod_{i: s_i = +1} w_i   (multi-affine in w_1..w_m), generators oriented so <u,g_i> > 0.
If P_u has no zero with all |w_i| < 1 (and, by symmetry, none with all |w_i| > 1) then every zero
of z -> FT(1_Z)(zu) is real.  We sample: fix w_1..w_{m-1} in the open disc, solve the affine
equation for w_m, record min |w_m|.  A value < 1 refutes the Lee-Yang property.
Run:  python leeyang.py              (the test)
      python leeyang.py --unoriented (control: generators left unoriented, so the minimum should fall below 1)
"""
import itertools, sys
import numpy as np
from scipy.spatial import ConvexHull

def vertex_coeffs(G, u):
    m = len(G)
    signs = np.array(list(itertools.product([1, -1], repeat=m)))
    pts = signs @ G
    hull = ConvexHull(pts)
    h = pts @ u
    c = np.zeros(len(pts)); c0 = 0.0
    for s in hull.simplices:
        T = pts[s]; vol6 = abs(np.linalg.det(T))        # apex at the centre 0, height 0
        hh = np.concatenate([[0.0], h[s]])
        for j in range(4):
            d = np.prod([hh[j] - hh[k] for k in range(4) if k != j])
            if j == 0: c0 += vol6 / d
            else: c[s[j - 1]] += vol6 / d
    keep = np.abs(c) > 1e-9 * np.abs(c).max()
    return signs[keep], c[keep], c0

def min_last_modulus(signs, c, rng, samples=200000):
    m = signs.shape[1]
    r = np.sqrt(rng.uniform(0, 1, (samples, m - 1))) ; th = rng.uniform(0, 2*np.pi, (samples, m - 1))
    w = r * np.exp(1j * th)
    # also sample near the torus, where violations would first appear
    w[: samples // 2] = (1 - 10 ** rng.uniform(-6, -1, (samples // 2, m - 1))) * np.exp(1j * th[: samples // 2])
    P0 = np.zeros(samples, complex); P1 = np.zeros(samples, complex)
    for s, cs in zip(signs, c):
        mon = cs * np.prod(np.where(s[:-1] == 1, w, 1.0), axis=1)
        if s[-1] == 1: P1 += mon
        else: P0 += mon
    return np.abs(-P0 / P1).min()

if __name__ == '__main__':
    rng = np.random.default_rng(11)
    oriented = '--unoriented' not in sys.argv
    for m in (3, 4, 5, 6, 7):
        worst = np.inf
        for trial in range(6):
            G = rng.normal(size=(m, 3)); u = rng.normal(size=3)
            if oriented: G = G * np.sign(G @ u)[:, None]      # orient generators so <u,g_i> > 0: then Im z > 0 <=> all |w_i| < 1
            signs, c, c0 = vertex_coeffs(G, u)
            assert abs(c0) < 1e-6 * np.abs(c).max(), c0
            worst = min(worst, min_last_modulus(signs, c, rng))
        print(f'{m} generators: min |w_m| over 6 random (zonotope, direction) pairs x 200000 samples = {worst:.6f}')
