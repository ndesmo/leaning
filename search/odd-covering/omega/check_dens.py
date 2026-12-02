"""Independent exact checker for the density-dependent bound (DENSITY.md, inequality (D)).

Written from the statement in DENSITY.md only; shares no code with dens.py.
Differences from dens.py: expectations E_rho Phi(S_T) are summed over the point law of T
(not via increments), B is recovered as (E_c - Phi(S_0))/c, affine coefficients come from the
closed product formula, a larger affine cutoff is used, and the initial expectation over D_3
uses a closed-form geometric tail.
usage: python check_dens.py params.json [more.json ...]
"""
import json, sys
from fractions import Fraction as Q


def isprime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


def geo_tail(r, M):
    """sum_{v>=M} r^v and sum_{v>=M} v r^v, exact, 0<r<1."""
    s0 = r ** M / (1 - r)
    s1 = r ** M * (M - (M - 1) * r) / (1 - r) ** 2
    return s0, s1


def check(prm):
    P = prm["primes"]; st = prm["stages"]
    assert P[0] == 3 and all(isprime(p) and p % 2 == 1 for p in P)
    assert all(P[i] < P[i + 1] for i in range(len(P) - 1)) and len(st) == len(P) - 1
    dl = []
    for s in st:
        d = Q(s[0]); assert s[1] == 0 and 0 <= d <= Q(1, 2); dl.append(d)
    k = len(P)
    cs = [1 / (1 - d) for d in dl]
    th = [Q(prm.get("theta", [1] * (k - 1))[i]) / cs[i] for i in range(k - 1)]
    assert all(0 <= th[i] <= 1 / cs[i] for i in range(k - 1))
    # affine region: x >= M_i  =>  x >= delta_j (p_j - 1) for every stage j >= i
    M = 2 * max(int(dl[j] * (P[j + 1] - 1)) + 2 for j in range(k - 1))
    # closed-form affine coefficients: V_i(x) = A_i x + C_i on x >= M (all hinges active)
    def affine(i):
        A = Q(0); C = Q(0); growth = Q(1)
        for j in range(i, k - 1):
            p = P[j + 1]
            A += cs[j] * growth / (p - 1); C -= cs[j] * dl[j]
            growth *= 1 + cs[j] / (p - 1)
        return A, C
    for i in range(k - 1):
        for j in range(i, k - 1):
            assert M >= dl[j] * (P[j + 1] - 1)
    V = None  # V[x] for 1 <= x < M of the next stage, with affine coefficients
    for i in reversed(range(k - 1)):
        p = P[i + 1]; c = cs[i]; d = dl[i]
        if V is None:
            Phi = lambda y: Q(0); An, Cn = Q(0), Q(0)
        else:
            tab, An, Cn = V
            Phi = (lambda tab, An, Cn: (lambda y: tab[y] if y < M else An * y + Cn))(tab, An, Cn)
        def E_rho(rho, x):
            # T: P(T=0)=1-rho/p, P(T=v)=rho (p-1)/p^(v+1); S_T corresponds to state x(T+1)
            tot = (1 - rho / p) * Phi(x); v = 1
            while x * (v + 1) < M:
                tot += rho * (p - 1) / Q(p) ** (v + 1) * Phi(x * (v + 1)); v += 1
            # v >= v_cut: Phi affine; sum_{u>=v} rho (p-1) p^-(u+1) (An x (u+1) + Cn)
            r = Q(1, p); s0, s1 = geo_tail(r, v)
            tot += rho * (p - 1) / p * (An * x * (s1 + s0) + Cn * s0)
            return tot
        tab = {}
        for x in range(1, M):
            a = Q(x, p - 1)
            Ec = E_rho(c, x); B = (Ec - Phi(x)) / c
            assert B >= 0
            if a < d:
                g = Q(0); kap = 1 / (1 - a)
                # direct check of the identity behind F: E_kappa = Phi(S0) + kappa B
                assert E_rho(kap, x) == Phi(x) + kap * B
            else:
                g = c * (a - d); kap = c
            Dl = c - kap
            tab[x] = g + Ec - Dl * min(B, th[i])
        A, C = affine(i)
        # consistency of the affine region with the recursion at a few points >= M
        for x in range(M, M + 5):
            a = Q(x, p - 1); assert a >= d
            assert c * (a - d) + E_rho(c, x) == A * x + C
        V = (tab, A, C)
    tab, A, C = V
    # U = sum_d P(D_3=d) V(d), P(D_3=1)=1/3, P(D_3=d)=4/3^d (d>=2)
    U = Q(1, 3) * tab[1]
    for dd in range(2, M):
        U += Q(4) / Q(3) ** dd * tab[dd]
    s0, s1 = geo_tail(Q(1, 3), M)
    U += 4 * (A * s1 + C * s0)
    return U


if __name__ == "__main__":
    for fn in sys.argv[1:]:
        prm = json.load(open(fn))
        U = check(prm)
        print(prm["name"], "U =", U if len(str(U)) < 120 else "(long rational)", "~", float(U),
              "VERIFIED <1" if U < 1 else "NOT below 1")
