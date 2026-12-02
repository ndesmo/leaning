"""Check: for random real point sets, (1) every straight rotation's order is among the abstract cuts,
(2) the classical ES construction / a deep-below construction is decomposable."""
import random, itertools, math
from directions import enumerate_cuts, order_from_cut
from decomp import is_decomposable

def sig_of(pts):
    pts = sorted(pts)
    N = len(pts)
    def cr(a, b, c):
        return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    return {(i, j, k): cr(pts[i], pts[j], pts[k]) > 0 for i, j, k in itertools.combinations(range(N), 3)}, pts

rng = random.Random(0)
for trial in range(30):
    N = rng.randint(4, 7)
    pts = [(rng.random(), rng.random()) for _ in range(N)]
    sig, pts = sig_of(pts)
    cuts = enumerate_cuts(sig, N)
    orders = {tuple(order_from_cut(T, N)) for T in cuts}
    for _ in range(200):
        th = rng.uniform(-math.pi / 2, math.pi / 2)
        w = (math.cos(th), math.sin(th))
        o = tuple(sorted(range(N), key=lambda i: pts[i][0]*w[0] + pts[i][1]*w[1]))
        assert o in orders or tuple(reversed(o)) in orders, (trial, o)
print('straight directions are cuts: OK')

# deep-below sanity: A = small cluster at origin, B = small cluster far above
def cluster(c, n, eps):
    return [(c[0] + eps*rng.random(), c[1] + eps*rng.random()) for _ in range(n)]
pts = cluster((0, 0), 3, 1.0) + cluster((0.3, 1000), 3, 1.0)
sig, pts = sig_of(pts)
print('two far clusters decomposable:', is_decomposable(sig, len(pts)))
