# Ledger

The index of everything proved here, the reusable Lean lemmas, the open gaps and the approaches
that failed. `/prove`, `/conjecture` and `/attack` read this first. `/publish-proofs` updates it
whenever something ships. Details live in each result's notes file.

Status words:
- **published**: live on the site.
- **open**: stated precisely, not proved.
- **idea**: untested.

## Results

### halfline-lieb-thirring: published 2026-11-25

- Page: https://ndesmo.github.io/leaning/halfline-lieb-thirring/
- Notes: [notes/halfline-lieb-thirring.md](notes/halfline-lieb-thirring.md)
- Write-up: [RESULTS.md](RESULTS.md)
- Lean: [halfline_lt/HalflineLt/Spec.lean](halfline_lt/HalflineLt/Spec.lean), 70 theorems, all clean.
- Reviewed 2026-11-25 by two independent Claude subagents (`/review`). There were 26 findings and
  all were addressed; see the notes' Review section.

| Result | Statement | Lean |
|---|---|---|
| Theorem 1 | L^N_γ ≤ Lcl(γ) + L1(γ) for γ ≥ 3/2 | `neumann_upper_ELU`, `even_extension_mass`, `r_lt_one` |
| Corollary 2 | Star graphs, odd N, γ ≥ 3/2: L_{γ,N} ≤ Lcl + L1/N | `star_graph_bound`, `star_graph_bound_strict` |
| Theorem 3 | 0 ≤ V ≤ 6a⁻² sech²(x/a) a.e. ⇒ S_γ ≤ 2L1·M_γ, all γ ≥ 1/2. Equality for half-solitons when 1/2 < γ ≤ 5/2, and only for V = 0 at γ = 1/2. "Only half-solitons" is conditional on G9. Not new for 1/2 < γ < 3/2 if the unrefereed preprint OAI26 (OpenAI, 23 Sep 2026, with Lean) is correct: with (a) and (b) it gives L^N_γ = 2L1(γ) for all V ≥ 0 there, [preprint: OAI26, Thm 1.1] + [paper: Demirel-Frank, Lemma 3] + [standard: LT76, PT33] (correction #250, 2026-12-02). γ ≥ 3/2 unaffected. | `psi2_two_unique_zero`, `at_most_one_state_ok`, `half_soliton_fits_iff_gamma` |
| Corollary 4 | A counterexample needs ≥ 2 Neumann states, must exceed every envelope, and has e > 2 − 1/r(γ) | `beating_needs_big_ground_state`, `threshold_tendsto_one` |

## Reusable Lean lemmas

All of these are in `HalflineLt/Spec.lean`, namespace `HalflineLt`. Reuse them with
`import HalflineLt.Spec`.

| Topic | Theorems |
|---|---|
| LT constants and their ratio | `L1`, `Lcl`, `r`, `L1_eq_r_mul_Lcl`, `Lcl_pos`, `L1_lt_Lcl`, `upper_bound_lt_two_Lcl`, `threshold_identity`, `r_eq_exp`, `r_strictAntiOn`, `r_lt_one`, `one_lt_r`, `two_exp_neg_one_lt_r`, `continuousOn_r`; closed forms `L1_one`, `L1_two`; numeric bounds `two_L1_one_bounds`, `two_L1_two_bounds` |
| Pöschl–Teller eigenfunctions | `psi0`, `psi2`, `pt_ground_state`, `psi0_neumann`, `psi2_neumann`, `pt_second_even_state`, `pt_second_even_state_sq_integrable`, `deriv_psi0`, `deriv_psi2`, `deriv2_psi2`, `psi2_two_formula`, `psi2_two_unique_zero`, `resonance_at_five_halves` |
| sech² envelopes | `envelope_excludes_large`, `half_soliton_fits_iff`, `half_soliton_fits_iff_gamma`, `sech2_family_opt` |
| Inequalities for t^p | `real_add_rpow_le` (superadditivity, p ≥ 1), `add_rpow_ge_tangent` (tangent bound, p ≥ 2) |
| Abstract spectral bookkeeping | `fact_a` … `fact_d`, `Admissible`, `single_state_ok`, `at_most_one_state_ok`, `localization_bookkeeping`, `uniqueness_skeleton` |
| Integrals | `even_extension_mass` (∫_ℝ V(\|x\|)^p = 2∫₀^∞ V^p) |
| Completed square (Read–Schulz) | `complete_square`, `complete_square_rpow`, `riccati_match_iff`, `mExp_new_range` |

## Open gaps

Each gap has a GitHub issue (number in brackets). Approval, priority and progress live on the issue.

| Id | Gap | Status | Where |
|---|---|---|---|
| G1 (#11) | **Main conjecture:** L^N_γ = 2L1(γ) on (3/2, 5/2] | open | notes, Task 5 |
| G2 (#12) | **Step 5, far mass:** the second-order remainder R₂ and the excited-state error R₂′ are o(M(W)), uniformly over tails that create extra Neumann states. This would give the conjecture on [3/2, 3/2 + ε). | open, main obstacle | notes, Task 5 round 2 |
| G3 (#13) | **Step 3 uniformity:** the Carlen–Frank–Lieb stability constant stays bounded below as γ ↓ 3/2 | open, unchecked | notes, Task 5 round 2 |
| G4 (#14) | **Step 1 citation:** the γ = 3/2 equality case (trace formula plus reflectionless classification) holds on L¹ ∩ L² | open, citation to check | notes, Task 5 |
| G5 (#15) | **Step 4 citation:** a perturbation small in ∫(1 + x)\|W\| keeps exactly one Neumann state for ν ∈ (1, 2) | open, citation to check | notes, Task 5 |
| G6 (#16) | **Fully formal (b):** formalize ∫₀^∞ cosh^{−s} = (√π/2) Γ(s/2)/Γ((s+1)/2), so the half-soliton value 2L1 is computed in Lean | idea | none |
| G7 (#17) | **Theorem 3, Bargmann and Hardy classes:** at most one Neumann state when ∫xV < 1 or V ≤ 1/(4x²). Stated as a remark, not proved in detail. | idea | RESULTS.md, Thm 3 remarks |
| G9 (#19) | **Optimizer uniqueness citation:** for γ > 1/2 and V ≢ 0, the one-bound-state optimizers in 1D are exactly c²(γ² − 1/4) sech²(c(x − x₀)). Needed for the "only if" half of Theorem 3's equality case. Found: Carlen–Frank–Lieb, GAFA 24 (2014), Thm 2.1 proves the optimal potential is unique up to translation and dilation for d = 1, γ > 1/2 (the load-bearing source). The sharp constant, equal to L1(γ), is from Dolbeault–Esteban–Loss, C. R. Math. 353 (2015) 813–818, Lemma 1, and Frank, arXiv:2007.09326, eq. (23). DEL15 Lemma 1 also states the equality case, as q(q−1) sech² (q = γ + 1/2) "up to scalings, translations and multiplications by a positive constant"; the constant multiple is spurious (its own proof and CFL14 exclude it), and its "only if" is only sketched. Our own argument, reviewed 2026-11-25 (notes, G9 review): G9 steps 2–5 (combining the citations, the even extension has the Neumann ground energy and evenness forces x₀ = 0, the γ > 5/2 exclusion) and the constant identities. Page and RESULTS.md not yet updated; the page should then also cite DEL15 or Frank eq. (23) for the sharp one-bound-state bound, now cited only to LT76 (not accessed), and label its γ = 1/2 argument. | citation found and reviewed; page update pending | review M3; notes, G9 section and G9 review |
| G10 (#20) | **DF15 eq. (5) for odd N ≥ 3:** check Demirel–Harrell's claim L_{γ,N} = L_γ (γ ≥ 2) for odd N ≥ 3 with Kirchhoff conditions. This decides where Corollary 2 is new. | **checked 2026-11-25:** eq. (5) holds for star graphs with N ≥ 2 infinite edges and a Kirchhoff centre, by [DH10, Thm 2.5 + Rem. 2.6] on finite stars with Dirichlet ends, plus [standard: Dirichlet truncation limit] as the leaves grow (Rem. 2.10 as corroboration; revised after the PR #6 review). The proof gives nothing at N = 1, which matches the N = 1 failure. Page updated 2026-12-02 (#32): the condition is dropped and the check cited. | notes, Literature item 4a |
| G8 (#18) | **Other conditions:** Robin conditions u′(0) = σu(0), or star graphs with even N or N₀ > 1. Do Theorem 1 and Theorem 3 transfer? | idea | none |

## Problems in progress

### weakly-consecutive: partial; not new, full proof posted elsewhere (P1, #21)

- **Earlier proofs (correction 2026-12-01, #254).** Our results are not new, and Conjecture 5.2 is
  no longer open as far as we know. A proof for every k ≥ 1, with a Lean formalization
  (their theorem garrison_conjecture_5_2, no sorry), was posted in GitHub kolinhuang0427/open-math-results,
  `lean/OpenMath/Garrison240109497Conj52.lean` and `targets/garrison-2401.09497-conj5.2/PROOF.md`
  (commit 5697c5af, 2026-11-27T18:17Z, before our page was first committed, 2026-11-28T04:13Z);
  a third-party build receipt (isitsolved/lean-receipts 559c9600ef4e, built 2026-11-28) says
  ACCEPTED. The prime-power case (our A6.3 / Theorem 4), with σ(1), σ(k) ∣ k and coprime, was proved
  in Lean earlier in rainwangphy/aftd-platform (commit e9c19436, 2026-10-02). Both unrefereed, not
  built by us. Ours are independent proofs of special cases. Our 2026-11-25…29 searches did not
  include GitHub. Found by the novelty watch (2026-12-01); notes, Literature, Re-check 2026-12-01.
- Notes: [notes/weakly-consecutive.md](notes/weakly-consecutive.md)
- Target: Conjecture 5.2 of Garrison–Seiler–Knowles, arXiv:2401.09497: every weakly consecutive
  permutation σ of [k] has σ(1) = 1 or σ(k) = 1. [conjecture] on our side (not proved by us); a
  Lean proof for every k was posted earlier elsewhere (see the correction above).
- Literature stage done 2026-11-25: no proof or counterexample found, and no citing work other than
  OEIS A395372, which lists counts only (scope in the notes; GitHub not searched, see the correction above). Exact enumeration finds no counterexample for k ≤ 23 (Python, not yet Lean); the
  authors report checking their stronger Conjecture 5.1 up to k = 500.
- Attack stage 2026-11-25 (#48): an argument for k a prime power (own argument, unreviewed; /review found no
  mathematical error; notes A6.3),
  via σ(1), σ(k) being coprime divisors of k. Gap: k with two or more distinct prime factors; class-size
  counting alone (A3's plan) cannot work: the size-only relaxation admits an interior 1 (Python search, notes A6.5).
- Lean 2026-11-25 (#47): Conjecture 5.2 for k ≤ 16 by `decide +kernel` (`conjecture_5_2_le_16`).
- Lean 2026-11-29 (#59): Conjecture 5.2 for every k ≤ 29 (`WeaklyConsecutiveLe29.conjecture_5_2_le_29`),
  from the k ≤ 16 kernel check and the structural theorems; k = 30 = 2·3·5 is the first length not covered.
- Lean 2026-11-28 (#58): the counts N(k), k ≤ 16, by proving the enumerator sound and
  duplicate-free (`WeaklyConsecutiveCount.wcs_count_le_16`, `card_eq_length`).
- Lean 2026-11-27 (#81): A6.0–A6.3 for all k (class lemma, reversal, window lemma, coprime ends,
  Conjecture 5.2 for prime-power k: `conjecture_5_2_prime_pow`), `Proofs/WeaklyConsecutiveEnds.lean`.
- Lean 2026-11-27 (#82): A7.1 slice lemma and mirror, A7.2 for all k = r·s^b with s ∤ r − 1
  (`conjecture_5_2_r_mul_s_pow`) and all k = pq (`conjecture_5_2_mul_primes`),
  `Proofs/WeaklyConsecutiveSlice.lean`.
- Attack stage 2026-11-26 (#68): a slice lemma (the slice through position 1 starts with 1, so
  its last value divides its length) gives Conjecture 5.2 for k = r·s^b with r, s distinct
  primes and s ∤ r − 1, including every squarefree k = pq and every 2·s^b (own argument,
  unreviewed; `/review` found no mathematical error; notes A7). Gap: p^a q^b with a, b ≥ 2, or r·s^b with b ≥ 2
  and s ∣ r − 1 (e.g. 12, 20, 36, 63; notes A7.3).
- Attack stage 2026-11-27 (#68): Conjecture 5.2 for k = 4r, r ≥ 5 prime (own argument, unreviewed;
  notes A7.4: A7.1 forces σ(1) = 2, σ(k − 1) = 4 up to reversal, the slice of T_4 forces
  σ(3) = 4r, contradicting T_r = multiples of r); with k = 12 from Lean, every k = 4r is done.
  Failed: extending the chain to 2^b·r, b ≥ 3 (the second slice need not end in a multiple of r).
- Page stage 2026-11-27 (#83/#107), revised 2026-11-28: page `docs/weakly-consecutive/index.html`,
  listed in the site index and the README. It presents A6.0–A6.3, A7.1–A7.2 (k = r·s^b with
  s ∤ r − 1, all k = pq), `conjecture_5_2_le_16`, A7.5 (Theorem 9: k = s²·r, s ∣ r − 1, with
  r ∤ s² − s + 1 or k ∈ {63, 2107}; `conjecture_5_2_s_sq_mul_r'`) and A7.4 (Corollary 10: k = 4r,
  r an odd prime; `conjecture_5_2_four_mul`) as [Lean]; the counts N(k), k ≤ 23, and the uncovered
  k ≤ 100 as [numerical]. /review: two fresh reviewers found no mathematical error and 9 wording
  points; the PR reviewer found one overclaim (OEIS scope), 3 minor points, and (on 4188f4f) that
  the page still called A7.4/A7.5 unproved after #106 merged; all fixed (notes, Review).
  Remaining gap: A7.3 (a) a, b ≥ 2 (36, 72, 100); (b) r·s^b with b ≥ 3, s ∣ r − 1 (24, 40, 48);
  b = 2 exceptions with r ∣ s² − s + 1 other than 12, 63, 2107 (smallest 26533).
- Attack stage 2026-11-27 (#68, later): Conjecture 5.2 for k = s²·r, s ∣ r − 1, when
  r ∤ s² − s + 1, and for k = 63 and 2107 (own argument, unreviewed; notes A7.5: A7.4's chain with
  s for 2, plus T_m = multiples of m for m ∣ k + 1). Remaining gap: A7.3 (a) (36, 72, 100),
  r·s^b with b ≥ 3 (24, 40, 48, 56, 80, 88, 96), and b = 2 exceptions such as 26533 = 13²·157.
- Attack stage 2026-11-28 (#68): Conjecture 5.2 for k = s^b·r whenever r > s^b, and for
  k = 24, 40, 56, hence for every k = 8r, r an odd prime ([Lean] `conjecture_5_2_s_pow_mul_r`, `conjecture_5_2_24_40_56`,
  `conjecture_5_2_eight_mul` in `WeaklyConsecutiveSBR.lean` (#119); page reviewed (#153); notes A7.6:
  the slice of T_{s^b} has prime length r, so by A6.3 it ends in s^b and k, and T_r = multiples
  of r then forces r ≤ s^b). Remaining gap: A7.3 (a) (36, 72, 100), r·s^b with s ∣ r − 1, b ≥ 3,
  r < s^b, k ≠ 8r (48, 80, 96), and b = 2 exceptions such as 26533. Not generalized: A7.6's
  ad hoc steps 7–8 (k = 24, 40, 56) to 16r, 32r.
- Attack stage 2026-11-28 (#68, 16r): Conjecture 5.2 for k = 2^b·r with r an odd prime ≡ 2
  (mod 3) (any b ≥ 1), and for k = 48, 112, 208; with A7.6 (i), for every k = 16r, r an odd prime
  (own argument, unreviewed; notes A7.7: the end values make T_2 the odd positions and T_r the
  multiples of r; a parity count, odd points of T_m = T_{2m}, then excludes every class of T_3,
  resp. of T_9 / T_27 for 48, 112, 208). A7.6's steps 3–8 are not used. Exact class-propagation
  check (`search/weakly-consecutive/wc_16r_cert.py`, Python, not Lean): every 2^b·r with r < 2^b
  and k ≤ 1100 has no WCS with an interior 1. Remaining gap: A7.3 (a) (36, 72, 100); 2^b·r with
  r ≡ 1 (mod 3) or r = 3, r < 2^b, b ≥ 5 (96, 192, 224, 384, 416, …) by a uniform argument; odd
  s with b ≥ 3, s ∣ r − 1, r < s^b (189, 351, 513); b = 2 exceptions such as 26533.
- Attack stage 2026-11-29 (#68, 32r): Conjecture 5.2 for k = 32r with r ∈ {3, 7, 13, 19, 31}
  (96, 224, 416, 608, 992); with A7.7 (i) for r ≡ 2 (mod 3) and A7.6 (i) for r ≥ 37, for every
  k = 32r, r an odd prime (own argument, unreviewed; notes A7.8: per-k hand certificates on top of
  A7.7 steps 1–3, fixing T_3, T_9, T_27, T_81, T_5, T_25, T_7 by window, nesting and collisions until
  some class has no candidate). Arithmetic re-checked by `search/weakly-consecutive/wc_32r_cert.py`
  (Python, not Lean). Remaining gap: A7.3 (a) (36, 72, 100); 2^b·r with r ≡ 1 (mod 3) or r = 3,
  r < 2^b, b ≥ 6 (192, 384, 448, 768, 832, …) by a uniform argument; odd s with b ≥ 3, s ∣ r − 1, r < s^b
  (e.g. 189, 351, 513, 567, …); b = 2
  exceptions such as 26533.

| Id | Item | Status | Where |
|---|---|---|---|
| WC1 (#21) | **Conjecture 5.2** for all k | not proved by us; a Lean proof is posted in kolinhuang0427/open-math-results (2026-11-27, unrefereed, not built by us; third-party build receipt ACCEPTED) | notes, Statement, Re-check 2026-12-01 |
| WC1a (#68) | **Conjecture 5.2 for k with 2 distinct prime factors** (k = r·s^b with s ∤ r − 1, incl. all pq: A7.2, [Lean] `conjecture_5_2_r_mul_s_pow` (#82); k = 4r: A7.4, [Lean] `conjecture_5_2_four_mul` (#106); k = s²·r with r ∤ s² − s + 1, and 63, 2107: A7.5, [Lean] `conjecture_5_2_s_sq_mul_r'` (#96); k = s^b·r with r > s^b, and k = 24, 40, 56 (so all k = 8r): A7.6, [Lean] `conjecture_5_2_s_pow_mul_r`, `conjecture_5_2_eight_mul` (#110); k = 2^b·r with r ≡ 2 (mod 3), and 48, 112, 208 (so all k = 16r): A7.7, [Lean] `conjecture_5_2_two_pow_mul_r`, `conjecture_5_2_sixteen_mul` (#124); k = 32r with r ∈ {3, 7, 13, 19, 31} (so all k = 32r): A7.8, [Lean] `conjecture_5_2_32r`, `conjecture_5_2_thirty_two_mul` (#142); otherwise own argument, unreviewed; GSK24 citations re-proved, #80) | partial (independent; the full conjecture has a Lean proof posted elsewhere, see WC1); not proved by us for a, b ≥ 2, r·s^b with b ≥ 3, s ∣ r − 1, r < s^b, k not 8r, 16r or 32r and not 2^b·r with r ≡ 2 (mod 3) (189, 192, 351, 384, 448, …; k ≤ 1100 with s = 2 closed numerically, A7.7), and b = 2 exceptions (e.g. 26533) | notes, A7.3, A7.5, A7.6, A7.7, A7.8 |
| WC1c | Conjecture 5.2 for prime-power k | [Lean] `conjecture_5_2_prime_pow` (#81, `halfline_lt/Proofs/WeaklyConsecutiveEnds.lean`); independent proof, not new: proved earlier in Lean in rainwangphy/aftd-platform (2026-10-02), unrefereed | notes, A6.3, Re-check 2026-12-01 |
| WC1b | Conjecture 5.2 for k with ≥ 3 distinct prime factors | not proved by us for k > 29 (covered by the full proof posted elsewhere, see WC1) | notes, A6.5 |
| WC2 | Lean check of 5.2 for small k by `decide`, plus Lemmas 2.2–2.4 of the paper | small-k part done (k ≤ 16, [Lean], `halfline_lt/Proofs/WeaklyConsecutive.lean`; with the structural theorems every k ≤ 29, [Lean], `conjecture_5_2_le_29`; counts N(k), k ≤ 16, [Lean], `WeaklyConsecutiveCount.lean`); of Lemmas 2.2–2.4 only the direction WCS ⇒ classes of Lemma 2.2 is formalized ([Lean] `WeaklyConsecutiveEnds.class_lemma`, `class_of_mem`, #81); Lemmas 2.3, 2.4 not formalized | notes, A5, A6.0, Log 2026-11-25 (Lean) |

### central-2adic: proved in Lean (P2, #22); not new, earlier proofs posted

- Notes: [notes/central-2adic.md](notes/central-2adic.md)
- **Earlier proofs (correction 2026-12-01, #246).** The result is not new. Lean proofs were posted
  before or alongside ours, none peer reviewed: the A402341 conjecture in GitHub 257-1807/oeis-a402341
  (repository created 2026-11-25, the first posted proof we know of) and the-omega-institute/trureturing
  PR #34439 (merged 2026-11-26); the general q = 2^r statement (CA3) in S. Levinstein, Zenodo
  10.5281/zenodo.24552348 (registered 2026-11-26), with Lean in s66lem/conjectures (first commit
  2026-11-26), then rucmeteor1025/oeis-a402341-lean4 (created 2026-11-27, also the divisibility iff
  form) and IvanGrigin/oeis-lean-proofs (first commit 2026-11-27, later that day). Ours is an
  independent proof; our 26–27 November searches did not cover GitHub. Found by the novelty watch
  (#243); GitHub repository and code search added to the scope 2026-12-01 (notes, Literature).
- Target: OEIS A402341 conjecture: for even n, v₂(a(n)) = s₂(15n/2), where a(n) is the central
  coefficient of (1 + x + … + x¹⁵)ⁿ. [conjecture]
- Literature stage done 2026-11-26: no proof, disproof or discussion found in the scope then searched,
  which omitted GitHub (see the correction above); the entry is unchanged since 2026-11-17 (scope in
  the notes). Closest known results are for the infinite product
  ∏(1 − x^{2^j}) (Gawron–Miska–Ulas arXiv:1703.01955, Shen arXiv:2609.16966).
- Attack stage 2026-11-27 (#65): proof by termwise 2-adic dominance in the entry's u-formula
  (notes, Attack S0–S5), for every q = 2^r and every even n. [own argument, unreviewed; steps
  checked numerically; Lean check done (#66, see below); /review 2026-11-27 (two fresh reviewers): no
  mathematical error found, 12 wording findings, all fixed (notes, Review)]
- Citation stage 2026-11-27 (#77): both `[standard]` inputs checked against source text. Coefficient
  formula for 2T_{2^j}(u/2) in S1: [standard: DLMF 18.5.11_1, text checked 2026-11-27] (notes L7,
  with the specialisation to γ_{j,k}). Kummer v₂(C(2m, m)) = s₂(m) in S5: [standard: Mathlib
  `sub_one_mul_multiplicity_choose_eq_sub_sum_digits`, statement checked 2026-11-27] (notes L3).
  Before this the coefficient formula was labelled "no reference text checked". /review 2026-11-27
  (two fresh reviewers): no error, 4 wording findings, all fixed (notes, Review).
- Numerics (Python, not Lean): holds for even n ≤ 4000; the analogue for q = 2^r (q = 4, 8, 32,
  64) holds for even n ≤ 2000 and fails for q = 3, 6, 12. In the entry's u-formula the top term
  C(15n, 15n/2) strictly dominates every other term 2-adically for even n ≤ 120 (notes A1); termwise dominance
  for all even n is now part of the Attack proof (S4–S5).
- Lean stage 2026-11-27 (#66): the full Theorem (every q = 2^r, every even n) is proved in Lean,
  `Central2adic.central_2adic` and `Central2adic.a402341_conjecture`, standard axioms only.
- Page stage 2026-11-27 (#78): page `docs/central-2adic/index.html`, listed in the site index and the
  README. /review 2026-11-27 (two fresh reviewers): no mathematical error, 11 wording findings, all fixed (notes, Review). Novelty re-check 2026-11-27 found nothing new: no proof or discussion in
  the works searched (GitHub not searched; superseded by the 2026-12-01 correction above). Bollinger–Burchard (original not accessible) and Granville (partly read) give
  only mod p results. MathOverflow and Math.SE could not be fetched this round (notes, Search scope
  2026-11-27).

| Id | Item | Status | Where |
|---|---|---|---|
| CA1 (#22) | **A402341 conjecture** for all even n | [Lean] `Central2adic.a402341_conjecture` (#66); independent proof, not new: first posted proof GitHub 257-1807/oeis-a402341 (2026-11-25), also Levinstein (Zenodo, 2026-11-26) and trureturing PR #34439 (2026-11-26), all unrefereed | notes, Attack; `halfline_lt/Proofs/Central2adic.lean` |
| CA2 | q = 4 case (A005190): termwise carry inequality t + v₂(C(n,t)) + s₂(3n/2 − t) > s₂(3n/2) | proved (special case of CA3, derived in the Attack Audit) [own argument, unreviewed] | notes, Attack |
| CA3 | General q = 2^r analogue, even n | [Lean] `Central2adic.central_2adic` (#66); independent proof, not new: first posted by Levinstein (Zenodo 10.5281/zenodo.24552348 and s66lem/conjectures, 2026-11-26), then rucmeteor1025/oeis-a402341-lean4 (2026-11-27), all unrefereed | notes, Attack; `halfline_lt/Proofs/Central2adic.lean` |
| CA4 | Odd n: any closed form for v₂(a(n)) (N3 shows v₂ − s₂(⌊15n/2⌋) ranges −11..10) | open, no conjecture | notes, N3 |

### min-modulus: open (P3, #23)

- Notes: [notes/min-modulus.md](notes/min-modulus.md)
- Target: Fonollosa's Conjecture 1 (arXiv:2607.08366 v2): for n ≥ 2 and N < 2^n − 2^⌊log₂ n⌋, no
  set of n residues mod N is valid. [conjecture] Statement in Lean:
  formal-conjectures `Arxiv/2607.08366/MinModulus.lean`, `min_modulus` (tagged open).
- Literature + setup 2026-11-27 (#86): not found resolved for n ≥ 8 in the works searched (notes, Search scope); the paper's
  CP-SAT certifies n ≤ 7.
  Known: the bound is attained by {2^k − 1} [preprint: Fon26, Thms A, B]; N ≥ 2^{n−1} (Inal, OSF
  preprint, not accessed; several Lean proofs); third-party Lean claims of n ≤ 6 and
  N ≥ 2^{n−1}(1 + 1/(72(n−1)√((n−1) ln n))) (Sun16z/min-modulus-gap, 2026-11-27). None re-checked here.
- Numerics (Python, not Lean): least valid modulus is 2, 6, 12, 28 for n = 2..5 (exhaustive).
  Rust search (not Lean, 2026-11-27, `search/min-modulus/`): 60, 124, 248 for n = 6, 7, 8 (notes N4).

| Id | Item | Status | Where |
|---|---|---|---|
| MM1 (#23) | **Conjecture 1** for all n | open | notes, Statement |
| MM2 (#87) | n = 8: no valid set for N < 248 (the scout wrote 252; the threshold is 248) | done by exhaustive search for all 8 ≤ N ≤ 247, valid sets exist at 248 [numerical, exact exhaustive search; Rust, not Lean; symmetry step own argument, reviewed 2026-11-28]; not a proof or Lean certificate | notes, N4 |
| MM3 (#88) | A general lower bound beating 2^{n−1}(1 + 1/(72(n−1)√((n−1) ln n))) | open, crowded. /attack 2026-11-28 gave a negative result. The barrier A1: (ℤ/2)^{n−1} carries a valid n-family, so arguments that only use "finite abelian group", including the anchor and other distinct-element families, stop at 2^{n−1}. The lifting lemma A2 and A2′: ℤ/2 × ℤ_{2^{n−1}−2^{⌊log₂(n−1)⌋}} carries a valid n-family of order below 2^n − 2^{⌊log₂ n⌋} unless n is a power of 2 (equal if it is), so for n not a power of 2 Conjecture 1's order bound (about ℤ_N) has no analogue for these non-cyclic groups. A1, A2, A2′ [own argument, reviewed 2026-11-28]; A2′ conditional on [preprint: Fon26, Thm A] for n ≥ 8; brute force n = 3..7 [numerical, exact]. The gap (an input that fails for (ℤ/2)^{n−1} is needed, for example one using cyclicity such as |G[2]| ≤ 2) is stated in the notes [own argument, unreviewed] | notes, L3–L4, Attack on #88 |
| MM4 (#23) | Use cyclicity / 2-torsion (\|G[2]\| ≤ 2) to beat 2^{n−1} | /attack 2026-11-28: additive gain only. T1 (differences in a valid family repeat only as reversed 2-torsion pairs; [Lean] `MinModulusR1.ValidFamily.diff_eq`, with the Count's k ≥ n − \|G[2]\| + 1 in `MinModulusR1.card_le_card_two_mul_add`) and T2: N ≥ 2^{n−1} + n − 1 for N odd, N ≥ 2^{n−1} + n − 2 for N even, \|G\| ≥ 2^{n−1} + n − 1 for odd \|G\| [own argument, reviewed 2026-11-28 (single /review reviewer; re-derived by reviewer-loop, PR #130)]; odd-N case also claimed in L3 (s66lem, not re-checked); [numerical, exact] check on all valid families in small groups. Above L4's claimed bound for 4 ≤ n ≤ 17 (and for odd N also n = 3, 18); below it from n = 19. No c·2^{n−1}, c > 1. Numerics (Python, not Lean): for n = 3, 4, 5 the least order with \|G[2]\| ≤ 2 is 6, 12, 28 and the least odd order is 7, 15, 31 = 2^n − 1; conjecture: odd \|G\| needs \|G\| ≥ 2^n − 1 [conjecture]. Refined gap (a dyadic distinct-values family of size c·2^{n−1} for odd groups; a substitute for even N) in the notes [own argument, unreviewed] | notes, Attack on #23 |
| MM5 (#129) | Refined gap after MM4: a dyadic family of size c·2^{n−1}, c > 1, for odd \|G\|; a substitute for even N | /attack 2026-11-29: additive gain doubled, no constant factor. R1 (reflect the doubles y_i through x_all): for n ≥ 4 and any finite abelian G, \|G\| ≥ 2^{n−1} + 2(k − 1), so N ≥ 2^{n−1} + 2n − 2 (N odd), N ≥ 2^{n−1} + 2n − 4 (N even), and Conjecture 1 for n = 4 by hand (already known) [own argument, reviewed 2026-11-29 (single /review reviewer)]; the \|G\| bound and the N odd / N even bounds [Lean] `MinModulusR1.r1_card`, `MinModulusR1.min_modulus_r1`; equality checked on all valid families in small groups, n = 4, 5 [numerical, exact; Python]. Above L4's claimed bound for 4 ≤ n ≤ 19, below from n = 20. Numerics (Python, not Lean): dyadic families containing a whole anchor set stop at 2^{n−1} + 2(n − 1) (R2, boxes, n = 4, 5, 6); the n = 5 dyadic clique number is 25 < 31 in all boxes tried (R3), so the clique method probably cannot reach the odd-order conjecture. Remaining gap (odd: an input beyond F − F ⊆ S ∪ {0}, e.g. the least index of an odd-index sublattice of L missing D; even: control of Σ d_i g_i = N/2) in the notes [own argument, unreviewed] | notes, Attack on #129 |
| MM6 (#171) | Gap after R1: c·2^{n−1}, c > 1, for odd \|G\| (or \|G\| ≥ 2^n − 1); control of Σ d_i g_i = N/2 for even N | /attack 2026-11-29: no general bound; sharper gap. New input U1: Cauchy–Schwarz over the cosets of K = ker φ, using that K is a lattice, so K ∩ supp R_f is a symmetric set whose differences avoid S (odd) or D plus a 2-torsion condition (\|G[2]\| ≤ 2) [own argument, reviewed 2026-11-30]; the coset bound and the constraints on K [Lean: `collision_bound`, `kernel_disjoint_S`, `kernel_disjoint_D`, `kernel_two_torsion`], the step to max-weight W on paper. On T_n = L ∩ {−1,0,1}^n with weights λ^{nz} it gives odd \|G\| ≥ 28 (n = 5; clique method 25) and ≥ 54 (n = 6; R1 42), and 23, 44 for \|G[2]\| ≤ 2 (R1 22, 40) [numerical; solver optimum except n = 6 odd, where CP-SAT gave a proven upper bound at a 400 s limit, not an optimum; CP-SAT/networkx, not an independently checked certificate; script not committed]. These are c ≈ 1.7 (odd) and 1.4 (even) for n = 5, 6 only, where the minima are known (except n = 6 with \|G[2]\| ≤ 2: non-cyclic orders 50, 54 not searched). Odd-order conjecture checked by exhaustive search for all odd-order groups for n ≤ 7 (n ≤ 5 by T4) and for cyclic groups at n = 8 (least odd order 63, 127; cyclic 255) [numerical, exact exhaustive search; cyclic: search.rs (Rust), run output not committed; non-cyclic: uncommitted DFS script; not Lean]. Failed: chromatic number of the S-graph (χ = 23 on T_5, below U1); Blichfeldt volume (< 2^{n−1}); even {1,2}-dyadic families (fibres ≤ 2, capped by the clique number 24 < 28 at n = 5). Remaining gap: an analytic bound on U1's max-weight W for general n [own argument, unreviewed] | notes, Attack on #171 |

### sumfree-periodic: open (P4, #24); not new, earlier proofs posted

- Notes: [notes/sumfree-periodic.md](notes/sumfree-periodic.md)
- **Earlier proofs (correction 2026-12-01, #251).** The main result is not new. It was posted before
  our page (2026-11-29), produced with AI and not peer reviewed, in GitHub rpinho/math-certificates,
  `conjectures/2609-16843-conj4/` (2026-11-26; Lean proof of the minimal (k, p, m) for d = 3, 4, 5
  and every d ≥ 6, not built by us) and raghavs1729/Research-Math, `R06-3-sumfree.md` (2026-11-27;
  written proof, also a general-f version; in Lean only a native_decide check of the d = 4, 6 sequences up to 200). Ours is an independent proof; the 2026-11-29 search did
  not run `gh search code "2609.16843"`. Found by the novelty watch (2026-11-30); notes, Literature,
  Re-check 2026-12-01.
- Target: van Berkel–Bosma Conjecture 4 (arXiv:2609.16843 **v2**, 11 Nov 2026; not in v1): for
  d ≥ 3, S_{1,d−1,2d−1} is ultimately periodic, and except for d = 3, 5 has preperiod length d + 3
  and period length d modulo 8d − 1. [conjecture]
- Literature + setup 2026-11-29: no proof or disproof found in the works searched (notes, Search
  scope), which omitted GitHub code search (see the correction above). Closest proved results: Theorems 17, 19, 20, 24 of the paper (block induction), and its
  Lemma 7, which certifies ultimate periodicity of a fixed sequence by a finite computation.
- Numerics (Python, not Lean, `search/sumfree-periodic/`): the generator reproduces all 84 rows of
  the paper's Table 1. **The conjecture as stated fails numerically (Lemma 7 certificate)**: for 6 ≤ d ≤ 400 the modulus is
  8d − 3, not 8d − 1, and d = 4 is a further exception. Most likely a misprint.

| Id | Item | Status | Where |
|---|---|---|---|
| SP1 (#24) | **Conjecture 4** as stated (modulus 8d − 1) | false for d = 4 and 6 ≤ d ≤ 400 [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]]; false for every d ≥ 6 [own argument, reviewed 2026-11-29] (SP4); independent proof, not new: shown earlier in rpinho/math-certificates (2026-11-26, with Lean, also d = 4) and raghavs1729/Research-Math (2026-11-27), produced with AI, unrefereed | notes, N2–N3, Proof of Conjecture 4′ |
| SP2 | Conjecture 4′: for d ≥ 6, z ∈ S ⟺ z ∈ {1, d−1, 3d−2, 4d−1} or (z ≥ 2d−1 and z mod (8d−3) ∈ [2d−2, 3d−3]); so (k, p, m) = (d+3, d, 8d−3) | proved for all d ≥ 6 [own argument, reviewed 2026-11-29] (/attack 2026-11-29, #174); the description of S (S = Σ) [Lean] `SumfreePeriodic.greedySet_eq_sig` (#182), (k, p, m) not in our Lean; independent proof, not new: rpinho/math-certificates (2026-11-26; Lean proof of (k, p, m), not built by us) and raghavs1729/Research-Math (2026-11-27), produced with AI, unrefereed; also holds for 6 ≤ d ≤ 400 [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] | notes, Proof of Conjecture 4′, N3 |
| SP3 | d = 3, 4, 5: (k, p, m) = (5, 1, 5), (7, 3, 27), (13, 10, 104) | done [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]]; the same values have an earlier Lean proof in rpinho/math-certificates (2026-11-26, AI-produced, unrefereed, not built by us) | notes, N2 |
| SP4 (#174) | Proof of SP2 for all d ≥ 6 (residue bound for survival, one-summand covers for exclusion; planned as block induction) | done 2026-11-29 [own argument, reviewed 2026-11-29]. Survival: every 3-sum of the conjectured set has residue sum in [3d − 2, 10d − 6], so it is never ≡ [2d − 2, 3d − 3] mod 8d − 3. Exclusion: one summand in the surviving interval of the same block plus a pair from the first block; d ≥ 6 is used only in the first block. Consequence: Conjecture 4 as stated (8d − 1) is false for every d ≥ 6 [own argument, reviewed 2026-11-29]. Lean: S = Σ done (#182). Next: page in PR (#183, docs/sumfree-periodic/) | notes, Proof of Conjecture 4′ |

### smooth-colouring: open (P11, #31, moonshot)

- Notes: [notes/smooth-colouring.md](notes/smooth-colouring.md) (exploration journal); search code
  in [search/smooth-colouring/](search/smooth-colouring/README.md).
- Target: does an n-satisfactory colouring exist for n = 195 (Caicedo–Chartier–Pach, EJC 28 (2021)
  P1.34)? The first open case is still open as of 2026-11-25. Wang–Wang, arXiv:2609.15081, settle
  n = 205 (no colouring) and state that 195 is open.

| Id | Item | Status | Where |
|---|---|---|---|
| SC1 (#31) | Existence of a 195-satisfactory colouring | open | notes |
| SC2 | No multiplicative colouring for n = 195 (known; our exhaustive search agrees) | numerical | search/…/multiplicative |
| SC3 | Early search (pass 1–2): no periodic colouring in kper's index-p class for n = 195, p ∈ {3, 5, 13} (kper and gtile agree for p = 3). Superseded by SC5, which covers these cases with two program families for every p | numerical, superseded by SC5 | search/…/periodic |
| SC4 | Early existence search: periodic tilings with |G| = 585, |B| = 3 (m_π = 3). Stopped at 310/776 classes NONE, 4 TIMEOUT; superseded by SC5, which excludes m_π = 3 (via (b_1^3) and Theorem 1) | superseded by SC5 | search/…/general |
| SC5 (#31, PR #141) | Finite levels: every periodic tiling T_195 ⊕ L = Z^44 with [Z^44 : Per(L)] = 195·m has m_π ∉ {1, 3, 9, 27, 81, 5, 25, 125, 13}, π = {3, 5, 13}. Does not settle whether 195 is satisfactory | [numerical: two independent program families], conditional on the reduction [own argument, refereed in passes 6, 12 and 19; not Lean-checked] | search/smooth-colouring/FINITE_LEVEL.md |

### distinct-distance-cube: open (P15, #170)

- Notes: [notes/distinct-distance-cube.md](notes/distinct-distance-cube.md)
- Page stage 2026-11-30 (#209): page `docs/distinct-distance-cube/index.html` (DD1, DD2, DD3 with
  their labels; DD4 and the conjecture as open), listed in the site index. Novelty re-check
  2026-11-30 found nothing new. /review 2026-11-30: 12 findings (all wording), 12 fixed, 0 rebutted (notes, Review).
- 2026-11-30 (#235): the perfect 11-set of the explorer's pass 2 (commit 906c1feb) brought to main
  (`good_m11n55`, `perfect_m11n55`); DD1 extended to m ≤ 11, DD2 to m = 11, DD4 narrowed; page updated. /review 2026-11-30 of the m = 11 additions: 4 findings (all wording), 4 fixed, 0 rebutted (notes, Review).
- Target: N(m) = least n with m points of {0,1}^n at pairwise distinct Hamming distances; [conjecture] N(m) = L(m), the parity bound. Object studied as "rainbow sets" in [preprint: BBR25, arXiv:2510.10869, Thm 5].

| Id | Item | Status | Where |
|---|---|---|---|
| DD1 | N(m) = L(m) for 2 ≤ m ≤ 11 (N = 1, 3, 6, 11, 15, 22, 29, 36, 47, 55) | upper bounds for every m = 2..11 [Lean: `Proofs/DistinctDistanceCube.lean`, certificates by `decide`; m ≤ 5 from Golomb rulers; m = 11: `good_m11n55`]; lower bound = parity bound N(m) ≥ L(m) [Lean: `Proofs/DistinctDistanceParity.lean`, `L_le_of_distinct`] with the values L(m) for m = 2..10 [Lean: `L_values`]; for m = 11 the lower bound is the trivial bound N(11) ≥ C(11,2) = 55 (55 distinct values in 1..n) [own argument, elementary, reviewed 2026-11-30; not in Lean]; the equality is combined on paper (the two Lean halves use different encodings); argument reviewed 2026-11-29 (m ≤ 10) | notes, entry 1; m = 11: notes, entry 2 (2026-11-30) |
| DD2 | Perfect sets (n = C(m,2), distances exactly 1..C(m,2)) for m = 2, 3, 4, 6, 9, 11 | m = 9, 11: [Lean: `perfect_m9n36`, `perfect_m11n55`]; m = 2, 3, 4, 6: [Lean + one-line counting step] (the certificates `good_m2n1`, `good_m3n3`, `good_m4n6`, `good_m6n15` have n = C(m,2), and C(m,2) distinct values in 1..C(m,2) are all of them). The m = 11 set was found by the explorer's pass 2 (commit 906c1feb) | notes, entries 1, 2 |
| DD3 | N(m) = m²/2 + O(m^1.525), via Sidon sets mod an even modulus (Bose 1942) and C_M ⊂ Q_{M/2} | [own argument, reviewed 2026-11-29] | notes, entry 1; `search/distinct-distance-cube/singer/ARGUMENT.txt` |
| DD4 | Perfect sets for infinitely many m | open. Attack 2026-12-02: the Delsarte inequalities, their mod-8/mod-4 congruences and the fractional parity-split two-class system give no second obstruction for m = k², k² + 2 (MacWilliams sums in closed form) [own argument, unreviewed]; the 0/1 two-class system is feasible for m = 6, 9, 11, 16, 18 [numerical]; other count-based constraints untested; parity is the t = N case of that family; nested lift k² → k² + 2 impossible for m ≥ 5 [own argument, elementary, unreviewed]; candidate family: perfect sets in (Z², ℓ1), found for m = 6, 9 [numerical: CP-SAT, checked by `verify_bits.py`], m = 11 undecided (CP-SAT timed out for min side ≥ 4). Gap: an obstruction needs another input (cut/ℓ1 structure, triples, or an untested count-based constraint); a construction needs a parametrised family | notes, "Attack on DD4 (2026-12-02, #170)"; `search/distinct-distance-cube/dd4/` |

### odd-covering: open (P16, #193)

- Notes: [notes/odd-covering.md](notes/odd-covering.md)
- Target: Erdős #7: is there a covering of ℤ with distinct odd moduli > 1? Certified lcm lower bounds; necessary divisibility conditions.

| Id | Item | Status | Where |
|---|---|---|---|
| OC1 | Lemma A (product measure): V(L,k) < 1 ⇒ no covering of ℤ/L by distinct divisors > 1 | [own argument, unreviewed]; independently rederived, known (Öztürk 2026, erdosproblems.com #7 forum; Hackmon 2026, Zenodo 10.5281/zenodo.19495464) | `search/odd-covering/lp/SUMMARY.md` |
| OC2 | No odd distinct covering has lcm ≤ 11,486,474 (via OC1) | [numerical: certificate checked by an independent script], conditional on OC1; known (Öztürk 2026; Hackmon 2026) | `search/odd-covering/lp/` |
| OC3 | Lemma P (coprime-split capacity); excludes all odd L ≤ 10⁶ except 675675 | [own argument, unreviewed] + [numerical: certificate checked by an independent script] | `search/odd-covering/fiber/` |
| OC4 | Odd distinct covering ⇒ 7 \| Q or 3³·5²·11·13 \| Q (distortion method of DLLY) | [numerical: certificate checked by an independent script], with four [own argument, unreviewed] adaptations | `search/odd-covering/distortion/` |
| OC5 | Lemma B′ (tree/cond adaptive measure) + profile reduction: V < 1 on a profile ⇒ no odd covering with that exponent profile and slot-dominated primes | [Lean] (`OddCoveringAssembly.tree_profile_no_covering`, `cond_profile_no_covering`), 2026-12-03; before that [own argument, reviewed 2026-12-01] (two independent reviewer subagents, PASS with minor gaps, fixed). The Lean proof is built from **Comparison** for stop-loss `f(z) = (z − c)_+`, `c ≥ 0`: the one-step bound (`OddCoveringComparison.one_step`, [Lean]) and the multi-stage induction `E(N − c)_+ ≤ E(r·D − c)_+` (`OddCoveringMultiStage.multi_stage`, [Lean]); and the arithmetic half of the profile reduction: q_i ≥ p_i, Q ≥ N_e, σ(Q)/Q ≤ σ(N_e)/N_e, abundant Q ≤ X ⇒ abundant N_e ≤ X (`OddCoveringProfile.profile_reduction`, [Lean]); and, at one prime conditional on the prefix, the tree Measure (`OddCoveringStage.class_mass_le`, [Lean]) and Stage bound (`OddCoveringStage.stage_bound`, [Lean]); and the cond first stage's class masses ≤ min(1, p^{−l}/(1 − w)) (`OddCoveringCond.cond_mass_le`, [Lean]); and **Comparison** for every convex nondecreasing `f`, E f(N) ≤ E f(r·D), when the prefix measure and the laws of the T_q are probabilities (`OddCoveringConvex.convex_comparison_real`, [Lean]); and the monotonicity steps of the profile reduction: E(r·D − c)_+ and V nondecreasing in componentwise-ordered valid survival vectors, the tree and cond bounds nonincreasing in the prime (`OddCoveringMonotone.rhs_mono_M`, `Vsum_mono`, `Mval_anti`, `condM_anti`, [Lean]); and the **Conclusion** in the abstract stage model, from the class-mass hypothesis and the Stage bound conditional on the prefix: P(covered) ≤ V and V < 1 ⇒ an uncovered point (`OddCoveringConclusion.conclusion`, `no_covering`, [Lean]); and the Conclusion with the **tree** measure at every prime on the digit model (stage k = the base-q_k digits of x mod q_k^{e_k}, each node zeroing c_{q_k,l} children active ones first): V < 1 ⇒ an uncovered digit vector (`OddCoveringTree.tree_no_covering`, [Lean]); and with the **cond** measure at the first prime (uniform on the complement of the pure classes, transported to digit vectors by their base-q value; pure classes get mass 0, so with caps 1 the first slot contributes 0): V < 1 ⇒ an uncovered digit vector (`OddCoveringCondStage.cond_no_covering`, `cond_no_covering_three`, `cond_slot_zero`, [Lean]); and the link to ℤ by CRT and base-q digits: for distinct primes q_k, V < 1 ⇒ no covering of ℤ by classes with distinct moduli 1 < d | ∏ q_k^{e_k} (`OddCoveringInt.tree_int_no_covering`, `cond_int_no_covering`, [Lean]); and the assembly of the profile reduction: for odd primes q_0 < … < q_{n−1}, V(Q) ≤ V_formal(e) computed with the slot primes p_i (`OddCoveringAssembly.tree_V_le`, `cond_V_le`, [Lean]), so V_formal(e) < 1 ⇒ no covering of ℤ by classes with distinct moduli 1 < d | Q = ∏ q_i^{e_i} (`OddCoveringAssembly.tree_profile_no_covering`, `cond_profile_no_covering`, [Lean]). Not part of OC5: the density step (a covering by distinct moduli 1 < d | Q forces σ(Q) ≥ 2Q) is [Lean] (`OddCoveringDensity.covering_sigma`, restricted to abundant profiles by `covering_profile`), 2026-12-03; OC6 uses it to restrict to abundant profiles | `search/odd-covering/floor/SUMMARY.md` |
| OC6 | No odd distinct covering has lcm ≤ 121,750,145,141,624 (via OC5; 27,887 profiles) | [numerical: certificate checked by an independent script] for the 27,887 profile checks; the implication "every abundant profile (all e_i ≥ 1) with N_e ≤ X passes ⇒ no odd distinct covering with lcm ≤ X" (OC5, the density step σ(Q) ≥ 2Q and reading off the profile of an odd lcm) is [Lean] (`OddCoveringFloor.no_odd_covering`), 2026-12-03, so OC6 is conditional only on the checked certificates. One of the 27,887 certificates is [Lean]: the worst, profile (5,4,2,2,1,1,1,1) with V = 66019241791/66284064000 (`OddCoveringCerts.certified_worst`, kernel evaluation of a computable V proved equal to the real one, `OddCoveringCerts.Vsum_eq_VsumQ`), 2026-12-03; a certified profile also covers every profile it dominates (as many or fewer slots, exponents no larger), as `check.py` accepts, by passing to Q′ = Q·(fresh larger primes) (`OddCoveringDominate.no_odd_covering_dom`, [Lean]), 2026-12-03; the enumeration is [Lean]: every abundant profile with N_e ≤ X is dominated by one of the 6,524 listed profiles `enumAb X` (first exponent raised as far as N ≤ X allows; that these are exactly the maximal profiles is checked in Python), so OC6 follows from those certificates (`OddCoveringEnum.no_odd_covering_enum`, `dominated_enumAb`), 2026-12-03 (that the list has 6,524 profiles is checked in Python); 1,395 of the 6,524 listed certificates are [Lean]: the parts of `enumAb X` with an empty tail or first tail exponent b = 5, …, 19 (`OddCoveringCertsNil.certs`, `OddCoveringCertsB5.certs` … `OddCoveringCertsB19.certs`, generated by `floor/lean_certs.py`, each checked over ℕ by `OddCoveringCertsNat.certified_treeN`/`certified_condN`, proved equivalent to V by `OddCoveringCertsNat.VsumMQ_eq_N`), 2026-12-03; the rest (b = 1, …, 4) are #293.; novelty: an lcm bound ≥ 1.2·10¹⁴ was not found in the works searched (`search/odd-covering/LITERATURE-pass8.md`, incl. AI-result announcements and trackers), 2026-12-03 (largest others: Gokalp 2026, Q ≥ 10¹⁰ conditional on DLLY lemmas; Schroeder 2026, 9,704,539,845, Lean) | `search/odd-covering/floor/` (certificate committed as `certs_all_floor.json.xz`; check: `python check.py certs_all_floor.json.xz 121750145141624 all`) |
| OC7 | Odd distinct covering ⇒ 27 \| Q or 25 \| Q or ω(Q) ≥ 31 (density DP with caps) | [numerical: certificate checked by an independent script], conditional on DLLY and [own argument, unreviewed] A3-DP, A4-DP | `search/odd-covering/f1support/` |
| OC8 | B′ with unbounded exponents on finite supports: odd distinct covering ⇒ ω(Q) ≥ 7; 27 ∤ Q ⇒ ω ≥ 12; 25 ∤ Q ⇒ ω ≥ 11; 27 ∤ Q and 25 ∤ Q ⇒ ω ≥ 27 | [numerical: certificate checked by an independent script], conditional on OC5 and an [own argument, unreviewed] support/domination step; no DLLY | `search/odd-covering/support/SUMMARY.md` |

### electrostatic-momentum: open (#312, owner-proposed; standard results)

- Notes: [notes/electrostatic-momentum.md](notes/electrostatic-momentum.md)
- Target: the momentum budget (force on the charges in a box = stress flux through its faces) and
  the stress ceiling for nonlinear electrostatics, L ∈ C², E = −∇Φ, T_ij = L′(I)E_iE_j − δ_ij L(I),
  I = ½|E|², ρ = ∇·(L′(I)E), in Lean. **Not new mathematics:** standard result; a Lean proof was not
  found in the works searched (Mathlib, Physlib, GitHub, arXiv; 2026-12-03, notes, Search for
  existing Lean formalizations).
- Notes and literature 2026-12-03 (#312, unit 1). Mathlib's box divergence theorem
  (`MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable'`) fits Theorem 1 part 2; next
  unit: `lean` sub-issue.

| Id | Item | Status | Where |
|---|---|---|---|
| EM1 | Theorem 1.1, Maxwell: ∂_jT_ij = ρE_i | [standard: Tong, *Electromagnetism*, §5.6.1, eqs (5.47)–(5.48)] | notes, Statement |
| EM1′ | Theorem 1.1, general L ∈ C²: ∂_jT_ij = ρE_i on Ω | [own argument, unreviewed, elementary]; no fetched source writes T_ij for general L | notes, Statement |
| EM2 | Theorem 1.2: ∫_V ρE_i = ∮_∂V T_ij n_j dS for every box V ⊂ Ω | [own argument, unreviewed, elementary], from EM1′ and the box divergence theorem | notes, Statement |
| EM3 | Theorem 1b: sup_{\|n\|=1} \|Tn\| = max(\|2IL′(I) − L(I)\|, \|L(I)\|), attained (sharp) | [own argument, unreviewed, elementary] | notes, Statement |
| EM4 | Maxwell: \|Tn\| = ½ε₀\|E\|² for every unit n | [own argument, unreviewed, elementary] | notes, Statement |
| EM4′ | For L ∈ C¹: \|Tn\| independent of the unit n at every I > 0 ⟺ L constant or L = κI | [own argument, unreviewed, elementary] | notes, Statement |
| EM5 | For L ∈ C¹, E continuous on a compact piecewise-flat S of area A: force through S ≤ A · sup max(\|2IL′ − L\|, \|L\|) | [own argument, unreviewed, elementary] | notes, Statement |
| EM6 | Corollary: Ω = ℝ³, ρ compactly supported, L(0) = 0, \|L′\| ≤ K near 0, \|E\| = o(\|x\|⁻¹) ⇒ ∫ρE = 0, for every such Φ | [own argument, unreviewed, elementary] | notes, Statement |
| EM7 | EM6 without L(0) = 0 | [own argument, unreviewed, elementary] | notes, Statement |

### electrostatic-momentum-a1: row A1 of the loophole map (#315, part of #312; classical results)

- Notes: [notes/electrostatic-momentum-a1.md](notes/electrostatic-momentum-a1.md)
- Target: row A1 "Physics the same at every point (no explicit position dependence)" of #312: let
  the Lagrangian depend explicitly on position, L(I, x) (a prescribed, non-dynamical background),
  prove the extra term in the momentum budget, and bound it. **Not new physics:** classical; a Lean
  proof of the identity with the explicit term was not found in the works searched (Mathlib,
  Physlib, GitHub; 2026-12-03); the translation-invariant Noether direction is in Lean in PDEAtlas
  (unrefereed).
- Result 2026-12-03: ∂_jT_ij = ρE_i − ∂L/∂x_i|explicit, so the budget gains ∫ ∂L/∂x_i (momentum
  from the background), and it closes for all fields iff L has no explicit x_i dependence. With
  the Eöt-Wash space-fixed bound (Be–Ti, < 8.8 × 10⁻¹⁵ m s⁻², 95%) and a gradient of α, the
  reference device's switchable force is ≤ 1.76 × 10⁻¹¹ N even if its whole rest energy switched
  (≤ 1.69 × 10⁻²⁰ N for 1 kW stored for a day): closed as a loophole
  for ≥ 1 mN within model class (P) (single static uniform background to which Be and Ti respond
  with contrast κ < 1.14 × 10¹¹; numbers for ∇ln α under (Δf), (S)); no bound found in the works
  searched outside it. Next:
  `lean` sub-issue for EM-A1.1 and EM-A1.4 (notes, Lean target).

| Id | Item | Status | Where |
|---|---|---|---|
| EM-A1.1 | ∂_jT_ij = ρE_i − L_{x_i}(I(x), x) for L(I, x) | [own argument, unreviewed, elementary] | notes, Theorem A1.1 |
| EM-A1.2 | ∫_V ρE_i = ∮_{∂V} T n + ∫_V L_{x_i}(I(x), x) on boxes | [own argument, unreviewed, elementary] | notes, Theorem A1.1 |
| EM-A1.3 | Whole space: ∫ρE_i = ∫L_{x_i}(I(x), x) under (C1), (C2′), (C3′), (C4), (C5); L(0, x) removable; dielectric example (agrees with the textbook Korteweg–Helmholtz force density) | [own argument, unreviewed, elementary]; dielectric example agrees with [standard: Melcher, *Continuum Electromechanics* (1981), §3.7, eq. (3.7.22); §3.11, eq. (3.11.2)] | notes, Corollary A1.2 |
| EM-A1.4 | Budget closes in direction i for all Φ ⟺ L_{x_i} ≡ 0 (⟺ local translation invariance along e_i) | [own argument, unreviewed, elementary] | notes, Theorem A1.3 |
| EM-A1.5 | ∂_μΘ^μ_ν = −(∂L/∂x^ν)\|explicit on Euler–Lagrange solutions; recovers EM-A1.1 with an external charge | [own argument, unreviewed, elementary]; invariant direction [standard: Tong, *Quantum Field Theory*, §1.3.2, eqs (1.41)–(1.42)] and in Lean in PDEAtlas (unrefereed) | notes, Proposition A1.4 |
| EM-A1.6 | Point body with mass m(x): dp/dt = −c²∇m/γ, at rest −∇(mc²) | [own argument, unreviewed, elementary]; agrees with [paper: Uzan, Living Rev. Relativ. 14, 2 (2011), §2.2.2, eqs (11), (13), (14)] | notes, Proposition A1.5 |
| EM-A1.7 | Lab-frame switchable force δF = −Σ(∂ΔE/∂λ_k − ΔE f_{E,k})∇λ_k; stored ΔE, not power flow; universal coupling ⇒ 0 | [own argument, unreviewed, elementary], conditional on model (P) | notes, Proposition A1.6 |
| EM-A1.8 | f = ∂ ln m/∂ ln α is Damour–Donoghue's Q_e; f_Be ≈ 4.9 × 10⁻⁴ (Q′_e; Q_e = 7.2 × 10⁻⁴), f_Ti ≈ 2.0 × 10⁻³ (Q′_e; Q_e = 2.28 × 10⁻³), \|f_Ti − f_Be\| ≈ 1.55 × 10⁻³; assumption (Δf) \|f_Be − f_Ti\| ≥ 1.0 × 10⁻³ kept as a margin; SEMF estimate (contrast 1.54 × 10⁻³) agrees | [paper: Damour–Donoghue, PRD 82, 084033 (2010), arXiv:1007.2792v2, §6 eq. (65), §7.1 eqs (72), (76), §7.3 eq. (88), Table 1] + [paper: Wagner et al., CQG 29, 184002 (2012), arXiv:1207.2442v1, Table 1] + [own argument, unreviewed, elementary: Q_e = ∂ ln m_A/∂ ln α from eqs (16), (65), (69), (72)]; cross-check [numerical: SEMF Coulomb term, a_C = 0.711 MeV from Wikipedia; error not quantified] | notes, Bounds |
| EM-A1.9 | Space-fixed Be–Ti differential acceleration < 8.8 × 10⁻¹⁵ m s⁻² (95%) "in any direction" (as stated; the text does not show how the component along the Earth's axis is treated); horizontal measurement; test bodies 4 Be + 4 hollow Ti, alloy not stated | [paper: Schlamminger et al., PRL 100, 041101 (2008), arXiv:0712.0607v1, abstract and body p. 4; test bodies p. 1] | notes, Bounds |
| EM-A1.10 | \|∇ ln α\| ≤ 9.79 × 10⁻²⁹ m⁻¹; \|δF\| ≤ κ(ΔE/c²)Δa_max | [own argument, unreviewed, elementary] + [numerical: exact arithmetic], conditional on model (P), EM-A1.8, EM-A1.9 | notes, Lemma A1.7 |
| EM-A1.11 | Reference device: \|δF\| ≤ 1.76 × 10⁻¹¹ N (ΔE = m c²), ≤ 1.69 × 10⁻²⁰ N (1 kW × 1 day); closed for ≥ 1 mN within model class (P) (single static uniform background to which Be and Ti respond with contrast κ < 1.14 × 10¹¹; numbers for ∇ln α under (Δf), (S)) | [numerical: exact arithmetic], conditional on EM-A1.7, EM-A1.10 and assumptions (Δf), (S) | notes, Thrust ceiling |
| EM-A1.12 | Context: quasar dipole 1.16 × 10⁻³¹ m⁻¹ (reported signal); clock drift of α; MICROSCOPE (Earth-directed, row A6) | [paper: King et al., MNRAS 422, 3370 (2012), abstract] + [numerical: exact arithmetic, 1 GLyr = 9.4607 × 10²⁴ m, for the conversion to m⁻¹]; [paper: Lange et al., PRL 126, 011102 (2021), abstract]; [paper: Touboul et al., PRL 129, 121102 (2022), abstract] | notes, Bounds |
| EM-A1.13 | Constant SME coefficients conserve energy–momentum (row A7, not A1); varying couplings break translations | [paper: Colladay–Kostelecký, PRD 58, 116002 (1998), §I]; [paper: Kostelecký–Lehnert–Perry, PRD 68, 123511 (2003), arXiv:astro-ph/0212003v1, abstract and unnumbered opening text of the body (no section or theorem numbers in the arXiv HTML; located 2026-12-04)] | notes, Bounds |

### electrostatic-momentum-a2: row A2 of the loophole map (#316, part of #312; classical results)

- Notes: [notes/electrostatic-momentum-a2.md](notes/electrostatic-momentum-a2.md)
- Target: row A2 "Isolation: fields decay at infinity" of #312: drop the decay hypothesis and bound
  the force an isolated device gets from fields reaching infinity (radiation). **Not new physics:**
  classical; a Lean proof of EM-A2.4 (|Tv| ≤ u|v|), of EM-A2.6 over ℝ³ (|S| ≤ cu) or of EM-A2.10
  (|⟨F⟩| ≤ P_rad/c) was not found in the works searched (Mathlib, Physlib, GitHub code and
  repository search; 2026-12-04). Lean proofs of related statements exist (x-oai/ProjectAinos: local
  momentum law, Poynting's theorem, box balances, and the variant of EM-A2.7; Eriksson repository:
  integer-vector |S| ≤ u); notes, Search scope.
- Result 2026-12-03, revised 2026-12-04 after review: under the stated hypotheses, including
  isolation (no matter outside B_{R₀}, nothing expelled, no incoming radiation), Maxwell's equations
  in flat space, internal non-electromagnetic forces summing to zero, a periodic steady state,
  asymptotically outgoing radiation (H-rad) and energy conservation (E1)–(E4) (full list: notes,
  Setting and Theorems A2.6, A2.9), the time-averaged electromagnetic force satisfies
  |⟨F⟩| ≤ P_rad/c ≤ P_in/c; reference device (1 kW) ≤ 3.34 μN, about 300× below 1 mN. So row A2
  would be closed as a loophole for ≥ 1 mN (pending review), conditional on [own argument,
  unreviewed] EM-A2.10 and EM-A2.14; recoil of non-electromagnetic channels is not covered. Next:
  `lean` sub-issue for EM-A2.4, EM-A2.6, EM-A2.7 (notes, Lean target; the EM-A2.7 variant already
  exists in ProjectAinos in units c = 1).

| Id | Item | Status | Where |
|---|---|---|---|
| EM-A2.1 | Local law ∂_jT_ij − ∂_tg_i = ρE_i + (J×B)_i | [standard: Tong, *Electromagnetism*, ch. 5 PDF, §5.6.1, eqs (5.46)–(5.48), p. 129, quoted in the notes] + [own argument, unreviewed, elementary: derivation written out]; corroborated by Wikipedia | notes, Theorem A2.1 |
| EM-A2.2 | F(t) = ∮_{∂B_R} Tn dS − (d/dt)G_R for R > R₀, no decay assumed | [own argument, unreviewed, elementary] | notes, Theorem A2.1 |
| EM-A2.3 | Static: F = lim ∮_{∂B_R} Tn; o(\|x\|⁻¹) decay ⇒ F = 0; F ≠ 0 ⇒ field energy in the shell R₀ < \|x\| < R is ≥ \|F\|(R − R₀) | [own argument, unreviewed, elementary] | notes, Corollary A2.2 |
| EM-A2.4 | \|Tv\| ≤ u\|v\|, equality for v ⊥ E, B (‖T‖_op = u) | [own argument, unreviewed, elementary] | notes, Lemma A2.4 |
| EM-A2.5 | Eigenvalues of T (multiset): −u, ±√(u² − \|S\|²/c²), on ℝ(E×B) and span{E, B} when E×B ≠ 0; {u, −u, −u} iff E×B = 0 | [standard: classical, source not fetched] + [own argument, unreviewed, elementary: derivation written out]; corroborated by Wikipedia | notes, Lemma A2.4 |
| EM-A2.6 | \|S\| ≤ cu, \|g\| ≤ u/c | [standard: classical, source not fetched] + [own argument, unreviewed, elementary: derivation written out] | notes, Lemma A2.4 |
| EM-A2.7 | E·n = B·n = 0 ⇒ Tn = −un; with \|E\| = c\|B\|, E ⊥ B, S·n ≥ 0 ⇒ S = cun and Tn = −(S·n/c)n | [own argument, unreviewed, elementary] | notes, Lemma A2.4 |
| EM-A2.8 | ⟨F⟩ = ⟨∮Tn⟩ − ΔG_R/τ, \|G_R\| ≤ U_R/c; periodic ⇒ ⟨F⟩ = ⟨∮Tn⟩ | [own argument, unreviewed, elementary] | notes, Theorem A2.3 |
| EM-A2.9 | Poynting's theorem; P_rad independent of R | [standard: Tong, *Electromagnetism*, ch. 5 PDF, §5.6.1, eq. (5.45), p. 128, quoted in the notes] + [own argument, unreviewed, elementary: derivation written out; P_rad independent of R] | notes, Lemma A2.5 |
| EM-A2.10 | Periodic + (H-rad) ⇒ ⟨F⟩ = −(1/c)lim⟨∮(S·n)n⟩ and \|⟨F⟩\| ≤ P_rad/c | [own argument, unreviewed, elementary], conditional on (H-rad) | notes, Theorem A2.6 |
| EM-A2.11 | Radiation-zone form of the fields (E^rad·n = 0, \|E^rad\| ≤ K/\|x\|, B^rad := c⁻¹n×E^rad, remainder ≤ K/\|x\|²) ⇒ (H-rad) | [own argument, unreviewed, elementary]; that real sources have this form is not proved or cited | notes, Proposition A2.7 |
| EM-A2.12 | 1/c cannot be lowered by an argument using only the angular distribution of radiated power (realisability by Maxwell fields not proved); strict inequality when P_rad > 0 and ⟨R²\|E^rad(Rn,·)\|²⟩ converges uniformly in n to a continuous density | [own argument, unreviewed, elementary] | notes, Sharpness |
| EM-A2.13 | DEC ⇒ \|Πn\| ≤ T⁰⁰; DEC alone does not give P/c; outgoing null-dust far field ⇒ P/c (massive dust, GW, neutrinos if of that form) | [own argument, unreviewed, elementary], the last parts conditional on the far-field form | notes, Lemma A2.8 |
| EM-A2.14 | \|⟨F⟩\| ≤ P_rad/c ≤ P_in/c under (E1)–(E4), F the electromagnetic force only | [own argument, unreviewed, elementary], conditional on energy conservation (E1)–(E4) and (H-rad) | notes, Theorem A2.9 |
| EM-A2.15 | Reference device: electromagnetic F ≤ 1000/299792458 N = 3.3356 μN; 1 mN is 299.79× larger; row A2 would be closed for ≥ 1 mN (pending review) | [numerical ± 0, exact arithmetic], conditional on [own argument, unreviewed] EM-A2.10 and EM-A2.14 and their hypotheses | notes, Thrust ceiling |
| EM-A2.16 | Measured radiation recoil: Pioneer 10, a_th = η(Q/mc), η_rtg = 0.0104, η_elec = 0.406 | [preprint: Turyshev et al., arXiv:1204.2507v1, §II, eq. (1)] (read from the v1 HTML, the only arXiv version; abs page: "accepted to Phys. Rev. Letters", journal-ref Phys. Rev. Lett. 108, 241101 (2012); the published text was not compared) | notes, Literature |

### electrostatic-momentum-a3: row A3 of the loophole map (#317, part of #312; classical results)

- Notes: [notes/electrostatic-momentum-a3.md](notes/electrostatic-momentum-a3.md)
- Target: row A3 "Static fields" of #312: allow time-dependent Maxwell fields (sources in a bounded
  region), prove the field-momentum term of the budget, decide whether a periodic steady state gives
  zero average force except through radiation, bound transients, and state hidden momentum. **Not
  new physics:** classical; a Lean proof of EM-A3.5, EM-A3.7 or EM-A3.9 was not found in the works
  searched (Mathlib, Physlib, GitHub code search; 2026-12-04); notes, Search scope. Results are by
  Claude.
- Result 2026-12-04: F_V = ∮_{∂V}Tn − (d/dt)∫_V ε₀E×B; periodic ⇒ ⟨F_V⟩ = ⟨∮_{∂V}Tn⟩; with
  asymptotically outgoing radiation (H-rad) |⟨F⟩| ≤ P_rad/c (row A2), so zero when nothing is
  radiated (derived, own argument, unreviewed; rests on EM-A2.10), and false without (H-rad)
  (charge in a uniform field). Transients: under (F) the EM
  impulse is I = −ΔG, |I| ≤ (2U₀ + W)/c, zero when the fields return to their initial state. From a
  static start, with a symmetric conserved stress-energy (SE1)–(SE4) and decay, total momentum is 0
  (hidden momentum (1/c²)m×E of a current-loop dipole cancels field momentum); the total momentum
  in a ball B_R, field momentum included, is ≤ (EM energy outside B_R at t₁)/c, and the matter
  momentum alone is ≤ (all EM energy at t₁)/c, which includes the stored field energy.
  Bound (iii): Abraham force on gases confirmed at 3 % (Rikken–van Tiggelen
  preprint), no bound directly applicable to the device found. Reference device: sustained
  ≤ 3.3356 μN, so row A3 would be closed for sustained ≥ 1 mN (pending review), conditional on
  [own argument, unreviewed] EM-A3.2, A3.3, A3.5, A3.9 and their hypotheses (flat-space Maxwell,
  sources in a bounded region, internal non-EM forces summing to zero, (H-rad) or (F) or
  (SE1)–(SE4), energy inputs (In1)–(In3); full list: notes, Verdict); average EM force ≥ 1 mN over
  intervals < 0.067 s (stored energy 10⁴ J, an input assumption) is not excluded by these theorems,
  which is not a claim that it is possible. Next: `lean` sub-issue for L1 and L3 (L2 is in #322).

| Id | Item | Status | Where |
|---|---|---|---|
| EM-A3.1 | F_V(t) = ∮_{∂V}Tn dS − (d/dt)G_V for V a ball or box (or bounded C¹ domain), time-dependent fields | [own argument, unreviewed, elementary] from EM-A2.1 (label in the A2 notes: [standard: Tong (5.46)–(5.48)] + [own argument, unreviewed, elementary]); divergence theorem for C¹ domains [standard: Evans, *Partial Differential Equations*, 2nd ed. (2010), App. C.2, Thm 1 (Gauss–Green); statement as recalled, text not re-checked] | notes, Theorem A3.1 |
| EM-A3.2 | Periodic steady state ⇒ ⟨F_V⟩ = ⟨∮_{∂V}Tn⟩ | [own argument, unreviewed, elementary] | notes, Theorem A3.2 |
| EM-A3.3 | Periodic ⇒ ⟨F⟩ = ⟨∮_{∂B_R}Tn⟩ for all R > R₀; with (H-rad) \|⟨F⟩\| ≤ P_rad/c, so P_rad = 0 ⇒ ⟨F⟩ = 0; false without (H-rad) | derived, not settled: items 1, 3 [own argument, unreviewed, elementary]; item 2 is EM-A2.10 of row A2 [own argument, unreviewed, elementary], conditional on (H-rad) | notes, Proposition A3.3 |
| EM-A3.4 | Smooth charge in a uniform field E₀: static, P_rad = 0, F = qE₀ ≠ 0 | [own argument, unreviewed, elementary] | notes, Example A3.4 |
| EM-A3.5 | Under (F): I = −ΔG, U(t₁) = U(t₀) + W, \|I\| ≤ (2U(t₀) + W)/c, I = 0 if G(t₁) = G(t₀), \|I\| ≤ W/c from zero fields; (F) holds if \|E\| + c\|B\| ≤ K\|x\|⁻² far out on [t₀, t₁] | [own argument, unreviewed, elementary], from EM-A2.1, A2.4, A2.6, A2.9 | notes, Theorem A3.5 |
| EM-A3.6 | \|g\| ≤ ε₀\|E\|\|B\| ≤ u/c pointwise, \|G_V\| ≤ U_V/c | [own argument, unreviewed, elementary] (proof written out in the notes; same inequality as EM-A2.6) | notes, Results used from row A2 |
| EM-A3.7 | (SE1), (SE3), static w, (D0) ⇒ total momentum P = 0 and ∫π_nem = −G | [own argument, unreviewed, elementary]; general theorem as stated by [standard: Griffiths, Resource Letter EM-1, Am. J. Phys. 80, 7 (2012), Sec. IV] (Coleman–Van Vleck proof not accessed) | notes, Theorem A3.7 |
| EM-A3.8 | Point magnetic dipole m in external E, conventional current-loop model (not a monopole dipole; charges on nonconductors, not a current in a conducting wire): field momentum (1/c²)E×m, hidden momentum (1/c²)m×E | value: [standard: Griffiths RL EM-1, Sec. IV, eq. (43) and the bracketed restriction after it]; cancellation: [own argument, unreviewed] via EM-A3.7 for smooth systems; point-dipole limit not proved | notes, Corollary A3.8 |
| EM-A3.9 | (SE1)–(SE4), static start, (D) ⇒ P(t₁) = 0; total momentum in B_R, field momentum included, \|P_R(t₁)\| ≤ U^ext_R(t₁)/c (EM energy outside B_R at t₁); matter momentum alone \|p_nem(t₁)\| = \|G(t₁)\| ≤ (U_{B_R}(t₁) + U^ext_R(t₁))/c | [own argument, unreviewed, elementary] | notes, Theorem A3.9 |
| EM-A3.10 | Abraham force on gases measured, 3 % systematic accuracy, agreement with theory; Feigel vacuum momentum excluded | [preprint: Rikken, van Tiggelen, arXiv:1107.5284v1, abstract and text] (journal reference not identified); transfer to the reference device [own argument, unreviewed]: no directly applicable bound found | notes, Bounds (iii) |
| EM-A3.11 | Reference device: periodic ≤ 3.3356 μN; EM impulse ≤ (2U₀ + P_inΔt)/c; total momentum in B_R (field momentum included) from static start ≤ (U₀ + P_inΔt)/c; average ≥ 1 mN only for Δt < 0.0669 s (resp. 0.0335 s) at U₀ = 10⁴ J; sustained ≥ 1 mN would be closed (pending review) | [numerical: exact arithmetic, rounded to the digits shown], conditional on [own argument, unreviewed] EM-A3.3 (with EM-A2.10, EM-A2.14), A3.5, A3.9 and inputs (In1)–(In3) | notes, Thrust ceiling |

## Approaches that failed

Don't repeat these without a new ingredient.

- **Aizenman–Lieb with the γ = 3/2 deficit.** The averaged deficit vanishes at the soliton as
  γ ↓ 3/2. (notes, Task 5)
- **Cumulative mass (Benguria–Loss, Read–Schulz).** It works only at γ = 1, since the Riccati form
  needs m = 3 (`riccati_match_iff`, `mExp_new_range`).
- **CFL stability alone for Step 5.** Its power 2γ − 1 gives a deficit of order
  m^{(2γ−1)/(γ+1/2)}, too small against an m-sized tail contribution.
- **Young's inequality for the commuted tail potential.** It loses a factor up to 2^p, too much
  against 2r(γ). (notes, Task 5 round 2)
- **ELU-type bounds alone up to γ = 2.** There is no uniform two-state gap: a soliton plus a small
  distant bump has ratio → 1.
- **The γ = 5/2 KdV trace formula.** Its scattering term has the wrong sign for an upper bound
  (hand derivation, unverified).
- **WCS: slice lemma alone for k = p^a q^b (#68).** Its divisibility constraints are satisfiable
  in at least one uncovered case (k = 12, (σ(1), σ(12)) = (4, 3)). For k = 12, (2, 3) the hand
  check closes it using the singleton class of 7 ∈ (k/2, k]. (notes, A7.3)
- **WCS: general form of A7.6 step 7 (slice of T_r) for 16r (#68).** A WCS of length 16 ending
  with 1 can have 16 at position 15: (2, 3, …, 16, 1), as 17 is prime. So the slice of T_r alone
  cannot exclude pos(k) = k − r; A7.7 uses parity counts on T_2, T_r, T_3, T_9 instead. (notes, A7.7)
- **min-modulus MM3: distinct-element families with differences in D (#88).** These include
  anchors, a second anchor and doubled weights. They are capped at 2^{n−1} because the same
  argument applies in (ℤ/2)^{n−1} (notes A1). A new ingredient must fail for (ℤ/2)^{n−1}, for example
  one using cyclicity such as |G[2]| ≤ 2. Even |G[2]| ≤ 4 with rank 2 cannot give Conjecture 1's bound: ℤ/2 × ℤ_M has a
  valid n-family below it unless n is a power of 2 (notes A2′; A2′ conditional on
  [preprint: Fon26, Thm A] for n ≥ 8; brute force n = 3..7 [numerical, exact]).
- **min-modulus MM4: 2-torsion on the anchor set (#23).** Adding the doubles 2(g_j − g_i) gives only
  +O(n) (notes T2). Higher multiples 3(g_j − g_i), the doubled anchor set 2X, and the dyadic safe set
  2^a D for even N (where 2D is not collision-free) all fail (notes, Attack on #23). Open lead: a
  dyadic family of size c·2^{n−1} for odd groups (notes T3).
- **min-modulus MM5: extending the anchor set, products, anchor-step recursion (#129).** Reflecting the doubles
  through x_all doubles T2's additive term (notes R1), but a dyadic family containing a whole anchor set
  stops at 2^{n−1} + 2(n − 1) (R2, numerical, boxes). Products on disjoint coordinates, the recursion
  F ∪ (F + e_j − e_n) and sign-split star sets all fail (notes, Attack on #129). For n = 5 the dyadic clique
  number is 25 < 31 in every box tried (R3), so a new input beyond F − F ⊆ S ∪ {0} is likely needed.
- **Delsarte / MacWilliams obstruction to perfect distinct-distance sets (DD4).** The MacWilliams
  sums of a perfect set have a closed form; all Delsarte inequalities, their mod-8 / mod-4
  congruences and the parity-split (two-class) fractional system hold for every m = k², k² + 2, so
  these give no second obstruction (the 0/1 two-class system only checked for m = 6, 9, 11, 16, 18; finer
  count-based constraints untested); a nested lift k² → k² + 2 is impossible for
  m ≥ 5. (notes/distinct-distance-cube.md, Attack on DD4)
- **Brute-force numerics.** No counterexample for γ ≤ 5/2 in four families. Use numerics to test
  claims, not as a proof strategy.
