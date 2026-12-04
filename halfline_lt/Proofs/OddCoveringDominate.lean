import Proofs.OddCoveringFloor

/-!
# Odd coverings: a certificate covers every profile it dominates

Source: `search/odd-covering/floor/SUMMARY.md` (reviewed 2026-12-01), **Check**: "every abundant
profile with N_e ≤ X is dominated by an entry", and gap 2, **Longer certificates**: "`check.py`
accepts a certificate profile that dominates the target profile and may be longer. This is sound:
a covering with lcm Q is also a covering of ℤ/Q′ for Q′ = Q·(fresh larger primes) with raised
exponents, and the i-th prime of Q′ is still ≥ p_i." Issue #293 (part of #193).

## Results

- `freshP`: the primes `q 0 < … < q (n−1)` of `Q`, continued by fresh odd primes larger than all
  of them.
- `freshP_facts`: `freshP` is an increasing sequence of odd primes, and `∏_{i<n} q_i^{e′_i}`
  divides `∏_{i<k} (freshP i)^{e_i}` when `n ≤ k` and `e′_i ≤ e_i` for `i < n` (the notes' `Q′`).
- `no_odd_covering_dom` (OC6 from dominating certificates): if every profile `e′` (all
  `e′_i ≥ 1`) with `N_{e′} ≤ X` and `σ(N_{e′}) ≥ 2N_{e′}` is dominated by a certified profile `e`
  (at least as many slots, `e′_i ≤ e_i` on the slots of `e′`), then no finite family of classes
  with distinct odd moduli `> 1` and lcm `≤ X` covers `ℤ`. This is the form `check.py` checks.

## Progress note (issue #293)

Proved here: domination, as the notes argue it (through `Q′`, not through monotonicity of `V`).
With `OddCoveringCerts` (evaluator, merging, the worst certificate), what is left for OC6 is:
1. **The enumeration**: a decidable check that every profile with `e_i ≥ 1`, `N_e ≤ X` and
   `σ(N_e) ≥ 2N_e` is dominated by a listed certificate, with its soundness, feeding
   `no_odd_covering_dom`.
2. **The certificates**: the 6,524 maximal certified profiles, each by kernel `decide` on
   `VsumMQ` as `OddCoveringCerts.certified_worst`, in generated files of a few hundred each so
   that `lake` checks them in parallel; time a batch in CI before generating all.
-/

namespace OddCoveringDominate

open Finset ArithmeticFunction OddCoveringProfile OddCoveringMultiStage OddCoveringTree
  OddCoveringCondStage OddCoveringMonotone OddCoveringAssembly OddCoveringDensity OddCoveringFloor

/-- The primes `q i` of `Q` for `i < n`, then fresh odd primes `oddPrime (B + i)` above them,
with `B = 1 + Σ_{i<n} q i`. -/
noncomputable def freshP (q : ℕ → ℕ) (n i : ℕ) : ℕ :=
  if i < n then q i else oddPrime ((∑ j ∈ range n, q j) + 1 + i)

lemma oddPrime_odd (i : ℕ) : Odd (oddPrime i) := by
  refine (oddPrime_prime i).odd_of_ne_two ?_
  have h3 : 3 ≤ oddPrime i := oddPrime_zero ▸ oddPrime_strictMono.monotone (Nat.zero_le i)
  omega

/-- **The notes' `Q′`.** `freshP q n` is an increasing sequence of odd primes, and
`∏_{i<n} q_i^{e′_i}` divides `∏_{i<k} (freshP q n i)^{e_i}` when `n ≤ k` and `e′ ≤ e` on
`range n`. -/
lemma freshP_facts {q : ℕ → ℕ} {n : ℕ} (hq : ∀ i < n, (q i).Prime) (hodd : ∀ i < n, Odd (q i))
    (hmono : ∀ i j, i < j → j < n → q i < q j) {k : ℕ} (hnk : n ≤ k) {e' e : ℕ → ℕ}
    (hle : ∀ i < n, e' i ≤ e i) :
    (∀ i, (freshP q n i).Prime) ∧ (∀ i, Odd (freshP q n i)) ∧
      (∀ i j, i < j → freshP q n i < freshP q n j) ∧
      ∏ i ∈ range n, q i ^ e' i ∣ ∏ i ∈ range k, freshP q n i ^ e i := by
  set B := (∑ j ∈ range n, q j) + 1 with hB
  have hqB : ∀ i < n, q i < B := fun i hi =>
    Nat.lt_succ_of_le (single_le_sum (fun j _ => Nat.zero_le (q j)) (mem_range.2 hi))
  refine ⟨fun i => ?_, fun i => ?_, fun i j hij => ?_, ?_⟩
  · unfold freshP; split_ifs with h
    · exact hq i h
    · exact oddPrime_prime _
  · unfold freshP; split_ifs with h
    · exact hodd i h
    · exact oddPrime_odd _
  · unfold freshP
    split_ifs with hi hj hj
    · exact hmono i j hij hj
    · exact (hqB i hi).trans_le ((Nat.le_add_right B j).trans (oddPrime_strictMono.id_le _))
    · omega
    · exact oddPrime_strictMono (by omega)
  · calc ∏ i ∈ range n, q i ^ e' i ∣ ∏ i ∈ range n, freshP q n i ^ e i :=
          prod_dvd_prod_of_dvd _ _ fun i hi => by
            have hi := mem_range.1 hi
            rw [freshP, ite_eq_left hi]
            exact pow_dvd_pow _ (hle i hi)
      _ ∣ ∏ i ∈ range k, freshP q n i ^ e i :=
          prod_dvd_prod_of_subset _ _ _ (range_subset_range.2 hnk)

/-- **OC6 from dominating certificates.** Notes: "every abundant profile with N_e ≤ X is dominated
by an entry", and "`check.py` accepts a certificate profile that dominates the target profile and
may be longer. This is sound: a covering with lcm Q is also a covering of ℤ/Q′ for
Q′ = Q·(fresh larger primes) with raised exponents, and the i-th prime of Q′ is still ≥ p_i."

If every profile `e′` (with `n` slots, `e′ i ≥ 1` for `i < n`) with `N_{e′} ≤ X` and
`σ(N_{e′}) ≥ 2N_{e′}` is dominated by a certified profile `e` with `k ≥ n` slots and
`e′ i ≤ e i` for `i < n`, then every finite family of classes `r i mod d i` with distinct odd
moduli `d i > 1` and lcm `≤ X` misses some integer. -/
theorem no_odd_covering_dom {X : ℕ}
    (hdom : ∀ n e', (∀ i < n, 1 ≤ e' i) → profileN n e' ≤ X →
      2 * profileN n e' ≤ sigma 1 (profileN n e') →
      ∃ k e, n ≤ k ∧ (∀ i < n, e' i ≤ e i) ∧ Certified k e)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hodd : ∀ i ∈ I, Odd (d i)) (hdinj : Set.InjOn d I)
    (hX : I.lcm d ≤ X) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  obtain ⟨n, q, e', hq, hqodd, hmono, he1, hQ⟩ := odd_profile (odd_lcm I d hodd)
  have hdQ : ∀ i ∈ I, d i ∣ ∏ j ∈ range n, q j ^ e' j := fun i hi => hQ ▸ Finset.dvd_lcm hi
  by_contra hne
  push Not at hne
  obtain ⟨hN, hσ⟩ := covering_profile hq hqodd hmono (hQ ▸ hX) I d r hd1 hdQ hdinj hne
  obtain ⟨k, e, hnk, hle, hcert⟩ := hdom n e' he1 hN hσ
  obtain ⟨hp, hpodd, hpmono, hdvd⟩ := freshP_facts hq hqodd hmono hnk hle
  have hdQ' : ∀ i ∈ I, d i ∣ ∏ j ∈ range k, freshP q n j ^ e j :=
    fun i hi => (hdQ i hi).trans hdvd
  obtain ⟨x, hx⟩ : ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
    rcases hcert with ⟨c, hc, hV⟩ | ⟨c, c0, hc, hc0, hV⟩
    · exact tree_profile_no_covering (freshP q n) e c k (fun i _ => hp i) (fun i _ => hpodd i)
        (fun i j hij _ => hpmono i j hij) hc hV I d r hd1 hdQ' hdinj
    · exact cond_profile_no_covering (freshP q n) e c k (fun i _ => hp i) (fun i _ => hpodd i)
        (fun i j hij _ => hpmono i j hij) hc c0 hc0 hV I d r hd1 hdQ' hdinj
  obtain ⟨i, hi, hxi⟩ := hne x
  exact hx i hi hxi

end OddCoveringDominate
