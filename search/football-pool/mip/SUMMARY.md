# MIP probe for the LMT route to K3(6,1) >= 73 (retrospective, computational)

All infeasibility statements are [numerical, uncertified] (floating-point MIP). Nothing here is a proof.

## Tools
HiGHS 1.16.1 (highspy). SCIP 6.3.0 (pyscipopt) installed but not used. OR-tools 9.15 (CP-SAT) tried in earlier passes. No exact SCIP, no VIPR available. 16 cores / 22 threads, Windows; runs shared the CPU with each other and SA jobs, so times are pessimistic (maybe 2x). Code: mip.py, sa.py; logs in bulk/.

## Models
Cover: ball sum >= 1 for each word, x binary. Slice symmetry (valid): the group can move any slice {w_i=a} to {w_0=0}, so WLOG slice (0,0) has the minimum count over all 3n slices. n=6: slice(0,0)=p exactly, all other slices >= p (as LMT). n=5: slice(0,0) <= floor(M/3) (min <= average), all slices >= slice(0,0).

## Results
1. n=5 optimisation, no symmetry breaking (`python mip.py opt 5`): not finished; at ~1475 s bound 24.05 vs incumbent 27, 27.6k nodes.
2. n=5 sum<=26 with slice constraints (`python mip.py feas 5 26 - 1200`): Infeasible in 701 s, 23,678 nodes [numerical, uncertified]. Plain CDCL/CP-SAT failed at 600 s.
3. n=6, p=18 (`python mip.py feas 6 72 18 1800`): time limit at 1805 s, 6,684 nodes, no solution, no infeasibility. Feasibility problem, so no dual-bound trajectory (stays 0). p=19 not attempted.
4. SA (`SATEMP=0.4 python sa.py p 300 72 2`), min holes: p=18:15, 19:17, 20:13, 21:11, 22:13, 24:17 (earlier short runs 11..28). Far above the known unconstrained 2, so the annealer is too weak to test LMT's lemma; uninformative.

## Rerun
cd /c/w/explorer/search/football-pool/mip; python mip.py opt 5; python mip.py feas 5 26 - 1200; python mip.py feas 6 72 18 1800; SATEMP=0.4 python sa.py 18 300 72 2

## Verdict
No evidence that modern MIP makes LMT's route feasible. n=5 needs ~12 min even with slice constraints; n=6 p=18 (LMT's cheapest case) made no conclusive progress in 30 min on 22 threads. p=21 alone cost LMT 5.6 CPU-years; even 100x leaves weeks, and there is no certificate. Uncertainty: one solver, default settings, no custom branching/cuts or orbital fixing, single contended runs, p=18 not run to completion, so no speedup factor can be quoted. LMT's tailored branching/isomorphism pruning probably matters more than raw solver speed.
