"""Try to realize a signotope (cup='1' means orient(i,j,k)>0 for x-sorted i<j<k) by real points.
Hinge-loss gradient descent with random restarts (numpy). On success writes integer coordinates
into the certificate ('points') after exact re-verification with Python integers.
usage: python realize.py cert.json [restarts] [seed]"""
import sys, json, itertools as it
import numpy as np
d = json.load(open(sys.argv[1])); N = d['N']
R = int(sys.argv[2]) if len(sys.argv) > 2 else 200
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
T = np.array(list(it.combinations(range(N), 3)))
sg = np.array([1.0 if b == '1' else -1.0 for b in d['sig']])
I, J, K = T[:, 0], T[:, 1], T[:, 2]


def orient(P):
    return ((P[J, 0] - P[I, 0]) * (P[K, 1] - P[I, 1]) - (P[J, 1] - P[I, 1]) * (P[K, 0] - P[I, 0]))


def exact_ok(Q):
    for (i, j, k), s in zip(T.tolist(), sg):
        o = (Q[j][0] - Q[i][0]) * (Q[k][1] - Q[i][1]) - (Q[j][1] - Q[i][1]) * (Q[k][0] - Q[i][0])
        if o == 0 or (o > 0) != (s > 0):
            return False
    return all(Q[i][0] < Q[i + 1][0] for i in range(N - 1))


for r in range(R):
    x = np.sort(rng.uniform(-1, 1, N)); y = rng.uniform(-1, 1, N)
    P = np.stack([x, y], 1)
    # initialise y to roughly follow cups: parabola + noise
    P[:, 1] = rng.uniform(0, 1) * P[:, 0] ** 2 + 0.3 * y
    lr = 0.02
    for step in range(4000):
        o = orient(P) * sg
        viol = o < 1e-3
        if not viol.any():
            break
        g = np.zeros_like(P)
        w = viol.astype(float) * sg
        # d orient / d points
        ax, ay = P[I, 0], P[I, 1]; bx, by = P[J, 0], P[J, 1]; cx, cy = P[K, 0], P[K, 1]
        np.add.at(g[:, 0], I, w * (-(cy - ay) + (by - ay)))
        np.add.at(g[:, 1], I, w * (-(bx - ax) * -1 * 0 + (-(bx - ax)) * 1 * 0 + (cx - ax) - (bx - ax)))
        np.add.at(g[:, 0], J, w * (cy - ay)); np.add.at(g[:, 1], J, w * (-(cx - ax)))
        np.add.at(g[:, 0], K, w * (-(by - ay))); np.add.at(g[:, 1], K, w * (bx - ax))
        P += lr * g
        # keep x order
        P[:, 0] = np.maximum.accumulate(P[:, 0] + np.arange(N) * 1e-9)
    o = orient(P) * sg
    if (o > 0).all():
        for scale in (10 ** 6, 10 ** 8, 10 ** 10):
            Q = [(int(round(p[0] * scale)), int(round(p[1] * scale))) for p in P]
            if exact_ok(Q):
                d['points'] = Q
                json.dump(d, open(sys.argv[1], 'w'))
                print('REALIZED at restart', r, 'scale', scale)
                sys.exit(0)
print('not realized in', R, 'restarts')
