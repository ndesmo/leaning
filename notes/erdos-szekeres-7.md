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
