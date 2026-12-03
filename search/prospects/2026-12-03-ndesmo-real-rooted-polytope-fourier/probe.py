"""Real-rootedness of z -> FT(1_P)(z u) for centrally symmetric convex polytopes P in R^3.

g(z) = (iz)^3 * int_P exp(i z <u,x>) dx is an exponential sum  sum_m c_m exp(i z h_m)
(tetrahedra from the centre, Hermite-Genocchi).  P = -P makes g(z)/i real and odd on R.
We count zeros of g in the box |Re z| < R, |Im z| < H by the argument principle and compare
with the number of real zeros found by sign changes; any excess is a non-real zero, which is
then located by Newton's method.   Run:  python probe.py
"""
import itertools, sys
import numpy as np
from scipy.spatial import ConvexHull

def expsum(V, u):
    """frequencies h and coefficients c with g(z) = sum c exp(i z h)."""
    hull = ConvexHull(V)
    cen = V.mean(axis=0)
    hs, cs = [], []
    for s in hull.simplices:
        T = np.vstack([cen, V[s]])
        vol6 = abs(np.linalg.det(T[1:] - T[0]))          # 6 * volume
        h = T @ u
        for j in range(4):
            d = np.prod([h[j] - h[k] for k in range(4) if k != j])
            hs.append(h[j]); cs.append(vol6 / d)
    hs, cs = np.array(hs), np.array(cs)
    # merge equal frequencies
    order = np.argsort(hs); hs, cs = hs[order], cs[order]
    H, C = [hs[0]], [cs[0]]
    for a, b in zip(hs[1:], cs[1:]):
        if abs(a - H[-1]) < 1e-9: C[-1] += b
        else: H.append(a); C.append(b)
    H, C = np.array(H), np.array(C)
    keep = np.abs(C) > 1e-9 * np.abs(C).max()
    return H[keep], C[keep]

def g(z, H, C):  return (C * np.exp(1j * np.multiply.outer(z, H))).sum(-1)
def dg(z, H, C): return (1j * H * C * np.exp(1j * np.multiply.outer(z, H))).sum(-1)

def count_box(H, C, R, Hh, n=400000):
    # rectangle contour, winding number of g
    t = np.linspace(0, 1, n, endpoint=False)
    pts = np.concatenate([-R - 1j*Hh + 2*R*t, R - 1j*Hh + 2j*Hh*t,
                          R + 1j*Hh - 2*R*t, -R + 1j*Hh - 2j*Hh*t])
    w = g(pts, H, C)
    ang = np.unwrap(np.angle(w))
    return int(round((np.angle(w[0]) + 0 - ang[0] + ang[-1] - ang[0] + (np.angle(w[0]/w[-1]))) / (2*np.pi))) if False else int(round((ang[-1] - ang[0] + np.angle(w[0]/w[-1])) / (2*np.pi)))

def real_zeros(H, C, R, n=2000001):
    x = np.linspace(-R, R, n)
    y = (g(x, H, C) / 1j).real
    return int((np.sign(y[1:]) * np.sign(y[:-1]) < 0).sum())

def newton_nonreal(H, C, R, Hh, rng, tries=4000):
    found = []
    z = rng.uniform(-R, R, tries) + 1j * rng.uniform(0.05, Hh, tries)
    for _ in range(60):
        z = z - g(z, H, C) / dg(z, H, C)
    ok = (np.abs(g(z, H, C)) < 1e-8 * np.abs(C).sum()) & (np.abs(z.imag) > 1e-4) & (np.abs(z.real) < R) & (np.abs(z) > 0.5)
    for w in z[ok]:
        w = complex(abs(w.real), abs(w.imag))
        if all(abs(w - f) > 1e-5 for f in found): found.append(w)
    return sorted(found, key=abs)

phi = (1 + 5 ** .5) / 2
def perms_signs(v, even=False):
    out = set()
    ps = [(0,1,2),(1,2,0),(2,0,1)] if even else list(itertools.permutations(range(3)))
    for p in ps:
        for s in itertools.product([1,-1], repeat=3):
            out.add(tuple(s[i]*v[p[i]] for i in range(3)))
    return list(out)
def hexprism():
    return [(np.cos(k*np.pi/3), np.sin(k*np.pi/3), s) for k in range(6) for s in (1,-1)]
def bipyr(n):
    return [(np.cos(2*k*np.pi/n), np.sin(2*k*np.pi/n), 0) for k in range(n)] + [(0,0,1),(0,0,-1)]
BODIES = {
 'cube': perms_signs((1,1,1)),
 'hexagonal prism': hexprism(),
 'octahedron': perms_signs((1,0,0)),
 'cuboctahedron': perms_signs((1,1,0)),
 'rhombic dodecahedron': perms_signs((1,1,1)) + perms_signs((2,0,0)),
 'truncated octahedron': perms_signs((0,1,2)),
 'truncated cube (t=0.3)': perms_signs((1,1,0.7)),
 'icosahedron': perms_signs((0,1,phi), even=True),
 'dodecahedron': perms_signs((1,1,1)) + perms_signs((0,1/phi,phi), even=True),
 'hexagonal bipyramid': bipyr(6),
 'rhombohedron+cap (cube conv with small octahedron)': perms_signs((1,1,1)) + perms_signs((1.2,0,0)),
}
if __name__ == '__main__':
    rng = np.random.default_rng(20261203)
    dirs = [rng.normal(size=3) for _ in range(6)]
    R, Hh = 60.0, 6.0
    for name, V in BODIES.items():
        V = np.array(V, float)
        bad = 0; ex = None
        for u in dirs:
            u = u / np.abs(V @ u).max()          # normalise width: top frequency 1
            H, C = expsum(V, u)
            total = count_box(H, C, R, Hh) - 3      # triple zero of g at 0 is not a zero of the FT
            real = real_zeros(H, C, R)
            if total != real:
                bad += 1
                if ex is None:
                    nr = newton_nonreal(H, C, R, Hh, rng)
                    ex = (total, real, nr[:2])
        print(f'{name:52s} vertices {len(V):2d}  directions with non-real zeros: {bad}/{len(dirs)}', '' if ex is None else f' e.g. zeros in box {ex[0]}, real {ex[1]}, non-real {[f"{w:.5f}" for w in ex[2]]}')
        sys.stdout.flush()
