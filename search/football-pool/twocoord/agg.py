"""Aggregate ILPs over block sizes. Usage: python agg.py g5file"""
import sys
from ortools.sat.python import cp_model

def load_g(fn):
    lb = {}
    for line in open(fn):
        p = line.split()
        if len(p) >= 4 and p[0] == '5':
            lb[int(p[1])] = int(p[3])  # proven lower bound on g(m)
    return lb

def u4(a): return max(0, 81 - 9 * a)

def g5_lb(g, m):
    if m in g: return g[m]
    return max(0, 243 - 11 * m) if m < 27 else 0

def model_2coord(g, use_rows=True, use_blocks=True, M=None):
    md = cp_model.CpModel()
    a = {(i, j): md.NewIntVar(0, 81, f"a{i}{j}") for i in range(3) for j in range(3)}
    for i in range(3):
        for j in range(3):
            nb = [a[(k, j)] for k in range(3) if k != i] + [a[(i, l)] for l in range(3) if l != j]
            if use_blocks:
                # |U_ij| >= u4(a_ij) and U_ij subset of union of rook-neighbour blocks
                md.Add(81 - 9 * a[(i, j)] <= sum(nb))
    if use_rows:
        # row slices (fix coordinate 1) and column slices (fix coordinate 2): one-coordinate constraints
        r = [md.NewIntVar(0, 243, f"r{i}") for i in range(3)]
        c = [md.NewIntVar(0, 243, f"c{i}") for i in range(3)]
        for i in range(3):
            md.Add(r[i] == sum(a[(i, j)] for j in range(3)))
            md.Add(c[i] == sum(a[(j, i)] for j in range(3)))
        for vec in (r, c):
            for i in range(3):
                gi = md.NewIntVar(0, 243, "")
                md.AddElement(vec[i], [g5_lb(g, m) for m in range(244)], gi)
                md.Add(gi <= sum(vec[k] for k in range(3) if k != i))
    tot = sum(a.values())
    md.Minimize(tot)
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 60
    st = s.Solve(md)
    return s.StatusName(st), int(s.ObjectiveValue()), int(s.BestObjectiveBound()), [[s.Value(a[(i, j)]) for j in range(3)] for i in range(3)]

if __name__ == "__main__":
    g = load_g(sys.argv[1])
    print("g5 lower bounds used:", {m: g5_lb(g, m) for m in range(14, 28)})
    print("blocks only (u4):", model_2coord(g, use_rows=False))
    print("rows/cols only (g5):", model_2coord(g, use_blocks=False))
    print("both:", model_2coord(g))
