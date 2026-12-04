"""Exact CP-SAT: does some set of M words of {0,1,2}^N leave <= k uncovered words?
usage: python cpsat5.py N M k timelimit [workers]
Symmetry breaking (valid, by transitivity of the isometry group on words): word 0 is a codeword.
Prints solver status; FEASIBLE/OPTIMAL comes with a witness that is re-checked here."""
import sys
from ortools.sat.python import cp_model
from lib5 import ballarr, holes
N, M, k, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
wk = int(sys.argv[5]) if len(sys.argv) > 5 else 8
B = ballarr(N); W = 3 ** N
m = cp_model.CpModel()
x = [m.NewBoolVar(f'x{w}') for w in range(W)]
h = [m.NewBoolVar(f'h{w}') for w in range(W)]
for w in range(W):
    m.AddBoolOr([x[int(v)] for v in B[w]] + [h[w]])
m.Add(sum(x) == M); m.Add(sum(h) <= k); m.Add(x[0] == 1)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = T; s.parameters.num_workers = wk
st = s.Solve(m)
name = s.StatusName(st)
line = f'N={N} M={M} k={k} status={name} wall={s.WallTime():.1f}s'
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    C = [w for w in range(W) if s.Value(x[w])]
    line += f' witness_holes={len(holes(C, B))} size={len(C)} words={" ".join(map(str, C))}'
print(line, flush=True)
