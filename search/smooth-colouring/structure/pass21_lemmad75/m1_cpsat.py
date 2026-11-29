#!/usr/bin/env python3
"""m1_cpsat.py -- Method 1 (CP-SAT, own code, no imports from other passes).
For d in {15,45,75}: enumerate ALL c: Z_d -> Z>=0 with sum c = s and Phi_d | c(x) (i.e. c(zeta_d)=0),
cubed by the mod-3 projection (n0,n1,n2), n_u = sum_{t = u mod 3} c_t (every c lies in exactly one cube).
Each cube: CP-SAT enumerate_all_solutions, 1 worker; status must be OPTIMAL (= search exhausted).
Then for every solution test exactly whether c vanishes at the order-a and order-b characters.
Lemma D <=> no solution is nonvanishing at both.
Usage: python m1_cpsat.py d s [procs]   -> prints summary, writes sols_m1_d{d}_s{s}.txt (sorted)."""
import sys, itertools, hashlib
from multiprocessing import Pool
from ortools.sat.python import cp_model

def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i + j] += x * y
    return r

def pdivexact(num, den):            # integer polys, low degree first, den monic
    num = num[:]; q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = num[i + len(den) - 1]
        for j, y in enumerate(den): num[i + j] -= q[i] * y
    assert all(v == 0 for v in num), "inexact"
    return q

_cyc = {}
def cyclo(n):                       # Phi_n via x^n - 1 = prod_{e|n} Phi_e
    if n not in _cyc:
        den = [1]
        for e in range(1, n):
            if n % e == 0: den = pmul(den, cyclo(e))
        _cyc[n] = pdivexact([-1] + [0] * (n - 1) + [1], den)
    return _cyc[n]

def reduction_rows(n, period):
    """rows R (deg Phi_n x period): column t = coefficients of x^(t mod n) mod Phi_n, with t in Z_period"""
    P = cyclo(n); deg = len(P) - 1
    cols = []
    for t in range(period):
        e = t % n; v = [0] * max(e + 1, deg); v[e] = 1
        for i in range(len(v) - 1, deg - 1, -1):     # reduce degree i term
            co = v[i]
            if co:
                for j, y in enumerate(P): v[i - deg + j] -= co * y
        cols.append(v[:deg])
    return [[cols[t][k] for t in range(period)] for k in range(deg)]

def vanishes(c, n):
    R = reduction_rows(n, len(c)) if (n, len(c)) not in _R else _R[(n, len(c))]
    _R[(n, len(c))] = R
    return all(sum(r[t] * c[t] for t in range(len(c)) if r[t]) == 0 for r in R)
_R = {}

class Col(cp_model.CpSolverSolutionCallback):
    def __init__(s, c): super().__init__(); s.c = c; s.out = []
    def on_solution_callback(s): s.out.append(tuple(s.Value(v) for v in s.c))

def cube(args):
    d, s, n3, n5 = args
    m = cp_model.CpModel(); c = [m.NewIntVar(0, s, "c%d" % t) for t in range(d)]
    m.Add(sum(c) == s)
    for r in reduction_rows(d, d): m.Add(sum(r[t] * c[t] for t in range(d) if r[t]) == 0)
    for u in range(3): m.Add(sum(c[t] for t in range(d) if t % 3 == u) == n3[u])
    if n5 is not None:   # sub-cube: also fix the mod-5 projection
        for u in range(5): m.Add(sum(c[t] for t in range(d) if t % 5 == u) == n5[u])
    sv = cp_model.CpSolver(); sv.parameters.enumerate_all_solutions = True; sv.parameters.num_workers = 1
    cb = Col(c); st = sv.Solve(m, cb)
    return (n3, n5), sv.StatusName(st), cb.out

if __name__ == "__main__":
    d, s = int(sys.argv[1]), int(sys.argv[2]); procs = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    a = {15: 3, 45: 9, 75: 3}[d]; b = d // a
    # cubes: mod-3 projection n3; the balanced cube n3 = (s/3,)*3 (if s % 3 == 0) is split further by
    # the mod-5 projection n5 (all compositions of s into 5 parts), so the cubes still partition the space.
    cubes = []
    for n3 in itertools.product(range(s + 1), repeat=3):
        if sum(n3) != s: continue
        if d == 75 and s % 3 == 0 and n3 == (s // 3,) * 3:
            cubes += [(d, s, n3, n5) for n5 in itertools.product(range(s + 1), repeat=5) if sum(n5) == s]
        else: cubes.append((d, s, n3, None))
    sols = []; bad_status = []
    with Pool(procs) as pool:
        for i, (n3, st, out) in enumerate(pool.imap_unordered(cube, cubes, chunksize=8)):
            if i % 250 == 0: print("  progress %d/%d cubes, %d solutions so far" % (i, len(cubes), len(sols)), file=sys.stderr, flush=True)
            if st not in ("OPTIMAL", "INFEASIBLE"): bad_status.append((n3, st))
            sols += out
    assert len(set(sols)) == len(sols)
    for c in sols: assert vanishes(list(c), d)         # independent re-check of every solution
    both = [c for c in sols if not vanishes(list(c), a) and not vanishes(list(c), b)]
    na = sum(1 for c in sols if not vanishes(list(c), a)); nb = sum(1 for c in sols if not vanishes(list(c), b))
    sols.sort(); h = hashlib.sha256(repr(sols).encode()).hexdigest()[:16]
    with open("sols_m1_d%d_s%d.txt" % (d, s), "w") as f:
        for c in sols: f.write(" ".join(map(str, c)) + "\n")
    print("M1 d=%d a=%d b=%d s=%d: cubes %d, non-exhausted cubes %s; #solutions of {sum=s, Phi_d|c} = %d (sha %s);"
          " nonvanishing at a: %d, at b: %d, at BOTH (Lemma D counterexamples): %d"
          % (d, a, b, s, len(cubes), bad_status or "none", len(sols), h, na, nb, len(both)))
    if both: print("  example counterexample:", both[0])
