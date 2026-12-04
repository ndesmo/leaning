"""Independent checker for the fiber/product capacity certificates.

Written from the definitions; shares no code with search.py / product.py.

Input: a chain file (CSV with columns M, LB, method) where method is one of
   "u(1)=1", "count", "base", "split A=.. N=.. LB(A)=.. LB(N)=..".
and a candidates file (CSV with column L, LB).

Checks, for every row of the chain:
  * u(1)=1            : M == 1 and LB <= 1.
  * count             : LB <= max(0, M - sum_{d|M, d>1} M/d).
  * base              : LB <= exact value listed in the exact table given with --exact (must exist).
  * split A N         : A*N == M, gcd(A,N) == 1, A>1, N>1, rows for A and N exist with
                        LB(A) >= quoted, LB(N) >= quoted, and
                        LB <= min over integers s in [LB(A), A], t in [LB(N), N] of s*t - G_A(s) G_N(t),
                        G_X(s) = sum_{x | X, x>1} min(s, X/x).
                        The minimum is evaluated (a) exactly on the full integer grid when the grid has
                        <= GRID points, and (b) otherwise on the product of the breakpoint sets
                        (justified: for fixed t the expression is concave-subtracted-linear in s, i.e.
                        convex piecewise linear with integer breakpoints X/x; same in t; so on every cell of
                        the breakpoint grid it is bilinear and its minimum is at a corner).
  For every candidate L: L odd, sum_{d|L,d>1} 1/d >= 1 recomputed exactly, its chain row has LB >= 1.
Also re-enumerates all odd L <= limit with sum_{d|L,d>1} 1/d >= 1 by brute force over divisors and
checks the candidate file lists exactly those.
Usage: python check.py chain.csv certs.csv LIMIT [--exact exact.csv]
"""
import sys, csv, re
from math import gcd
from fractions import Fraction

GRID = 200000

def divs(n):
    out = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            out.append(i)
            if i != n // i:
                out.append(n // i)
        i += 1
    return sorted(out)

def G(X, DX, s):
    tot = 0
    for x in DX:
        if x > 1:
            q = X // x
            tot += s if s < q else q
    return tot

def split_min(A, N, sA, sN):
    DA, DN = divs(A), divs(N)
    if (A - sA + 1) * (N - sN + 1) <= GRID:
        GA = [G(A, DA, s) for s in range(sA, A + 1)]
        GN = [G(N, DN, t) for t in range(sN, N + 1)]
        return min((sA + i) * (sN + j) - GA[i] * GN[j]
                   for i in range(len(GA)) for j in range(len(GN)))
    S = sorted({sA, A} | {A // x for x in DA if sA <= A // x})
    T = sorted({sN, N} | {N // x for x in DN if sN <= N // x})
    return min(s * t - G(A, DA, s) * G(N, DN, t) for s in S for t in T)

def main():
    chain_fn, cert_fn, limit = sys.argv[1], sys.argv[2], int(sys.argv[3])
    exact = {}
    if "--exact" in sys.argv:
        with open(sys.argv[sys.argv.index("--exact") + 1]) as fh:
            for r in csv.DictReader(fh):
                if r["method"].startswith("exact-bruteforce"):
                    exact[int(r["M"])] = int(r["u"])
    chain = {}
    with open(chain_fn) as fh:
        for r in csv.DictReader(fh):
            chain[int(r["M"])] = (int(r["LB"]), r["method"])
    bad = 0
    for M, (lb, meth) in sorted(chain.items()):
        ok = True
        if meth == "u(1)=1":
            ok = (M == 1 and lb <= 1)
        elif meth == "count":
            ok = lb <= max(0, M - sum(M // d for d in divs(M) if d > 1))
        elif meth == "base":
            ok = M in exact and lb <= exact[M]
        else:
            m = re.fullmatch(r"split A=(\d+) N=(\d+) LB\(A\)=(\d+) LB\(N\)=(\d+)", meth)
            if not m:
                ok = False
            else:
                A, N, qa, qn = map(int, m.groups())
                ok = (A * N == M and gcd(A, N) == 1 and A > 1 and N > 1
                      and A in chain and N in chain and chain[A][0] >= qa and chain[N][0] >= qn
                      and lb <= split_min(A, N, qa, qn))
        if not ok:
            bad += 1
            print("FAIL chain", M, lb, meth)
    # candidates
    listed = {}
    with open(cert_fn) as fh:
        for r in csv.DictReader(fh):
            listed[int(r["L"])] = int(r["LB"])
    expect = []
    for L in range(3, limit + 1, 2):
        if sum(Fraction(1, d) for d in divs(L) if d > 1) >= 1:
            expect.append(L)
    if sorted(listed) != expect:
        bad += 1
        print("FAIL candidate list mismatch", len(listed), len(expect))
    excl = 0
    surv = []
    for L in expect:
        if L in chain and chain[L][0] >= 1 and listed.get(L, 0) >= 1:
            excl += 1
        else:
            surv.append(L)
    print(f"chain rows={len(chain)} failures={bad} candidates={len(expect)} "
          f"div45={sum(1 for L in expect if L % 45 == 0)} excluded={excl} survivors={surv}")

if __name__ == "__main__":
    main()
