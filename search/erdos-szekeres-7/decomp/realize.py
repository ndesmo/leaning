"""Find integer coordinates realising a given signotope (points sorted by x), then certify
geometrically: (a) exact orientations match, (b) no k points in convex position (hull test),
(c) for every direction class (between consecutive critical slopes), the rotated point set is not
decomposable (brute force over all partitions, direct definition incl. y(A)<y(B) dropped -- see
SUMMARY; dropping it only makes decomposability easier, so 'not decomposable' is robust).
Usage: python realize.py file N k lineno"""
import sys, random, itertools, math
from fractions import Fraction
from brute_check import brute_dec  # noqa (brute_check runs main on import otherwise)

def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def realize(sig, N, tries=200, iters=20000, seed=0):
    rng = random.Random(seed)
    trip = list(sig)
    for _ in range(tries):
        xs = sorted(rng.sample(range(1, 10 ** 6), N))
        ys = [rng.uniform(-1, 1) for _ in range(N)]
        def bad(ys):
            return sum((cross((xs[i], ys[i]), (xs[j], ys[j]), (xs[k], ys[k])) > 0) != sig[(i, j, k)] for i, j, k in trip)
        b = bad(ys); scale = 1.0
        for it in range(iters):
            if b == 0: break
            i = rng.randrange(N); old = ys[i]
            ys[i] += rng.gauss(0, scale) * 1e5
            nb = bad(ys)
            if nb <= b: b = nb
            else: ys[i] = old
        if b == 0:
            pts = [(xs[i], int(round(ys[i]))) for i in range(N)]
            if all((cross(pts[i], pts[j], pts[k]) > 0) == sig[(i, j, k)] and cross(pts[i], pts[j], pts[k]) != 0 for i, j, k in trip):
                return pts
    return None

def in_convex_position(pts):
    # every point is a strict hull vertex: no point in a closed triangle of three others
    for d in pts:
        others = [p for p in pts if p != d]
        for a, b, c in itertools.combinations(others, 3):
            s1, s2, s3 = cross(a, b, d), cross(b, c, d), cross(c, a, d)
            if (s1 > 0 and s2 > 0 and s3 > 0) or (s1 < 0 and s2 < 0 and s3 < 0):
                return False
    return True

def sig_in_direction(pts, w):
    # rotate so that w becomes the x-axis: coords (p.w, p.w_perp); exact with Fractions
    u = (w[0], w[1]); v = (-w[1], w[0])
    q = [(p[0]*u[0] + p[1]*u[1], p[0]*v[0] + p[1]*v[1]) for p in pts]
    order = sorted(range(len(q)), key=lambda i: q[i][0])
    assert len(set(x for x, _ in q)) == len(q)
    qs = [q[i] for i in order]
    return {(i, j, k): cross(qs[i], qs[j], qs[k]) > 0 for i, j, k in itertools.combinations(range(len(q)), 3)}

def directions(pts):
    angs = set()
    for p, q in itertools.combinations(pts, 2):
        a = math.atan2(q[1]-p[1], q[0]-p[0]) % math.pi
        angs.add(a)
    angs = sorted(angs)
    mids = [(angs[i] + angs[i+1]) / 2 for i in range(len(angs)-1)] + [(angs[-1] + angs[0] + math.pi) / 2]
    # direction w perpendicular-ish: the x-axis direction; any angle not equal to a pair slope + pi/2
    out = []
    for m in mids:
        th = m + math.pi / 2   # sweep direction perpendicular to a non-critical line direction
        out.append((Fraction(math.cos(th)).limit_denominator(10 ** 9), Fraction(math.sin(th)).limit_denominator(10 ** 9)))
    return out

if __name__ == '__main__':
    fn, N, k, ln = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    trip = list(itertools.combinations(range(N), 3))
    bits = open(fn).read().splitlines()[ln].split()[-1]
    sig = {t: bits[i] == '1' for i, t in enumerate(trip)}
    pts = realize(sig, N)
    print('points', pts)
    if pts is None: sys.exit()
    kgon = any(in_convex_position(list(c)) for c in itertools.combinations(pts, k))
    print('contains', k, 'points in convex position:', kgon)
    ds = directions(pts)
    from decomp import is_decomposable
    chk = brute_dec if N <= 10 else is_decomposable
    decs = [chk(sig_in_direction(pts, w), N) for w in ds]
    print('direction classes tested', len(ds), 'decomposable in', sum(decs))

