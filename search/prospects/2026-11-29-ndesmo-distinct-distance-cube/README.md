# Reproduction

Probe report: `prospects/2026-11-29-ndesmo-distinct-distance-cube.md`.
Needs ortools (CP-SAT).

```
python nmin.py <m> <n> [time_limit_seconds]    # for example: python nmin.py 6 15
```

- `nmin.py` decides whether `{0,1}^n` has m points whose C(m,2) pairwise Hamming distances are
  all distinct, and prints the points if it does. N(m) is the least such n: it is found by
  running a feasible n and an infeasible n - 1. The default time limit is 600 seconds.
- `certificates.txt` holds the output for m = 6, 7, 8: for each, a line `m n STATUS`, then the
  points as 0/1 strings with the sorted list of their distances. A certificate can be rechecked
  without the solver, by computing the Hamming distances of the listed points.
