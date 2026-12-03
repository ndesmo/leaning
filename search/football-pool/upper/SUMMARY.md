# football-pool upper-bound pass 1 (K3(6,1) <= 72?)

Verdict: no 72-word covering code found. Calibration OK (73-word code, `code73.txt`, verified with `verify.py`).
No G-invariant code of size <= 75 for any of the 185 sampled cyclic/abelian groups (best 77). Best 72-word sets leave 2 words uncovered.

## Files
- `sa.py` numba simulated annealing at fixed size K minimising uncovered words (step 1 and step 3).
- `groups.py` enumerates conjugacy classes of cyclic subgroups of S3 wr S6 (key = multiset of (coordinate-cycle length, order of the symbol-permutation product round that cycle)) plus a few abelian 2-generator groups; saves to bulk/groups.pkl.
- `solve_groups.py` orbit CP-SAT (min sum |orbit| x_orbit s.t. all 729 words covered), 15 s, 7 workers per group.
- `lns.py` LNS (keep 58 of 72 words, CP-SAT re-optimises 14 minimising holes).
- `verify.py` standalone verifier (does not import common.py). `code73.txt` verified 73-word code. `best72_2holes.txt` a 72-set with 2 uncovered words (NOT a covering code).
- `group_results.jsonl` one line per group (key, order, #orbits, status, best, bound).

## Step 2: prescribed groups (185 groups; 180 cyclic classes of order <= 12 found by sampling 40000 random elements - 206 classes seen in all, ones of order > 12 skipped - plus 5 abelian 2-generator groups of order <= 12)
Time limit 15 s per group (so FEASIBLE rows are NOT proofs; lower bounds are CP-SAT's bound at timeout). "best" = best G-invariant size found.

| order | #groups | orbit counts (min-max) | best size found (min over groups) | #proved optimal | min proven lower bound |
|--|--|--|--|--|--|
| 2 | 10 | 366-405 | 96 | 0 | 57 |
| 3 | 6 | 243-297 | 89 | 0 | 57 |
| 4 | 18 | 183-216 | 84 | 0 | 58 |
| 5 | 1 | 153-153 | 88 | 0 | 61 |
| 6 | 86 | 122-198 | 78 | 0 | 60 |
| 8 | 5 | 93-99 | 81 | 1 | 64 |
| 9 | 7 | 81-81 | 81 | 1 | 63 |
| 10 | 3 | 77-102 | 81 | 0 | 65 |
| 12 | 49 | 62-99 | 77 | 14 | 63 |

Ten best groups:
| group (conjugacy-class key) | order | orbits | best | bound | status |
|--|--|--|--|--|--|
| `('cyc', ((6, 2),))` | 12 | 63 | 77 | 77.0 | OPTIMAL |
| `('cyc', ((1, 2), (1, 3), (4, 3)))` | 12 | 69 | 78 | 66.0 | FEASIBLE |
| `('cyc', ((1, 3), (1, 3), (2, 1), (2, 3)))` | 6 | 135 | 78 | 60.0 | FEASIBLE |
| `('cyc', ((1, 1), (1, 3), (2, 3), (2, 3)))` | 6 | 135 | 78 | 60.0 | FEASIBLE |
| `('cyc', ((1, 1), (2, 2), (3, 2)))` | 12 | 84 | 80 | 72.0 | FEASIBLE |
| `('cyc', ((1, 2), (2, 2), (3, 1)))` | 12 | 88 | 80 | 74.0 | FEASIBLE |
| `('cyc', ((1, 1), (1, 3), (2, 2), (2, 3)))` | 12 | 72 | 81 | 69.0 | FEASIBLE |
| `('cyc', ((1, 2), (1, 2), (4, 3)))` | 12 | 68 | 81 | 81.0 | OPTIMAL |
| `('cyc', ((1, 2), (1, 3), (2, 2), (2, 3)))` | 12 | 69 | 81 | 69.0 | FEASIBLE |
| `('cyc', ((1, 2), (2, 2), (3, 2)))` | 12 | 83 | 81 | 69.0 | FEASIBLE |

Smallest G-invariant covering sizes found: 77 (cyclic order 12, key ((6,2),), proved optimal for that group), 78 (two groups of order 6, one of order 12). Nothing at or below 75, let alone 72. Caveats: groups of order 2-6 (the most promising, since they allow 72) mostly hit the 15 s limit with bounds ~57-60, so they are NOT excluded; only 1+1+14 groups of order 8/9/12 were proved optimal (all >72). Cyclic classes of order >12 and non-abelian / larger groups were not searched; conjugacy-class enumeration by random sampling may miss a few rare classes.

## Step 3: hole landscape at 72 words
SA, 30e6 moves per restart, T 0.6 -> 0.15 geometric, 8 seeds x up to 40 restarts (stopped early; 60 restarts total finished):
holes histogram: 2 holes: 54, 3 holes: 2, 7: 1, 8: 1, 9: 2 (the 7-9 are probably unlucky restarts).
Best = 2 holes, found in 90% of restarts, i.e. 2 appears to be a robust floor for this method (1 hole was never seen). LNS (2 runs x 30 rounds, keep 58, 20 s per round) never improved on 2 holes.
Sanity: 73 words reaches 0 holes in seconds (5e6 moves).

## Rerun (from this directory, Windows Git Bash)
    python sa.py 73 3 1 5e6                       # step 1 -> bulk/best_sa_K73_s1.txt (copied to code73.txt)
    python verify.py code73.txt 73
    python groups.py                              # writes bulk/groups.pkl
    python solve_groups.py 0 2 15 & python solve_groups.py 1 2 15     # step 2; results in bulk/groups_result_*.jsonl
    for s in 1 2 3 4 5 6 7 8; do python sa.py 72 40 $s 30e6 > bulk/sa72_s$s.log & done   # step 3
    python lns.py bulk/best_sa_K72_s1.txt 30 58 1
