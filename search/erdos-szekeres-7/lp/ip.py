"""Class-size integer program for C7 (Schroeder 2026, Lemma 5.3 / 5.4 / Cor 5.5).

[own argument, unreviewed]

S: planar set, general position, distinct x, no 6-cup, no 6-cap, no convex 7-gon.
Su/Eu = actual 5-cup starters/enders, Sn/En = actual 5-cap starters/enders.
Junction: Su & En = {} and Eu & Sn = {}.  So each point has an
"a-side" in {a=Su, b=En, z1=neither} and a "c-side" in {c=Sn, d=Eu, z2=neither}:
nine cells.  L=ac, X=ad, Y=bc, R=bd, plus a2,b2,c1,d1,zz.

Constraints (all derived in README of this dir / the report):
 M:  every 5-cap-free family member has <= 25 (M7(5,6)=25), same for 5-cup-free.
     cap-free: Su, Eu, S\\Sn, S\\En ; cup-free: Sn, En, S\\Su, S\\Eu.
 F:  A cap-free, B cup-free  =>  A&B has no 5-cup, no 5-cap  => <= 20 (ES f(5,5)=21)
     and (Lemma 5.4(ii) and its three reflections) BOTH |T| <= 19 + #(non-starters in T)
     (drop trailing non-starters; last point then starts a 5-cup or 5-cap)
     AND |T| <= 19 + #(non-enders in T) (x-reflection).
 T:  |X| <= 13 (5.4(i)), |Y| <= 13 (cup<->cap reflection).
 N:  min(|N0|,|R|) <= 16 (5.4(iii)), N0 = ends neither; reflection min(|N0'|,|L|) <= 16,
     N0' = starts neither.
Bounds are parameters so the sensitivity analysis can tighten each one.

Usage: python search/erdos-szekeres-7/lp/ip.py
"""
import itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

CELLS = [(s, t) for s in "abz" for t in "cdz"]   # (a-side, c-side)
NAMES = {("a", "c"): "L", ("a", "d"): "X", ("b", "c"): "Y", ("b", "d"): "R",
         ("a", "z"): "a2", ("b", "z"): "b2", ("z", "c"): "c1", ("z", "d"): "d1",
         ("z", "z"): "zz"}
IDX = {c: i for i, c in enumerate(CELLS)}
NC = len(CELLS)

def Su(c): return c[0] == "a"
def En(c): return c[0] == "b"
def Sn(c): return c[1] == "c"
def Eu(c): return c[1] == "d"
def neg(f): return lambda c: not f(c)

CAPFREE = {"Su": Su, "Eu": Eu, "S-Sn": neg(Sn), "S-En": neg(En)}
CUPFREE = {"Sn": Sn, "En": En, "S-Su": neg(Su), "S-Eu": neg(Eu)}
NOSTART = lambda c: not (Su(c) or Sn(c))
NOEND = lambda c: not (Eu(c) or En(c))

DEFAULT = dict(M=25, F20=20, F19=19, T=13, N=16, Lmax=None, Rmax=None, XLmax=None)


def solve(n, p=None, objective=None):
    """Feasibility at |S|=n.  Returns a solution dict or None."""
    p = dict(DEFAULT, **(p or {}))
    # variables: 9 cell sizes, then binaries
    rows, lo, hi = [], [], []
    nb = 0
    binrows = []          # (coef over cells, binary index, bigM coef, ub)

    def vec(pred):
        return np.array([1.0 if pred(c) else 0.0 for c in CELLS])

    def add(v, l, u):
        rows.append(v); lo.append(l); hi.append(u)

    add(np.ones(NC), n, n)
    for f in list(CAPFREE.values()) + list(CUPFREE.values()):
        add(vec(f), 0, p["M"])
    disj = []  # list of (vecA, vecB, bound): vecA.x <= bound OR vecB.x <= bound'
    for (na, A), (nbn, B) in itertools.product(CAPFREE.items(), CUPFREE.items()):
        T = lambda c, A=A, B=B: A(c) and B(c)
        vT = vec(T)
        if vT.sum() == 0:
            continue
        add(vT, 0, p["F20"])
        # both valid: |T| - |T & nostart| <= F19  AND  |T| - |T & noend| <= F19
        v1 = vT - vec(lambda c: T(c) and NOSTART(c))
        v2 = vT - vec(lambda c: T(c) and NOEND(c))
        add(v1, -np.inf, p["F19"]); add(v2, -np.inf, p["F19"])
    x_ = vec(lambda c: c == ("a", "d")); y_ = vec(lambda c: c == ("b", "c"))
    add(x_, 0, p["T"]); add(y_, 0, p["T"])
    l_ = vec(lambda c: c == ("a", "c")); r_ = vec(lambda c: c == ("b", "d"))
    disj.append((vec(NOEND), p["N"], r_, p["N"]))
    disj.append((vec(NOSTART), p["N"], l_, p["N"]))
    if p["Lmax"] is not None:
        add(l_, 0, p["Lmax"]); add(r_, 0, p["Lmax"])
    if p["XLmax"] is not None:   # |Su \ Eu| = L + a2 (cup-starters that end no cup)
        add(vec(lambda c: Su(c) and not Eu(c)), 0, p["XLmax"])
        add(vec(lambda c: Eu(c) and not Su(c)), 0, p["XLmax"])
    nbin = len(disj)
    big = 100.0
    A = []
    for r in rows:
        A.append(np.concatenate([r, np.zeros(nbin)]))
    for k, (v1, b1, v2, b2) in enumerate(disj):
        e = np.zeros(nbin); e[k] = 1.0
        A.append(np.concatenate([v1, -big * e])); lo.append(-np.inf); hi.append(b1)
        A.append(np.concatenate([v2, big * e])); lo.append(-np.inf); hi.append(b2 + big)
    A = np.array(A)
    c = np.zeros(NC + nbin)
    if objective is not None:
        c[:NC] = objective
    res = milp(c, constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(NC + nbin),
               bounds=Bounds(np.zeros(NC + nbin), np.r_[np.full(NC, n), np.ones(nbin)]))
    if res.status != 0:
        return None
    return {NAMES[cc]: int(round(res.x[i])) for i, cc in enumerate(CELLS)}


def tvals(n, p=None):
    out = []
    for t in range(0, 26):
        q = dict(DEFAULT, **(p or {}))
        # fix |X| = t by bounding with T and a lower bound via objective trick
        sol_lo = solve_fixed(n, q, "X", t)
        if sol_lo is not None:
            out.append(t)
    return out


def solve_fixed(n, p, cell, val):
    # min (X - val)^2 not linear; just check feasibility of X == val by two solves
    i = [k for k, cc in enumerate(CELLS) if NAMES[cc] == cell][0]
    obj = np.zeros(NC); obj[i] = 1.0
    s = solve(n, p, obj)
    if s is None or s[cell] > val:
        return None
    s2 = solve(n, p, -obj)
    if s2[cell] < val:
        return None
    return True  # X range is an interval? verified separately by profiles()


def profiles(n, p=None):
    """Enumerate all feasible cell-size vectors (brute force, small when n near 50)."""
    p = dict(DEFAULT, **(p or {}))
    res = []
    # n <= 50 - |Z1| and 50 - |Z2|
    zmax = max(0, 50 - n)
    for zz in range(zmax + 1):
        for c1 in range(zmax + 1 - zz):
            for d1 in range(zmax + 1 - zz - c1):
                for a2 in range(zmax + 1):
                    for b2 in range(zmax + 1 - a2):
                        if zz + a2 + b2 > zmax:
                            continue
                        for X in range(0, 26):
                            for L in range(0, 26):
                                for Y in range(0, 26):
                                    R = n - (zz + c1 + d1 + a2 + b2 + X + L + Y)
                                    if R < 0:
                                        continue
                                    v = dict(L=L, X=X, Y=Y, R=R, a2=a2, b2=b2,
                                             c1=c1, d1=d1, zz=zz)
                                    if check(v, p):
                                        res.append(v)
    return res


def check(v, p):
    x = np.array([v[NAMES[c]] for c in CELLS], float)
    def s(pred): return sum(v[NAMES[c]] for c in CELLS if pred(c))
    for f in list(CAPFREE.values()) + list(CUPFREE.values()):
        if s(f) > p["M"]:
            return False
    for A, B in itertools.product(CAPFREE.values(), CUPFREE.values()):
        T = lambda c: A(c) and B(c)
        t = s(T)
        if t > p["F20"]:
            return False
        if max(t - s(lambda c: T(c) and NOSTART(c)), t - s(lambda c: T(c) and NOEND(c))) > p["F19"]:
            return False
    if v["X"] > p["T"] or v["Y"] > p["T"]:
        return False
    if min(s(NOEND), v["R"]) > p["N"] or min(s(NOSTART), v["L"]) > p["N"]:
        return False
    if p["Lmax"] is not None and (v["L"] > p["Lmax"] or v["R"] > p["Lmax"]):
        return False
    if p["XLmax"] is not None and (s(lambda c: Su(c) and not Eu(c)) > p["XLmax"]
                                   or s(lambda c: Eu(c) and not Su(c)) > p["XLmax"]):
        return False
    return True


def maxn(p=None):
    for n in range(50, 0, -1):
        if solve(n, p) is not None:
            return n
    return 0


if __name__ == "__main__":
    print("== baseline (paper constraints) ==")
    for n in (50, 49, 48):
        pr = profiles(n)
        xs = sorted({q["X"] for q in pr})
        print(f"|S|={n}: {len(pr)} feasible profiles; X range {xs[0] if xs else '-'}..{xs[-1] if xs else '-'}"
              f"; milp feasible: {solve(n) is not None}")
    print("51 feasible?", solve(51) is not None, "(largest feasible n =", maxn(), ")")
    pr50 = profiles(50)
    print("n=50 profiles (L,X,Y,R):", sorted({(q['L'], q['X'], q['Y'], q['R']) for q in pr50}))
    pr49 = profiles(49)
    print("n=49 distinct (|Su|,|En|,|Sn|,|Eu|,|Z1|,|Z2|):",
          sorted({(q['L']+q['X']+q['a2'], q['Y']+q['R']+q['b2'], q['L']+q['Y']+q['c1'],
                   q['X']+q['R']+q['d1'], q['c1']+q['d1']+q['zz'], q['a2']+q['b2']+q['zz'])
                  for q in pr49}))
    print("n=49 (L,X,Y,R,a2,b2,c1,d1,zz) count", len(pr49))
    for q in pr49:
        if q['zz'] or q['c1'] + q['d1'] + q['a2'] + q['b2']:
            pass
    print("n=49 sample non-50-restriction profiles:",
          [tuple(q.values()) for q in pr49 if q['zz'] == 1][:5])

    print("\n== sensitivity: largest feasible |S| when one bound is tightened ==")
    for key, rng in (("T", range(13, 4, -1)), ("N", range(16, 8, -1)),
                     ("F19", range(19, 10, -1)), ("Lmax", range(19, 8, -1)),
                     ("XLmax", range(19, 8, -1))):
        row = []
        for b in rng:
            row.append(f"{b}:{maxn({key: b})}")
        print(f"{key:6s}", " ".join(row))
