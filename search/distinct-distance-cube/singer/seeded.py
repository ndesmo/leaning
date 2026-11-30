"""CP-SAT minimise n over all cut weights, hinted with the cycle (Sidon mod even M) construction.
usage: python seeded.py m time_limit  [A comma-separated] [M]"""
import sys, itertools, time
from ortools.sat.python import cp_model
from cyc import L
from math import comb
m, tl = int(sys.argv[1]), float(sys.argv[2])
A = [int(x) for x in sys.argv[3].split(",")]; M = int(sys.argv[4]); h = M // 2
# cycle cut weights: arc cut k = {x : (x-k) mod M < h}
side = lambda S, i: 0 if i == 0 else (S >> (i - 1)) & 1
hint = {}
for k in range(h):
    bits = [1 if (x - k) % M < h else 0 for x in A]
    if bits[0]: bits = [1 - b for b in bits]
    S = sum(b << (i - 1) for i, b in enumerate(bits) if i > 0)
    if S: hint[S] = hint.get(S, 0) + 1
n0 = sum(hint.values())
Mo = cp_model.CpModel()
splits = range(1, 2 ** (m - 1))
c = {S: Mo.NewIntVar(0, n0, f"c{S}") for S in splits}
tot = Mo.NewIntVar(comb(m, 2), n0, "n"); Mo.Add(tot == sum(c.values()))
d = []
for i, j in itertools.combinations(range(m), 2):
    v = Mo.NewIntVar(1, n0, ""); Mo.Add(v == sum(c[S] for S in splits if side(S, i) != side(S, j))); d.append(v)
Mo.AddAllDifferent(d)
Mo.Add(tot >= L(m))
for S in splits: Mo.AddHint(c[S], hint.get(S, 0))
Mo.Minimize(tot)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
r = s.Solve(Mo)
print("m", m, "seed n", n0, "L", L(m), s.StatusName(r), "best", s.Value(tot), "bound", s.BestObjectiveBound())
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit()
pts = [""] * m
for S in splits:
    for _ in range(s.Value(c[S])):
        for i in range(m): pts[i] += str(side(S, i))
with open(f"seeded_m{m}.txt", "w") as f: f.write(f"seeded_m{m} {m} {len(pts[0])} {' '.join(pts)}\n")
