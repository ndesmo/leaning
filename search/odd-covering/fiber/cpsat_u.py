"""Compute u(M) (min uncovered points of Z/M using one class per divisor d>1) with CP-SAT.
Symmetry breaking: translation x -> x+c lets us fix a_M' = 0 for the largest proper... we fix the class of
the smallest divisor >1 to residue 0 (translation acts transitively on its residues).
Usage: python cpsat_u.py M [M ...] [--time T]
Prints: M, best found (upper bound on u), solver lower bound, status.  [numerical: solver]
"""
import sys, time
from ortools.sat.python import cp_model

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def solve(M, tl=60.0, workers=8):
    ds = [d for d in divisors(M) if d > 1]
    m = cp_model.CpModel()
    x = {d: [m.NewBoolVar(f"x{d}_{a}") for a in range(d)] for d in ds}
    for d in ds:
        m.AddExactlyOne(x[d])
    if ds:
        m.Add(x[ds[0]][0] == 1)
    unc = []
    for p in range(M):
        u = m.NewBoolVar(f"u{p}")
        # u >= 1 - sum covering
        m.AddBoolOr([u] + [x[d][p % d] for d in ds])
        unc.append(u)
    m.Minimize(sum(unc))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = workers
    t0 = time.time()
    st = s.Solve(m)
    sol = {d: next(a for a in range(d) if s.Value(x[d][a])) for d in ds} if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return int(s.ObjectiveValue()), int(s.BestObjectiveBound()), s.StatusName(st), time.time() - t0, sol

if __name__ == "__main__":
    tl = 60.0
    args = sys.argv[1:]
    if "--time" in args:
        i = args.index("--time"); tl = float(args[i + 1]); args = args[:i] + args[i + 2:]
    for a in args:
        M = int(a)
        ub, lb, st, dt, sol = solve(M, tl)
        print(f"{M},{ub},{lb},{st},{dt:.1f},{sol}", flush=True)
