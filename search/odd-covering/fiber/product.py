"""Product-capacity lower bounds (Lemma P in ARGUMENT.md).

For coprime A, N > 1 with M = A N:
   u(M) >= min_{s in [u(A),A], t in [u(N),N]}  s*t - F_A(s) * F_N(t),
   F_X(s) = sum_{x | X, x > 1} min(s, X/x).
Exclusion criterion for L = A N: F_A(sA)/sA * F_N(sN)/sN < 1 for lower bounds sA <= u(A), sN <= u(N).
Base: u(1)=1 is excluded from splittings (A,N>1); counting bound u(M) >= M - sum_{d|M,d>1} M/d.
Optional exact base values (from brute force) via --base file.
Usage: python product.py LIMIT [--base u_table.csv]
"""
import sys, csv, time
from fractions import Fraction

def sieve_spf(n):
    spf = list(range(n + 1))
    i = 2
    while i * i <= n:
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf

SPF = None
def factor(n):
    f = {}
    while n > 1:
        p = SPF[n]; e = 0
        while n % p == 0:
            n //= p; e += 1
        f[p] = e
    return f

def divisors_from(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p**i for d in ds for i in range(e + 1)]
    return sorted(ds)

def F(X, divX, s):
    return sum(min(s, X // x) for x in divX if x > 1)

BASE = {}
MEMO = {}

def LB(M):
    if M in MEMO:
        return MEMO[M]
    if M == 1:
        MEMO[M] = (1, "u(1)=1"); return MEMO[M]
    f = factor(M)
    divs = divisors_from(f)
    cnt = M - sum(M // d for d in divs if d > 1)
    best = (max(cnt, 0), "count")
    if M in BASE and BASE[M] > best[0]:
        best = (BASE[M], "base")
    ps = list(f.items())
    # unitary splittings A|M, gcd(A, M/A)=1, A containing the first prime (avoid duplicates)
    r = len(ps)
    for mask in range(1, 1 << r):
        if not (mask & 1) or mask == (1 << r) - 1:
            continue
        A = 1
        for i in range(r):
            if mask >> i & 1:
                A *= ps[i][0] ** ps[i][1]
        N = M // A
        sA, _ = LB(A); sN, _ = LB(N)
        divA = [d for d in divs if A % d == 0]
        divN = [d for d in divs if N % d == 0]
        S = {sA, A} | {A // a for a in divA if sA <= A // a <= A}
        T = {sN, N} | {N // n for n in divN if sN <= N // n <= N}
        FA = {s: F(A, divA, s) for s in S}
        FN = {t: F(N, divN, t) for t in T}
        val = min(s * t - FA[s] * FN[t] for s in S for t in T)
        if val > best[0]:
            best = (val, f"split A={A} N={N} LB(A)={sA} LB(N)={sN}")
    MEMO[M] = best
    return best

def main():
    global SPF
    limit = int(sys.argv[1])
    if "--base" in sys.argv:
        with open(sys.argv[sys.argv.index("--base") + 1]) as fh:
            for row in csv.DictReader(fh):
                if row["method"].startswith("exact-bruteforce"):
                    BASE[int(row["M"])] = int(row["u"])
    SPF = sieve_spf(limit)
    t0 = time.time()
    rows, surv = [], []
    for L in range(3, limit + 1, 2):
        f = factor(L)
        # quick abundancy filter: sigma(L) >= 2L
        sig = 1
        for p, e in f.items():
            sig *= (p**(e + 1) - 1) // (p - 1)
        if sig < 2 * L:
            continue
        b, meth = LB(L)
        rows.append((L, int(L % 45 == 0), b, meth))
        if b < 1:
            surv.append(L)
    dt = time.time() - t0
    with open(f"bulk/pcerts_{limit}.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["L", "div45", "LB", "method"]); w.writerows(rows)
    with open(f"bulk/pchain_{limit}.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["M", "LB", "method"])
        for M in sorted(MEMO):
            w.writerow([M, *MEMO[M]])
    print(f"limit={limit} candidates={len(rows)} div45={sum(r[1] for r in rows)} "
          f"excluded={len(rows)-len(surv)} survivors={len(surv)} time={dt:.1f}s")
    print("survivors:", surv[:100])
    with open(f"bulk/psurvivors_{limit}.txt", "w") as fh:
        fh.write("\n".join(map(str, surv)) + "\n")

if __name__ == "__main__":
    main()
