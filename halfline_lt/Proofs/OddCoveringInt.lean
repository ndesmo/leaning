import Proofs.OddCoveringCondStage

/-!
# Odd coverings, Lemma B′: the link from digit vectors to ℤ

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Conclusion** (reviewed 2026-12-01, two independent
reviewers). Issue #264 (part of #193).

Notes, **Conclusion**: "P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+. So V < 1 means no
covering of ℤ/L."

## The link

`OddCoveringTree.tree_no_covering` and `OddCoveringCondStage.cond_no_covering` give, when
`V < 1`, a tuple `z` of digit vectors (stage `k`: `e k` base-`q k` digits) that lies in no stage
set of the family. Here, for distinct primes `q 0, …, q (n−1)` and `L = ∏_{k<n} q_k^{e_k}`:

- a class `r mod d` with `1 < d ∣ L` becomes the digit-model class with level vector
  `v k = ν_{q_k}(d)` (`0` for `k ≥ n`), top stage the last `k < n` with `q_k ∣ d`, and residue
  digits at stage `k` the base-`q_k` digits of `r mod q_k^{e_k}` (`clsV`, `clsTop`, `clsA`);
  distinct moduli give distinct level vectors, since `d` is determined by its valuations at the
  `q_k` (`d ∣ L`);
- by CRT there is an integer `x` with `x ≡ digitVal (e k) z_k (mod q_k^{e_k})` for every `k < n`;
  if `x ≡ r (mod d)` then `x ≡ r (mod q_k^{v k})` at every stage, which is the `digitCls`
  condition (`OddCoveringCondStage.mem_digitCls_iff`), so `z` would be in the class.

## Results

- `int_of_digits`: an uncovered digit tuple gives an uncovered integer.
- `tree_int_no_covering`, `cond_int_no_covering`: `V < 1` (tree measure at every prime, or the
  cond measure at the first prime, `q 0 ≥ 3`) ⇒ some integer lies in no class `r_i mod d_i` of a
  finite family with distinct moduli `1 < d_i ∣ ∏_{k<n} q_k^{e_k}`.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
`OddCoveringProfile` (PR #276), `OddCoveringStage` (PR #278), `OddCoveringCond` (PR #280),
`OddCoveringConvex` (PR #282), `OddCoveringMonotone` (PR #283), `OddCoveringConclusion`
(PR #284), `OddCoveringTree` (PR #285), `OddCoveringCondStage` (PR #289), and here the link to `ℤ`.

Left: the final assembly of the profile reduction: `V(Q) ≤ V_formal(e)` by `Vsum_mono`,
`Mval_anti`, `condM_anti`, combined with `OddCoveringProfile.profile_reduction`.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringInt

open Finset OddCoveringMultiStage OddCoveringStage OddCoveringMonotone OddCoveringConclusion
  OddCoveringCond OddCoveringTree OddCoveringCondStage

/-- **Conclusion on ℤ, tree measure (Lemma B′).** Notes: "V < 1 means no covering of ℤ/L."

For distinct primes `q 0, …, q (n−1)`, caps `c k j < q k` and
`V = Vsum (Mtr q e c) e (capR c) n < 1`: for every finite family of classes `r i mod d i` with
distinct moduli `1 < d i ∣ ∏_{k<n} q_k^{e_k}`, some integer lies in none of them. -/
theorem tree_int_no_covering (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (n : ℕ)
    (hq : ∀ k < n, (q k).Prime) (hqinj : ∀ k < n, ∀ k' < n, q k = q k' → k = k')
    (hc : ∀ k j, c k j < q k)
    (hV : Vsum (Mtr q e c) e (capR c) n < 1)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdL : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (hdinj : Set.InjOn d I) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  sorry

/-- **Conclusion on ℤ, cond measure at the first prime (Lemma B′).** Notes: "The first prime may
instead use "cond" … V < 1 means no covering of ℤ/L."

For distinct primes `q 0, …, q (n−1)` with `q 0 ≥ 3`, caps `c0 l ≥ 0` at the first prime and
`c k j < q k` at the others, and `V = Vsum (condMtr q e c) e (condCap c0 c) n < 1`: for every
finite family of classes `r i mod d i` with distinct moduli `1 < d i ∣ ∏_{k<n} q_k^{e_k}`, some
integer lies in none of them. -/
theorem cond_int_no_covering (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (n : ℕ)
    (hq : ∀ k < n, (q k).Prime) (hqinj : ∀ k < n, ∀ k' < n, q k = q k' → k = k')
    (hc : ∀ k, 1 ≤ k → ∀ j, c k j < q k) (hq0 : 3 ≤ q 0)
    (c0 : ℕ → ℝ) (hc0 : ∀ l, 0 ≤ c0 l)
    (hV : Vsum (condMtr q e c) e (condCap c0 c) n < 1)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdL : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (hdinj : Set.InjOn d I) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  sorry

end OddCoveringInt
