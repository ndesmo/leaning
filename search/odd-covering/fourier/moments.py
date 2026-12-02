"""Phase-free moment (Delsarte / Bonferroni-LP) test for odd coverings of Z/N.

f(x) = sum_{d | N, d > 1} 1[x = a_d mod d]  (WLOG every divisor used).
Binomial moments B_j = E C(f, j) = sum_{|S|=j} P(all of S hit) where
P(...) = 1/lcm(S) if the classes of S are pairwise compatible, else 0.
Phase-free information:
  B_1 = sigma(N)/N - 1                        (exact)
  L_j <= B_j <= U_j,  U_j = sum_{|S|=j} 1/lcm(S),
                      L_j = sum over pairwise-coprime S (forced by CRT) of 1/prod(S).
Covering => f >= 1 integer valued => there is a distribution q on {1..M}
(M = tau(N)-1) with sum q_m C(m,j) in [L_j, U_j].  If that LP is infeasible, N is excluded.
Exact certificate: polynomial p(m) = sum_j c_j C(m,j) >= 0 on m = 1..M with
c_0 + c_1 B_1 + sum_{j>=2} max(c_j U_j, c_j L_j) < 0.

usage: python moments.py N [kmax]
"""
import sys
from fractions import Fraction as Fr
from math import comb, gcd
from itertools import combinations
import numpy as np
from scipy.optimize import linprog


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    return sorted(d for d in range(1, n + 1) if n % d == 0) if n < 10**5 else _divs(n)


def _divs(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**i for d in ds for i in range(e + 1)]
    return sorted(ds)


def mobius(n):
    r = 1
    for p, e in factor(n).items():
        if e > 1:
            return 0
        r = -r
    return r


def U_moments(N, kmax):
    """U_j = sum over j-subsets S of divisors>1 of 1/lcm(S), via Mobius over the divisor lattice."""
    D = _divs(N)
    tau = {d: len(_divs(d)) for d in D}
    U = [Fr(0)] * (kmax + 1)
    for L in D:
        if L == 1:
            continue
        for M in _divs(L):
            mu = mobius(L // M)
            if mu == 0:
                continue
            for j in range(1, kmax + 1):
                U[j] += Fr(mu * comb(tau[M] - 1, j), L)
    return U


def L_moments(N, kmax):
    """L_j = sum over pairwise coprime j-subsets of divisors>1 of 1/prod."""
    fac = factor(N)
    ps = sorted(fac)
    r = len(ps)
    # g[mask] = sum of 1/d over d with support exactly mask
    g = {}
    for mask in range(1, 1 << r):
        v = Fr(1)
        for i in range(r):
            if mask >> i & 1:
                p, e = ps[i], fac[ps[i]]
                v *= sum(Fr(1, p**t) for t in range(1, e + 1))
        g[mask] = v
    memo = {0: [Fr(1)] + [Fr(0)] * kmax}

    def F(mask):
        if mask in memo:
            return memo[mask]
        i = (mask & -mask).bit_length() - 1
        rest = mask & ~(1 << i)
        out = list(F(rest))
        sub = rest
        while True:
            T = sub | (1 << i)
            inner = F(mask & ~T)
            for j in range(kmax):
                out[j + 1] += g[T] * inner[j]
            if sub == 0:
                break
            sub = (sub - 1) & rest
        memo[mask] = out
        return out

    return F((1 << r) - 1)


def brute_check(N, kmax):
    D = [d for d in _divs(N) if d > 1]
    U = [Fr(0)] * (kmax + 1)
    L = [Fr(0)] * (kmax + 1)
    for j in range(1, kmax + 1):
        for S in combinations(D, j):
            l = 1
            for d in S:
                l = l * d // gcd(l, d)
            U[j] += Fr(1, l)
            if all(gcd(a, b) == 1 for a, b in combinations(S, 2)):
                L[j] += Fr(1, l)
    return U, L


def lp_dual(B1, U, L, M, k):
    """Search c_0..c_k (c_j split into positive/negative parts for j>=2), p(m)>=0 on 1..M,
    minimise c0 + c1 B1 + sum(c+_j U_j - c-_j L_j).  Normalise sum |c| <= 1 style via box."""
    # variables: c0, c1 (free, boxed), cp_j, cm_j for j=2..k
    nv = 2 + 2 * (k - 1)
    obj = np.zeros(nv)
    obj[0] = 1
    obj[1] = float(B1)
    for t, j in enumerate(range(2, k + 1)):
        obj[2 + 2 * t] = float(U[j])
        obj[3 + 2 * t] = -float(L[j])
    A, b = [], []
    for m in range(1, M + 1):
        row = np.zeros(nv)
        row[0] = 1
        row[1] = m
        for t, j in enumerate(range(2, k + 1)):
            row[2 + 2 * t] = comb(m, j)
            row[3 + 2 * t] = -comb(m, j)
        A.append(-row / max(1.0, comb(m, k)))
        b.append(0.0)
    bounds = [(-1, 1), (-1, 1)] + [(0, 1)] * (2 * (k - 1))
    res = linprog(obj, A_ub=np.array(A), b_ub=np.array(b), bounds=bounds, method="highs")
    return res


def exact_verify(c, B1, U, L, M):
    """c = list of Fractions c_0..c_k (net coefficients). Returns (ok, value)."""
    k = len(c) - 1
    for m in range(1, M + 1):
        if sum(c[j] * comb(m, j) for j in range(k + 1)) < 0:
            return False, None
    val = c[0] + c[1] * B1 + sum(max(c[j] * U[j], c[j] * L[j]) for j in range(2, k + 1))
    return val < 0, val


def main():
    N = int(sys.argv[1])
    kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    D = _divs(N)
    M = len(D) - 1
    B1 = sum(Fr(1, d) for d in D if d > 1)
    U = U_moments(N, kmax)
    L = L_moments(N, kmax)
    if M <= 40:
        Ub, Lb = brute_check(N, min(kmax, 3))
        assert all(Ub[j] == U[j] and Lb[j] == L[j] for j in range(1, min(kmax, 3) + 1)), "brute mismatch"
        print("brute-force check of U_j, L_j (j<=3): OK")
    assert L[1] == B1 == U[1]
    print(f"N={N} {factor(N)} M={M} B1={float(B1):.6f}")
    for j in range(2, kmax + 1):
        print(f"  j={j}: L_j={float(L[j]):.6g}  U_j={float(U[j]):.6g}")
    for k in range(2, kmax + 1):
        res = lp_dual(B1, U, L, M, k)
        print(f"  degree {k}: LP optimum {res.fun:.6g} ({'EXCLUDED' if res.fun < -1e-9 else 'no exclusion'})")
        if res.fun < -1e-9:
            x = res.x
            c = [Fr(x[0]).limit_denominator(10**6), Fr(x[1]).limit_denominator(10**6)]
            for t in range(k - 1):
                c.append(Fr(x[2 + 2 * t] - x[3 + 2 * t]).limit_denominator(10**6))
            ok, val = exact_verify(c, B1, U, L, M)
            print(f"    exact certificate: {ok} value={val}")


if __name__ == "__main__":
    main()
