# INDEPENDENT checker for floor certificates (shares no code with search.py).
# Certificate entry: [profile e_1..e_k, schemes, claimed]. Slot i carries the i-th odd prime p_i (a lower
# bound for the i-th smallest prime of Q). Scheme per slot: list of caps c_1..c_e (tree, 0<=c<p) or
# "cond" (only slot 1). Class-mass bounds: tree M(l)=prod_{j<=l} 1/(p-c_j); cond M(l)=min(1,p^-l/(1-w)),
# w=sum_{l<=e} p^-l. T_i: P(T_i>=l)=M_i(l), l<=e_i. D_i = prod_{j<i}(1+T_j) (independent).
# V = sum_i sum_l M_i(l) E(D_i - c_{i,l})_+   (cond slot contributes 0).
# Lemma B (tree/cond form): V<1 => no covering of Z/L by distinct moduli d>1, d|L, for every odd L whose
# profile in prime order (slot i = i-th smallest prime of L) is dominated by e. Checks: exact V<1 for every entry, and that every odd profile with
# N_e<=X and sigma(N_e)>=2N_e (and 9|N_e in mode 45) is dominated by a certified entry.
import sys, json, lzma
from fractions import Fraction

def need(cond, *msg):
    # explicit check (not assert): survives python -O
    if not cond: raise SystemExit("CHECK FAILED: " + " ".join(map(str, msg)))

def primes_upto(n):
    ps = []
    for m in range(3, n + 1, 2):
        if all(m % q for q in ps if q * q <= m): ps.append(m)
    return ps

def bounds(p, e, sch):
    if sch == "cond":
        w = sum(Fraction(1, p**l) for l in range(1, e + 1))
        return [Fraction(1)] + [min(Fraction(1), Fraction(1, p**l) / (1 - w)) for l in range(1, e + 1)]
    need(isinstance(sch, list) and len(sch) == e and all(isinstance(c, int) and 0 <= c < p for c in sch), "bad scheme", p, e, sch)
    out = [Fraction(1)]
    for c in sch: out.append(out[-1] / (p - c))
    return out

def value(profile, schemes, ps):
    need(len(profile) == len(schemes) and all(e >= 1 for e in profile), "bad entry", profile)
    dist = [(1, Fraction(1))]
    total = Fraction(0)
    for idx, e in enumerate(profile):
        p, sch = ps[idx], schemes[idx]
        if sch == "cond": need(idx == 0, "cond only allowed at the first slot", profile)
        M = bounds(p, e, sch)
        need(all(M[l + 1] <= M[l] for l in range(e)), "non-monotone bounds", profile)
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
        need(sum(pr for _, pr in dist) == 1, "distribution mass != 1", profile)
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
    # usage: python check.py <cert.json | cert.json.xz> <X> <mode: all|45|single>
    # X and the mode come from the command line and must match the file, so a certificate for a
    # smaller X or a weaker mode cannot print OK for the claimed one.
    if len(sys.argv) != 4: raise SystemExit("usage: python check.py <cert> <X> <mode>")
    path, X, mode = sys.argv[1], int(float(sys.argv[2])) if "e" in sys.argv[2] else int(sys.argv[2]), sys.argv[3]
    data = json.load(lzma.open(path, "rt") if path.endswith(".xz") else open(path))
    need(data["X"] == X, "file X", data["X"], "!= claimed X", X)
    need(data["mode"] == mode, "file mode", data["mode"], "!= claimed mode", mode)
    need(mode in ("all", "45", "single"), "unknown mode", mode)
    need9 = mode == "45"
    ps = primes_upto(400)
    cert = {}
    worst = Fraction(0)
    for prof, schs, claimed in data["certs"]:
        v = value(prof, schs, ps)
        need(v == Fraction(claimed), "value mismatch", prof, v, claimed)
        need(v < 1, "V >= 1", prof, v)
        worst = max(worst, v); cert[tuple(prof)] = v
    certs = list(cert)
    missing = 0
    if mode == "single":
        print("mode single: checks the value V < 1 of each entry only; no profile coverage is claimed")
    for prof in all_profiles(X, ps, need9):
        if prof in cert: continue
        if not any(len(c) >= len(prof) and all(a <= b for a, b in zip(prof, c)) for c in certs):
            missing += 1; print("NOT COVERED", prof)
    print("X =", X, "mode =", mode, "entries =", len(certs), "max V =", worst, "~ %.6f" % float(worst), "uncovered =", missing)
    print("OK" if missing == 0 else "FAILED")
    if missing: sys.exit(1)
