# INDEPENDENT checker for floor certificates (shares no code with search.py).
# Certificate entry: [profile e_1..e_k, schemes, claimed]. Slot i carries the i-th odd prime p_i (a lower
# bound for the i-th smallest prime of Q). Scheme per slot: list of caps c_1..c_e (tree, 0<=c<p) or
# "cond" (only slot 1). Class-mass bounds: tree M(l)=prod_{j<=l} 1/(p-c_j); cond M(l)=min(1,p^-l/(1-w)),
# w=sum_{l<=e} p^-l. T_i: P(T_i>=l)=M_i(l), l<=e_i. D_i = prod_{j<i}(1+T_j) (independent).
# V = sum_i sum_l M_i(l) E(D_i - c_{i,l})_+   (cond slot contributes 0).
# Lemma B (tree/cond form): V<1 => no covering of Z/L by distinct moduli d>1, d|L, for every odd L whose
# sorted profile is dominated by e. Checks: exact V<1 for every entry, and that every odd profile with
# N_e<=X and sigma(N_e)>=2N_e (and 9|N_e in mode 45) is dominated by a certified entry.
import sys, json
from fractions import Fraction

def primes_upto(n):
    ps = []
    for m in range(3, n + 1, 2):
        if all(m % q for q in ps if q * q <= m): ps.append(m)
    return ps

def bounds(p, e, sch):
    if sch == "cond":
        w = sum(Fraction(1, p**l) for l in range(1, e + 1))
        return [Fraction(1)] + [min(Fraction(1), Fraction(1, p**l) / (1 - w)) for l in range(1, e + 1)]
    assert isinstance(sch, list) and len(sch) == e and all(isinstance(c, int) and 0 <= c < p for c in sch)
    out = [Fraction(1)]
    for c in sch: out.append(out[-1] / (p - c))
    return out

def value(profile, schemes, ps):
    assert len(profile) == len(schemes) and all(e >= 1 for e in profile)
    dist = [(1, Fraction(1))]
    total = Fraction(0)
    for idx, e in enumerate(profile):
        p, sch = ps[idx], schemes[idx]
        if sch == "cond": assert idx == 0, "cond only allowed at the first slot"
        M = bounds(p, e, sch)
        assert all(M[l + 1] <= M[l] for l in range(e))
        if sch != "cond":
            for l in range(1, e + 1):
                c = sch[l - 1]
                total += M[l] * sum(pr * (d - c) for d, pr in dist if d > c)
        agg = {}
        for d, pr in dist:
            for t in range(e + 1):
                pt = M[t] - (M[t + 1] if t < e else 0)
                if pt: agg[d * (1 + t)] = agg.get(d * (1 + t), 0) + pr * pt
        dist = sorted(agg.items())
        assert sum(pr for _, pr in dist) == 1
    return total

def all_profiles(X, ps, need9):
    res = []
    stack = [((), 1, 1)]
    while stack:
        prof, N, S = stack.pop()
        if prof and 2 * N <= S and (not need9 or prof[0] >= 2): res.append(prof)
        p = ps[len(prof)]
        q = p
        while N * q <= X:
            stack.append((prof + (_exp(q, p),), N * q, S * (q * p - 1) // (p - 1)))
            q *= p
    return res

def _exp(q, p):
    e = 0
    while q > 1: q //= p; e += 1
    return e

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    X = data["X"]; need9 = data["mode"] == "45"
    ps = primes_upto(400)
    cert = {}
    worst = Fraction(0)
    for prof, schs, claimed in data["certs"]:
        v = value(prof, schs, ps)
        assert v == Fraction(claimed), (prof, v, claimed)
        assert v < 1, (prof, v)
        worst = max(worst, v); cert[tuple(prof)] = v
    certs = list(cert)
    missing = 0
    for prof in all_profiles(X, ps, need9):
        if prof in cert: continue
        if not any(len(c) >= len(prof) and all(a <= b for a, b in zip(prof, c)) for c in certs):
            missing += 1; print("NOT COVERED", prof)
    print("X =", X, "mode =", data["mode"], "entries =", len(certs), "max V =", worst, "~ %.6f" % float(worst), "uncovered =", missing)
    print("OK" if missing == 0 else "FAILED")
