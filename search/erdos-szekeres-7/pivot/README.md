# Pivot: several split variants and coupling (ES(7), pass-4 lateral)

Goal: break the additive floor ES(7) <= C7 + X + 2 by using two split variants at once, or by
coupling |U| and |L|. Verdict: **no unconditional improvement; both versions are dead as
practical routes.** One conditional bound survives, but its condition looks harder to certify than
the current bottleneck C7 <= 49. Details are below.

## Definitions

- Q7 set S: x-sorted, general position, no 6-cap, no convex 7-gon. ES(7) <= Q7 + 2 (Schroeder Prop. 2.1).
- Variant 1 (Schroeder Thm 3.2): p(x) = the neighbour of x with minimum slope.
  U1 = {x : p(x) > x} (caps ending at x extend right), L1 = {x : p(x) < x} (cups starting at x extend left).
  So U1 has no 5-cap (M7(5,7)-type) and L1 has no 6-cup (C7-type).
- Variant 2 (mirror x -> -x): p'(x) = the neighbour with maximum slope.
  U2 = {p'(x) < x} (caps starting at x extend left), L2 = {p'(x) > x} (cups ending at x extend right).
- Orientation form (z < x < y; checked against real slopes in `test_real.py`):
  - x in U1 iff there is y > x with (z,x,y) a cap for every z < x;
  - x in L1 iff there is z < x with (z,x,y) a cup for every y > x;
  - U2 and L2 are the same with the roles of y and z swapped.
- The y-reflection and other sweep directions are not usable: the y-reflection turns "no 6-cap"
  into "no 6-cup", and with a fixed root every admissible projective frame gives the same
  signotope. Other roots give different Q-sets on different point subsets.

## Cells [own argument, unreviewed; numerical: `test_real.py`, 1500 real sets, 0 violations]

Each chain gains one point for each end that extends; extensions at the two ends add distinct
outside points.

| cell | members | extra structure | capacity |
|---|---|---|---|
| a = U1&U2 | caps extend at both ends | no 4-cap | M7(4,7) = 16 [numerical: Glucose4, SAT at 16, UNSAT at 17 in 1.1 s, no proof certificate] (classically <= 21) |
| b = U1&L2 | caps and cups ending at x extend right | no 5-cap, no 6-cup | M7(5,6) = 25 (Schroeder, LRAT) |
| c = L1&U2 | cups and caps starting at x extend left | no 6-cup, no 5-cap | 25 |
| d = L1&L2 | cups extend at both ends | no 5-cup | M7(6,5) = 25 |

## (a) Two variants: dead

- **Four-cell bound.** The cell LP (`cell_lp.py`, with a+b, a+c <= m and b+d, c+d <= C7) never
  beats m + C7.
  - Without C7 it gives |S| <= m + 50, i.e. ES(7) <= M7(5,7) + 2·M7(5,6) + 2. That is the
    known C7 <= M7(5,6) + M7(6,5) = 50 split again, one worse than Schroeder's 49.
  - At n = 6 the LP gives 25 against the true Q6 = 15. The slack lies entirely in how the cells
    interact.
- **Labelled coupling of b and c.** Points of b and c carry labels, and a chain from s to t
  satisfies len + [s in c] + [t in b] <= 5 for caps and <= 6 for cups. Let K7 be the largest
  labelled set of this kind (`ksat.py`).
  - Then **ES(7) <= M7(4,7) + K7 + M7(6,5) + 2 = K7 + 43** [own argument, unreviewed].
  - This needs neither C7 nor M7(5,7).
  - It beats 81 iff K7 <= 37. K7 <= 30 would give 73.
  - Data: K6 = 14 exactly (UNSAT at 15). That equals C6, and the actual maximum of b + c over
    Q6 sets is also 14, so the abstraction is tight at n = 6.
  - K7 >= 30 [numerical: SAT witness `K_n7_N30_b0_c0.json`, checked by `kcheck.py`]. N = 31 gave no result in 600 s, and N = 32–36 were killed after about 13 min, on a loaded machine. So K7 may well be 30, like K6 = C6.
  - Trivially K7 <= 25 + 25 = 50.
  - So the condition K7 <= 37 asks to certify 13 points below the trivial bound. C7 <= 49, 1 point
    below its trivial bound, already took Schroeder's state-space LRAT. If K_n tracks C_n (as at
    n = 6), the route is conjecturally worse than C7 + D7.
  - Verdict: conditional, checkable, but impractical.
- **Different roots (real sets, `roots.py`).** The greedy random 7-gon-free sets only reach 21
  points.
  - Intersections across roots of the L-parts are 0–8 points and contain convex 5- and 6-gons.
  - No extra forbidden structure is visible, and no lemma connects chains in different frames.
  - Inconclusive and weak.
- **Witnesses (`witnesses.py`).** On every Q7 witness (ES(7) minus its root, 31 points, and the
  certs), all cells stay well within their capacities. For example, ES7 minus point 0 has
  (a,b,c,d) = (0,15,1,15), U2 = 1 and L2 = 30.

## (b) Coupling g(b) at n = 6: dead

Exact (`n6grid.py`, Glucose4, 60 s limit, abstract signotopes):

- Every split |U1| = u, |L1| = N − u with 1 <= u <= min(11, N−1) is feasible for every N <= 15.
- So g6(b) = 15 − b for b >= 4 (g6(14) = 1). The frontier is exactly u + l <= Q6: the coupling
  is total, but it *is* Q6 = 15, with no intermediate structure to exploit.
- At N = 15 each cell reaches its own capacity separately: max a = 5, b = c = d = 10. Also
  max |U2| = 11, max |L2| = 14, max (|U1|+|U2|) = 19 and max (b+c) = 14.
- So individual cell capacities are tight, and any gain must come from joint constraints, which
  are as hard as the problem itself.

## Files and reproduction (run from this directory)

- `lib.py`: helpers.
- `python test_real.py 1 1500`, `python test_label.py 2 1500`: soundness tests on real point sets.
- `python witnesses.py`: cell table on the witnesses.
- `python cell_lp.py`: the LPs.
- `python n6grid.py 60 > n6grid.txt`: the n = 6 tables.
- `python ksat.py n N timeout` and `python kcheck.py K_n7_N30_b0_c0.json`: K_n.
- `python a7sat.py 17 300`: M7(4,7).
- `python roots.py 1 3`: different roots on real sets.
- Logs: `n6grid.txt`, `klog_7_*.txt`, `alog_*.txt`.
