# Pass 2 (computational) - Ferrers-state encoding

Files: menc2.py (menc.build + Schroeder Lemma 5.1 clauses + sound x-reflection lex-breaking; soundness
argued in its docstring), run2.py (single solve), cnc2.py (cube-and-conquer, exhaustive: all 2^depth sign
patterns of `depth` orientation vars S(i,i+1,i+2), every orientation lies in exactly one cube), p2a.sh.
menc.py untouched.

## Sanity (all agree with menc.py; all < 1 s)
cd upper; python run2.py N n a b 120 STATES SYM [1 = plain menc]
- M6(4,5): N=9,10 SAT; N=11 UNSAT (states on, states+sym 6, plain menc all agree)
- n=5,a=4,b=4: N=6 SAT, N=7 UNSAT (all variants agree)
- M7(5,6): N=25 SAT (0.4s plain, 0.4s states, 0.8s states+sym12)
- M7(5,7): N=26 SAT (0.4s plain, 0.9s states, 1.3s states+sym12)
Size at N=26 (5,7): plain 20000 vars / 230700 clauses; states 43140 / 315537.

## Hard instances: NOTHING FINISHED
- M7(5,6) N=26 (published UNSAT) and M7(5,7) N=27, each with {plain, states, states+sym12}: no result.
- python cnc2.py 30 7 5 7 6 14 120 1 0 (64 cubes, 14 workers): no cube reported in ~10 min.
Runs were cut off by the tool's ~10 min background limit.

Tooling finding: pysat cadical195 does NOT honour Solver.interrupt() (solve_limited(expect_interrupt=True)
never returns on the timer). So timeouts in run.py, cnc.py, run2.py, cnc2.py are ineffective and a TIMEOUT
is never printed; this likely explains the empty logs of the previous pass (logs/m757_27.log etc.). Use a
hard process kill (`timeout 600 python ...`), a subprocess per cube, or a solver with interrupt support.

## Verdict
No UNSAT obtained; no bound on M7(5,7) claimed; no DRAT proof. The state clauses give no visible speedup
on instances that finish (SAT cases slightly slower); no evidence on UNSAT hardness.
Next: per-cube subprocess with hard kill, deeper cubes (depth 12+), a native cadical/kissat with DRAT.
