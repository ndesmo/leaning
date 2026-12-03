"""Local-search attempt to falsify the 'consecutive-corner deletion theorem' used by balanced-cut.tex:
  for 17 points in general position and any three consecutive hull corners a,b,c,
  at least one of P-a, P-b, P-c contains a convex hexagon.
Counterexample <=> every convex hexagon of P contains all of a,b,c.
Objective(P) = min over consecutive hull triples of #(convex hexagons not containing {a,b,c}).
Hill-climbs on random point moves; prints the best objective. Weak evidence only.
Usage: python corner_search.py SECONDS [seed]
"""
import sys, time, random, itertools
import numpy as np

N = 17
SUB = np.array(list(itertools.combinations(range(N), 6)))
Q4 = np.array(list(itertools.combinations(range(6), 4)))


def orient(P, a, b, c):
    return (P[b, ..., 0] - P[a, ..., 0]) * (P[c, ..., 1] - P[a, ..., 1]) - \
           (P[b, ..., 1] - P[a, ..., 1]) * (P[c, ..., 0] - P[a, ..., 0])


def hexagons(P):
    X = P[SUB]                       # (m,6,2)
    ok = np.ones(len(SUB), bool)
    for q in Q4:                     # convex iff every 4-subset convex (Caratheodory)
        Y = X[:, q, :]
        s = []
        for t in itertools.combinations(range(4), 3):
            s.append(np.sign((Y[:, t[1], 0] - Y[:, t[0], 0]) * (Y[:, t[2], 1] - Y[:, t[0], 1]) -
                             (Y[:, t[1], 1] - Y[:, t[0], 1]) * (Y[:, t[2], 0] - Y[:, t[0], 0])))
        # 4 points convex iff the 4 sorted-index triple signs are not (+,-,+,-) pattern of a point inside:
        # point d inside abc iff sign(abd)=sign(bcd)=sign(cad)=sign(abc)
        abc, abd, acd, bcd = s
        # inside tests for each of the 4 points
        ins = ((abd == abc) & (bcd == abc) & (-acd == abc)) | \
              ((abc == abd) & (-bcd == abd) & (acd == abd)) | \
              ((-abc == acd) & (bcd == acd) & (abd == acd)) | \
              ((abc == bcd) & (acd == bcd) & (-abd == bcd))
        ok &= ~ins
    return SUB[ok]


def hull(P):
    pts = sorted(range(N), key=lambda i: tuple(P[i]))
    cr = lambda o, a, b: (P[a, 0] - P[o, 0]) * (P[b, 1] - P[o, 1]) - (P[a, 1] - P[o, 1]) * (P[b, 0] - P[o, 0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def objective(P):
    H = hexagons(P)
    h = hull(P)
    best = None
    for i in range(len(h)):
        a, b, c = h[i], h[(i + 1) % len(h)], h[(i + 2) % len(h)]
        cnt = int(np.sum(~((H == a).any(1) & (H == b).any(1) & (H == c).any(1))))
        best = cnt if best is None else min(best, cnt)
    return best, len(H)


if __name__ == '__main__':
    T = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    t0 = time.time(); overall = None; restarts = 0
    while time.time() - t0 < T:
        restarts += 1
        P = rng.random((N, 2)); f, nh = objective(P)
        stall = 0
        while stall < 400 and time.time() - t0 < T:
            Q = P.copy(); i = rng.integers(N)
            Q[i] += rng.normal(0, rng.choice([0.3, 0.05, 0.01]), 2)
            g, gh = objective(Q)
            if g <= f:
                stall = 0 if g < f else stall + 1
                P, f, nh = Q, g, gh
            else:
                stall += 1
            if f == 0:
                np.save('corner_counterexample.npy', P)
                print('COUNTEREXAMPLE candidate saved (check general position!)', flush=True)
                sys.exit(0)
        overall = f if overall is None else min(overall, f)
        print(f'restart {restarts}: final objective {f} (hexagons {nh}); best so far {overall}', flush=True)
    print(f'done: {restarts} restarts, best objective {overall} (0 would be a counterexample)')
