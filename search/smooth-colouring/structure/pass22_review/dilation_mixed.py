"""Mixed non-cyclic analogue of the pass-13 step: H = Z2 x Z6 (= Z2^2 x Z3), p = 5, |B| = 6 = 2*3.
B is a random lift {(h, c_h)} of a 6-subset B0 of H (random Z5 parts), so B is generally NOT in H x 0.
For every B that tiles G = H x Z5 (complements found by exact cover, <= 20 per B), check D and the
setting via dilation_check.check. Extra control: t with gcd(t, 6) > 1 for which tB does NOT collapse
(|tB| = 6) -- does A (+) tB = G fail there?
Usage: python dilation_mixed.py N SEED [Hmods p m]"""
import random, sys, itertools
from math import gcd
from dilation_check import group, complements, check, new_stats, mul, is_tiling, exp_of
N, seed = int(sys.argv[1]), int(sys.argv[2])
Hmods = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "2,6").split(",")]
p = int(sys.argv[4]) if len(sys.argv) > 4 else 5
m = int(sys.argv[5]) if len(sys.argv) > 5 else 6
rnd = random.Random(seed)

mods = Hmods + [p]
els, idx = group(mods)
Hels = list(itertools.product(*[range(q) for q in Hmods]))
st = new_stats(); ntile = 0; nfac = 0; strong_ctrl = 0; strong_fail = 0
for _ in range(N):
    B0 = [Hels[0]] + rnd.sample(Hels[1:], m - 1)
    B = [Hels[0] + (0,)] + [tuple(h) + (rnd.randrange(p),) for h in B0[1:]]
    cs = complements(B, mods, els, idx, limit=20)
    if cs: ntile += 1
    for A in cs:
        nfac += 1
        check(Hmods, p, A, B, st)
        for t in range(1, exp_of(mods) + 1):
            if gcd(t, m) > 1:
                tB = [mul(t, b, mods) for b in B]
                if len(set(tB)) == m:
                    strong_ctrl += 1
                    if not is_tiling(A, tB, mods, len(els)): strong_fail += 1
print(f"mixed H={Hmods} p={p} |B|={m}: lifts tried={N} tiling B={ntile} factorizations={nfac} "
      + " ".join(f"{k}={v}" for k, v in sorted(st.items()))
      + f" noncollapsing_ctrl_tests={strong_ctrl} noncollapsing_ctrl_fail={strong_fail}", flush=True)
