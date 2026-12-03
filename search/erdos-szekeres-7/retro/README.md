# Retrospective check of the ES(7) <= 79 argument and the 16/17 cut lemma

Sources checked: `upper/lit/es7-79.tex` and `upper/lit/balanced-cut.tex`, local copies of the TeX in
jojo259/erdos107-slop-attempt (an AI-written repository that nobody has reviewed), against Schroeder's text
`upper/lit/schroeder.txt` (Zenodo 10.5281/zenodo.22842891). Repository facts (section 4) come from reading
its GitHub sources on 2026-12-03. We downloaded no traces or ZIPs.
All arguments below are **[own argument, unreviewed]** unless they are labelled as a computation.

## 1. ES(7) <= 79 (es7-79.tex)

### Claim structure
Take a 79-point counterexample and chart it from a hull vertex o. This gives S: 78 points with no 6-cap and no convex 7-gon.
Run a greedy pass from right to left. It selects s if some 6-cup starts at s and its other 5 vertices lie to the right and are unselected.
Call the selected points T and the rest Q = S \ T.
- (G) Q has no 6-cup, so |Q| <= C7 = M7(6,6) <= 49 (Schroeder Prop 5.6, computer-assisted).
- |T| <= 28. Then 78 <= 77, a contradiction. So ES(7) <= 1 + 49 + 28 + 1 = 79. This uses X = 28 in our scheme ES(7) <= C7 + X + 2, which is consistent with the pass-2 floor X >= 26.

The proof of |T| <= 28 rests on these lemmas:
1. Protection: no 5-cap ends at any point that starts a 6-cup. So T contains no 5-cap.
2. Junction: no h in T ends a 5-cup and starts a 4-cap inside T. This reduces to the three-chain bridge (Schroeder Lemma 3.1, n = 7) with q in T and t in Q, so q != t.
3. Right roots: every endpoint of a 6-cup inside T starts only cups in T.
4. Anchoring: this is the same as Schroeder Lemma 4.2.
5. Exchange: let D be in F (no 5-cap, no 6-cup), |D| >= 9, with D before s. If D+s has a 6-cup and an ambient 6-cup s,q,...,t exists, then D+q is in F. The 6-cup half of this is proved by hand. The 5-cap half reduces to the **15-point exclusion** (a SAT/LRAT certificate).
6. Consequence: no 25-point member of F lies strictly before a selected point. This follows from Theorem 5.2 (M7(5,6) = 25, computer-assisted) and Exchange.
7. Endpoint argument: suppose |T| >= 29, take 29 points of T, let y be the last and P the other 28. The 6-cups of P have transversal number >= 4. The endpoint set E is a cup together with y, so 4 <= |E| <= 5. Each case gives a 24-point D in F before x = max E, and a cap x,y,t for every t > y. Exchange at x yields q > y, and the cap x,y,t together with the witness cup x..t forms a heptagon.

### Verdict per step
| Step | Verdict |
|---|---|
| Chart reduction, (G), \|Q\| <= 49 given Prop 5.6 | verified (by hand) |
| Protection | verified (by hand) |
| Bridge (Lemma 3.1, n=7) | verified twice: the paper's case analysis re-derived by hand, and SAT on signotopes is UNSAT for every number m = 5..9 of points after s |
| Junction, Right roots, Anchoring | verified (by hand) |
| Exchange, 6-cup half | verified (by hand) |
| Exchange, 5-cap half (reduction to the 15-point configuration, including the fill to 9 points) | verified (by hand) |
| 15-point exclusion | **independently re-verified**: our own encoding over rank-3 signotopes with the full heptagon exclusion is UNSAT with CaDiCaL 1.9.5 and Glucose 4 in under 1 s. Dropping any single premise gives SAT, so every premise is needed and the encoding is not vacuous. One SAT model with a premise dropped passed the independent `upper/check.py` |
| Consequence | verified (given Thm 5.2) |
| Endpoint argument (k=4 and k=5 cases, common contradiction) | verified (by hand). No gap found |

**Overall:** no gap or error was found. Our independent SAT run checks the only new finite computation, the 15-point exclusion. So ES(7) <= 79 rests on exactly the same unchecked-by-us inputs as Schroeder's ES(7) <= 81: Theorem 5.2 (M7(5,6) <= 25) and Proposition 5.6 (C7 <= 49). Both are Schroeder's computer certificates, replayed in Lean through `native_decide` (the repository's RELEASE.md counts "19 from Schroeder's proofs" among the native evaluations). The bound therefore **stands conditional on Schroeder's two computations**. It adds no new trusted computation beyond the 15-point check, which is small and which we reproduced. Neither paper has been peer-reviewed.

Our signotope check is stronger than needed, since it covers abstract order types and not only point sets. It does not reuse the repository's "path/span bit" encoding.

## 2. The 16/17 cut lemma (balanced-cut.tex)
Statement: every 33 points in general position contain a convex 7-gon, or a line splits them 16/17 with a convex hexagon on each side.

Structure: if some strict 16-side contains a hexagon, the 17-point complement has one by ES(6) = 17. Otherwise:
- (a) Counting: there are M strict 17-sides and 2M nested (16,17) pairs with a common direction. So the removable points over all 17-sides total 2M.
- (b) If a 17-side has >= 3 removable points, then 3 consecutive hull corners of it are removable.
- (c) By the **consecutive-corner deletion theorem**, one of them can be deleted while keeping a hexagon, which contradicts the assumption. So every 17-side has exactly 2 removable points B and b, and its complement lies strictly on one side of line Bb.
- (d) Median ray: take A leftmost and B of radial rank 16. W is the 15 points radially before B and V the 16 after. W+A and W+B are hexagon-free 16-sides, so the hexagon guaranteed in W+A+B uses both A and B. Together with b this gives a 6-cap in the chart from A, hence a heptagon.

| Step | Verdict |
|---|---|
| (a) counting identity | verified by hand. Random test: 0 failures in 500 sets of 33 points, 2000 of 13, 2000 of 9 (`cut_test.py`, C1/C2) |
| (b) three consecutive corners | argument checked. Random test C3: 0 failures (17-sides with 3-5 removable points occur often) |
| tie property for exactly 2 removable points | argument checked. Random test C4: 0 failures |
| median-ray set-up (V and V+B strict sides, B removable) | verified. Random test C5: 0 failures |
| radial positivity, chart (y/x, -1/x) flips signs (det -1), 6-cap, rooted-cap transfer | verified (by hand) |
| ES(6) = 17 | published theorem (Szekeres-Peters 2006) |
| consecutive-corner deletion theorem (17 points) | **not checked by us.** It is their own computer-assisted claim: CaDiCaL traces of about 700k RUP lines each, checked by DRAT-trim and replayed in Lean's LRAT checker via `native_decide`. The geometric-to-SAT reduction is in papers/consecutive-hull-corners.tex, which we have not read. A 300 s local-search hunt (`corner_search.py`, 2 restarts) found no counterexample. Its best set had only 5 hexagons, and for every consecutive corner triple at least 5 of them avoid some corner. This is weak evidence |

**Overall:** the lemma is correct if the consecutive-corner deletion theorem is correct, and we found no gap in the human part. The ES(7) <= 79 argument does not use this lemma.

## 3. Repository facts (from GitHub, read only)
- `lean79/ES7Bound79.lean`: `es7_le_79` = `es7_le_79_of_capacities ES7CapacityStage.restricted25 ES7FinalVerified.balanced49 ...`. The 25 and 49 bounds are Lean terms imported from Schroeder's upstream proof ZIP, not axioms of this repository. We did not inspect the upstream terms.
- 15-point certificate: `lean79/Certificate.lean` proves `exchangeCNF_unsat` with the Lean core LRAT checker (`Std.Tactic.BVDecide.LRAT`, `check_sound`) under `native_decide`. The data are `lean79/generated/exchange.{clauses,lrat,rules,variables}`. `PathEncoding.lean` checks with `native_decide` that each clause is an instance of a rule proved semantically valid. The repository contains no generator script for these files.
- Hexagon traces (ES(6)=17 and corner deletion): CaDiCaL 1.9.5 produced them, DRAT-trim checked them, and Lean replays them with LRAT and `native_decide`. They are read from a `.es7-lean-deps` path outside the repository.
- The repository has no CI (`.github/workflows` returns 404) and no issues. RELEASE.md reports a single audit on 28 Nov 2026 whose axioms were propext, Classical.choice, Quot.sound and the "auxiliary axioms from native_decide". The trust base therefore includes Lean's compiler.

## Reproduce (from this directory)
```
python sat_checks.py all          # exchange + bridge SAT checks, ~25 s; log: sat_checks.log
python cut_test.py 500 33 1       # balanced-cut lemma random tests; log: cut_test.log
python cut_test.py 2000 13 2
python corner_search.py 300 1     # local search vs corner-deletion theorem; log: corner_search.log
python ../upper/check.py exchange_drop_wcap_model.json   # independent check of a SAT model (premise dropped)
```
Requirements: python-sat, numpy (and scipy only for an optional sanity test).

## Files
`sat_checks.py`, `sat_checks.log`, `cut_test.py`, `cut_test.log`, `corner_search.py`, `corner_search.log`,
`exchange_drop_wcap_model.json`, `README.md`.
