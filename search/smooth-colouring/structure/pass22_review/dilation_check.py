"""Referee check of the pass-13 dilation step on small analogues.

Setting: G = H x Z_p (p prime, p not dividing |H|), A (+) B = G, |B| = m with gcd(m, p) = 1.
Claim D: for every t with gcd(t, m) = 1, A (+) tB = G (and |tB| = m).
Claim S (the setting): for t = p, and for t = k with k = 0 mod p, k = 1 mod exp(H),
tB lies in H x {0}; with k, tB = pi_H(B) x {0}.
Control: t with gcd(t, m) > 1 -- count how often A (+) tB = G fails.

Usage: python dilation_check.py exhaustive          (all B containing 0, all complements A containing 0)
       python dilation_check.py sample N SEED        (random B in Z2 x Z6 x Z5, |B| = 6, mixed)
"""
import itertools, random, sys
from math import gcd

def group(mods):
    els = list(itertools.product(*[range(q) for q in mods]))
    idx = {e: i for i, e in enumerate(els)}
    return els, idx

def add(x, y, mods):
    return tuple((a + b) % q for a, b, q in zip(x, y, mods))

def mul(t, x, mods):
    return tuple((t * a) % q for a, q in zip(x, mods))

def complements(B, mods, els, idx, limit=None):
    """All A with 0 in A and A (+) B = G (exact cover by translates a + B)."""
    N = len(els)
    full = (1 << N) - 1
    trans = {}
    for a in els:
        mask = 0
        for b in B:
            mask |= 1 << idx[add(a, b, mods)]
        if bin(mask).count("1") == len(B):
            trans[a] = mask
    # translate a+B covers element g iff a in g - B
    negB = [mul(-1, b, mods) for b in B]
    out = []
    zero = tuple(0 for _ in mods)
    if zero not in trans:
        return out
    def rec(cov, chosen):
        if limit and len(out) >= limit:
            return
        if cov == full:
            out.append(list(chosen)); return
        # first uncovered element
        g = (~cov & (cov + 1)).bit_length() - 1
        ge = els[g]
        for nb in negB:
            a = add(ge, nb, mods)
            m = trans.get(a)
            if m is not None and not (m & cov):
                chosen.append(a); rec(cov | m, chosen); chosen.pop()
    rec(trans[zero], [zero])
    return out

def is_tiling(A, B, mods, N):
    s = set(add(a, b, mods) for a in A for b in B)
    return len(s) == N and len(A) * len(B) == N

def exp_of(mods):
    e = 1
    for q in mods:
        e = e * q // gcd(e, q)
    return e

def check(Hmods, p, A, B, stats):
    mods = Hmods + [p]
    N = 1
    for q in mods: N *= q
    eG = exp_of(mods); eH = exp_of(Hmods); m = len(B)
    k = next(k for k in range(1, p * eH + 1) if k % p == 0 and k % eH == 1)
    for t in range(1, eG + 1):
        tB = [mul(t, b, mods) for b in B]
        ok = len(set(tB)) == m and is_tiling(A, tB, mods, N)
        if gcd(t, m) == 1:
            stats["D_tests"] += 1
            if not ok: stats["D_fail"] += 1
        else:
            stats["ctrl_tests"] += 1
            if not ok: stats["ctrl_fail"] += 1
    for t, name in ((p, "t=p"), (k, "t=k")):
        tB = [mul(t, b, mods) for b in B]
        inH = all(x[-1] == 0 for x in tB)
        ok = inH and len(set(tB)) == m and is_tiling(A, tB, mods, N)
        stats[name + "_tests"] += 1
        if not ok: stats[name + "_fail"] += 1
        if name == "t=k":
            proj = sorted(tuple(b[:-1]) + (0,) for b in B)
            if sorted(tB) != proj: stats["k_not_projection"] += 1
    if any(b[-1] != 0 for b in B): stats["B_not_in_Hx0"] += 1

def new_stats():
    from collections import Counter
    return Counter()

LIM = 200
def exhaustive():
    cases = [([4], 3, [2]), ([2, 2], 3, [2]), ([2, 2, 2], 3, [2, 4]), ([2, 4], 3, [2, 4]),
             ([3, 3], 2, [3]), ([9], 2, [3]), ([3, 3], 5, [3]), ([2, 2], 5, [2]),
             ([2, 6], 5, [3, 4]),   # H = Z2 x Z6 (non-cyclic, mixed |B| = 6), p = 5
             ([2, 3], 5, [2, 3])]
    for Hmods, p, ms in cases:
        mods = Hmods + [p]
        els, idx = group(mods)
        zero = tuple(0 for _ in mods)
        for m in ms:
            st = new_stats(); nfac = 0
            others = [e for e in els if e != zero]
            if len(others) >= 1 and sum(1 for _ in itertools.combinations(range(len(others)), m - 1)) > 300000:
                print(f"H={Hmods} p={p} m={m}: skipped (too many B)"); continue
            for rest in itertools.combinations(others, m - 1):
                B = [zero] + list(rest)
                for A in complements(B, mods, els, idx, limit=LIM):
                    nfac += 1
                    check(Hmods, p, A, B, st)
            print(f"H={Hmods} p={p} |B|={m} (<= {LIM} complements per B): factorizations(0 in A,B)={nfac} " + " ".join(f"{k}={v}" for k, v in sorted(st.items())), flush=True)

def sample(n, seed):
    rnd = random.Random(seed)
    Hmods, p, m = [2, 6], 5, 6
    mods = Hmods + [p]
    els, idx = group(mods)
    zero = tuple(0 for _ in mods)
    others = [e for e in els if e != zero]
    st = new_stats(); nfac = 0; ntile = 0
    for _ in range(n):
        B = [zero] + rnd.sample(others, m - 1)
        cs = complements(B, mods, els, idx, limit=20)
        if cs: ntile += 1
        for A in cs:
            nfac += 1; check(Hmods, p, A, B, st)
    print(f"sample H={Hmods} p={p} |B|={m}: B tried={n} tiling B={ntile} factorizations={nfac} " + " ".join(f"{k}={v}" for k, v in sorted(st.items())), flush=True)

if __name__ == "__main__":
    if sys.argv[1] == "exhaustive": exhaustive()
    else: sample(int(sys.argv[2]), int(sys.argv[3]))
