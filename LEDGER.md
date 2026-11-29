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
| Theorem 3 | 0 ≤ V ≤ 6a⁻² sech²(x/a) a.e. ⇒ S_γ ≤ 2L1·M_γ, all γ ≥ 1/2. Equality for half-solitons when 1/2 < γ ≤ 5/2, and only for V = 0 at γ = 1/2. "Only half-solitons" is conditional on G9. | `psi2_two_unique_zero`, `at_most_one_state_ok`, `half_soliton_fits_iff_gamma` |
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
| G10 (#20) | **DF15 eq. (5) for odd N ≥ 3:** check Demirel–Harrell's claim L_{γ,N} = L_γ (γ ≥ 2) for odd N ≥ 3 with Kirchhoff conditions. This decides where Corollary 2 is new. | open, citation to check | review M6 |
| G8 (#18) | **Other conditions:** Robin conditions u′(0) = σu(0), or star graphs with even N or N₀ > 1. Do Theorem 1 and Theorem 3 transfer? | idea | none |

## Problems in progress

### weakly-consecutive: open (P1, #21)

- Notes: [notes/weakly-consecutive.md](notes/weakly-consecutive.md)
- Target: Conjecture 5.2 of Garrison–Seiler–Knowles, arXiv:2401.09497: every weakly consecutive
  permutation σ of [k] has σ(1) = 1 or σ(k) = 1. [conjecture]
- Literature stage done 2026-11-25: no proof or counterexample found, and no citing work other than
  OEIS A395372, which lists counts only (scope in the notes). Exact enumeration finds no counterexample for k ≤ 23 (Python, not yet Lean); the
  authors report checking their stronger Conjecture 5.1 up to k = 500.

| Id | Item | Status | Where |
|---|---|---|---|
| WC1 (#21) | **Conjecture 5.2** for all k | open | notes, Statement |
| WC2 | Lean check of 5.2 for small k by `decide`, plus Lemmas 2.2–2.4 of the paper | idea | notes, A5 |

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
- **Brute-force numerics.** No counterexample for γ ≤ 5/2 in four families. Use numerics to test
  claims, not as a proof strategy.
