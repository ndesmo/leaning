import Proofs.OddCoveringProfile

/-!
# Odd coverings: the density step

Source: `notes/odd-covering.md`, opening paragraph: "A necessary condition is
Σ_{d|L, d>1} 1/d ≥ 1, i.e. σ(L) ≥ 2L", used in `search/odd-covering/floor/SUMMARY.md`
(**Profile reduction**: "So it suffices to certify every profile e with N_e ≤ X and
σ(N_e) ≥ 2N_e") to restrict the certificates to abundant profiles. Issue #264 (part of #193).

## Results

- `card_filter_modEq_le`: for `d ∣ Q`, at most `Q / d` of `0, …, Q − 1` lie in a given
  class mod `d`.
- `covering_sigma` (the density step): if finitely many classes `r i mod d i` with distinct
  moduli `1 < d i ∣ Q` cover `ℤ`, then `σ(Q) ≥ 2Q`.
- `covering_profile`: for odd primes `q 0 < … < q (k−1)` and `Q = ∏ q_i^{e_i} ≤ X`, such a covering
  forces `N_e ≤ X` and `σ(N_e) ≥ 2N_e` (with `OddCoveringProfile.profile_reduction`).

## Progress note (issue #264)

Proved: Lemma B′ and the profile reduction on `ℤ` (`OddCoveringAssembly`, PR #298), and here the
density step with the restriction to abundant profiles.

Left for OC6: reading off the profile of an arbitrary odd `Q` (its prime factors listed in
increasing order) and the final statement "every abundant profile with `N_e ≤ X` has a passing
certificate ⇒ no covering of ℤ by distinct odd moduli > 1 with lcm ≤ X", then the certificates.
-/

namespace OddCoveringDensity

open Finset ArithmeticFunction OddCoveringProfile

/-- For `d ∣ Q`, at most `Q / d` of the numbers `0, …, Q − 1` lie in the class `r mod d`. -/
lemma card_filter_modEq_le {Q d : ℕ} (hdQ : d ∣ Q) (r : ℤ) :
    ((range Q).filter (fun x : ℕ => (x : ℤ) ≡ r [ZMOD (d : ℤ)])).card ≤ Q / d := by
  calc _ ≤ (range (Q / d)).card := by
        apply card_le_card_of_injOn (fun x => x / d)
        · intro x hx
          have hx' := (mem_filter.1 hx).1
          rw [mem_range] at hx'
          rw [mem_coe, mem_range]
          exact Nat.div_lt_div_of_lt_of_dvd hdQ hx'
        · intro x hx y hy hxy
          have hx' := (mem_filter.1 (mem_coe.1 hx)).2
          have hy' := (mem_filter.1 (mem_coe.1 hy)).2
          have h : x ≡ y [MOD d] := Int.natCast_modEq_iff.1 (hx'.trans hy'.symm)
          have hxy' : x / d = y / d := hxy
          rw [← Nat.div_add_mod x d, ← Nat.div_add_mod y d, hxy', h]
    _ = Q / d := card_range _

/-- **The density step.** Notes: "A necessary condition is Σ_{d|L, d>1} 1/d ≥ 1, i.e.
σ(L) ≥ 2L."

If a finite family of classes `r i mod d i`, with distinct moduli `1 < d i` all dividing
`Q > 0`, covers `ℤ`, then `2Q ≤ σ(Q)`. -/
theorem covering_sigma {Q : ℕ} (hQ : 0 < Q) {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdQ : ∀ i ∈ I, d i ∣ Q) (hdinj : Set.InjOn d I)
    (hcov : ∀ x : ℤ, ∃ i ∈ I, x ≡ r i [ZMOD (d i : ℤ)]) :
    2 * Q ≤ sigma 1 Q := by
  classical
  have h1 : Q ≤ ∑ i ∈ I, Q / d i := by
    calc Q = (range Q).card := (card_range Q).symm
      _ ≤ (I.biUnion fun i =>
            (range Q).filter fun x : ℕ => (x : ℤ) ≡ r i [ZMOD (d i : ℤ)]).card := by
          apply card_le_card
          intro x hx
          obtain ⟨i, hi, h⟩ := hcov x
          exact mem_biUnion.2 ⟨i, hi, mem_filter.2 ⟨hx, h⟩⟩
      _ ≤ ∑ i ∈ I, ((range Q).filter fun x : ℕ => (x : ℤ) ≡ r i [ZMOD (d i : ℤ)]).card :=
          card_biUnion_le
      _ ≤ _ := sum_le_sum fun i hi =>
          card_filter_modEq_le (hdQ i hi) (r i)
  have h2 : ∑ i ∈ I, Q / d i ≤ ∑ m ∈ Q.divisors.erase 1, Q / m := by
    rw [← sum_image (f := fun m => Q / m) (fun i hi j hj h => hdinj hi hj h)]
    apply sum_le_sum_of_subset
    intro m hm
    obtain ⟨i, hi, rfl⟩ := mem_image.1 hm
    exact mem_erase.2 ⟨(hd1 i hi).ne', Nat.mem_divisors.2 ⟨hdQ i hi, hQ.ne'⟩⟩
  have h3 : ∑ m ∈ Q.divisors.erase 1, Q / m + Q = sigma 1 Q := by
    have h := sum_erase_add Q.divisors (fun m => Q / m) (Nat.one_mem_divisors.2 hQ.ne')
    simp only [Nat.div_one] at h
    rw [h, sigma_one_apply, Nat.sum_div_divisors Q (fun m => m)]
  omega

/-- **The density step on a profile.** Notes: "So it suffices to certify every profile e with
N_e ≤ X and σ(N_e) ≥ 2N_e."

Let `q 0 < q 1 < … < q (k−1)` be odd primes and `Q = ∏ q_i^{e_i} ≤ X`. If a finite family of
classes `r i mod d i`, with distinct moduli `1 < d i ∣ Q`, covers `ℤ`, then the profile
`N_e = ∏ p_i^{e_i}` (`p_i = oddPrime i`) has `N_e ≤ X` and `2N_e ≤ σ(N_e)`. -/
theorem covering_profile {k X : ℕ} {q e : ℕ → ℕ} (hq : ∀ i < k, (q i).Prime)
    (hodd : ∀ i < k, Odd (q i)) (hmono : ∀ i j, i < j → j < k → q i < q j)
    (hX : ∏ i ∈ range k, q i ^ e i ≤ X)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdQ : ∀ i ∈ I, d i ∣ ∏ j ∈ range k, q j ^ e j)
    (hdinj : Set.InjOn d I) (hcov : ∀ x : ℤ, ∃ i ∈ I, x ≡ r i [ZMOD (d i : ℤ)]) :
    profileN k e ≤ X ∧ 2 * profileN k e ≤ sigma 1 (profileN k e) :=
  profile_reduction hq hodd hmono hX
    (covering_sigma (prod_pos fun i hi => pow_pos (hq i (mem_range.1 hi)).pos _) I d r hd1 hdQ
      hdinj hcov)

end OddCoveringDensity
