"""Signotope CNF for M_n(a,b): N points (abstract rank-3 signotope on [N], x-sorted) with
no a-cap, no b-cup and no n points in convex position.

s(i,j,k) True = cup triple (middle below chord). Signotope axiom: for i<j<k<l the sequence
s(ijk), s(ijl), s(ikl), s(jkl) is monotone (at most one sign change).
Path vars X[p][(a,i,j)]: some p-chain (cups for U, caps for C) starts at a and ends with i,j.
Implications only force them true, so every real point set (orientation of x-sorted triples)
gives a satisfying assignment: UNSAT => no real set exists.
Forbidden: any b-cup, any a-cap, and a p-cup and q-cap with common endpoints, p+q = n+2
(that union is a convex n-gon; conversely every convex n-gon has that form with p,q>=2).
Options: D-mode (residual D_n: no (n-2)-cap, no n-gon, no point ending an (n-2)-cup and
starting an (n-3)-cap) is selected with mode='D'.
"""
import itertools


def build(N, n, a, b, mode='M', symbreak=False):
    nv = [0]

    def new():
        nv[0] += 1
        return nv[0]
    S = {}
    for t in itertools.combinations(range(N), 3):
        S[t] = new()
    cls = []
    for i, j, k, l in itertools.combinations(range(N), 4):
        seq = [S[(i, j, k)], S[(i, j, l)], S[(i, k, l)], S[(j, k, l)]]
        for x, y, z in itertools.combinations(seq, 3):
            cls.append([-x, y, -z])
            cls.append([x, -y, z])

    def chains(sign, maxlen):
        # X[p] for p = 3..maxlen ; returns X and E (endpoint vars) ; forbids length maxlen+1
        X = {}
        for p in range(3, maxlen + 1):
            X[p] = {t: new() for t in itertools.combinations(range(N), 3)}
            # key (a,i,j) with a<=... note a<i<j ; for p=3 a is the start, i middle
        for t in itertools.combinations(range(N), 3):
            cls.append([-sign * S[t], X[3][t]])
        for p in range(3, maxlen + 1):
            for (s0, i, j), v in X[p].items():
                for l in range(j + 1, N):
                    if p < maxlen:
                        cls.append([-v, -sign * S[(i, j, l)], X[p + 1][(s0, j, l)]])
                    else:
                        cls.append([-v, -sign * S[(i, j, l)]])  # no (maxlen+1)-chain
        E = {}
        for p in range(3, maxlen + 1):
            for s0 in range(N):
                for t in range(s0 + 2, N):
                    e = new()
                    E[(p, s0, t)] = e
                    for i in range(s0 + 1, t):
                        cls.append([-X[p][(s0, i, t)], e])
        return X, E
    XU, U = chains(+1, b - 1)
    XC, C = chains(-1, a - 1)
    for s0 in range(N):
        for t in range(s0 + 2, N):
            for p in range(2, b):
                q = n + 2 - p
                if q < 2 or q > a - 1:
                    continue
                if p == 2 and q == 2:
                    continue
                lit = []
                if p >= 3:
                    lit.append(-U[(p, s0, t)])
                if q >= 3:
                    lit.append(-C[(q, s0, t)])
                cls.append(lit)
    if mode == 'D':
        # no point v ending an (n-2)-cup and starting an (n-3)-cap.
        # endcup[v]: some (n-2)-cup ends at v ; startcap[v]: some (n-3)-cap starts at v.
        for v in range(N):
            ec = new(); sc = new()
            for (s0, i, j), x in XU[n - 2].items():
                if j == v:
                    cls.append([-x, ec])
            for t in range(v + 2, N):
                if n - 3 >= 3:
                    cls.append([-C[(n - 3, v, t)], sc])
            cls.append([-ec, -sc])
    if symbreak and a == b:
        cls.append([S[(0, 1, 2)]])  # vertical reflection swaps cups/caps
    return nv[0], cls, S


def solve(N, n, a, b, mode='M', solver='cadical195', proof=None, symbreak=False):
    from pysat.solvers import Solver
    nvars, cls, S = build(N, n, a, b, mode, symbreak)
    with Solver(name=solver, bootstrap_with=cls) as s:
        r = s.solve()
        m = s.get_model() if r else None
    sig = None
    if m:
        ms = set(x for x in m if x > 0)
        sig = {t: (v in ms) for t, v in S.items()}
    return r, sig, nvars, len(cls)
