import Proofs.OddCoveringMonotone

/-!
# Odd coverings, Lemma B′: the Conclusion over the stages (`P(covered) ≤ V`)

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraphs **Stage bound**, **Comparison** and **Conclusion** (reviewed
2026-12-01, two independent reviewers). Issue #264 (part of #193).

Notes, **Stage bound**: "So P(stage p covers at level l) ≤ M_p(l)·E(N_l − c_{p,l})_+."

Notes, **Conclusion**: "P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+. So V < 1 means no
covering of ℤ/L."

## The model

As in `OddCoveringMultiStage`: stage `k` is the `k`-th prime of `L`, `x` is drawn one stage at a
time by the kernels `κ k y` (probabilities), and the prefix measure is `meas κ`. A class `i` of the
family `I` has a level vector `v i` (the exponents of the primes in its modulus `d`), stage sets
`S i k` (its residue class mod `q^{v i k}`), and a top stage `top i`, the largest prime of `d`:
`v i (top i) ≥ 1`, and above it `v i k = 0` (so `S i k` is everything there; the proof does not
need this).

- "Distinct moduli" is: two classes of `I` with the same level vector are the same class.
- The conditional mass hypothesis of the Comparison is assumed below each class's top stage
  (`OddCoveringStage.class_mass_le` and `OddCoveringCond.cond_mass_le` give it for the tree and
  cond stages).
- The **Stage bound conditional on the prefix** is assumed as `hstage`: at stage `k` and level
  `l`, given the prefix `y`, the probability that `x_k` lies in a class of top stage `k` and
  level `l` that is active at `y` is `≤ M k l · (N_l(y) − c k l)_+`, with `N_l(y)` the number of
  those active classes (`OddCoveringStage.stage_bound` gives it for a tree stage; a cond first
  stage covers nothing, since its measure lives on the complement of the pure classes).

## Results

- `conclusion`: `P(covered) ≤ Vsum M J c n`, the notes' `V` (`OddCoveringMonotone.Vsum`). The
  proof takes the expectation of the stage bound over the prefix and applies
  `OddCoveringMultiStage.multi_stage` with `r = 1` (distinct moduli) to each stage and level.
- `no_covering`: if `V < 1`, some point is in no class of the family.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
the arithmetic of the profile reduction (`OddCoveringProfile`, PR #276), the tree Measure and
conditional Stage bound (`OddCoveringStage`, PR #278), the cond first stage (`OddCoveringCond`,
PR #280), the convex-`f` corollary (`OddCoveringConvex`, PR #282), the monotonicity steps
(`OddCoveringMonotone`, PR #283), and here the Conclusion over the stages, from the conditional
stage bound and the class-mass hypothesis.

Left, in order:
1. **Instantiation** on `ℤ/L`: stage `k` is `x mod q_k^{e_k}` (CRT `ℤ/L ≅ ∏_k ℤ/q_k^{e_k}`),
   written by its base-`q_k` digits (a nested `Pre`); the stage kernel is the tree kernel
   `OddCoveringStage.treeK` (or the cond measure at the first prime), with the zeroed children
   chosen "active ones first" from the family; derive `hmass` from `class_mass_le` /
   `cond_mass_le` and `hstage` from `stage_bound`, and conclude with `no_covering`: `V < 1` ⇒ no
   covering of `ℤ` by classes with distinct moduli `d | L`, `d > 1`.
2. The final assembly of the profile reduction (see `OddCoveringMonotone`): `V(Q) ≤ V_formal(e)`
   by `Vsum_mono`, `Mval_anti`, `condM_anti`, combined with `OddCoveringProfile.profile_reduction`.
-/

namespace OddCoveringConclusion

open Finset OddCoveringMultiStage OddCoveringMonotone

variable {X : ℕ → Type} [∀ k, Fintype (X k)] [∀ k, DecidableEq (X k)]

omit [∀ k, Fintype (X k)] in
lemma memb_succ (n : ℕ) (y : Pre X n) (x : X n) (S : ∀ k, Finset (X k)) :
    memb (n + 1) ((y, x) : Pre X n × X n) S = true ↔ memb n y S = true ∧ x ∈ S n := by
  simp [memb]

/-- The prefix measure is a probability when every kernel is. -/
lemma sum_meas_one (κ : ∀ k, Pre X k → X k → ℝ) (hκ1 : ∀ k y, ∑ x, κ k y x = 1) :
    ∀ n, ∑ z : Pre X n, meas κ n z = 1
  | 0 => by
    change ∑ _z : Unit, (1 : ℝ) = 1
    simp
  | n + 1 => by
    rw [sum_pre_succ]
    change ∑ y : Pre X n, ∑ x : X n, meas κ n y * κ n y x = 1
    simp_rw [← mul_sum, hκ1, mul_one]
    exact sum_meas_one κ hκ1 n

/-- **Conclusion (Lemma B′).** Notes: "P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+."

The probability, under the prefix measure over the first `n` stages, that `x` lies in some class
of the family whose top stage is below `n`, is at most `Vsum M J c n`. The model and the
hypotheses are described in the module docstring. -/
theorem conclusion {ι : Type*} [DecidableEq ι]
    (κ : ∀ k, Pre X k → X k → ℝ) (hκ : ∀ k y x, 0 ≤ κ k y x) (hκ1 : ∀ k y, ∑ x, κ k y x = 1)
    (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) (hMJ : ∀ k, M k (J k + 1) = 0)
    (c : ℕ → ℕ → ℝ) (hc : ∀ k l, 0 ≤ c k l)
    (I : Finset ι) (v : ι → ℕ → ℕ) (S : ι → ∀ k, Finset (X k)) (top : ι → ℕ)
    (htop : ∀ i ∈ I, 1 ≤ v i (top i))
    (hvJ : ∀ i ∈ I, ∀ k ≤ top i, v i k ≤ J k)
    (hv0 : ∀ i ∈ I, ∀ k, top i < k → v i k = 0)
    (hinj : ∀ i ∈ I, ∀ i' ∈ I, (∀ k, v i k = v i' k) → i = i')
    (hmass : ∀ i ∈ I, ∀ k < top i, ∀ y : Pre X k, ∑ x ∈ S i k, κ k y x ≤ M k (v i k))
    (hstage : ∀ k l (y : Pre X k), 1 ≤ l → l ≤ J k →
      ∑ x, κ k y x *
          (if ∃ i ∈ I, top i = k ∧ v i k = l ∧ memb k y (S i) = true ∧ x ∈ S i k then 1 else 0) ≤
        M k l * max ((((I.filter fun i => top i = k ∧ v i k = l).filter
          fun i => memb k y (S i) = true).card : ℝ) - c k l) 0) :
    ∀ n, ∑ z : Pre X n, meas κ n z *
        (if ∃ i ∈ I, top i < n ∧ memb n z (S i) = true then 1 else 0) ≤ Vsum M J c n := by
  intro n
  induction n with
  | zero => simp [Vsum]
  | succ n ih =>
    -- the indicator of "covered by a class of top stage `n` and level `l`"
    set B : ℕ → Pre X n → X n → ℝ := fun l y x =>
      if ∃ i ∈ I, top i = n ∧ v i n = l ∧ memb n y (S i) = true ∧ x ∈ S i n then 1 else 0
      with hB
    set A : Pre X n → ℝ := fun y =>
      if ∃ i ∈ I, top i < n ∧ memb n y (S i) = true then 1 else 0 with hA
    have hB0 : ∀ l y x, 0 ≤ B l y x := fun l y x => by
      simp only [hB]; split_ifs <;> norm_num
    have hA0 : ∀ y, 0 ≤ A y := fun y => by
      simp only [hA]; split_ifs <;> norm_num
    -- covered at `n + 1` ⇒ covered by a class below `n`, or by one of top stage `n`
    have hcov : ∀ (y : Pre X n) (x : X n),
        (if ∃ i ∈ I, top i < n + 1 ∧ memb (n + 1) ((y, x) : Pre X n × X n) (S i) = true
          then (1 : ℝ) else 0) ≤ A y + ∑ l ∈ Icc 1 (J n), B l y x := by
      intro y x
      split_ifs with h
      · obtain ⟨i, hi, hlt, hm⟩ := h
        rw [memb_succ] at hm
        rcases Nat.lt_succ_iff_lt_or_eq.1 hlt with hlt | heq
        · have : A y = 1 := by
            simp only [hA, ite_eq_left_iff]
            exact fun h => absurd ⟨i, hi, hlt, hm.1⟩ h
          rw [this]
          linarith [sum_nonneg fun l (_ : l ∈ Icc 1 (J n)) => hB0 l y x]
        · have hmem : v i n ∈ Icc 1 (J n) :=
            mem_Icc.2 ⟨heq ▸ htop i hi, hvJ i hi n heq.ge⟩
          have h1 : B (v i n) y x = 1 := by
            simp only [hB, ite_eq_left_iff]
            exact fun h => absurd ⟨i, hi, heq, rfl, hm.1, hm.2⟩ h
          have := single_le_sum (fun l _ => hB0 l y x) hmem
          rw [h1] at this
          linarith [hA0 y]
      · exact add_nonneg (hA0 y) (sum_nonneg fun l _ => hB0 l y x)
    -- the expectation of the stage bound over the prefix, then `multi_stage` with `r = 1`
    have hlev : ∀ l ∈ Icc 1 (J n),
        ∑ y : Pre X n, meas κ n y * ∑ x, κ n y x * B l y x ≤ M n l * rhs M J n 1 (c n l) := by
      intro l hl
      obtain ⟨hl1, hlJ⟩ := mem_Icc.1 hl
      set G := I.filter fun i => top i = n ∧ v i n = l with hG
      have hM0 : 0 ≤ M n l := M_nonneg (hManti n) (hMJ n) (hlJ.trans (Nat.le_succ _))
      have hms := multi_stage κ hκ M J hManti hMJ v S (c n l) (hc n l) n G 1
        (fun i hi k hk => by
          obtain ⟨hiI, htop', _⟩ := mem_filter.1 hi
          exact hvJ i hiI k (htop' ▸ hk.le))
        (fun i hi k hk y => by
          obtain ⟨hiI, htop', _⟩ := mem_filter.1 hi
          exact hmass i hiI k (htop' ▸ hk) y)
        (fun w => by
          have : ((G.filter fun i => ∀ k < n, v i k = w k).card) ≤ 1 := by
            refine card_le_one.2 fun a ha b hb => ?_
            obtain ⟨haG, haw⟩ := mem_filter.1 ha
            obtain ⟨hbG, hbw⟩ := mem_filter.1 hb
            obtain ⟨haI, hat, hal⟩ := mem_filter.1 haG
            obtain ⟨hbI, hbt, hbl⟩ := mem_filter.1 hbG
            refine hinj a haI b hbI fun k => ?_
            rcases lt_trichotomy k n with hk | hk | hk
            · rw [haw k hk, hbw k hk]
            · rw [hk, hal, hbl]
            · rw [hv0 a haI k (hat ▸ hk), hv0 b hbI k (hbt ▸ hk)]
          exact_mod_cast this)
      calc ∑ y : Pre X n, meas κ n y * ∑ x, κ n y x * B l y x
          ≤ ∑ y : Pre X n, meas κ n y *
              (M n l * max (((G.filter fun i => memb n y (S i) = true).card : ℝ) - c n l) 0) :=
            sum_le_sum fun y _ =>
              mul_le_mul_of_nonneg_left (hstage n l y hl1 hlJ) (meas_nonneg κ hκ n y)
        _ = M n l * ∑ y : Pre X n, meas κ n y *
              max (((G.filter fun i => memb n y (S i) = true).card : ℝ) - c n l) 0 := by
            rw [mul_sum]
            exact sum_congr rfl fun y _ => by ring
        _ ≤ M n l * rhs M J n 1 (c n l) := mul_le_mul_of_nonneg_left hms hM0
    rw [sum_pre_succ]
    change ∑ y : Pre X n, ∑ x : X n, meas κ n y * κ n y x *
      (if ∃ i ∈ I, top i < n + 1 ∧ memb (n + 1) ((y, x) : Pre X n × X n) (S i) = true
        then (1 : ℝ) else 0) ≤ _
    calc ∑ y : Pre X n, ∑ x : X n, meas κ n y * κ n y x *
          (if ∃ i ∈ I, top i < n + 1 ∧ memb (n + 1) ((y, x) : Pre X n × X n) (S i) = true
            then (1 : ℝ) else 0)
        ≤ ∑ y : Pre X n, ∑ x : X n, meas κ n y * κ n y x * (A y + ∑ l ∈ Icc 1 (J n), B l y x) :=
          sum_le_sum fun y _ => sum_le_sum fun x _ =>
            mul_le_mul_of_nonneg_left (hcov y x)
              (mul_nonneg (meas_nonneg κ hκ n y) (hκ n y x))
      _ = ∑ y : Pre X n, meas κ n y * A y +
            ∑ l ∈ Icc 1 (J n), ∑ y : Pre X n, meas κ n y * ∑ x, κ n y x * B l y x := by
          rw [sum_comm (s := Icc 1 (J n)), ← sum_add_distrib]
          refine sum_congr rfl fun y _ => ?_
          have h1 : ∑ x : X n, meas κ n y * κ n y x * A y = meas κ n y * A y := by
            rw [← sum_mul, ← mul_sum, hκ1, mul_one]
          have h2 : ∑ l ∈ Icc 1 (J n), meas κ n y * ∑ x, κ n y x * B l y x =
              ∑ x, ∑ l ∈ Icc 1 (J n), meas κ n y * κ n y x * B l y x := by
            rw [sum_comm]
            refine sum_congr rfl fun l _ => ?_
            rw [mul_sum]
            exact sum_congr rfl fun x _ => by ring
          rw [← h1, h2, ← sum_add_distrib]
          refine sum_congr rfl fun x _ => ?_
          rw [mul_add, mul_sum]
      _ ≤ Vsum M J c n + ∑ l ∈ Icc 1 (J n), M n l * rhs M J n 1 (c n l) :=
          add_le_add ih (sum_le_sum hlev)
      _ = Vsum M J c (n + 1) := by
          simp only [Vsum, sum_range_succ]

/-- **Conclusion: `V < 1` means no covering.** Notes: "So V < 1 means no covering of ℤ/L." Under
the hypotheses of `conclusion`, if `Vsum M J c n < 1`, some point `z` (a prefix over all `n`
stages) lies in no class of the family whose top stage is below `n`. -/
theorem no_covering {ι : Type*} [DecidableEq ι]
    (κ : ∀ k, Pre X k → X k → ℝ) (hκ : ∀ k y x, 0 ≤ κ k y x) (hκ1 : ∀ k y, ∑ x, κ k y x = 1)
    (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) (hMJ : ∀ k, M k (J k + 1) = 0)
    (c : ℕ → ℕ → ℝ) (hc : ∀ k l, 0 ≤ c k l)
    (I : Finset ι) (v : ι → ℕ → ℕ) (S : ι → ∀ k, Finset (X k)) (top : ι → ℕ)
    (htop : ∀ i ∈ I, 1 ≤ v i (top i))
    (hvJ : ∀ i ∈ I, ∀ k ≤ top i, v i k ≤ J k)
    (hv0 : ∀ i ∈ I, ∀ k, top i < k → v i k = 0)
    (hinj : ∀ i ∈ I, ∀ i' ∈ I, (∀ k, v i k = v i' k) → i = i')
    (hmass : ∀ i ∈ I, ∀ k < top i, ∀ y : Pre X k, ∑ x ∈ S i k, κ k y x ≤ M k (v i k))
    (hstage : ∀ k l (y : Pre X k), 1 ≤ l → l ≤ J k →
      ∑ x, κ k y x *
          (if ∃ i ∈ I, top i = k ∧ v i k = l ∧ memb k y (S i) = true ∧ x ∈ S i k then 1 else 0) ≤
        M k l * max ((((I.filter fun i => top i = k ∧ v i k = l).filter
          fun i => memb k y (S i) = true).card : ℝ) - c k l) 0)
    (n : ℕ) (hV : Vsum M J c n < 1) :
    ∃ z : Pre X n, ∀ i ∈ I, top i < n → memb n z (S i) = false := by
  by_contra hcon
  push Not at hcon
  have hall : ∀ z : Pre X n, ∃ i ∈ I, top i < n ∧ memb n z (S i) = true := by
    intro z
    obtain ⟨i, hi, hlt, hm⟩ := hcon z
    exact ⟨i, hi, hlt, by simpa using hm⟩
  have h := conclusion κ hκ hκ1 M J hManti hMJ c hc I v S top htop hvJ hv0 hinj hmass
    hstage n
  simp only [hall, ite_true, mul_one] at h
  rw [sum_meas_one κ hκ1 n] at h
  linarith

end OddCoveringConclusion
