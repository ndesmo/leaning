# pop: class-size lower bounds for C7-sets (ES(7), Schroeder classes)

Question: can C7 <= 49 be improved without the big LRAT certificate, via (bound on |X|) + (bound on min(|N0|,|R|)) <= 24?
Result: no. C7-sets exist with |X| = 13 (N=24) and, separately, with min(|N0|,|R|) = 13 (N=30), so x+m = 26 > 24.

Files: popsearch.py (CNF = upper/menc.build for M n7 a6 b6, plus fully-equivalent chain-length DP variables for
"ends/starts a 5-cup/5-cap", membership vars implying the class conditions, seqcounter cardinality), runall.py
(subprocess + hard timeout, glucose4, saves cert), greedy.py (raise t, runs the checker after each SAT),
check_pop.py (independent brute-force checker: signotope axiom on all 4-sets, no 6-cup/6-cap, no convex 7-gon via
the Caratheodory triangle test, recomputed class sizes; shares no code with the search), certs/, logs/.

Results (every cert re-verified by check_pop.py):
- |X| >= 13 at N=24 (certs/pop_X_N24_t13.json). N=30 reached 10; N=20 reached 12.
- |R| alone: >= 17 at N=24, >= 16 at N=30.
- min(|N0|,|R|) >= 13 at N=30 (certs/pop_NR_N30_t13.json, joint query: |N0|=13, |R|=14); 13 at N=28; 12 at N=26; 11 at N=24.
  N0 and R are disjoint, so min <= N/2.
- Witness M_n7_a6_b6_N30: X=2, R=7, N0=14 (reproduced).
UNSAT (pysat glucose4, no proof checked; fixed-N facts only): X>=13 at N=20; R>=14 at N=20; R>=18 at N=24;
min>=12 at N=24; min>=13 at N=26; min>=14 at N=28.
Timeouts (150-200 s): X>=14 N=24, X>=11 N=30, min>=14 N=30, N0>=21.

Reproduce: `python runall.py X 24 13 300`; `python runall.py NR 30 13 300`;
`python check_pop.py certs/pop_X_N24_t13.json certs/pop_NR_N30_t13.json`; sweep: `python greedy.py X 24 2 150`.

Caveat: all numbers are lower bounds on maxima (witnesses). The proved bounds are 13 and 16, so |X|=13 is tight
and min(|N0|,|R|) is between 13 and 16.
