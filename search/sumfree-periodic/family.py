"""Conjecture 4 of van Berkel-Bosma (arXiv:2609.16843v2): S_{1,d-1,2d-1}, d >= 3.
For each d compute minimal (k, p, m) certified by Lemma 7, compare with (d+3, d, 8d-1),
and print preperiod entries and the period entries (one period, K+1..K+m)."""
import sys
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sumfree import analyse
D = int(sys.argv[1]) if len(sys.argv) > 1 else 60
for d in range(3, D + 1):
    r = analyse((1, d - 1, 2 * d - 1))
    pred = (d + 3, d, 8 * d - 1)
    got = (r["k"], r["p"], r["m"])
    print(f"d={d} k,p,m={got} cert={r['certified']} K={r['K']} conj={'OK' if got == pred else 'DIFF ' + str(pred)}")
    print("   pre:", r["pre"])
    print("   per:", r["per"])
    print("   res:", r["resid"])
