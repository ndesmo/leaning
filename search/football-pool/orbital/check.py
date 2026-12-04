"""Independent checker for an orbit-IP bound (shares no code with orbital.py).

Builds the group by full closure on tuples, orbits as sets of words, the matrix
c(O,O') = #{u in O : d(u,v) <= 1} for EVERY v in O' (asserted constant), then solves
min sum z with HiGHS (scipy.optimize.milp), a different solver from CP-SAT.
Usage: python check.py n "spec" [claimed_bound]
Spec grammar identical to orbital.py, reimplemented here.
"""
import sys, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def make_map(part, n):
    k, a = part.split(':'); v = list(map(int, a.split(',')))
    def f(x):
        x = list(x)
        if k == 'T':
            return tuple((p + q) % 3 for p, q in zip(x, v))
        if k == 'N':
            return tuple((-x[i]) % 3 if i in v else x[i] for i in range(n))
        if k == 'S':
            i, s, t = v; y = x[:]
            y[i] = {s: t, t: s}.get(x[i], x[i]); return tuple(y)
        if k == 'C':
            y = x[:]
            for j in range(len(v)): y[v[(j + 1) % len(v)]] = x[v[j]]
            return tuple(y)
    return f

def main():
    n = int(sys.argv[1]); spec = sys.argv[2]
    pts = list(itertools.product(range(3), repeat=n))
    gens = []
    for g in spec.split(';'):
        fs = [make_map(p, n) for p in g.split('|') if p]
        def comp(x, fs=fs):
            for f in fs: x = f(x)
            return x
        gens.append({x: comp(x) for x in pts})
    # closure of the group as dicts
    ident = tuple(pts)
    elems = {ident}; todo = [ident]
    idx = {x: i for i, x in enumerate(pts)}
    while todo:
        g = todo.pop()
        for h in gens:
            gh = tuple(h[y] for y in g)
            if gh not in elems: elems.add(gh); todo.append(gh)
    order = len(elems)
    # orbit of x = {g(x)}
    orbit_of = {}; orbs = []
    for i, x in enumerate(pts):
        if x in orbit_of: continue
        O = frozenset(g[i] for g in elems)
        for y in O: orbit_of[y] = len(orbs)
        orbs.append(O)
    k = len(orbs)
    # check isometry of every element
    for g in elems:
        for i in range(0, len(pts), max(1, len(pts)//50)):
            for j in range(len(pts)):
                d1 = sum(a != b for a, b in zip(pts[i], pts[j]))
                d2 = sum(a != b for a, b in zip(g[i], g[j]))
                assert d1 == d2
    dist1 = lambda a, b: sum(p != q for p, q in zip(a, b)) <= 1
    C = np.zeros((k, k), dtype=int)
    for Op in range(k):
        vals = None
        for v in orbs[Op]:
            row = [sum(1 for u in orbs[O] if dist1(u, v)) for O in range(k)]
            if vals is None: vals = row
            assert vals == row, "c not constant"
        C[:, Op] = vals
    sizes = np.array([len(O) for O in orbs])
    assert sizes.sum() == 3 ** n
    res = milp(c=np.ones(k), constraints=LinearConstraint(C, lb=sizes, ub=np.inf),
               integrality=np.ones(k), bounds=Bounds(0, sizes),
               options=dict(time_limit=float(sys.argv[4]) if len(sys.argv) > 4 else 600))
    lp = milp(c=np.ones(k), constraints=LinearConstraint(C, lb=sizes, ub=np.inf), bounds=Bounds(0, sizes))
    print(f"order={order} orbits={k} LP={lp.fun:.4f} HiGHS status={res.status} ({res.message}) opt={res.fun} dualbound={getattr(res,'mip_dual_bound',None)}")
    if len(sys.argv) > 3:
        b = int(sys.argv[3])
        ok = res.status == 0 and round(res.fun) == b
        print("claimed", b, "AGREES" if ok else "DISAGREES/UNRESOLVED")

main()
