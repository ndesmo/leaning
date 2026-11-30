"""Markdown table: the 33 odd L <= 1e8 where Lemma A fails, with the flat Lemma B margin and the
Lemma PM value nu (positive = excluded).  Usage: python table33.py ../lp/bulk/certs_1e8.json"""
import sys, json
from blocklib import best_nu, flat_block_best, factor
S = json.load(open(sys.argv[1]))['survivors']
print("| L | factorisation | Lemma B margin | Lemma PM nu | k | tree |\n|---|---|---|---|---|---|")
for L in S:
    fac = factor(L); fb, _ = flat_block_best(fac); v, k, tr = best_nu(fac)
    f = "*".join(f"{q}^{e}" if e > 1 else str(q) for q, e in fac)
    print(f"| {L} | {f} | {fb:.4f} | {v:.5f} | {''.join(map(str,k))} | {tr if v > 0 else "-"} |", flush=True)
