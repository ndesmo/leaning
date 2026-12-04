"""Necessary conditions for the signed relaxation from k-coordinate marginals: the conditions for
directions u supported in a k-set S depend only on the marginal of e on F_3^S. Minimal M such that a
nonneg integer marginal on F_3^k with total X = 13M - 729 satisfies all congruences for u supported in S.
(With holes: marginal = marginal of e+ minus marginal of the hole indicators; e+ >= 0.)"""
import itertools, sys, argparse
from ortools.sat.python import cp_model
ap = argparse.ArgumentParser(); ap.add_argument("--k", type=int, default=2)
ap.add_argument("--M", type=int, nargs="+", default=list(range(57, 64)))
ap.add_argument("--hole2", default=None, help="projection of second hole onto the k coords, e.g. 10 (first hole at 0)")
ap.add_argument("--t", type=float, default=60)
a = ap.parse_args(); k = a.k
cells = list(itertools.product(range(3), repeat=k))
dirs = [u for u in itertools.product(range(3), repeat=k) if any(u) and [c for c in u if c][0] == 1]
for M in a.M:
    X = 13 * M - 729
    m = cp_model.CpModel()
    holes = []
    if a.hole2 is not None:
        holes = [tuple([0] * k), tuple(int(c) for c in a.hole2)]
    n = {c: m.NewIntVar(0, X + 2, str(c)) for c in cells}
    tot = {c: n[c] - holes.count(c) for c in cells}
    m.Add(sum(tot.values()) == X)
    for u in dirs:
        w = sum(1 for c in u if c); mod = abs(13 - 3 * w)
        if mod == 1: continue
        E = [sum(tot[c] for c in cells if sum(x * y for x, y in zip(u, c)) % 3 == r) for r in range(3)]
        for r in (1, 2):
            q = m.NewIntVar(-X - 5, X + 5, ""); m.Add(E[r] - E[0] == mod * q)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = a.t; sv.parameters.num_workers = 8
    r = sv.Solve(m)
    print(f"k={k} M={M} X={X} hole2={a.hole2}: {sv.StatusName(r)}", ({c: sv.Value(n[c]) for c in cells if sv.Value(n[c])} if r in (2, 4) and k <= 3 else ""), flush=True)
