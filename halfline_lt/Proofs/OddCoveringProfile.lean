import Mathlib

/-!
# Odd coverings: the arithmetic of the profile reduction

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Profile reduction** (reviewed 2026-12-01, two independent
reviewers). Issue #264 (part of #193).

Notes: "Let q_i be the i-th smallest prime of an odd Q, and e_i ≥ 1 its exponent … Then
q_i ≥ p_i, the i-th odd prime. … Also Q ≥ N_e := ∏ p_i^{e_i}, and σ(Q)/Q ≤ σ(N_e)/N_e. So it
suffices to certify every profile e with N_e ≤ X and σ(N_e) ≥ 2N_e."

## The model

- Indices are `0, 1, …, k − 1` (the notes count from 1). `oddPrime i = Nat.nth Nat.Prime (i + 1)`
  is the `i`-th odd prime: `oddPrime 0 = 3`, `oddPrime 1 = 5`, ….
- `Q = ∏_{i<k} q i ^ e i` with `q` strictly increasing and every `q i` an odd prime: this is the
  factorisation of an odd `Q` with its primes in increasing order (the `i`-th smallest prime of `Q`
  is `q i`, with exponent `e i`). The results hold for every `e`; the notes' `e i ≥ 1` (which makes
  `q i` a prime *of* `Q`) is not needed.
- `profileN k e = ∏_{i<k} oddPrime i ^ e i` is `N_e`, and `σ = ArithmeticFunction.sigma 1`.

## Results

- `oddPrime_le`: `q_i ≥ p_i`.
- `profileN_le`: `N_e ≤ Q`.
- `sigma_ratio_le`: `σ(Q)·N_e ≤ σ(N_e)·Q`, i.e. `σ(Q)/Q ≤ σ(N_e)/N_e`; `sigma_ratio_le_rat` is the
  same inequality as a quotient in `ℚ`.
- `profile_reduction`: if `Q ≤ X` and `σ(Q) ≥ 2Q` (`Q` abundant, as the lcm of an odd distinct
  covering must be), then `N_e ≤ X` and `σ(N_e) ≥ 2N_e`. This is the notes' "So it suffices to
  certify every profile e with N_e ≤ X and σ(N_e) ≥ 2N_e", on the arithmetic side.

## Progress note (issue #264)

Proved elsewhere: `OddCoveringComparison.one_step` (PR #271); the multi-stage Comparison
`OddCoveringMultiStage.multi_stage` is in PR #274.

Proved here: the arithmetic half of the **Profile reduction** (all four results above).

Left for the profile reduction: the monotonicity half, "for componentwise-ordered valid survival
vectors `M_q`, `T_q` is stochastically ordered, so `D` and `V` are monotone; the tree and cond
bounds decrease in `q`. So `V(Q) ≤ V_formal(e)`". It needs the definition of `V` (Conclusion), so
it comes after **Measure**, **Stage bound** and **Conclusion** (see the progress note of
`OddCoveringMultiStage`).
-/

namespace OddCoveringProfile

open Finset ArithmeticFunction

/-- The `i`-th odd prime, counting from `0`: `oddPrime 0 = 3`, `oddPrime 1 = 5`, …. -/
noncomputable def oddPrime (i : ℕ) : ℕ := Nat.nth Nat.Prime (i + 1)

theorem oddPrime_zero : oddPrime 0 = 3 := Nat.nth_prime_one_eq_three

theorem oddPrime_prime (i : ℕ) : (oddPrime i).Prime :=
  Nat.nth_mem_of_infinite Nat.infinite_setOfPred_prime _

theorem oddPrime_strictMono : StrictMono oddPrime := fun _ _ h =>
  Nat.nth_strictMono Nat.infinite_setOfPred_prime (Nat.succ_lt_succ h)

/-- `N_e = ∏_{i<k} p_i^{e_i}`, with `p_i` the `i`-th odd prime. -/
noncomputable def profileN (k : ℕ) (e : ℕ → ℕ) : ℕ := ∏ i ∈ range k, oddPrime i ^ e i

/-- Notes: "q_i ≥ p_i, the i-th odd prime". Here `q 0 < q 1 < … < q (k−1)` are odd primes. -/
theorem oddPrime_le {k : ℕ} {q : ℕ → ℕ} (hq : ∀ i < k, (q i).Prime) (hodd : ∀ i < k, Odd (q i))
    (hmono : ∀ i j, i < j → j < k → q i < q j) : ∀ i < k, oddPrime i ≤ q i := by
  intro i
  induction i with
  | zero =>
    intro h0
    rw [oddPrime_zero]
    rcases (hq 0 h0).eq_two_or_odd' with h2 | _
    · exact absurd (h2 ▸ hodd 0 h0) (by decide)
    · have := (hq 0 h0).two_le
      rcases Nat.lt_or_ge (q 0) 3 with h | h
      · have : q 0 = 2 := by omega
        exact absurd (this ▸ hodd 0 h0) (by decide)
      · exact h
  | succ i ih =>
    intro hi
    have h1 : oddPrime i < q (i + 1) :=
      lt_of_le_of_lt (ih (by omega)) (hmono i (i + 1) (by omega) hi)
    by_contra hlt
    push_neg at hlt
    have := Nat.le_nth_of_lt_nth_succ (p := Nat.Prime) (k := i + 1) hlt (hq (i + 1) hi)
    exact absurd this (not_le.2 h1)

/-- Notes: "Q ≥ N_e := ∏ p_i^{e_i}". -/
theorem profileN_le {k : ℕ} {q e : ℕ → ℕ} (hq : ∀ i < k, (q i).Prime)
    (hodd : ∀ i < k, Odd (q i)) (hmono : ∀ i j, i < j → j < k → q i < q j) :
    profileN k e ≤ ∏ i ∈ range k, q i ^ e i := by
  unfold profileN
  apply Finset.prod_le_prod' fun i hi => ?_
  exact Nat.pow_le_pow_left (oddPrime_le hq hodd hmono i (mem_range.1 hi)) _

/-- For primes `p ≤ q`: `σ(q^e)·p^e ≤ σ(p^e)·q^e`. -/
theorem sigma_pow_ratio_le {p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p ≤ q) (e : ℕ) :
    sigma 1 (q ^ e) * p ^ e ≤ sigma 1 (p ^ e) * q ^ e := by
  rw [sigma_one_apply_prime_pow hq, sigma_one_apply_prime_pow hp, Finset.sum_mul,
    Finset.sum_mul]
  apply Finset.sum_le_sum fun j hj => ?_
  have hj : j ≤ e := Nat.lt_succ_iff.1 (mem_range.1 hj)
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hj
  rw [pow_add, pow_add]
  calc q ^ j * (p ^ j * p ^ d) = p ^ j * q ^ j * p ^ d := by ring
    _ ≤ p ^ j * q ^ j * q ^ d := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hpq d)
    _ = p ^ j * (q ^ j * q ^ d) := by ring

/-- `σ` of a product of powers of distinct primes is the product of the `σ`s. -/
theorem sigma_prod_pow {k : ℕ} {q e : ℕ → ℕ} (hq : ∀ i < k, (q i).Prime)
    (hinj : ∀ i j, i < j → j < k → q i ≠ q j) :
    sigma 1 (∏ i ∈ range k, q i ^ e i) = ∏ i ∈ range k, sigma 1 (q i ^ e i) := by
  apply isMultiplicative_sigma.map_prod
  intro i hi j hj hij
  simp only [coe_range, Set.mem_Iio] at hi hj
  apply Nat.Coprime.pow
  rw [Nat.coprime_primes (hq i hi) (hq j hj)]
  rcases Nat.lt_or_gt_of_ne hij with h | h
  · exact hinj i j h hj
  · exact (hinj j i h hi).symm

/-- Notes: "σ(Q)/Q ≤ σ(N_e)/N_e", cross-multiplied in `ℕ`. -/
theorem sigma_ratio_le {k : ℕ} {q e : ℕ → ℕ} (hq : ∀ i < k, (q i).Prime)
    (hodd : ∀ i < k, Odd (q i)) (hmono : ∀ i j, i < j → j < k → q i < q j) :
    sigma 1 (∏ i ∈ range k, q i ^ e i) * profileN k e
      ≤ sigma 1 (profileN k e) * ∏ i ∈ range k, q i ^ e i := by
  unfold profileN
  rw [sigma_prod_pow hq (fun i j h hj => (hmono i j h hj).ne),
    sigma_prod_pow (fun i _ => oddPrime_prime i)
      (fun i j h _ => (oddPrime_strictMono h).ne),
    ← Finset.prod_mul_distrib, ← Finset.prod_mul_distrib]
  apply Finset.prod_le_prod' fun i hi => ?_
  have hi := mem_range.1 hi
  exact sigma_pow_ratio_le (oddPrime_prime i) (hq i hi) (oddPrime_le hq hodd hmono i hi) _

/-- Notes: "σ(Q)/Q ≤ σ(N_e)/N_e", as quotients in `ℚ`. -/
theorem sigma_ratio_le_rat {k : ℕ} {q e : ℕ → ℕ} (hq : ∀ i < k, (q i).Prime)
    (hodd : ∀ i < k, Odd (q i)) (hmono : ∀ i j, i < j → j < k → q i < q j) :
    (sigma 1 (∏ i ∈ range k, q i ^ e i) : ℚ) / (∏ i ∈ range k, q i ^ e i : ℕ)
      ≤ (sigma 1 (profileN k e) : ℚ) / (profileN k e : ℕ) := by
  have hQ : (0 : ℚ) < (∏ i ∈ range k, q i ^ e i : ℕ) := by
    exact_mod_cast Finset.prod_pos fun i hi => pow_pos (hq i (mem_range.1 hi)).pos _
  have hN : (0 : ℚ) < (profileN k e : ℕ) := by
    exact_mod_cast Finset.prod_pos fun i _ => pow_pos (oddPrime_prime i).pos _
  rw [div_le_div_iff₀ hQ hN]
  exact_mod_cast sigma_ratio_le hq hodd hmono

/-- Notes: "So it suffices to certify every profile e with N_e ≤ X and σ(N_e) ≥ 2N_e": if the odd
`Q = ∏ q_i^{e_i}` has `Q ≤ X` and `σ(Q) ≥ 2Q`, then its profile has `N_e ≤ X` and
`σ(N_e) ≥ 2N_e`. -/
theorem profile_reduction {k X : ℕ} {q e : ℕ → ℕ} (hq : ∀ i < k, (q i).Prime)
    (hodd : ∀ i < k, Odd (q i)) (hmono : ∀ i j, i < j → j < k → q i < q j)
    (hX : ∏ i ∈ range k, q i ^ e i ≤ X)
    (habund : 2 * ∏ i ∈ range k, q i ^ e i ≤ sigma 1 (∏ i ∈ range k, q i ^ e i)) :
    profileN k e ≤ X ∧ 2 * profileN k e ≤ sigma 1 (profileN k e) := by
  refine ⟨(profileN_le hq hodd hmono).trans hX, ?_⟩
  have hQ : 0 < ∏ i ∈ range k, q i ^ e i :=
    Finset.prod_pos fun i hi => pow_pos (hq i (mem_range.1 hi)).pos _
  have h := sigma_ratio_le (e := e) hq hodd hmono
  have : 2 * profileN k e * ∏ i ∈ range k, q i ^ e i
      ≤ sigma 1 (profileN k e) * ∏ i ∈ range k, q i ^ e i := by
    calc 2 * profileN k e * ∏ i ∈ range k, q i ^ e i
        = (2 * ∏ i ∈ range k, q i ^ e i) * profileN k e := by ring
      _ ≤ sigma 1 (∏ i ∈ range k, q i ^ e i) * profileN k e := Nat.mul_le_mul_right _ habund
      _ ≤ _ := h
  exact Nat.le_of_mul_le_mul_right this hQ

end OddCoveringProfile
