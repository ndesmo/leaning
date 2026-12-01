"""Constructive adversary aimed at the bound's own extremal configuration: every class is nested
on earlier coordinates through one point z (so Thm 2.6's nesting is tight) and the classes of a
stage take distinct residues on the stage coordinate, avoiding z_p (so later fibres through z
keep density c). 3-power classes: r3 = 0, r9 = 1 (disjoint, gamma3 = 9/5 attained), z_3 = 2.
usage: python extremal.py L [z-offset seed]"""
import sys, json, numpy as np
from sympy import factorint
from ledger import vexp

L = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
fac = sorted(factorint(L).items()); P = [p for p, _ in fac]; H = dict(fac)
mods = sorted(d for d in range(2, L + 1) if L % d == 0)
z = {3: 2}
for p in P[1:]: z[p] = 0
used = {p: {} for p in P}       # per stage prime: residue mod p^h -> count
res = []
from sympy.ntheory.modular import crt
for d in mods:
    big = max(p for p in P if d % p == 0)
    if big == 3:
        res.append({3: 0, 9: 1, 27: 10}.get(d, 1 if d == 9 else 0)); continue
    e = vexp(d, big)
    # residue on the stage coordinate: least-used value != z mod p, among residues mod p^e
    cands = [r for r in range(big ** e) if r % big != z[big] % big]
    cnt = used[big]
    r_p = min(cands, key=lambda r: (cnt.get(r % big, 0), rng.random()))
    cnt[r_p % big] = cnt.get(r_p % big, 0) + 1
    ms, rs = [], []
    for q in P:
        v = vexp(d, q)
        if not v: continue
        ms.append(q ** v); rs.append(r_p if q == big else z[q] % q ** v)
    res.append(int(crt(ms, rs)[0]))
json.dump({"L": L, "mods": mods, "results": [[0, res]]}, open(f"bulk/extremal_{L}.json", "w"))
print("wrote", f"bulk/extremal_{L}.json")
