# C7 = M7(6,6): is there a 31-point signotope? (no cup6, cap6, convex 7-gon)

Result: no 31-point signotope found; nothing proved. Evidence is weak-to-moderate negative; see below.

## What was run (all under hard `timeout`; no stray processes left)
1. `sat31.py` N=31, upper/menc2 encoding (Ferrers-state clauses, optional reflection lex-leader on a prefix of 60 triples),
   7 configs in parallel, 1500 s each: cadical195 {states+sym60, states only, sym60 only, states+sym60 with random phases seed 1,2},
   glucose4 states+sym60, maplechrono states+sym60. ALL TIMED OUT (no SAT, no UNSAT). Uninformative.
2. `ext.py` (one-point extension, glucose4, 100k-conflict budget, every insertion position 0..30): the 30-point witness
   upper/certs/M_n7_a6_b6_N30.json and 22 further diverse 30-point witnesses (`gen30b.py`: keep k random points of the base witness
   at random positions, with random reflection / cup-cap swap, re-solve N=30 with random phases; bulk/w30_*.json, pairwise distinct,
   Hamming distance ~1500-2500 of 4060 triples from base, two spot-checked by check31.py). Result: 23 of 23 witnesses
   non-extendable at all 31 positions, every call UNSAT well within budget (pysat, no proof). 0 extendable.
3. `lns.py` (large-neighbourhood search; replaces the requested stochastic local search): keep 30-r points of a witness (signs fixed,
   random positions among 31 indices), SAT for the rest. r=4,8,12: all UNSAT in ~0.3 s each (small sample, console only: ~5 + 3 + 3 rounds
   on the base witness; logged: 20 rounds r=12, all UNSAT). r=13,14 rounds take minutes (glucose, 200k conflicts) and no result was logged within
   the 300-900 s windows (the first 900 s run lost its output because progress was only printed at the end; fixed afterwards).
   So the LNS covers only r<=12 reliably, i.e. a 31-point model sharing >=18 points with a known witness is ruled out for the few
   tested subsets only (pysat, no proof, not exhaustive).
4. A true stochastic local search (flip-with-axiom-check, objective = #6-cup+#6-cap+#7-gon) was NOT written.

## Independent checker
`check31.py cert.json`: from definitions (axiom on all 4-sets, DFS longest cup/cap, convex 7-subset search by Caratheodory triangle tests).
Passes on the N=30 witness and on two generated witnesses; rejects an all-cup N=6 sequence. No 31-point cert exists to check (certs/ empty).

## Verdict
Not found; inconclusive. The strongest observation is rigidity: all 23 witnesses are maximal under one-point insertion, and
random 18-point sub-signotopes of a witness already admit no 31-point completion. This is consistent with C7 = 30 but is not evidence
of a proof, and the N=31 full SAT is far beyond a 25-minute single-solver budget.

## Reproduce (from this dir)
    timeout 1500 python sat31.py 31 1 60 cadical195 0
    timeout 300 python gen30b.py 11 6        # -> bulk/w30_11.json
    python ext.py bulk/w30_11.json 100000
    timeout 300 python lns.py ../upper/certs/M_n7_a6_b6_N30.json 12 400 1 200000
    python check31.py ../upper/certs/M_n7_a6_b6_N30.json
