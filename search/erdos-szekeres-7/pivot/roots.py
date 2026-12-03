"""Several pivots on REAL point sets: for each hull vertex o of a 7-gon-free set P, the Q-set
S_o = P minus o, x-ordered by angle around o (projective normal form, Schroeder Prop. 2.1),
oriented so that S_o has no 6-cap. For each root and both variants v in {1,2} we get U_{o,v},
L_{o,v} as subsets of P. We report, over pairs of (root,variant), the intersection sizes of the
C7-type parts L and of the D-type parts U, and the largest convex polygon / cup / cap (in each
frame) inside the intersections.
Greedy random 7-gon-free sets: add random points while no convex 7-gon appears.
Usage: python roots.py seed nsets"""
import sys, random, math, itertools
from lib import sig_from_points, stats, splits, restrict

def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def hull(P):
    P = sorted(P); lo = []; up = []
    for p in P:
        while len(lo) >= 2 and orient(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and orient(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def maxpoly(P):
    n, s = sig_from_points(P); return stats(s, n)[2]

def greedy(rng, target=26, fails=400):
    P = []
    f = 0
    mode = rng.randrange(3)
    while f < fails and len(P) < target:
        if mode == 0:
            q = (rng.randint(0, 10**6), rng.randint(0, 10**6))
        elif mode == 1:
            x = rng.randint(0, 10**6); q = (x, rng.choice([1, -1]) * (x - 5*10**5)**2 // 10**6 + rng.randint(0, 10**5))
        else:
            r = rng.random() ** 3 * 10**6; th = rng.random() * 2 * math.pi
            q = (int(r * math.cos(th)), int(r * math.sin(th)))
        if any(q[0] == p[0] for p in P): f += 1; continue
        Q = P + [q]
        try:
            ok = maxpoly(Q) <= 6
        except AssertionError:
            ok = False
        if ok: P = Q; f = 0
        else: f += 1
    return P

def frame(P, o):
    """Return list of other points in x-order of the projective image and the Q-signotope."""
    others = [p for p in P if p != o]
    # pick reference direction: a direction d such that all others lie strictly left-turn side... use
    # angle sort around o within the open half-plane given by the hull
    H = hull(P); i = H.index(o); nxt = H[(i + 1) % len(H)]
    base = math.atan2(nxt[1]-o[1], nxt[0]-o[0])
    def ang(p):
        a = math.atan2(p[1]-o[1], p[0]-o[0]) - base
        while a < -1e-12: a += 2 * math.pi
        return a
    others.sort(key=ang)
    N = len(others); sig = {}
    for i, j, k in itertools.combinations(range(N), 3):
        sig[(i, j, k)] = orient(others[i], others[j], others[k]) > 0
    # with o prepended, every triple (o,a,b) a before b ccw-angularly is ccw => cups; so S has no 6-cup.
    sig = {t: not v for t, v in sig.items()}   # y-flip: now no 6-cap (Q7 convention)
    return others, sig

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); T = int(sys.argv[2])
    worst = {}
    for t in range(T):
        P = greedy(rng)
        H = hull(P)
        parts = {}
        for o in H:
            pts, sig = frame(P, o)
            n = len(pts); cu, ca, po = stats(sig, n)
            assert ca <= 5 and po <= 6, (ca, po)
            U1, L1, U2, L2 = splits(sig, n)
            for v, (U, L) in ((1, (U1, L1)), (2, (U2, L2))):
                parts[(o, v)] = ({pts[i] for i in U}, {pts[i] for i in L})
        keys = list(parts)
        maxL = max(len(parts[k][1]) for k in keys); maxU = max(len(parts[k][0]) for k in keys)
        same = []; cross = []
        for k1, k2 in itertools.combinations(keys, 2):
            I = parts[k1][1] & parts[k2][1]
            J = parts[k1][0] & parts[k2][0]
            rec = (len(I), maxpoly(list(I)) if len(I) > 2 else len(I), len(J), maxpoly(list(J)) if len(J) > 2 else len(J))
            (same if k1[0] == k2[0] else cross).append(rec)
        # best 'cover' bound: min over pairs of |U_k1 cup U_k2| + |L_k1 cap L_k2| is trivially |P|-1 for same root
        print(f"set {t}: |P|={len(P)} hull={len(H)} max|U|={maxU} max|L|={maxL} "
              f"same-root L&L={[r[0] for r in same]} polyL&L={[r[1] for r in same]} "
              f"cross-root min/max |L&L|={min(r[0] for r in cross) if cross else '-'}/{max(r[0] for r in cross) if cross else '-'} "
              f"max poly(L&L) cross={max(r[1] for r in cross) if cross else '-'} "
              f"cross |U&U| min/max={min(r[2] for r in cross) if cross else '-'}/{max(r[2] for r in cross) if cross else '-'}", flush=True)
