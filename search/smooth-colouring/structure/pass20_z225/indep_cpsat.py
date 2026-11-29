"""Pass 20, SECOND, independent checker (OR-tools CP-SAT; shares no code with z225cube.py).

Claim checked: there are no sets A, C in Z_N, N = p^2 q^2, |A| = |C| = pq, with A (+) C = Z_N
and neither A nor C periodic.

Model (written from the definitions, deliberately different from z225cube.py):
  * booleans in_A[x], in_C[x]; sum = pq each.
  * exact cover: for every z, sum_x prod[x][z] == 1 where prod[x][z] <-> in_A[x] and in_C[z-x]
    (full reification, both directions).
  * multiplier lemma (README, Lemma M): for each divisor g of N, g < N, not both
    "A has two elements differing by some d with gcd(d,N)=g" and the same for C.  Encoded by
    integer counts: hasA[g] >= in_A[x] + in_A[x+d] - 1.
  * aperiodicity: for r | N prime, sum_x [in_X[x] and not in_X[x + N/r]] >= 1.
  * case split by which Phi_m divide which factor, encoded with the linear residue-count
    equalities cnt_m(X, r) == cnt_m(X, r + m/r0) (NOT exact vectors: no cubes, no symmetry
    reduction except "Phi_p | A", which is justified by A <-> C symmetry), plus 0 in A, 0 in C.
Usage: python indep_cpsat.py N s1|s2|plain[dropC] [workers] [timelimit]   (dropC = control)
       python indep_cpsat.py 72 ctl72     (negative control: |A|=6,|C|=12 in Z72, expects FEASIBLE)
"""
import sys, time
from math import gcd
from ortools.sat.python import cp_model


def factor(n):
    out, d = [], 2
    while n > 1:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    return out


def check(A, C, N):
    s = sorted((x + y) % N for x in A for y in C)
    if s != list(range(N)):
        return False
    for X in (A, C):
        S = frozenset(X)
        for g in range(1, N):
            if frozenset((x + g) % N for x in S) == S:
                return False
    return True


def main():
    N = int(sys.argv[1]); mode = sys.argv[2]
    dropC = mode.endswith("dropC")        # CONTROL ONLY: C's aperiodicity not required
    mode = mode.replace("dropC", "")
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 3600.0
    ps = factor(N)
    if mode == "ctl72":
        sa, sc = 6, 12
    else:
        p, q = ps
        sa = sc = p * q
    m = cp_model.CpModel()
    A = [m.NewBoolVar(f"A{x}") for x in range(N)]
    C = [m.NewBoolVar(f"C{x}") for x in range(N)]
    m.Add(sum(A) == sa); m.Add(sum(C) == sc)
    m.Add(A[0] == 1); m.Add(C[0] == 1)
    for z in range(N):
        terms = []
        for x in range(N):
            b = m.NewBoolVar("")
            m.AddBoolAnd([A[x], C[(z - x) % N]]).OnlyEnforceIf(b)
            m.AddBoolOr([A[x].Not(), C[(z - x) % N].Not()]).OnlyEnforceIf(b.Not())
            terms.append(b)
        m.AddExactlyOne(terms)
    for g in [g for g in range(1, N) if N % g == 0]:
        hA = m.NewBoolVar(""); hC = m.NewBoolVar("")
        for d in range(1, N):
            if gcd(d, N) != g:
                continue
            for x in range(N):
                m.AddBoolOr([A[x].Not(), A[(x + d) % N].Not(), hA])
                m.AddBoolOr([C[x].Not(), C[(x + d) % N].Not(), hC])
        m.AddBoolOr([hA.Not(), hC.Not()])
    for X in ((A,) if dropC else (A, C)):
        for r in ps:
            h = N // r
            w = []
            for x in range(N):
                b = m.NewBoolVar("")
                m.AddImplication(b, X[x]); m.AddImplication(b, X[(x + h) % N].Not())
                w.append(b)
            m.AddBoolOr(w)
    if mode in ("s1", "s2"):
        p, q = ps
        def phi(X, mm, r0):     # Phi_mm | X, mm = r0^k
            st = mm // r0
            cnt = [sum(X[x] for x in range(N) if x % mm == r) for r in range(mm)]
            for r in range(mm):
                if r + st < mm:
                    m.Add(cnt[r] == cnt[r + st])
        phi(A, p, p); phi(C, p * p, p)
        if mode == "s1":
            phi(A, q, q); phi(C, q * q, q)
        else:
            phi(A, q * q, q); phi(C, q, q)
    sol = cp_model.CpSolver()
    sol.parameters.num_search_workers = workers
    sol.parameters.max_time_in_seconds = tl
    t0 = time.time()
    st = sol.Solve(m)
    dt = time.time() - t0
    name = sol.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        a = [x for x in range(N) if sol.Value(A[x])]; c = [x for x in range(N) if sol.Value(C[x])]
        ok = check(a, c, N) if not dropC else sorted((x + y) % N for x in a for y in c) == list(range(N))
        print(f"N={N} {mode} dropC={dropC}: {name} ({dt:.1f}s) A={a} C={c} recheck={ok}")
        return 10
    print(f"N={N} {mode}: {name} ({dt:.1f}s)")
    return 0 if st == cp_model.INFEASIBLE else 3


if __name__ == "__main__":
    sys.exit(main())
