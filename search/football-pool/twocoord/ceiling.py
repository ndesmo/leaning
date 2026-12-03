"""Ceiling for aggregate models: plug UPPER bounds of g (from heuristics) — since g_true <= g_ub, the optimum
with g_ub is >= the optimum with the true g, so it upper-bounds what any such aggregate model can prove."""
from ortools.sat.python import cp_model
GUB = {17: 56, 18: 45, 19: 42, 20: 39, 21: 37, 22: 32, 23: 26, 24: 20, 25: 14, 26: 7, 27: 0}
def g(m): return GUB.get(m, max(0, 243 - 11 * m) if m < 17 else 0)
def solve(rows=True, cols=True, blocks=True, one_coord_only=False):
    md = cp_model.CpModel()
    a = {(i, j): md.NewIntVar(0, 81, "") for i in range(3) for j in range(3)}
    if blocks:
        for i in range(3):
            for j in range(3):
                md.Add(81 - 9 * a[(i, j)] <= sum(a[(k, j)] for k in range(3) if k != i) + sum(a[(i, l)] for l in range(3) if l != j))
    tab = [g(m) for m in range(244)]
    vecs = []
    if rows: vecs.append([sum(a[(i, j)] for j in range(3)) for i in range(3)])
    if cols: vecs.append([sum(a[(j, i)] for j in range(3)) for i in range(3)])
    for vec in vecs:
        vv = [md.NewIntVar(0, 243, "") for _ in range(3)]
        for i in range(3): md.Add(vv[i] == vec[i])
        for i in range(3):
            gi = md.NewIntVar(0, 243, ""); md.AddElement(vv[i], tab, gi)
            md.Add(gi <= sum(vv[k] for k in range(3) if k != i))
    md.Minimize(sum(a.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    st = s.Solve(md)
    return s.StatusName(st), s.ObjectiveValue(), [[s.Value(a[(i, j)]) for j in range(3)] for i in range(3)]
print("one coordinate (rows) only, g_ub:", solve(cols=False, blocks=False))
print("rows+cols, g_ub:", solve(blocks=False))
print("rows+cols+blocks, g_ub:", solve())
