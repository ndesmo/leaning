"""Sweep: certify every odd L<=N with sigma(L)>=2L by Lemma A (k-vector) or, failing that, by
Lemma PM (k-vector + binary split tree).  Usage: python sweep.py N [lemmaA_certs.json]
If a Lemma-A certificate file from ../lp/gen_certs.py with the same N is given, it is reused
(its entries are re-verified by verify_block.py anyway); otherwise the enumeration is redone.
Writes bulk/certs_pm_<N>.json = {"N":N, "A":[[L,[[q,e,k],..]],..], "PM":[[L,[[q,e,k],..],tree],..],
"survivors":[L,..]}."""
import sys, json, time
sys.path.insert(0, '../lp')
from blocklib import best_nu, factor
t = time.time(); Ns = sys.argv[1]; N = int(float(Ns))
if len(sys.argv) > 2:
    src = json.load(open(sys.argv[2])); assert src["N"] == N
    A = src["certs"]; fails = src["survivors"]
else:
    from crit import odd_abundant, best
    A = []; fails = []
    for L, fac in sorted(odd_abundant(N)):
        v, k = best(fac)
        if v < 1 - 1e-9: A.append([L, [[q, e, kk] for (q, e), kk in zip(fac, k)]])
        else: fails.append(L)
    print("enumerated", len(A) + len(fails), "lemmaA fails", len(fails), round(time.time() - t), "s", flush=True)
PM = []; surv = []
for L in fails:
    fac = factor(L); v, k, tree = best_nu(fac)
    if v > 1e-9: PM.append([L, [[q, e, kk] for (q, e), kk in zip(fac, k)], tree, v])
    else: surv.append(L)
print("N", N, "A", len(A), "PM", len(PM), "survivors", len(surv), "time", round(time.time() - t), "s")
print("first survivors:", surv[:20])
print("min nu over PM certs:", min((p[3] for p in PM), default=None))
json.dump({"N": N, "A": A, "PM": [p[:3] for p in PM], "survivors": surv},
          open(f"bulk/certs_pm_{Ns}.json", "w"), separators=(',', ':'))
