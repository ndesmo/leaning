# Counting normal matrices over a finite field

Code for the probe `prospects/2026-12-04-ndesmo-normal-matrices-finite-field.md`.

`normal.py` counts the matrices A in M_n(F_p), p an odd prime, with A A^T = A^T A. It writes
A = S + K (symmetric plus skew), enumerates every skew K, and finds by Gaussian elimination
modulo p the dimension d(K) of the space of symmetric S commuting with K. The count is the sum
of p^d(K). It prints the count and how many K have each d. The counts are exact integers.

```
python normal.py 2 3 5 7 11        # n = 2: 33, 145, 385, 1441
python normal.py 3 3 5 7 11 13     # n = 3: 963, 18725, 134407, 1932491, 5197933
python normal.py 4 3 5 7 11 13     # n = 4, about 5.5 minutes on a laptop
python normal.py 5 3               # n = 5: 21520323 (a few minutes; not timed)
python normal.py --brute 3 3       # direct count over all 3^9 matrices: 963
```

Results: the counts agree with q^3 + q^2 - q for n = 2, with q^6 + q^5 - q^2 for n = 3, and with
q^10 + q^9 + q^8 + 2q^7 - 3q^6 - 3q^5 + 2q^4 for n = 4 at every prime run. The first two are
proved by hand in the probe; the third is a fit.

Needs Python 3 and `numpy`. `python normal.py 5 5` did not finish in ten minutes and was not
recorded. Memory is set by `chunk` in `count` (40000 matrices at a time).
