# Pass 17: adversarial review of Theorem 4 (pass14_struct/NOTE.md) and Σ_R (pass16_R/SPEC.md)

Reviewer: independent subagent, 2026-11-28. No existing file was edited. New files in this directory:
`indep_z36.py` / `indep_z36.out` (an independent Z4×Z9 re-check that shares no code with pass 14).

Coven–Meyerowitz was re-read from the arXiv PDF (math/9802122, via pdftotext). Verbatim:
- **Thm B1:** "Let A be a finite set of nonnegative integers with corresponding polynomial
  A(x) = Σ_{a∈A} x^a and let S_A be the set of prime powers s such that the cyclotomic polynomial
  Φ_s(x) divides A(x). If A tiles the integers, then (T1) A(1) = Π_{s∈S_A} Φ_s(1)."
- **Thm B2:** "... such that #A has at most two prime factors ... If A tiles the integers, then (T2) If
  s_1, …, s_m ∈ S_A are powers of distinct primes, then Φ_{s_1···s_m}(x) divides A(x)."
- **Lemma 2.1:** "Let A(x) and B(x) be polynomials with coefficients 0 and 1, n = A(1)B(1), and R the set
  of prime power factors of n. If Φ_t(x) divides A(x) or B(x) for every factor t > 1 of n, then
  (1) A(1) = Π_{s∈S_A} Φ_s(1) and B(1) = Π_{s∈S_B} Φ_s(1). (2) S_A and S_B are disjoint sets whose
  union is R."
- **Lemma 2.4 [San]:** "Let A ⊕ C = Z be a tiling of period n such that A is finite, 0 ∈ A ∩ C, and n has
  one or two prime factors. Then there is a prime factor p of n such that either A ⊂ pZ or C ⊆ pZ."
  CM state that they prove a more general result implying it in their §3.

## Findings

1. **OK: CM B1/B2 are used within their hypotheses.** (NOTE §3, opening paragraph.)
   - A_k and B' lift to sets of nonnegative integers in [0,225) that tile Z with period 225.
   - #A = 15 = 3·5 has two prime factors, so B2 applies to both factors.
   - Φ_d | A(x) for d | 225 does not depend on the lift or on the CRT identification.

   *Imprecision (minor).* NOTE derives "S_{B'} and S_{A_k} partition {3,9,5,25}" from B1. But CM's S_A
   ranges over *all* prime powers, so a priori Φ_27 | A(x) could hold for the lifted polynomial. The
   clean justification is CM Lemma 2.1(2), quoted above, which gives exactly the partition of
   R = {3,9,5,25}.
   *Fix:* cite Lemma 2.1.

2. **OK: Lemmas 1, 1', 2 and 3 are correct.** (NOTE §2.) I checked each proof line by line.
   - **Lemma 1:** period N/p holds iff X has zeros at every d with v_p(d) = v_p(N).
   - **Lemma 1':** the characters of H/⟨g3⟩ that are nontrivial on (1,0) have orders 3, 15 and 75.
   - **Lemma 2:** π is injective on B because A is ⟨g⟩-periodic and the sum is direct. The size count then
     makes A + B̃ direct.
   - **Lemma 3:** Q(ζ25) has basis 1, …, ζ^4 over Q(ζ5). The only vanishing 0/1 sums of 5th roots of
     unity are the empty sum and the complete sum.
   - **Many-fibre use of Lemma 2:** it needs the *same* period for every A_k. That holds in case (ii),
     where every A_k is g3-periodic.

3. **OK: the case split is exhaustive.** (NOTE §3.)
   - By T1, each of S_{B'} and S_{A_k} contains exactly one 3-power and one 5-power. So S_{B'} is one of
     {9,25}, {3,25}, {9,5}, {3,5}, and all four are treated.
   - S_{B'} is the same for every k, so the case cannot vary between fibres.

   I re-derived each case:
   - **Case (i), S_{B'} = {9,25}.** Φ_225 | B', and aperiodicity rules out Φ_45 and Φ_75. So every
     complement has S = {3,5} and lacks both Φ_9 and Φ_25, which makes it aperiodic. That contradicts
     goodness of Z225.
   - **Case (ii), S_{B'} = {3,25}.**
     - Exhaustiveness of steps 4–6: any nonzero period of B̄' generates a subgroup containing an element of
       prime order 3 or 5.
     - Step 5: Φ_25 | B' implies Φ_25 | E, because each point of E is hit 3 times.
     - Step 6: a periodic 5-point set has an order-5 period. The unique order-5 subgroup of Z3×Z25, pulled
       back together with ⟨g3⟩, is P.
   - **Case (iii), S_{B'} = {3,5}.**
     - In every sub-case each A_k is g3- or g5-periodic.
     - A g3-periodic fibre that is not a P-coset forces Φ_75 | B'. Otherwise Φ_75 | A_k, so A_k is also
       g5-periodic and hence a P-coset. The hypothesis "when Φ_75 | B'" of the shape paragraph is
       therefore automatic.
     - The step from Ā'' ⊕ (Z3×E) to Ã'' ⊕ E = Z25 is valid. Two points of Ā'' in the same Z25-column
       would give a repeated sum, because Z3×E is (1,0)-invariant.

   I found no tiling outside outcomes 1–3.

4. **OK: independent numerical check.** `indep_z36.py` is my own code. It reads complements off zero
   signatures, which is exact by the tiling criterion. On H = Z4×Z9 it finds:
   - 0 factorizations with both factors aperiodic;
   - for every aperiodic B with S_B = {2,3}, every complement is a C-, D- or P-translate;
   - Φ_12 ∤ B gives only C/P complements, and Φ_18 ∤ B gives only D/P complements;
   - counts of aperiodic B of 7020, 270, 468, 18, 90 and 936, which reproduce the pass-14 table exactly.

   The proof uses nothing about p and q beyond goodness of Z_{p²q²} and Z_{pq²}, so the analogue is a
   faithful test.

5. **Gap, fixable: the Sands "good groups" citation is removable.** (NOTE §1; used in (i).4, (ii).6 and
   the "both divide" bullet of (iii).)

   *Status and under-listing.* The citation is still [cited, secondary]. It is also *under-listed*.
   - NOTE §1 says "Only two instances are used" (Z225 and Z75). But the symmetric case S_{B'} = {9,5}
     needs Z45 = Z_{3²·5}, which is H/⟨g5⟩.
   - Z45 is in the p^n q class, so the claim stays true.
   - The symmetric case also needs the Z9 analogue of Lemma 3, which is trivial.

   **Suggested fix: replace Sands with CM Lemma 2.4 (verbatim above) plus Lemma 3**, for exactly the
   factor sizes that are used. I checked the following sketch by hand only.

   *Z225, sizes 15 × 15.*
   1. Translate so that 0 ∈ A ∩ C.
   2. By Lemma 2.4, and by symmetry between A and C, we may assume A ⊆ pZ225 =: K with p ∈ {3,5}.
   3. Each coset of K meets C in a set C_c, and A ⊕ (C_c − c) = K. Either K ≅ Z75 with |C_c| = 5 (p = 3),
      or K ≅ Z45 with |C_c| = 3 (p = 5).
   4. If A is aperiodic, the two claims below make every C_c periodic. A periodic set of prime size is a
      coset of the unique subgroup of that order. So C is a union of such cosets, and C is periodic.

   *Z75, sizes 15 (A) and 5 (C).* Apply Lemma 2.4 with n = 75. There are four cases.
   - **C ⊆ 3K ≅ Z25.** A splits into 3 pieces of size 5, each complementing C in Z25. By Lemma 3(2),
     either C is a 5Z25-coset (so C is periodic), or every piece is a coset of the same order-5 subgroup
     (so A is periodic).
   - **C ⊆ 5K ≅ Z15.** The pieces have size 3, and CM Lemma 2.1 gives S_C = {5}. Either Φ_15 | C, and
     then C is periodic by Lemma 1, or Φ_15 divides every piece, and then each piece is a coset of the
     order-3 subgroup.
   - **A ⊆ 3K.** Impossible, since 15 ∤ 25.
   - **A ⊆ 5K.** Then A = 5K, which is periodic.

   This case is exactly (ii).6.

   *Z45, sizes 15 and 3.* The same argument works with Z15 and the Z9 version of Lemma 3. This is the
   symmetric case of (ii).6.

   With this fix, Theorem 4 depends only on CM (read in the source) and elementary lemmas.

6. **OK: SPEC's Σ_R faithfully covers outcomes 2 and 3.** (SPEC §§1–4.)
   - **Normalisations.** No translation, complement choice or coordinate choice is made.
     - ψ(1) = 0 holds automatically for a homomorphism.
     - B' never enters Σ_R.
     - H = G_3 × G_5, 3Z9 and 5Z25 are all canonical.
     - B' ⊆ H×{0} comes from dilating B by 13 (pass 13, composite_B step 3), which leaves ψ unchanged.
   - **(R2') ⇔ (R2).** Correct: a consistent fibre has at most 15 points, and 13·15 = 195.
   - **Symmetry.** Aut(Z2925) = U(9)×U(25)×U(13) acts coordinatewise. It maps C-translates to
     C-translates (ui runs over Z3, and w permutes the rows), D-translates to D-translates, and permutes
     the Z13-fibres. So restricting ψ(2) to a gcd orbit representative is sound. Only ψ(2) is reduced:
     ψ(3) runs over all of G (`rsearch.rs`, main).
   - **Large primes.** Exactly 19 primes lie in (97,195], and each occurs in T only as itself. The
     deficiency is 195 − 176 = 19. A consistent partial fibre always completes to a full C- or D-shape,
     and fibres are disjoint, so the elimination is exact.
   - **Code** (`rsearch.rs`). The implementation matches the spec.
     - `place` rejects a point if the fibre is full, if it collides with an existing point, or if the
       fibre is then neither C- nor D-consistent. Both tests are monotone under taking subsets, so the
       pruning is sound.
     - `cands` is a pure filter on the point a = l.
     - Groups are ordered so that every m in a = l·m is assigned before a.
   - **Log** (`n195_R_sym.log`): 6831 distinct TASK ids are done, the result is NONE, and there are
     0 FOUND lines.

7. **Minor: "exactly one" is an overstatement.** (notes/smooth-colouring.md line 882: "Exactly one of
   three outcomes holds".)
   - The outcomes are not mutually exclusive. All-P-coset fibres are outcome 2, and they also lie in the
     shape family of outcome 3 (case (iii) with Φ_45, Φ_75 ∤ B').
   - A periodic replacement could coexist with them.
   - NOTE.md itself correctly says "one of the following holds".

   *Fix:* write "at least one".

8. **Minor: label clash.**
   - NOTE §3 uses (i)/(ii)/(iii) for the S_{B'} *cases*; there, (i) is the impossible case {9,25}.
   - The theorem statement, the journal and SPEC §5 ("Theorem 4 (i) ⇒ closed cases") use (i)/(ii)/(iii),
     or 1/2/3, for the *outcomes*.
   - A reader who matches SPEC §5's "(i)" to NOTE §3 (i) lands on the wrong case.

   *Fix:* write "outcome 1/2/3" for outcomes and "case S_{B'} = {…}" for cases.

9. **Minor (completeness): the chain behind "closed" is not listed.** (Theorem 4 outcome 1; SPEC §5.) The
   final claim also needs:
   - Prop 1 of pass 13 for *periodic* B'. SPEC §5 omits this case, and Theorem 4 assumes B' aperiodic.
   - The m_π = 3 and m_π = 5 closures (composite_B Theorem 2 and prime_B_reduction).
   - The numerical NONEs for (b_1^3) and (b_1^5), each from a single implementation.
   - The exclusion of (a) by CCP/FP90.

   I did not re-review any of these, since they are outside this brief.
   *Fix:* list them explicitly in SPEC §5.

10. **Minor: numerical status.**
    - Σ_R NONE rests on one program, `rsearch.rs`, run with symmetry breaking.
    - It is validated by:
      - count controls against `brute_r.py` (n = 30 only);
      - Aut(G)-orbit invariance checks;
      - positive witnesses.
    - The `--nosym` control is at 1433/841272. The symmetry argument is proved, so this is not a gap.
      There is, however, no second implementation of the full Σ_R at n = 195.
    - The (c_{2,2}) part has two programs: c22.rs and `rsearch --onlyC --onlyD`. CP-SAT is inconclusive.

11. **Could not verify.** None of the following was in scope:
    - the primary Sands papers (moot if the fix in finding 5 is adopted);
    - the chain in finding 9 (pass 13, composite_B, prime_B);
    - Lemma A's use of the Horak–Kim dilation.

## Verdict

I found no fatal error and no loss of generality.

**Theorem 4 is correct as a mathematical argument.** It assumes:
- CM B1, B2 and Lemma 2.1, verified in the source;
- goodness of Z225, Z75 and Z45, which can be replaced by the self-contained Lemma 2.4 argument in
  finding 5.

**SPEC's Σ_R contains every outcome-2 and outcome-3 tiling**, and `rsearch.rs` implements Σ_R faithfully.

So Theorem 4, SPEC and the R-search NONE together establish: **no periodic tiling with m_π = 15, cyclic
H = Z9×Z25 and aperiodic B' falls under outcome 2 or outcome 3.**

The full statement "no periodic tiling with m_π = 15 and cyclic H" also rests on the items in finding 9:
Prop 1 for periodic B', and the m_π ∈ {3,5} closures with their numerical NONEs. I did not review those.
With them, the claim holds at the level [own argument, reviewed once] plus [numerical: single program for
Σ_R]. The c22 CP-SAT result is not needed, because Σ_R already includes outcome 2.

**Recommended edits.**
1. Say "at least one" instead of "exactly one" (finding 7).
2. Disambiguate the case and outcome labels (finding 8).
3. Add Z45 and CM Lemma 2.1 to the citations. Better, adopt the proof in finding 5 and drop Sands.
4. List the full dependency chain in SPEC §5 (finding 9).
