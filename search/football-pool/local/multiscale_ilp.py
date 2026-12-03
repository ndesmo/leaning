"""Model D: multi-scale subcube aggregation ILP lower bound for K_3(n,1).

Fix k.  a_y = #codewords in the k-subcube Q_y (y in H(n-k,3), last n-k coordinates fixed to y).
For every face F of H(n-k,3) (some coordinates free, the rest fixed) the union R_F of the Q_y, y in F,
is a (k+s)-subcube (s = #free coords of F).  Lemma C (ARGUMENT.md) applied to R_F:
    b_F := sum over faces F' obtained from F by changing ONE fixed coordinate of S_{F'} >= u_{k+s}(S_F),
where S_F = sum_{y in F} a_y and u_d(a) is any valid lower bound on the number of words of H(d,3)
left uncovered (within H(d,3)) by a words.  Minimise sum a_y with CP-SAT.

u_d is computed exactly (CP-SAT max coverage) for d <= dmax_exact; for larger d we use the valid bound
u_d(a) >= max(0, 3^d - (2d+1) a).  Faces with k+s > dmax_use are skipped.

usage: python multiscale_ilp.py n k dmax_use [time_limit] [dmax_exact]
"""
import sys, os, time, json
from itertools import product
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import ball

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bulk", "umin_cache.json")


def umin_exact(d, tl=600):
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    if str(d) in cache:
        return cache[str(d)]
    N = 3 ** d
    tab = []
    a = 0
    while True:
        if a == 0:
            tab.append(N); a += 1; continue
        m = cp_model.CpModel()
        x = [m.NewBoolVar("") for w in range(N)]
        c = [m.NewBoolVar("") for w in range(N)]
        for w in range(N):
            m.AddBoolOr([x[v] for v in ball(w, d)]).OnlyEnforceIf(c[w])
        m.Add(sum(x) == a)
        m.Maximize(sum(c))
        s = cp_model.CpSolver()
        s.parameters.num_workers = 20
        s.parameters.max_time_in_seconds = tl
        st = s.Solve(m)
        assert st == cp_model.OPTIMAL, (d, a, s.StatusName(st))
        u = N - int(round(s.ObjectiveValue()))
        tab.append(u)
        if u == 0:
            break
        a += 1
    cache[str(d)] = tab
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(cache, open(CACHE, "w"))
    return tab


def utable(d, dmax_exact):
    if d <= dmax_exact:
        return umin_exact(d)
    if d == 5 and os.environ.get("USE_U5"):
        # CP-SAT-bound table from u5_bounds.py, plus u_5(a) >= 1 for a <= 26 (K_3(5,1) = 27, cited)
        tab = json.load(open(os.path.join(os.path.dirname(CACHE), "u5_lb.json")))["table"]
        tab = [max(t, 243 - 11 * a, 1 if a <= 26 else 0) for a, t in enumerate(tab)]
        return tab
    N = 3 ** d
    tab = []
    a = 0
    while True:
        u = max(0, N - (2 * d + 1) * a)
        tab.append(u)
        if u == 0:
            return tab
        a += 1


def solve(n, k, dmax_use, tl=600, dmax_exact=4, extra_tables=None, hint=None):
    m = n - k
    Y = list(product(range(3), repeat=m))
    md = cp_model.CpModel()
    a = {y: md.NewIntVar(0, 3 ** k, "a" + "".join(map(str, y))) for y in Y}
    faces = list(product([0, 1, 2, None], repeat=m))
    S = {}
    for F in faces:
        members = [y for y in Y if all(f is None or f == yi for f, yi in zip(F, y))]
        S[F] = sum(a[y] for y in members)
    tables = {}
    ncons = 0
    for F in faces:
        s = sum(f is None for f in F)
        d = k + s
        if d > dmax_use or s == m:
            continue
        if d not in tables:
            tables[d] = (extra_tables or {}).get(d) or utable(d, dmax_exact)
        tab = tables[d]
        K = len(tab) - 1
        nb = []
        for j, f in enumerate(F):
            if f is None:
                continue
            for e in range(3):
                if e != f:
                    G = list(F); G[j] = e
                    nb.append(S[tuple(G)])
        sv = md.NewIntVar(0, 3 ** d, "")
        md.Add(sv == S[F])
        t = md.NewIntVar(0, K, "")
        md.AddMinEquality(t, [sv, K])
        uv = md.NewIntVar(0, 3 ** d, "")
        md.AddElement(t, tab, uv)
        md.Add(sum(nb) >= uv)
        ncons += 1
    md.Minimize(sum(a.values()))
    sol = cp_model.CpSolver()
    sol.parameters.num_workers = 20
    sol.parameters.max_time_in_seconds = tl
    t0 = time.time()
    st = sol.Solve(md)
    return dict(n=n, k=k, dmax_use=dmax_use, tables=tables, ncons=ncons, status=sol.StatusName(st),
                obj=sol.ObjectiveValue(), bound=sol.BestObjectiveBound(), time=time.time() - t0,
                a={"".join(map(str, y)): sol.Value(a[y]) for y in Y})


if __name__ == "__main__":
    n, k, du = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 600
    dx = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    r = solve(n, k, du, tl, dx)
    print(f"n={n} k={k} dmax_use={du} dmax_exact={dx} cons={r['ncons']} status={r['status']} "
          f"obj={r['obj']} bound={r['bound']} time={r['time']:.1f}s")
    print("tables:", r["tables"])
    print("a:", r["a"])
