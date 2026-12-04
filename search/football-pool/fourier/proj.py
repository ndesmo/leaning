"""k-coordinate projection of the signed relaxation (exact reformulation of the k-marginal congruences):
y = pi_S(x) in Z^{3^k}, pi_S(Bx) = (B_k + 2(6-k) I) y, marginal of 1 is 3^(6-k).
min sum y  s.t. (B_k + 2(6-k)I) y >= 3^(6-k) (minus #holes projecting to the cell), y integer, y >= lo.
lo = -inf: signed relaxation marginal; lo = 0: nonneg (projection of a true code)."""
import argparse, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
ap = argparse.ArgumentParser(); ap.add_argument("--k", type=int, nargs="+", default=[1, 2, 3, 4, 5])
ap.add_argument("--lo", type=float, default=-np.inf); ap.add_argument("--t", type=float, default=300)
ap.add_argument("--hole2", default=None, help="full 6-digit word of 2nd hole (1st at 0); projected onto first k coords")
ap.add_argument("--M", type=int, default=None, help="feasibility with sum y = M instead of minimisation")
a = ap.parse_args()
for k in a.k:
    cells = list(itertools.product(range(3), repeat=k)); n = len(cells); idx = {c: i for i, c in enumerate(cells)}
    A = np.zeros((n, n))
    for c in cells:
        A[idx[c], idx[c]] += 1 + 2 * (6 - k)
        for i in range(k):
            for s in range(3):
                if s != c[i]:
                    d = list(c); d[i] = s; A[idx[c], idx[tuple(d)]] += 1
    rhs = np.full(n, 3.0 ** (6 - k))
    if a.hole2 is not None:
        rhs[idx[tuple([0] * k)]] -= 1; rhs[idx[tuple(int(ch) for ch in a.hole2[:k])]] -= 1
    cons = [LinearConstraint(A, rhs, np.inf)]
    c = np.ones(n)
    if a.M is not None:
        cons.append(LinearConstraint(np.ones((1, n)), a.M, a.M)); c = np.zeros(n)
    res = milp(c, constraints=cons, integrality=np.ones(n), bounds=Bounds(a.lo, np.inf), options={"time_limit": a.t})
    lp = milp(np.ones(n), constraints=[LinearConstraint(A, rhs, np.inf)], bounds=Bounds(a.lo, np.inf))
    y = None if res.x is None else np.rint(res.x).astype(int)
    print(f"k={k} lo={a.lo} hole2={a.hole2} M={a.M}: status {res.status} obj {None if y is None else y.sum()} dual {getattr(res,'mip_dual_bound',None)} LP {lp.fun:.4f}",
          "" if y is None else f"y range [{y.min()},{y.max()}]", flush=True)
