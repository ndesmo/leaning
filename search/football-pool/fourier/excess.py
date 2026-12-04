"""Signed lattice relaxation in excess form.
x in Z^729 with Bx = 1 + e  <=>  (Fourier, p != 3 local maximality) for every direction u != 0 the three
hyperplane sums E_c(u) = sum_{u.v=c} e(v) are congruent mod |13 - 3 wt(u)|, and sum e = 13M - 729.
Feasibility of e >= 0 (or e = -1 on prescribed holes) for given M.  Any solution is re-checked by
recovering x = B^{-1}(1+e) exactly and testing integrality (check_x)."""
import argparse, itertools, numpy as np
from ortools.sat.python import cp_model
from common6 import digits, Q, N
def directions():
    out = []
    for u in itertools.product(range(3), repeat=N):
        nz = [c for c in u if c]
        if nz and nz[0] == 1: out.append(u)
    return out
DIG = [digits(v) for v in range(Q)]
def build(M, holes=(), t=60, emax=None, workers=16, hint=None, fix_weights=None):
    X = 13 * M - 729
    m = cp_model.CpModel()
    ub = X + len(holes) if emax is None else emax
    e = []
    for v in range(Q):
        if v in holes: e.append(m.NewConstant(-1))
        else: e.append(m.NewIntVar(0, ub, f"e{v}"))
    m.Add(sum(e) == X)
    for u in directions():
        w = sum(1 for c in u if c); mod = abs(13 - 3 * w)
        if mod == 1: continue
        if fix_weights is not None and w not in fix_weights: continue
        E = [[], [], []]
        for v in range(Q):
            E[sum(a * b for a, b in zip(u, DIG[v])) % 3].append(e[v])
        for c in (1, 2):
            k = m.NewIntVar(-X - 3, X + 3, "")
            m.Add(sum(E[c]) - sum(E[0]) == mod * k)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = t; sv.parameters.num_workers = workers
    r = sv.Solve(m)
    sol = [sv.Value(z) for z in e] if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return sv.StatusName(r), sol
def check_x(e):
    """Independent check: solve Bx = 1+e exactly (fraction-free via numpy float + rounding + exact verify)."""
    from common6 import Bmat
    B = Bmat(); rhs = 1 + np.array(e, dtype=np.int64)
    x = np.linalg.solve(B.astype(float), rhs.astype(float))
    xi = np.rint(x).astype(np.int64)
    ok = np.array_equal(B @ xi, rhs) and np.abs(x - xi).max() < 1e-6
    return ok, xi
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--M", type=int, nargs="+", default=[57, 58, 59, 60])
    ap.add_argument("--holes", type=int, default=None, help="distance d: holes at 0 and 1..10..0")
    ap.add_argument("--t", type=float, default=60); ap.add_argument("--emax", type=int, default=None)
    ap.add_argument("--weights", default=None)
    a = ap.parse_args()
    holes = ()
    if a.holes is not None: holes = (0, sum(3 ** i for i in range(a.holes)))
    fw = None if a.weights is None else {int(c) for c in a.weights}
    for M in a.M:
        st, sol = build(M, holes, a.t, a.emax, fix_weights=fw)
        line = f"M={M} holes={a.holes} emax={a.emax} weights={a.weights}: {st}"
        if sol is not None:
            ok, x = check_x(sol)
            sup = [(v, s) for v, s in enumerate(sol) if s]
            line += f" | x integral & Bx=1+e: {ok}, sum x={x.sum()}, x range [{x.min()},{x.max()}], e support {len(sup)}, max e {max(sol)}"
            np.savetxt(f"sol_M{M}_h{a.holes}_emax{a.emax}_w{a.weights}.txt", np.array([sol, x]).T, fmt="%d")
        print(line, flush=True)
