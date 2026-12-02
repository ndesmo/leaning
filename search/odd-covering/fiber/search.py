"""Fiber-capacity lower bounds for u(M) and exclusion of odd L (Erdos #7).

u(M) = min over choices of one residue class a_d mod d for every divisor d>1 of M
       of the number of points of Z/M left uncovered.   (u(1) = 1.)
L is coverable (by distinct divisors >1 of L) iff u(L) = 0.

Lemma F (see ARGUMENT.md): if M = q^k N with q prime, q not dividing N, then
   u(M) >= min_{t integer, LB(N) <= t <= N} max(0, q^k t - sum_{j=1..k} q^(k-j) sum_{n|N} min(t, N/n))
Lemma C (counting):  u(M) >= M - sum_{d|M, d>1} M/d.
LB(M) = max of these over all primes q | M.  L is excluded iff LB(L) >= 1.

Usage: python search.py LIMIT [--base base.csv]
   writes bulk/candidates_LIMIT.csv, survivors_LIMIT.txt, certs_LIMIT.csv
"""
import sys, csv, time
from functools import lru_cache

def factor(n):
    f = {}
    d = 3 if n % 2 else 2
    while n % 2 == 0:
        f[2] = f.get(2, 0) + 1; n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors_from(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p**i for d in ds for i in range(e + 1)]
    return sorted(ds)

BASE = {}   # M -> certified-or-claimed lower bound from external source (exact brute force)

def fiber_bound(q, k, N, lbN, divN):
    """min over t in [lbN, N] of q^k t - c * sum_n min(t, N/n), c = sum_{j=1..k} q^(k-j)."""
    c = sum(q**(k - j) for j in range(1, k + 1))
    Q = q**k
    def g(t):
        return Q * t - c * sum(min(t, N // n) for n in divN)
    # g convex piecewise linear in t with integer breakpoints N/n; check endpoints + breakpoints
    pts = {lbN, N} | {N // n for n in divN if lbN <= N // n <= N}
    best = min(g(t) for t in pts)
    return max(0, best), best

MEMO = {}
def LB(M):
    if M not in MEMO:
        MEMO[M] = _LB(M)
    return MEMO[M]

def _LB(M):
    """returns (lower bound, method string)"""
    if M == 1:
        return (1, "u(1)=1")
    f = factor(M)
    divs = divisors_from(f)
    cnt = M - sum(M // d for d in divs if d > 1)
    best = (max(cnt, 0), "count")
    if M in BASE and BASE[M][0] > best[0]:
        best = BASE[M]
    for q, k in f.items():
        N = M // q**k
        lbN, _ = LB(N)
        divN = [d for d in divs if N % d == 0]
        b, raw = fiber_bound(q, k, N, lbN, divN)
        if b > best[0]:
            best = (b, f"fiber q={q}^{k} N={N} LB(N)={lbN}")
    return best

def sigma_ok(L, divs):
    # sum_{d|L,d>1} 1/d >= 1  <=>  sigma(L) - 1... exact: sum_{d|L} L/d - L >= L
    return sum(L // d for d in divs) - L >= L

def main():
    limit = int(sys.argv[1])
    if "--base" in sys.argv:
        fn = sys.argv[sys.argv.index("--base") + 1]
        with open(fn) as fh:
            for row in csv.DictReader(fh):
                if row["method"].startswith("exact"):
                    BASE[int(row["M"])] = (int(row["u"]), row["method"])
    sys.setrecursionlimit(10000)
    t0 = time.time()
    cands, surv = [], []
    rows = []
    for L in range(1, limit + 1, 2):
        f = factor(L)
        divs = divisors_from(f)
        if not sigma_ok(L, divs):
            continue
        cands.append(L)
        b, meth = LB(L)
        rows.append((L, int(L % 45 == 0), b, meth))
        if b < 1:
            surv.append(L)
    dt = time.time() - t0
    with open(f"bulk/certs_{limit}.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["L", "div45", "LB", "method"]); w.writerows(rows)
    # full certificate chain: every M reached in recursion with its bound and method
    with open(f"bulk/chain_{limit}.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["M", "LB", "method"])
        for M in sorted(MEMO):
            b, meth = LB(M); w.writerow([M, b, meth])
    print(f"limit={limit} candidates={len(cands)} div45={sum(r[1] for r in rows)} "
          f"excluded={len(cands)-len(surv)} survivors={len(surv)} time={dt:.1f}s")
    print("survivors:", surv[:200])
    with open(f"survivors_{limit}.txt", "w") as fh:
        fh.write("\n".join(map(str, surv)) + "\n")

if __name__ == "__main__":
    main()
