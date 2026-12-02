"""Delsarte / MacWilliams test of perfect sets (n = N = C(m,2), distances exactly 1..N).

Part 1 (one class). For P in {0,1}^N, S_t := sum_{|T|=t} Phat(T)^2 = sum_{p,q in P} K_t(d(p,q)),
K_t the binary Krawtchouk polynomial of length N, Phat(T) = sum_p (-1)^{p.T}. For a perfect set
the right side is fixed:  S_t = m*C(N,t) + 2*sum_{k=1..N} K_t(k).  Checks, exactly:
  (i)  sum_{k=0..N} K_t(k) = C(N+1,t+1) if t even, 0 if t odd   (so S_t = (m-2)C(N,t) + 2C(N+1,t+1)[t even])
  (ii) S_t >= 0 for all t                                          (Delsarte inequalities)
  (iii) S_N = (a-b)^2 is a square  <=>  m = k^2 or k^2+2          (the known parity condition)
  (iv) congruences: m odd => S_t = C(N,t) mod 8; m even => S_t = 0 mod 4 (Phat(T) = m mod 2).
Part 2 (two classes, the parity split E, O with |E| = a, |O| = b). For each t the 2x2 matrix
  [[S_EE(t), S_EO(t)], [S_EO(t), S_OO(t)]],  S_XY(t) = sum_{|T|=t} Xhat(T) Yhat(T),
is PSD (sum of PSD rank-one matrices). Cross distances are exactly the odd k <= N, so S_EO(t) is
fixed; S_EE + S_OO = S_t - 2 S_EO is fixed; S_EE(t) = a C(N,t) + 2 sum_{d in D_E} K_t(d) depends
on which even distances D_E lie inside E. PSD <=> S_EE(t) in [r-, r+] (roots of the quadratic).
LP / MILP over x_d = [d in D_E] (d even), sum x_d = C(a,2): infeasible => no perfect m-set.
Usage: python delsarte.py [m ...]     (default: 6 9 11 16 18 25 27 36 38)
"""
import sys, math
from fractions import Fraction
from math import comb, isqrt

def kraw_table(N, tmax):
    """K[t][x] for 0<=t<=tmax, 0<=x<=N, exact ints, via the three-term recurrence in t."""
    K = [[1]*(N+1), [N - 2*x for x in range(N+1)]]
    for t in range(1, tmax):
        K.append([((N - 2*x)*K[t][x] - (N - t + 1)*K[t-1][x]) // (t + 1) for x in range(N+1)])
    return K[:tmax+1]

def split(m):
    N = m*(m-1)//2
    for a in range(m+1):
        b = m - a
        if a >= b and (a-b)**2 == (m if N % 2 == 0 else m - 2):
            return a, b
    return None

def part1(m):
    N = m*(m-1)//2
    K = kraw_table(N, N)
    ok = True
    for t in range(N+1):
        tot = sum(K[t])
        assert tot == (comb(N+1, t+1) if t % 2 == 0 else 0), (m, t)
        S = m*comb(N, t) + 2*(tot - K[t][0])
        assert S == (m-2)*comb(N, t) + 2*(comb(N+1, t+1) if t % 2 == 0 else 0) or t == 0
        if S < 0: ok = False
        if m % 2 and (S - comb(N, t)) % 8: ok = False
        if m % 2 == 0 and S % 4: ok = False
    SN = m*1 + 2*sum((-1)**k for k in range(1, N+1))
    sq = isqrt(SN)**2 == SN
    return ok, sq

def part2(m, milp=False):
    from scipy.optimize import linprog, milp as MILP, LinearConstraint, Bounds
    import numpy as np
    sp = split(m)
    if sp is None:
        return "no split"
    a, b = sp
    N = m*(m-1)//2
    tmax = N//2
    K = kraw_table(N, tmax)
    evens = list(range(2, N+1, 2)); odds = list(range(1, N+1, 2))
    rows, lo, hi, worst = [], [], [], None
    for t in range(1, tmax+1):
        C = comb(N, t)
        St = m*C + 2*(sum(K[t]) - K[t][0])
        SEO = sum(K[t][k] for k in odds)
        T = St - 2*SEO
        disc = T*T - 4*SEO*SEO
        if disc < 0:
            return f"INFEASIBLE outright at t={t} (S_EE+S_OO < 2|S_EO|)"
        # r-/r+ as floats normalised by C; disc exact, sqrt of big int via isqrt
        s = isqrt(disc)
        rlo = Fraction(T - s - 1, 2*C); rhi = Fraction(T + s + 1, 2*C)  # slightly widened: safe side
        # S_EE/C = a + 2 sum x_d K_t(d)/C
        rows.append([2*float(Fraction(K[t][d], C)) for d in evens])
        lo.append(float(rlo) - a); hi.append(float(rhi) - a)
    A = np.array(rows); nv = len(evens)
    Aeq = np.ones((1, nv)); beq = [a*(a-1)//2]
    eps = 1e-9
    if not milp:
        res = linprog(np.zeros(nv), A_ub=np.vstack([A, -A]), b_ub=np.array(hi + [-x for x in lo]) + eps,
                      A_eq=Aeq, b_eq=beq, bounds=[(0, 1)]*nv, method="highs")
        return f"split ({a},{b}) N={N} LP status={res.status} ({res.message.split('.')[0]})"
    cons = [LinearConstraint(A, np.array(lo) - eps, np.array(hi) + eps), LinearConstraint(Aeq, beq, beq)]
    res = MILP(np.zeros(nv), constraints=cons, integrality=np.ones(nv), bounds=Bounds(0, 1),
               options={"time_limit": 300})
    exact = "n/a"
    if res.x is not None:
        DE = [d for d, v in zip(evens, res.x) if v > 0.5]
        Kf = kraw_table(N, N)
        good = len(DE) == a*(a-1)//2
        for t in range(N+1):
            C = comb(N, t)
            St = m*C + 2*(sum(Kf[t]) - Kf[t][0]); SEO = sum(Kf[t][k] for k in odds)
            SEE = a*C + 2*sum(Kf[t][d] for d in DE); SOO = St - 2*SEO - SEE
            good = good and SEE >= 0 and SOO >= 0 and SEE*SOO >= SEO*SEO
        exact = f"exact re-check of the 0/1 solution over all t: {good}; D_E = {DE}"
    return f"split ({a},{b}) N={N} MILP status={res.status} ({res.message}); {exact}"

if __name__ == "__main__":
    ms = [int(x) for x in sys.argv[1:]] or [6, 9, 11, 16, 18, 25, 27, 36, 38]
    for m in ms:
        if m*(m-1)//2 <= 400:
            ok, sq = part1(m)
            print(f"m={m}: part1 Delsarte+congruences ok={ok}; S_N square={sq}")
        print(f"m={m}: part2 {part2(m)}")
        if m*(m-1)//2 <= 200:
            print(f"m={m}: part2 {part2(m, milp=True)}")
        sys.stdout.flush()
