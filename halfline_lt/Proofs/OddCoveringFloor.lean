import Proofs.OddCoveringAssembly
import Proofs.OddCoveringDensity

/-!
# Odd coverings: every certified profile ⇒ no odd distinct covering with lcm ≤ X

Source: `search/odd-covering/floor/SUMMARY.md`, paragraph **Profile reduction** (reviewed
2026-12-01): "Let q_i be the i-th smallest prime of an odd Q, and e_i ≥ 1 its exponent … So it
suffices to certify every profile e with N_e ≤ X and σ(N_e) ≥ 2N_e." Issue #264 (part of #193),
whose scope is "the implication *every profile check passes ⇒ no odd distinct covering with
lcm ≤ X*".

## Results

- `odd_profile`: an odd `Q` is `∏_{i<n} q_i^{e_i}` with `q_0 < … < q_{n−1}` its prime factors
  in increasing order (all odd) and `e_i ≥ 1` their exponents.
- `Certified k e`: the profile `e` (with `k` slots) passes a check, i.e. `V_formal(e) < 1` for
  the tree scheme with caps `c i j < p_i` at every slot, or for the cond scheme at the first slot
  (caps `c i j < p_i` at the slots `i ≥ 1`, any `c0 ≥ 0`), computed with the slot primes
  `p_i = oddPrime i`.
- `no_odd_covering` (OC6 from the certificates): if every profile `e` (all `e_i ≥ 1`, as the
  checker enumerates them) with `N_e ≤ X` and
  `σ(N_e) ≥ 2N_e` is certified, then no finite family of classes with distinct odd moduli
  `> 1` and lcm `≤ X` covers `ℤ`.

## Progress note (issue #264)

Proved: Lemma B′ and the profile reduction on `ℤ` (`OddCoveringAssembly`, PR #298), the density
step (`OddCoveringDensity`, PR #299), and here reading off the profile of an odd lcm and the final
implication. This completes the scope of #264. The certificate sweep itself (the 27,887 abundant
profiles with `N_e ≤ 121,750,145,141,624`) is out of #264's scope and is not Lean (issue #293).
-/

namespace OddCoveringFloor

open Finset ArithmeticFunction OddCoveringProfile OddCoveringMultiStage OddCoveringTree
  OddCoveringCondStage OddCoveringMonotone OddCoveringAssembly OddCoveringDensity

/-- **The profile of an odd number.** Notes: "Let q_i be the i-th smallest prime of an odd Q, and
e_i ≥ 1 its exponent."

An odd `Q` is `∏_{i<n} q_i^{e_i}`, where `q 0 < q 1 < … < q (n−1)` are odd primes and
`e i ≥ 1`. -/
theorem odd_profile {Q : ℕ} (hQ : Odd Q) :
    ∃ (n : ℕ) (q e : ℕ → ℕ), (∀ i < n, (q i).Prime) ∧ (∀ i < n, Odd (q i)) ∧
      (∀ i j, i < j → j < n → q i < q j) ∧ (∀ i < n, 1 ≤ e i) ∧
      Q = ∏ i ∈ range n, q i ^ e i := by
  classical
  set s := Q.primeFactors with hs
  let f := s.orderIsoOfFin rfl
  let q : ℕ → ℕ := fun i => if h : i < s.card then (f ⟨i, h⟩ : ℕ) else 0
  have hqf : ∀ i (h : i < s.card), q i = f ⟨i, h⟩ := fun i h => by simp only [q, h, dite_true]
  have hq_mem : ∀ i (h : i < s.card), q i ∈ s := fun i h => by
    rw [hqf i h]; exact (f ⟨i, h⟩).2
  refine ⟨s.card, q, fun i => Q.factorization (q i), fun i hi => ?_, fun i hi => ?_,
    fun i j hij hj => ?_, fun i hi => ?_, ?_⟩
  · exact Nat.prime_of_mem_primeFactors (hq_mem i hi)
  · exact Odd.of_dvd_nat hQ (Nat.dvd_of_mem_primeFactors (hq_mem i hi))
  · rw [hqf i (hij.trans hj), hqf j hj]
    exact Subtype.coe_lt_coe.2 (f.strictMono (Fin.mk_lt_mk.2 hij))
  · have h := hq_mem i hi
    exact (Nat.prime_of_mem_primeFactors h).factorization_pos_of_dvd hQ.pos.ne'
      (Nat.dvd_of_mem_primeFactors h)
  · conv_lhs => rw [Nat.prod_primeFactors_pow_factorization hQ.pos.ne']
    rw [← hs, ← Finset.prod_coe_sort s,
      ← Fin.prod_univ_eq_prod_range (fun i => q i ^ Q.factorization (q i))]
    exact (Fintype.prod_equiv f.toEquiv _ _ fun i => by
      rw [hqf i i.isLt]; rfl).symm

/-- A profile `e` with `k` slots **passes a check**: `V_formal(e) < 1`, computed with the slot
primes `p_i = oddPrime i`, for the tree scheme (caps `c i j < p_i` at every slot) or for the cond
scheme at the first slot (caps `c i j < p_i` at the slots `i ≥ 1`, and any `c0 ≥ 0`). -/
def Certified (k : ℕ) (e : ℕ → ℕ) : Prop :=
  (∃ c : ℕ → ℕ → ℕ, (∀ i j, c i j < oddPrime i) ∧ Vsum (Mtr oddPrime e c) e (capR c) k < 1) ∨
  (∃ (c : ℕ → ℕ → ℕ) (c0 : ℕ → ℝ), (∀ i, 1 ≤ i → ∀ j, c i j < oddPrime i) ∧ (∀ l, 0 ≤ c0 l) ∧
    Vsum (condMtr oddPrime e c) e (condCap c0 c) k < 1)

/-- The lcm of a finite family of odd numbers is odd. -/
lemma odd_lcm {ι : Type*} (I : Finset ι) (d : ι → ℕ) (hodd : ∀ i ∈ I, Odd (d i)) :
    Odd (I.lcm d) := by
  have hprod : Odd (∏ i ∈ I, d i) := Finset.prod_induction _ Odd (fun _ _ => Odd.mul) odd_one hodd
  exact Odd.of_dvd_nat hprod (Finset.lcm_dvd fun i hi => Finset.dvd_prod_of_mem d hi)

/-- **OC6 from the certificates.** Notes: "So it suffices to certify every profile e with N_e ≤ X
and σ(N_e) ≥ 2N_e"; issue #264: "every profile check passes ⇒ no odd distinct covering with
lcm ≤ X".

If every profile `e` (with any number `k` of slots, every exponent `e i ≥ 1` for `i < k`, as in
the notes' "e_i ≥ 1") with `N_e ≤ X` and `σ(N_e) ≥ 2N_e` passes a
check, then every finite family of classes `r i mod d i` with distinct odd moduli `d i > 1` and
lcm `≤ X` misses some integer. -/
theorem no_odd_covering {X : ℕ}
    (hcert : ∀ k e, (∀ i < k, 1 ≤ e i) → profileN k e ≤ X →
      2 * profileN k e ≤ sigma 1 (profileN k e) → Certified k e)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hodd : ∀ i ∈ I, Odd (d i)) (hdinj : Set.InjOn d I)
    (hX : I.lcm d ≤ X) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  obtain ⟨n, q, e, hq, hqodd, hmono, he1, hQ⟩ := odd_profile (odd_lcm I d hodd)
  have hdQ : ∀ i ∈ I, d i ∣ ∏ j ∈ range n, q j ^ e j := fun i hi => hQ ▸ Finset.dvd_lcm hi
  by_contra hne
  push Not at hne
  obtain ⟨hN, hσ⟩ := covering_profile hq hqodd hmono (hQ ▸ hX) I d r hd1 hdQ hdinj hne
  obtain ⟨x, hx⟩ : ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
    rcases hcert n e he1 hN hσ with ⟨c, hc, hV⟩ | ⟨c, c0, hc, hc0, hV⟩
    · exact tree_profile_no_covering q e c n hq hqodd hmono hc hV I d r hd1 hdQ hdinj
    · exact cond_profile_no_covering q e c n hq hqodd hmono hc c0 hc0 hV I d r hd1 hdQ hdinj
  obtain ⟨i, hi, hxi⟩ := hne x
  exact hx i hi hxi

end OddCoveringFloor
