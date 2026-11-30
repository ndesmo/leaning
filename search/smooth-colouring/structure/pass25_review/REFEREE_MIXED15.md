# Referee report: `MIXED_15.md` (no periodic tiling with m_π = 15 at n = 195)

Referee: independent adversarial subagent, pass 25. Read-only on existing files. I formed the
judgement below before opening any earlier referee report (`structure/pass2*_review/`). I opened
only `pass24_review/REFEREE_BRIDGE.md` §4 and the finding headings of
`pass21_review/REFEREE_DESCENT.md`, and only afterwards (§4).

Line numbers refer to `MIXED_15.md` as it was on 2026-11-29 at about 11:30. Its status text was
being edited by another agent while I worked; as instructed, I review the mathematics, not the
status wording.

## 1. What I checked

**Step A (Lemma A step 0, §3.0).** Checked from first principles, with `pass2.md` §2 open beside
me.
- Write φ(T) ⊕ φ(L) = G0. Take k0 ≡ 1 mod exp(G0_π) and k0 ≡ 0 mod exp(G0_π′). Then
  gcd(k0, 195) = 1, so the finite Frobenius dilation (pass2's replacement for Horak–Kim) gives
  k0φ(T) ⊕ φ(L) = G0.
- k0φ(T) lies in the subgroup G0_π. Restricting to that subgroup gives ψ(T) ⊕ (φ(L) ∩ G0_π) = G0_π,
  and |φ(L) ∩ G0_π| = 2925/195 = 15.
- ψ = k0φ is a homomorphism onto k0·G0 = G0_π. It is injective on T because the sum is direct.
- L′ = ψ⁻¹(B) is a tiling with period lattice ker ψ of index 2925.

Correct. The case split over H is complete: groups of order 9 are Z9 and Z3², groups of order 25
are Z25 and Z5². The π′-part is removed exactly here.

**Dilation D (`prime_B_reduction.md` §1).** This is the standard Frobenius argument in Z[G]:
B(x)^q ≡ B(x^q) mod q, then positivity and counting. Correct for every finite abelian G.
- In Part N it is applied with k ≡ 0 (13) and k ≡ 1 (225). gcd(k, 15) = 1, so kB = π_H(B) × 0.
  Correct.
- 13 ∤ |B| is genuinely needed here, as the text says.

**Fibre form, Lemma D, Lemma P, projection (pass20_noncyclic §1–3.2).** I re-derived each step.
- Lemma D, steps 1–9:
  - The minimal polynomial of θ over Q(ω_p) is Φ_{r^k}, by the degree count.
  - The multiples of Φ_r(x^{r^{k−1}}) of degree < r^k force D_y to be constant on the cosets of
    the order-r subgroup.
  - The column decomposition is c = v_ρ + m_y·1.
  - The parity count r·V + p·M = 15 has no solution with V, M ≥ 1. Checked for both (p, r) = (3, 5)
    and (5, 3).
  - All of this is correct.
- Lemma P: a nontrivial λ and μ with non-vanishing transform always exist, since 15/9 and 15/25 are
  not integers. The pushforward to Z_{ord λ} × Z_{ord μ} then reduces Lemma P to Lemma D. Correct.
- Projection π = (j_λ, j_μ):
  - π is onto, since each character maps onto its full cyclic image and the factors are separate.
  - The Galois-closure/CRT argument covers all characters of types (a,1), (1,b) and (a,b).
  - B0 = S_3 × S_5 vanishes at every other nontrivial character.
  - L0 for multisets then gives π(A_k) ⊕ B0 = Q.
  - The three cases (3,5), (9,5) and (3,25) land on (a), (b_1^3) in Z9 × Z65 and (b_1^5) in
    Z25 × Z39. These are exactly the objects of FINITE_LEVEL §2.1: same group, the coset
    condition, injectivity. (9,25) cannot occur for non-cyclic H.
  - Correct.

**Part C: Theorem D chain (pass20_descent §2–4), with BR.**
- L0 and L1 are correct (modulo item F1 below). L2 is correct: K_p ⊆ B^♭ when α_p < n_p, and the
  image of B^♭ is again the standard complement.
- The descent from Z2925 stops at M_α with α ∈ {1,2} × {1,2} × {1}.
- "Pure (J) = (b)": I checked the (2,1,1) case by hand. Separating the ξ-sum gives |A_k| = 3 and
  Φ_9 | A_k, so A_k is one coset of 3Z9. (1,1,1) is a bijection T → Z195, which is (a).
- (J_{2,2,1}) ⇔ for every k, |A_k| = 15 and Â_k vanishes at characters of order 9, 25 and 225 ⇔
  A_k ⊕ Q = H. This follows from L0 and the zero set of Q directly; it does not even need (T1).
- BR is correct: Theorem D's statement applies verbatim to (L′, ker ψ), and Z^44/ker ψ ≅ G is
  cyclic.

**Łaba–Londner, checked against the arXiv source myself.** I downloaded arXiv:2106.14042v3 (PDF)
and ran pdftotext.
- Theorem 1.1, Theorem 6.1 and Corollary 6.2 agree word for word with the quotes in
  `pass20_descent/README.md` §1.
- Cor 6.2 hypothesis: "M = p1^{n1} p2^{n2} p3^{n3} … pK^{nK}. Assume that for each i ≥ 3, the
  prime factor p_i divides at most one of |A| and |B|."
  - The primes are only required to be distinct (paper line ≈346: "p1, …, pK are distinct primes").
  - There is no ordering or size assumption, and no oddness assumption.
  - A ⊕ B = Z_M with A and B sets.
- For M = 2925 = 3²·5²·13, |A| = 195 and |B| = 15, take p1 = 3, p2 = 5, p3 = 13. Then 13 divides
  |A| but not |B|, so the hypothesis holds.
  - The proof's induction step dilates B by 13 and applies Thm 6.1. That reduces to tilings of
    Z225 with |A′| = |B′| = 15, i.e. two primes, where CM Thm 1.1 bullet 3 applies.
  - **2925 fits T2.**
- Not verified by me: LL-odd (arXiv:2106.14044) Thm 1.2 and Lemma 4.7(i). Neither is load-bearing
  for m_π = 15. Lemma D has its own elementary proof, which I checked.

**Encodings against the reduction.**
- Σ_R in `pass16_R/SPEC.md` §2 is (R1) + (R2), and its search form is (R2′). The counting proof
  of (R1)+(R2) ⇔ (R1)+(R2′) is correct.
- The large-prime elimination of §4 is correct.
- Aut(G)-invariance is correct: the complement-of-Q condition depends only on character orders.
- `rsearch.rs`, read in full:
  - `add_counts` / `place`: cbad counts extra q-residues and extra p-residues per exact row; dbad
    is the same with p and q swapped. A placement is rejected iff cbad > 0 and dbad > 0, or the
    point collides, or the fibre is full. This is exactly (R1) + (R2′).
  - `cands` returns the union of the C-compatible and D-compatible values, a superset of every
    accepted placement.
  - The groups assign every a whose largest prime factor is l. ψ(1) = 0.
- `rsat.py`, encoding read in full:
  - one-hot coordinates; homomorphism clauses through the smallest prime factor; pairwise
    injectivity through E-literals;
  - TC ∨ TD per fibre; C: at most one q-residue per fibre and at most one p-residue per exact
    Z25-row; D: the same with p and q swapped;
  - `--card` is redundant; `--need` would restrict.
  - Matches SPEC.
- FINITE_LEVEL (b_1^p): the `dfs2.rs` header formulation (P) is exactly the definition in
  FINITE_LEVEL §2.1.

**Audit script.** `python search/smooth-colouring/audit_mixed15.py` returns exit 0 and
`FINAL: ALL CHECKS PASSED`. C1 is now PASS: 9435/9435 checkpoints, all UNSAT, weighted split
= 2925², run-log ids = checkpoint ids (1404 + 218 + 7409 + 264 + 140).
- I read the C1 code. Its task list comes from its own orbit code. Its weights are orbit size of
  ψ(2) times the Stab(ψ(2))-orbit size of ψ(3), and they sum to |G|². Every checkpoint's `vals` is
  compared with that list.
- So C1 checks what §6 says it checks.

**My own numerics** (files in this directory):
1. `qcomp_indep.py` → `qcomp_indep.out`. An independent bitmask exact cover in column-major order
   (I did not reuse qcomp's search). Each complement is classified directly against the C/D
   definitions, with no translate list.
   - Result: `complements=1575 distinct=1575 C=1215 D=375 both=15 neither=0`.
   - This independently confirms the inclusion "every complement of Q is a C/D translate". Until
     now that inclusion rested on `qcomp.py` alone (MIXED_15 §7 residual risk 2). The converse
     inclusion is audit C3.
2. `rsearch_tasks.py` → `rsearch_tasks.out`. It recomputes rsearch's task count at n = 195 from the
   Σ_R definition: the 18 gcd-orbit representatives of ψ(2) × all 2925 values of ψ(3), keeping the
   pairs whose 3-smooth part of [195] is injective and C- or D-consistent with ≤ 15 points per
   fibre.
   - Result: `reps 18 tasks 6831`, equal to the rsearch log header `tasks=6831`.
   - So "the split of rsearch.rs at n = 195 is not re-checked" (line 169) is now partly answered:
     the task count is confirmed. The task-to-pair map is not.

I did not run the analogous full chain on a brute-forceable small n. There is no small n at which
the analogous claim is a non-trivial NONE, and the n = 30 analogues have solutions.

## 2. Findings

No BLOCKER.

**F1. FIX: `structure/pass20_descent/README.md`, L1 (lines ≈114–118), used by Theorem D and so
by Part C.**
- The problem. L1 assumes only "A ⊆ Z_M satisfies (T1)" and asserts a unique level α_p with
  Φ_{p^{α_p}} | A. (T1) alone gives a unique 3-power, 5-power and 13-power in S_A (S_A computed in
  Z). It does not give α_p ≤ n_p, i.e. that the cyclotomic divisor is one that is defined modulo
  X^M − 1.
- Why it matters. Theorem D's conclusion α_p ≤ v_p(|G|) (here α_3, α_5 ≤ 2, α_13 = 1) needs that
  bound. That bound is what limits Part C to four cases.
- The missing argument is standard:
  - B also tiles Z, so (T1) holds for B.
  - Every prime-power s | M has Φ_s | A or Φ_s | B.
  - Then |A||B| = M forces S_A ∩ S_B = ∅ and S_A ∪ S_B = {prime powers dividing M}.
  - Concretely, if neither 3 nor 9 were in S_A, both would be in S_B, so 9 | |B| = 15, which is
    false.
- Fix: add one sentence to L1: "Since B also tiles, (T1) for A and B and |A||B| = M give
  S_A ⊔ S_B = {s | M prime power}, so α_p ≤ n_p." The conclusion is true; only the justification
  is missing.

**F2. MINOR: §4, line 141, table row "Σ_R, second program": "pysat glucose4".**
- The problem. `pass17_R_sat/README.md` line 131 says run 1 (1404 of the 9435 tasks) used
  **cadical195**; glucose4 was used from run 2 on.
- The solver is also not recorded in the run-log headers or the checkpoints. Neither is `--need`.
  `rsat.py` prints alllarge, onlyC, onlyD and split, but not solver, need or card. So the logs
  alone cannot show that no run used a restricting `--need`.
- Fix:
  - Write "cadical195 (run 1) and glucose4 (runs 2–5)".
  - Optionally make `rsat.py` print solver, need and card in its header and in each checkpoint,
    and have C1 require need = "". This is a rule-level fix, not a hand fix.

**F3. MINOR: line 169: "The split of `rsearch.rs` at n = 195 is not re-checked."**
- This referee recomputed the task count independently (6831, `rsearch_tasks.out`).
- Fix: say "task count 6831 re-derived independently (pass 25 referee); the task-to-pair order is
  not re-checked".
- Also update §7 residual risk 2: the "complement ⇒ C/D translate" inclusion now has a second,
  independent enumeration (`qcomp_indep.out`).

**F4. MINOR: §3.2 step 3, line 125: "some λ ∈ Ĝ_3, μ ∈ Ĝ_5 have B̂′(λ), B̂′(μ), B̂′(λμ) all ≠ 0".**
- The words "nontrivial" are missing. With λ = 1 the statement is vacuous, and the projection in
  step 4 would not be the one intended.
- Fix: "some nontrivial λ ∈ Ĝ_3 and nontrivial μ ∈ Ĝ_5".

**F5. MINOR: §3.2 step 4, line 128: "B0 = S_3 × S_5" is used without definition.**
- Fix: add "S_p = {0, 1, …, d_p/p − 1}, d_p the order of the p-character (so S_p = {0} when
  d_p = p)", as in pass20_noncyclic §3.2 step 2.

**F6. MINOR: label collision on "D".**
- MIXED_15 uses "D" for three things: dilation D (row D), Lemma D (row LD, pass20_noncyclic) and
  Theorem D (row TD).
- `pass20_descent/README.md` has a fourth, its own "Lemma D (exact descent criterion)", which is a
  different lemma from row LD.
- A reader following "Lemma D" from §3.2 into pass20_descent finds the wrong lemma.
- Fix: in row TD or §3.1, say that Theorem D also uses pass20_descent's "Lemma D (exact descent
  criterion)", which is not row LD. Or rename one of them.

**F7. MINOR: line 39: "Together with FINITE_LEVEL (which excludes m_π ∈ {1, 3, 5})".**
- FINITE_LEVEL excludes {1, 3, 9, 27, 81, 5, 25, 125, 13}. The parenthesis reads as if that were
  all it excludes. The next sentence lists the full set, so this is wording only.
- Fix: "(which excludes, among others, the divisors 1, 3, 5 of 15)".

**F8. MINOR: line 38: "Every step is argued for an arbitrary period lattice Λ".**
- This is true for MIXED_15's chain.
- But the cited `pass20_descent/README.md` (Theorem D paragraph, lines ≈163–165, and §6) still
  says the m_π = 15 consequence is "stated for Λ = Per(L)". That is now narrower than what MIXED_15
  uses through BR. This is pass-24 BRIDGE MINOR 3, which looks only partly applied: §6 now points
  to BR, the Theorem D paragraph does not.
- Fix: add the BR pointer to the Theorem D paragraph too.

**F9. MINOR: status churn (noted only because the claim depends on it).**
- With C1 now PASS (9435/9435 UNSAT), every "PENDING" in MIXED_15 must be updated together, with
  the label "[numerical: two programs, rsearch.rs and rsat.py, sharing no code]":
  - title line 1; lines 9–12; Part C label, lines 32–36; row ΣR-2; §4 row and completion
    criterion; the §6 sample output; §7 lines 243–245 and 260–261;
  - also `pass20_descent/README.md` §4 status ("9417/9435 … still running").
- I did not check whether the other agent has done this.

**F10. MINOR: row LD cross-reference and pass20_noncyclic line ≈98: "For N ∈ {15, 45, 75}, take
M = 7N".**
- The quoted hypothesis of LL-odd Lemma 4.7 is "M = p_i^{n_i} p_j^{n_j} p_k^{n_k} with p_i ∤ N". I
  did not check whether LL-odd's standing assumptions (that paper is about M = (p_i p_j p_k)²) allow
  an arbitrary auxiliary prime with exponent 1.
- It is labelled as a cross-reference only, and the elementary proof stands. So the only fix is to
  say "(cross-reference only; applicability of LL-odd's standing assumptions to M = 7N not
  checked)".

## 3. Things I looked for and did not find

- No unmet hypothesis in LL Cor 6.2 or Thm 1.1 as used. Their primes are unordered and need not be
  odd, and 13 ∤ 15.
- No gap in the H case split, the π′-part removal, or the identification of the reduced objects
  with FINITE_LEVEL's (a), (b_1^3) and (b_1^5) (same groups Z9 × Z65 and Z25 × Z39).
- No mismatch between SPEC Σ_R, (J_{2,2,1}), `rsearch.rs` and `rsat.py`. The direction needed is
  (J_{2,2,1}) ⇒ Σ_R, so a NONE for Σ_R is a NONE for (J_{2,2,1}). Σ_R's extra (R1) is implied, and
  the large-prime elimination is exact.
- `audit_mixed15.py` does what §6 says. Its limits (no solver re-run, no node counts, the d = 75
  Lemma D lists read from logs) are stated honestly.

## 4. Comparison with earlier referees (read after forming the above)

- pass24 REFEREE_BRIDGE: no blocker, four MINORs. I agree.
  - Its MINOR 1 (the L′ verification) is applied at line 93.
  - Its MINOR 3 is only partly applied (my F8).
- pass21 REFEREE_DESCENT: its three FIXes concern scope and witness wording. None of them is my
  F1. That referee checked the LL quotes against the arXiv HTML; I checked them independently
  against the PDF, and they agree.
- No disagreement with any earlier verdict.

## 5. Verdict

**Correct with fixes.**
- The mathematics of both parts is sound.
- F1 is a missing (standard) justification in a cited lemma. The conclusion is true, and the fix is
  one sentence.
- F2–F10 are wording, labels and evidence bookkeeping.
- With rsat complete (9435/9435 UNSAT, audit exit 0), Part C rests on two independent programs for
  Σ_R, as the document's own completion criterion requires.
- The claim stays conditional on the usual caveats: not Lean-checked; Σ_R and the FINITE_LEVEL
  level-1 searches are symmetry-broken and give no proof certificates; there is no unrestricted
  p = 5 negative control.
