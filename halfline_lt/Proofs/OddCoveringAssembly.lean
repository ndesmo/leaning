import Proofs.OddCoveringInt
import Proofs.OddCoveringProfile

/-!
# Odd coverings: the profile reduction, assembled

Source: `search/odd-covering/floor/SUMMARY.md`, paragraph **Profile reduction** (reviewed
2026-12-01, two independent reviewers). Issue #264 (part of #193).

Notes: "Let q_i be the i-th smallest prime of an odd Q, and e_i ≥ 1 its exponent … Then
q_i ≥ p_i, the i-th odd prime. For componentwise-ordered valid (nonincreasing) survival vectors
M_q, T_q is stochastically ordered, so D and V are monotone; the tree and cond bounds decrease in
q. So V(Q) ≤ V_formal(e), computed with slot primes p_i and Q's exponent profile e."

## Results

- `Mtr_anti`, `condMtr_anti`: the tree and cond survival vectors are valid (nonincreasing in the
  level).
- `Mtr_le`, `condMtr_le`: at a larger prime they are pointwise smaller (`Mval_anti`,
  `condM_anti`).
- `tree_V_le`, `cond_V_le`: `V(Q) ≤ V_formal(e)` (`Vsum_mono`).
- `tree_profile_no_covering`, `cond_profile_no_covering`: for odd primes
  `q 0 < q 1 < … < q (n−1)` and `Q = ∏ q_k^{e_k}`, if `V_formal(e) < 1`, computed with the slot
  primes `p_k = oddPrime k` (tree caps `c k j < p_k` at every slot, or the cond measure at the
  first slot), then every finite family of classes with distinct moduli `1 < d ∣ Q` misses some
  integer.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
`OddCoveringProfile` (PR #276), `OddCoveringStage` (PR #278), `OddCoveringCond` (PR #280),
`OddCoveringConvex` (PR #282), `OddCoveringMonotone` (PR #283), `OddCoveringConclusion`
(PR #284), `OddCoveringTree` (PR #285), `OddCoveringCondStage` (PR #289), `OddCoveringInt`
(PR #296), and here the assembly `V(Q) ≤ V_formal(e)` with the conclusion on `ℤ`.

Left (for OC6, beyond Lemma B′): the density step (a covering by distinct moduli `d ∣ Q`, `d > 1`
forces `σ(Q) ≥ 2Q`) and reading off the profile of an odd `Q` from its factorization, which with
`OddCoveringProfile.profile_reduction` turns "every abundant profile with `N_e ≤ X` has a
certificate" into "no odd distinct covering has lcm ≤ X".
-/

set_option linter.unusedSectionVars false

namespace OddCoveringAssembly

open Finset OddCoveringMultiStage OddCoveringStage OddCoveringMonotone OddCoveringCond
  OddCoveringTree OddCoveringCondStage OddCoveringProfile OddCoveringInt

/-- The tree survival vector is nonincreasing in the level. -/
lemma Mtr_anti (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (k : ℕ) (hc : ∀ j, c k j < q k) (t : ℕ) :
    Mtr q e c k (t + 1) ≤ Mtr q e c k t := by
  have hMval : ∀ t, 0 ≤ Mval (q k) (c k) t := fun t =>
    prod_nonneg fun i _ => by
      have : (c k i : ℝ) + 1 ≤ q k := by exact_mod_cast hc i
      exact (one_div_pos.2 (by linarith)).le
  unfold Mtr
  by_cases h1 : t + 1 ≤ e k
  · rw [ite_eq_left h1, ite_eq_left (by omega : t ≤ e k), Mval, Mval, prod_range_succ]
    have hf : 1 / ((q k : ℝ) - c k t) ≤ 1 := by
      have : (c k t : ℝ) + 1 ≤ q k := by exact_mod_cast hc t
      rw [div_le_one (by linarith)]; linarith
    exact mul_le_of_le_one_right (hMval t) hf
  · rw [ite_eq_right h1]
    split_ifs
    · exact hMval t
    · exact le_rfl

/-- At a larger prime the tree survival vector is pointwise smaller. -/
lemma Mtr_le (p q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (k : ℕ) (hc : ∀ j, c k j < p k)
    (hpq : p k ≤ q k) (t : ℕ) : Mtr q e c k t ≤ Mtr p e c k t := by
  unfold Mtr
  split_ifs
  · exact Mval_anti (c k) hc hpq t
  · exact le_rfl

lemma condM_succ_le {p : ℕ} (hp : 3 ≤ p) (e t : ℕ) : condM p e (t + 1) ≤ condM p e t := by
  unfold OddCoveringMonotone.condM
  have hp0 : (1 : ℝ) ≤ p := by exact_mod_cast (by omega : 1 ≤ p)
  have hw := wcond_lt_half hp e
  refine min_le_min le_rfl (div_le_div_of_nonneg_right ?_ (by linarith))
  exact inv_anti₀ (pow_pos (by linarith) t) (pow_le_pow_right₀ hp0 (Nat.le_succ t))

/-- The cond survival vector (cond at the first prime, tree at the others) is nonincreasing. -/
lemma condMtr_anti (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (hc : ∀ k, 1 ≤ k → ∀ j, c k j < q k)
    (hq0 : 3 ≤ q 0) : ∀ k t, condMtr q e c k (t + 1) ≤ condMtr q e c k t
  | 0, t => by
    show (if t + 1 ≤ e 0 then condM (q 0) (e 0) (t + 1) else 0) ≤
      (if t ≤ e 0 then condM (q 0) (e 0) t else 0)
    have hw := wcond_lt_half hq0 (e 0)
    by_cases h1 : t + 1 ≤ e 0
    · rw [ite_eq_left h1, ite_eq_left (by omega)]
      exact condM_succ_le hq0 _ t
    · rw [ite_eq_right h1]
      split_ifs
      · exact condM_nonneg (by linarith) t
      · exact le_rfl
  | k + 1, t => Mtr_anti q e c (k + 1) (hc (k + 1) (by omega)) t

/-- At larger primes the cond survival vector is pointwise smaller. -/
lemma condMtr_le (p q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (hc : ∀ k, 1 ≤ k → ∀ j, c k j < p k)
    (hp0 : 3 ≤ p 0) (hpq : ∀ k, p k ≤ q k) : ∀ k t, condMtr q e c k t ≤ condMtr p e c k t
  | 0, t => by
    show (if t ≤ e 0 then condM (q 0) (e 0) t else 0) ≤
      (if t ≤ e 0 then condM (p 0) (e 0) t else 0)
    split_ifs
    · exact condM_anti hp0 (hpq 0) _ t
    · exact le_rfl
  | k + 1, t => Mtr_le p q e c (k + 1) (hc (k + 1) (by omega)) (hpq (k + 1)) t

/-- **`V(Q) ≤ V_formal(e)`, tree measure at every prime.** Notes: "So V(Q) ≤ V_formal(e),
computed with slot primes p_i and Q's exponent profile e." -/
theorem tree_V_le (p q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (hc : ∀ k j, c k j < p k)
    (hpq : ∀ k, p k ≤ q k) (n : ℕ) :
    Vsum (Mtr q e c) e (capR c) n ≤ Vsum (Mtr p e c) e (capR c) n :=
  Vsum_mono _ _ e
    (fun k t => Mtr_anti q e c k (fun j => (hc k j).trans_le (hpq k)) t)
    (fun k t => Mtr_anti p e c k (hc k) t)
    (fun k => by simp [Mtr]) (fun k => by simp [Mtr])
    (fun k t => Mtr_le p q e c k (hc k) (hpq k) t) _ n

/-- **`V(Q) ≤ V_formal(e)`, cond measure at the first prime.** -/
theorem cond_V_le (p q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (hc : ∀ k, 1 ≤ k → ∀ j, c k j < p k)
    (hp0 : 3 ≤ p 0) (hpq : ∀ k, p k ≤ q k) (c0 : ℕ → ℝ) (n : ℕ) :
    Vsum (condMtr q e c) e (condCap c0 c) n ≤ Vsum (condMtr p e c) e (condCap c0 c) n := by
  have hcq : ∀ k, 1 ≤ k → ∀ j, c k j < q k := fun k hk j => (hc k hk j).trans_le (hpq k)
  have hMJ : ∀ (r : ℕ → ℕ) k, condMtr r e c k (e k + 1) = 0 := fun r k => by
    rcases k with _ | k
    · show (if e 0 + 1 ≤ e 0 then _ else (0 : ℝ)) = 0
      simp
    · show Mtr r e c (k + 1) (e (k + 1) + 1) = 0
      simp [Mtr]
  exact Vsum_mono _ _ e (condMtr_anti q e c hcq (hp0.trans (hpq 0)))
    (condMtr_anti p e c hc hp0) (hMJ q) (hMJ p) (condMtr_le p q e c hc hp0 hpq) _ n

/-- The actual primes `q k` for `k < n`, the slot primes `oddPrime k` above. -/
noncomputable def extP (q : ℕ → ℕ) (n k : ℕ) : ℕ := if k < n then q k else oddPrime k

/-- Facts about `extP q n`: it dominates the slot primes, is prime and injective below `n`, and its
product of powers over `range n` is `Q = ∏ q_k ^ e_k`. The fallback `oddPrime k` for `k ≥ n` never
enters `Vsum … n` or the product, so its choice does not matter; it only makes `extP ≥ oddPrime`
hold at every `k`. The argument `e` is used only in the last conjunct. -/
lemma ext_facts {q : ℕ → ℕ} {n : ℕ} (hq : ∀ i < n, (q i).Prime) (hodd : ∀ i < n, Odd (q i))
    (hmono : ∀ i j, i < j → j < n → q i < q j) (e : ℕ → ℕ) :
    (∀ k, oddPrime k ≤ extP q n k) ∧ (∀ k < n, (extP q n k).Prime) ∧
      (∀ k < n, ∀ k' < n, extP q n k = extP q n k' → k = k') ∧
      ∏ k ∈ range n, extP q n k ^ e k = ∏ k ∈ range n, q k ^ e k := by
  refine ⟨fun k => ?_, fun k hk => ?_, fun k hk k' hk' h => ?_, ?_⟩
  · unfold extP
    split_ifs with h
    · exact oddPrime_le hq hodd hmono k h
    · exact le_rfl
  · rw [extP, ite_eq_left hk]; exact hq k hk
  · rw [extP, ite_eq_left hk, extP, ite_eq_left hk'] at h
    rcases lt_trichotomy k k' with h' | h' | h'
    · exact absurd h (hmono k k' h' hk').ne
    · exact h'
    · exact absurd h (hmono k' k h' hk).ne'
  · exact prod_congr rfl fun k hk => by rw [extP, ite_eq_left (mem_range.1 hk)]

/-- **Profile reduction with the tree measure (Lemma B′ on ℤ).** Notes: "So V(Q) ≤ V_formal(e),
computed with slot primes p_i and Q's exponent profile e."

Let `q 0 < q 1 < … < q (n−1)` be odd primes and `Q = ∏_{k<n} q_k^{e_k}`. With caps
`c k j < p_k` (`p_k = oddPrime k`, the `k`-th odd prime) and
`V_formal(e) = Vsum (Mtr oddPrime e c) e (capR c) n < 1`: every finite family of classes
`r i mod d i` with distinct moduli `1 < d i ∣ Q` misses some integer. -/
theorem tree_profile_no_covering (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (n : ℕ)
    (hq : ∀ i < n, (q i).Prime) (hodd : ∀ i < n, Odd (q i))
    (hmono : ∀ i j, i < j → j < n → q i < q j)
    (hc : ∀ k j, c k j < oddPrime k)
    (hV : Vsum (Mtr oddPrime e c) e (capR c) n < 1)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdQ : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (hdinj : Set.InjOn d I) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  obtain ⟨hle, hq', hinj', hprod⟩ := ext_facts hq hodd hmono e
  refine tree_int_no_covering (extP q n) e c n hq' hinj' (fun k j => (hc k j).trans_le (hle k))
    ((tree_V_le oddPrime (extP q n) e c hc hle n).trans_lt hV) I d r hd1 ?_ hdinj
  intro i hi
  rw [hprod]; exact hdQ i hi

/-- **Profile reduction with the cond measure at the first prime (Lemma B′ on ℤ).** As
`tree_profile_no_covering`, with the cond measure at the first slot (caps `c0 l ≥ 0`) and tree
caps `c k j < p_k` at the slots `k ≥ 1`, and
`V_formal(e) = Vsum (condMtr oddPrime e c) e (condCap c0 c) n < 1`. -/
theorem cond_profile_no_covering (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (n : ℕ)
    (hq : ∀ i < n, (q i).Prime) (hodd : ∀ i < n, Odd (q i))
    (hmono : ∀ i j, i < j → j < n → q i < q j)
    (hc : ∀ k, 1 ≤ k → ∀ j, c k j < oddPrime k) (c0 : ℕ → ℝ) (hc0 : ∀ l, 0 ≤ c0 l)
    (hV : Vsum (condMtr oddPrime e c) e (condCap c0 c) n < 1)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdQ : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (hdinj : Set.InjOn d I) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  obtain ⟨hle, hq', hinj', hprod⟩ := ext_facts hq hodd hmono e
  have h3 : 3 ≤ oddPrime 0 := oddPrime_zero.ge
  refine cond_int_no_covering (extP q n) e c n hq' hinj'
    (fun k hk j => (hc k hk j).trans_le (hle k)) (h3.trans (hle 0)) c0 hc0
    ((cond_V_le oddPrime (extP q n) e c hc h3 hle c0 n).trans_lt hV) I d r hd1 ?_ hdinj
  intro i hi
  rw [hprod]; exact hdQ i hi

end OddCoveringAssembly
