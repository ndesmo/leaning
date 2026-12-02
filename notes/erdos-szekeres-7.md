# Erdős–Szekeres ES(7) = 33 (Erdős #107)

Issue #194 (moonshot, P17). Branch `explore/erdos-szekeres-7`. Search code:
`search/erdos-szekeres-7/`.

## Statement

ES(n) is the least N such that every N points in the plane in general position (no three
collinear) contain n points in convex position. Erdős–Szekeres (1935, 1961): 2ⁿ⁻² + 1 ≤ ES(n),
conjectured equal. Known: ES(4) = 5, ES(5) = 9, ES(6) = 17 (Szekeres–Peters 2006). **Open:**
ES(7) = 33, i.e. every 33 points in general position contain a convex 7-gon.

**Why it matters:** Erdős–Szekeres is a founding problem of Ramsey theory and discrete geometry
(Erdős #107, $500). Suk (2017) proved ES(n) = 2^{n+o(n)}, so the exact conjecture now turns on
small cases; ES(7) is the first open one (Dumitru 2025). A decided ES(7) either confirms the
conjecture's next case or refutes it, and a certified method would be the template for exact
Ramsey-type geometric values.
**Significant result:** a certificate, with a trusted encoding, that excludes a natural and
large class of 33-point counterexamples not already excluded (for example by hull size or
layer structure), or a reduction that provably shrinks the 33-point search space by orders of
magnitude; ES(7) = 33 itself. More values of easier quantities (ES(6) re-checks, small
cups-caps numbers already known) do not count.
**Stop when:** three passes in a row yield nothing, or the best certified class covers a vanishing
fraction of the space with costs growing faster than our compute (more than about 10⁴ CPU hours
estimated for the next class), or ES(7) is settled elsewhere.

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| ES1 | Maximum k-gon-free sets need not be Baek–Balko decomposable, in any direction (k=5: an explicit 8-point set; k=6: all 336 sampled 16-point signotopes) | 8-point set: no convex 5-gon [numerical: checked by an independent script]; non-decomposability in all 28 directions [numerical: brute force by the search's own checker, cross-checked against a second brute force on 60 models] | `search/erdos-szekeres-7/decomp/` |
| ES2 | Signotope witnesses: M7(5,6) ≥ 25, M7(6,6) ≥ 30, M7(5,7) ≥ 26, D7 ≥ 26 (Schroeder's notation) | [numerical: models checked by an independent script]; match conjectured values, so not new | `search/erdos-szekeres-7/upper/certs/` |
| ES3 | ES(7) ≤ C7 + M7(5,7) + 2 (U/L split) | correct [own argument, reviewed by an independent subagent], **not new**: implied by Schroeder's Thm 3.2 with his remark D_n ≤ M_n(n−2,n) (schroeder.txt l. 886); never beats C7 + D7 + 2 | notes, pass 2 |
| ES4 | 6-cup transversals: some 18-point set with no 5-cap and no 7-gon needs 5 points to meet every 6-cup (τ = 5); some 16-point D7-set has τ = 4 | [numerical: witness checked by two independent scripts] (`upper/check.py`, brute-force `lateral/tauchk.py`) | `search/erdos-szekeres-7/lateral/tau_*.json` |

## Literature

Checked 2026-12-02 (pass 1). ES(7) is still open: erdosproblems.com/107 is open with no proof
claims, and formal-conjectures `erdos_107` still has `sorry`.
- **ES(6) = 17 is already Lean-verified:** Subercaseaux et al., ITP 2024, arXiv:2403.17370
  (`gon_6_theorem`, using a cake_lpr-checked UNSAT result as an axiom). Partial win 2 of the issue
  is therefore already done. Marić, Isabelle 2019, verified the encoding.
- **Explicit bounds:** Schroeder, Zenodo 10.5281/zenodo.22842891 (Sep 2026), proves ES(7) ≤ 81
  (Lean, native evaluation, no peer review) via ES(7) ≤ C7 + D7 + 2, with C7 = M7(6,6) ≤ 49,
  D7 ≤ M7(5,6) + 5 and M7(5,6) = 25 (LRAT). jojo259/erdos107-slop-attempt (AI, unreviewed)
  claims ES(7) ≤ 79 and a 33-point "16/17 cut" lemma. Hu–Shao–Shen arXiv:2611.29344 is asymptotic.
- **33-point SAT:** Dumitru arXiv:2512.24061 (v1 only): 13 convex-layer templates are UNSAT
  (Kissat, up to 2.3·10⁶ s each, relaxed 5-point axioms, no proof checking), with no claim that
  they are exhaustive. aliromman/math PR #9 (AI): ES construction minus 2 plus 3 points, LRAT, "Partial".
- **Abstraction limits:** Balko–Valtr show the pure 3-uniform ordered hypergraph analogue has
  ES̄(7) > 32, so the signotope axioms are essential. Whether the signotope ES(7) equals 33 is not
  known.
- **Baek–Balko, SoCG 2025:** ES conjecture true for decomposable sets (Thm 8).
- Koshelev–Koshka arXiv:2604.20120: hexagon variants, not ES(7).

## Exploration journal

### 2026-12-02: pass 1 (claim, literature, imagination, three strategies)

**Literature:** see above. The issue's partial win 2 (Lean ES(6)=17) is already done
(Subercaseaux et al. 2024). The live explicit bound is 81 (Schroeder; 79 claimed, unreviewed).

**Imagined angles (from the imagination subagent), not yet taken:**
- adapt the Lean empty-hexagon development to 7-gons (now known to give only a Lean ES(6));
- point-anchored cup/cap labels as SAT variables plus radial symmetry breaking;
- cube-and-conquer with a Knuth tree-size estimate for N = 33;
- hull-size and layer classes beyond Dumitru's;
- stability: enumerate 7-gon-free sets at 30–32 points;
- local search for a 33-point 7-gon-free signotope (which would refute the abstract version);
- flag-algebra-style double counting of 6-gons;
- halving-line split (16/17, cf. the jojo259 cut lemma);
- find which signotope axioms the ES(6) proof needs.

**Strategies.**
1. *Computational (new): strong encoding plus a cube-and-conquer cost estimate.* Not run: the
   subagent was refused by the session's permission classifier. My own baseline encoder
   (`encode.py`) reproduces ES(5)=9 but does not finish N=17, k=6 in 15 minutes, so any serious
   run needs the Subercaseaux/Scheucher encoding (radial order around an extremal point, anchored
   cup/cap counters).
2. *Lateral (new): certified improvement of the explicit bound below 79.*
   - It extracted Schroeder's proof structure (above).
   - Observation [own argument, unreviewed]: in Schroeder's U/L split by minimum-slope
     neighbour, U has no 5-cap and L has no 6-cup, so ES(7) ≤ C7 + M7(5,7) + 2 without the bridge
     lemma. M7(5,7) ≤ 27 would give ES(7) ≤ 78. The conjectured value of M7(5,7) is 26.
   - Witnesses (checked) reach exactly the conjectured values: M7(6,6) ≥ 30, M7(5,7) ≥ 26.
   - No UNSAT result: the runs at N = 27–31 did not finish. Windows power throttling (EcoQoS)
     slowed background solvers about 12×, and the naive encoding is too weak.
   - Verdict: no bound, but a concrete target: certify M7(5,7) ≤ 27 (UNSAT at N = 28).
3. *Radical (new): reduce ES(7) to Baek–Balko decomposable sets.*
   - Dead: maximum k-gon-free sets need not be decomposable, in any direction (ES1). The first
     failures are at 7 points for k=5 and k=6.
   - Even if the claim held for 32-point sets, it would not glue to 33 points.
   - The salvage left is a subset-closed class with a Theorem-8-type bound.

**Dead ends.** The decomposability reduction (it fails at k = 5 and 6). The baseline naive
encoding (too weak for even N = 17, k = 6).

**Next ideas, ranked.**
1. A strong encoding (radial symmetry breaking, anchored labels) plus solver runs in the
   foreground or unthrottled. First target: UNSAT for M7(5,7) at N = 28, then 27, with DRAT/LRAT.
   This would give ES(7) ≤ 78, a new explicit bound, once the U/L observation passes review.
2. Have the U/L observation reviewed (it is short).
3. A Knuth tree-size estimate for the full N = 33 instance with the strong encoding.
4. C7 = M7(6,6) ≤ 49 is the loosest step (conjectured 30). Attack it with Schroeder's
   Ferrers-state method.

Yield: yes (new lead: ES(7) ≤ C7 + M7(5,7) + 2 survived a first check of witnesses and gives a concrete SAT target; unreviewed)

### 2026-12-02: pass 2 (imagination, one lateral, one computational, one review)

**Imagined angles (pass 2), not yet taken:** (1) stability of extremal M7(5,6) sets and gluing
(the subagent guessed C7 ≤ 49 is a 25+25−1 split; it is not, it is a direct 50-point LRAT
refutation, so the angle needs reframing); (2) LP over the whole M-table with dual-guided SAT (done
by hand inside strategy B below); (3) full certified M6(a,b) table as a model for M7; (4) mine
recurring learned clauses from DRAT proofs of easy instances into geometric lemmas; (5)
allowable-sequence (wiring-diagram) encoding with lexicographic symmetry breaking; (6) ham-sandwich
quadrant normal form for 33 points; (7) supersaturation of 6-gons vs. extension constraints;
(8) realizability gap via the order-type database (≤ 11 points); (9) point-anchored quantities
M_k(a,b; p); (10) decomposability up to t deleted points.

**Strategies.**
1. *Review of ES3 (verification).* The U/L observation is correct (re-derived; random-set test
   `review/ul_split_test.py`, 3000 sets, 0 violations) but **not new**: Schroeder states
   D_n ≤ M_n(n−2,n), so it is the pre-transfer step of his Thm 3.2 and can only help if M7(5,7)
   is easier to certify than D7.
2. *Lateral (new): inequalities over the M-table.* Results [own argument, unreviewed]:
   - The split inside C7 gives only C7 ≤ M7(5,6) + M7(6,5) = 50 (Schroeder has 49).
   - A residual transfer inside C7 (analogue of Lemma 3.1) is dead: `lateral/bridge66.py` finds a
     12-point signotope with the three chains and no 6-cup, 6-cap or 7-gon (abstractly; not checked
     for realizability).
   - **Scheme floor:** every known route has the form ES(7) ≤ C7 + X + 2 with X ∈ {D7, M7(5,7),
     jojo's |T|}, and X ≥ 26 by witnesses, so while C7 ≤ 49 nothing below **77** is possible. C7
     (bound 49, conjectured 30) is the single bottleneck.
   - **Transversal limit (ES4):** a "delete c points to kill all 6-cups, then use M7(5,6) = 25"
     argument needs c ≥ 5 for M7(5,7) (18-point witness with τ = 5), so on M7(5,7) it gives at best
     30, i.e. no improvement on 81. For D7, τ ≥ 4 is attained (16 points); τ ≥ 5 is undecided at
     N = 16–20 (runs killed). Schroeder's 5 is optimal for M7(5,7)-type sets; for D7 a τ ≤ 4 proof
     would give only 80. Partial argument: 6-cup last points lie no earlier than any 6-cup's first
     point, so |E| ≤ 4 ⇒ τ ≤ 4.
3. *Computational (new ingredient: Schroeder's Ferrers states as redundant clauses, plus sound
   reflection lex-leader).* `upper/menc2.py`, `run2.py`, `cnc2.py`, summary `upper/runs_pass2.md`.
   Sanity cases agree with `menc.py`. **Nothing hard finished:** M7(5,6) at N = 26 (published
   UNSAT) and M7(5,7) at N = 27 ran about 64 min in every variant without a result; the
   64-cube run at N = 30 produced no cube in 10 min. The state clauses do not speed up SAT cases.
   Tooling bug found: pysat's cadical195 ignores `interrupt()`, so all our in-script timeouts are
   ineffective (explains pass 1's empty logs; processes had to be killed by hand).

**Dead ends.** Residual transfer inside C7 (abstract counterexample). Transversal + M7(5,6) route
for M7(5,7) (τ = 5 witness). Ferrers-state redundant clauses with pysat CaDiCaL (no help; cannot
even reproduce the published M7(5,6) ≤ 25 in an hour, which Schroeder does with a hole-set
formula over the 35 states, not over points).

**Next ideas, ranked.**
1. Re-implement Schroeder's *state-space* (hole-set) formula, not the point encoding: for
   M7(5,6) it is 461 variables; for M7(5,7) the universe is 56 states. This is the only encoding
   seen that reaches these sizes. First reproduce M7(5,6) = 25, then try M7(5,7) ≤ 29 (→ 80) and
   ≤ 27 (→ 78).
2. Attack C7 itself (the bottleneck, every unit is a unit of ES(7)): a state-space certificate
   for C7 ≤ 48, using Schroeder's equality partition (Lemma 5.3) with stronger population lemmas.
3. Hard-kill harness (subprocess per cube) for any further point-encoding runs.
4. Imagined angles 5 (wiring diagrams) and 8 (realizability gap at small sizes).

Yield: no (the transversal limit and scheme floor are clarifications of known routes, not a new route; no bound moved)

