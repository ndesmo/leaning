import Proofs.OddCoveringMultiStage

/-!
# Odd coverings, Lemma B′: the multi-stage comparison for every convex nondecreasing `f`

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Comparison** (reviewed 2026-12-01, two independent
reviewers). Issue #264 (part of #193).

Notes: "**Comparison.** Let f be convex and nondecreasing. Let m range over all m | L_{<p},
including m = 1 (hence D ≥ 1), and allow at most r classes per modulus, possibly coinciding …
The hypothesis is stated for any prefix measure whose conditional stage masses satisfy the M_q
bounds. Then E f(N) ≤ E f(r·D), where D = ∏_{q<p}(1 + T_q), the T_q are independent, and
P(T_q ≥ j) = M_q(j)."

The stop-loss case `f(z) = (z − c)_+` is `OddCoveringMultiStage.multi_stage`; the model (prefixes,
kernels `κ`, level vectors `v`, stage sets `S`, bounds `M`, `J`) is described there. Here the
general `f` follows: on `ℕ`, a convex nondecreasing `f` agrees on `[0, K]` with
`f_K(z) = f(0) + Σ_{c<K} w_c (z − c)_+`, `w_c ≥ 0`, and `f_K ≤ f` everywhere on `ℕ`. The constant
term `f(0)` needs the normalisation: the prefix measure is a probability (each stage kernel
`κ k y` sums to `1`) and so is the law of each `T_k` (`M k 0 = 1`).

## Results

- `rhsF g M J n r` is `E g(r·D)` with `D = ∏_{k<n}(1 + T_k)`, `T_k` independent with
  `P(T_k = t) = M k t − M k (t+1)` for `t ≤ J k`, as an iterated expectation;
  `rhs_eq_rhsF`: it extends `OddCoveringMultiStage.rhs` (the case `g(z) = (z − c)_+`).
- `convex_comparison`: `E f(N) ≤ E f(r·D)` for `f : ℕ → ℝ` nondecreasing and convex
  (`f(z+1) − f(z)` nondecreasing).
- `convex_comparison_real`: the same for `f : ℝ → ℝ` convex and nondecreasing on `[0, ∞)`, the
  notes' statement.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
the arithmetic of the profile reduction (`OddCoveringProfile`, PR #276), the tree **Measure** and
the conditional **Stage bound** (`OddCoveringStage`, PR #278), the **cond** first stage
(`OddCoveringCond`, PR #280), and here the Comparison for every convex nondecreasing `f`.

Left, in order (each a later unit):
1. **Conclusion**: assemble the stages over the primes of `L` (CRT: `ℤ/L ≅ ∏_q ℤ/q^{e_q}`, digit
   expansion), take the expectation of `OddCoveringStage.stage_bound` over the prefix, apply
   `multi_stage` with the truncated `M` (the truncation note in `OddCoveringMultiStage`), and get
   `P(covered) ≤ V`, so `V < 1` ⇒ no covering of `ℤ/L`.
2. **Profile reduction**, monotonicity half: `V(Q) ≤ V_formal(e)` (see `OddCoveringProfile`).
-/

set_option linter.unusedSectionVars false

namespace OddCoveringConvex

open Finset OddCoveringMultiStage

variable {X : ℕ → Type} [∀ k, Fintype (X k)] [∀ k, DecidableEq (X k)]

/-- `E g(r·D)` with `D = ∏_{k<n} (1 + T_k)`, `T_k` independent with
`P(T_k = t) = M k t − M k (t+1)` for `t ≤ J k`, as an iterated expectation. -/
def rhsF (g : ℕ → ℝ) (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) : ℕ → ℕ → ℝ
  | 0, r => g r
  | n + 1, r => ∑ t ∈ range (J n + 1), (M n t - M n (t + 1)) * rhsF g M J n (r * (t + 1))

/-- `rhsF` extends the stop-loss right side `OddCoveringMultiStage.rhs`. -/
theorem rhs_eq_rhsF (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) (c : ℝ) :
    ∀ (n r : ℕ), rhs M J n (r : ℝ) c = rhsF (fun z => max ((z : ℝ) - c) 0) M J n r
  | 0, _ => rfl
  | n + 1, r => by
    simp only [rhs, rhsF]
    refine sum_congr rfl fun t _ => ?_
    rw [← rhs_eq_rhsF M J c n (r * (t + 1))]
    push_cast
    rfl

lemma rhsF_add (g h : ℕ → ℝ) (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) :
    ∀ n r, rhsF (fun z => g z + h z) M J n r = rhsF g M J n r + rhsF h M J n r
  | 0, _ => rfl
  | n + 1, r => by
    simp only [rhsF, rhsF_add g h M J n, mul_add, sum_add_distrib]

lemma rhsF_smul (a : ℝ) (g : ℕ → ℝ) (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) :
    ∀ n r, rhsF (fun z => a * g z) M J n r = a * rhsF g M J n r
  | 0, _ => rfl
  | n + 1, r => by
    simp only [rhsF, rhsF_smul a g M J n, mul_sum]
    exact sum_congr rfl fun _ _ => by ring

lemma rhsF_sum {α : Type*} (s : Finset α) (F : α → ℕ → ℝ) (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) :
    ∀ n r, rhsF (fun z => ∑ a ∈ s, F a z) M J n r = ∑ a ∈ s, rhsF (F a) M J n r
  | 0, _ => rfl
  | n + 1, r => by
    simp only [rhsF, rhsF_sum s F M J n, mul_sum]
    exact sum_comm

lemma rhsF_const (a : ℝ) (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hsum : ∀ k, ∑ t ∈ range (J k + 1), (M k t - M k (t + 1)) = 1) :
    ∀ n r, rhsF (fun _ => a) M J n r = a
  | 0, _ => rfl
  | n + 1, r => by
    simp only [rhsF, rhsF_const a M J hsum n, ← sum_mul, hsum, one_mul]

lemma rhsF_mono (g h : ℕ → ℝ) (hgh : ∀ z, g z ≤ h z) (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) :
    ∀ n r, rhsF g M J n r ≤ rhsF h M J n r
  | 0, r => hgh r
  | n + 1, _ =>
    sum_le_sum fun t _ => mul_le_mul_of_nonneg_left (rhsF_mono g h hgh M J hManti n _)
      (sub_nonneg.2 (hManti n t))

/-- The prefix measure is a probability when every stage kernel is. -/
lemma meas_sum_one (κ : ∀ k, Pre X k → X k → ℝ) (hκ1 : ∀ k y, ∑ x, κ k y x = 1) :
    ∀ n, ∑ y : Pre X n, meas κ n y = 1
  | 0 => by
    rw [Fintype.sum_eq_single (show Pre X 0 from ()) (fun y hy => (hy rfl).elim)]
    rfl
  | n + 1 => by
    rw [sum_pre_succ]
    calc ∑ y : Pre X n, ∑ x : X n, meas κ (n + 1) (y, x)
        = ∑ y : Pre X n, meas κ n y * ∑ x, κ n y x := by
          refine sum_congr rfl fun y _ => ?_
          rw [mul_sum]
          rfl
      _ = 1 := by simp only [hκ1, mul_one]; exact meas_sum_one κ hκ1 n

/-- The weights of the stop-loss expansion of `f` on `ℕ`: `w_0 = f(1) − f(0)`,
`w_{c+1} = (f(c+2) − f(c+1)) − (f(c+1) − f(c))`. -/
def wt (f : ℕ → ℝ) : ℕ → ℝ
  | 0 => f 1 - f 0
  | c + 1 => (f (c + 2) - f (c + 1)) - (f (c + 1) - f c)

lemma sum_wt (f : ℕ → ℝ) : ∀ m, ∑ c ∈ range (m + 1), wt f c = f (m + 1) - f m
  | 0 => by simp [wt]
  | m + 1 => by
    rw [sum_range_succ, sum_wt f m]
    simp only [wt]
    ring

/-- The stop-loss expansion of `f`, truncated at `K`. -/
def fK (f : ℕ → ℝ) (K : ℕ) (z : ℕ) : ℝ :=
  f 0 + ∑ c ∈ range K, wt f c * max ((z : ℝ) - c) 0

lemma stop_step (z c : ℕ) :
    max (((z + 1 : ℕ) : ℝ) - c) 0 - max ((z : ℝ) - c) 0 = if c ≤ z then 1 else 0 := by
  have hc : ((c : ℝ) ≤ z) ↔ c ≤ z := Nat.cast_le
  push_cast
  split_ifs with h
  · have h' : (c : ℝ) ≤ z := hc.2 h
    rw [max_eq_left (by linarith), max_eq_left (by linarith)]
    ring
  · have h' : (z : ℝ) + 1 ≤ c := by exact_mod_cast Nat.lt_of_not_le h
    rw [max_eq_right (by linarith), max_eq_right (by linarith)]
    ring

lemma fK_step (f : ℕ → ℝ) (K : ℕ) (hK : 1 ≤ K) (z : ℕ) :
    fK f K (z + 1) - fK f K z = f (min (K - 1) z + 1) - f (min (K - 1) z) := by
  have h1 : fK f K (z + 1) - fK f K z =
      ∑ c ∈ range K, wt f c * (max (((z + 1 : ℕ) : ℝ) - c) 0 - max ((z : ℝ) - c) 0) := by
    simp only [fK, mul_sub, sum_sub_distrib]
    ring
  rw [h1, ← sum_wt f (min (K - 1) z)]
  simp only [stop_step, mul_ite, mul_one, mul_zero]
  rw [← sum_filter]
  congr 1
  ext c
  simp only [mem_filter, mem_range]
  omega

lemma fK_zero (f : ℕ → ℝ) (K : ℕ) : fK f K 0 = f 0 := by
  simp only [fK, Nat.cast_zero, zero_sub]
  rw [sum_eq_zero fun c _ => by
    rw [max_eq_right (by simp only [neg_nonpos]; exact Nat.cast_nonneg c), mul_zero]]
  ring

lemma fK_le (f : ℕ → ℝ) (hconv : ∀ z, f (z + 1) - f z ≤ f (z + 2) - f (z + 1))
    (K : ℕ) (hK : 1 ≤ K) : ∀ z, fK f K z ≤ f z
  | 0 => (fK_zero f K).le
  | z + 1 => by
    have hmonoD : Monotone fun z => f (z + 1) - f z :=
      monotone_nat_of_le_succ fun z => hconv z
    have hs := fK_step f K hK z
    have hd : f (min (K - 1) z + 1) - f (min (K - 1) z) ≤ f (z + 1) - f z :=
      hmonoD (min_le_right _ _)
    have := fK_le f hconv K hK z
    linarith

lemma fK_eq (f : ℕ → ℝ) (K : ℕ) (hK : 1 ≤ K) : ∀ z, z ≤ K → fK f K z = f z
  | 0, _ => fK_zero f K
  | z + 1, hz => by
    have hs := fK_step f K hK z
    rw [min_eq_right (by omega)] at hs
    have := fK_eq f K hK z (by omega)
    linarith

lemma wt_nonneg (f : ℕ → ℝ) (hmono : ∀ z, f z ≤ f (z + 1))
    (hconv : ∀ z, f (z + 1) - f z ≤ f (z + 2) - f (z + 1)) : ∀ c, 0 ≤ wt f c
  | 0 => by simp only [wt]; linarith [hmono 0]
  | c + 1 => by simp only [wt]; linarith [hconv c]

/-- **Multi-stage comparison (Lemma B′, Comparison), for every convex nondecreasing `f` on `ℕ`.**

Notes (`search/odd-covering/floor/SUMMARY.md`, Comparison): "Let f be convex and nondecreasing.
… allow at most r classes per modulus, possibly coinciding … The hypothesis is stated for any
prefix measure whose conditional stage masses satisfy the M_q bounds. Then E f(N) ≤ E f(r·D),
where D = ∏_{q<p}(1 + T_q), the T_q are independent, and P(T_q ≥ j) = M_q(j)."

The model is that of `OddCoveringMultiStage.multi_stage`, with the normalisation that makes both
expectations expectations of probability laws: each stage kernel `κ k y` sums to `1` and
`M k 0 = 1`. Here `f : ℕ → ℝ` is nondecreasing and convex (`f(z+1) − f(z)` nondecreasing). -/
theorem convex_comparison {ι : Type*} [DecidableEq ι]
    (κ : ∀ k, Pre X k → X k → ℝ) (hκ : ∀ k y x, 0 ≤ κ k y x) (hκ1 : ∀ k y, ∑ x, κ k y x = 1)
    (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) (hMJ : ∀ k, M k (J k + 1) = 0) (hM0 : ∀ k, M k 0 = 1)
    (v : ι → ℕ → ℕ) (S : ι → ∀ k, Finset (X k))
    (f : ℕ → ℝ) (hmono : ∀ z, f z ≤ f (z + 1))
    (hconv : ∀ z, f (z + 1) - f z ≤ f (z + 2) - f (z + 1))
    (n : ℕ) (I : Finset ι) (r : ℕ)
    (hlev : ∀ i ∈ I, ∀ k < n, v i k ≤ J k)
    (hmass : ∀ i ∈ I, ∀ k < n, ∀ y : Pre X k, ∑ x ∈ S i k, κ k y x ≤ M k (v i k))
    (hr : ∀ w : ℕ → ℕ, ((I.filter fun i => ∀ k < n, v i k = w k).card : ℝ) ≤ r) :
    ∑ y : Pre X n, meas κ n y * f (I.filter fun i => memb n y (S i)).card ≤ rhsF f M J n r := by
  set K := I.card + 1 with hKdef
  have hK : 1 ≤ K := by omega
  have hsum : ∀ k, ∑ t ∈ range (J k + 1), (M k t - M k (t + 1)) = 1 := fun k => by
    rw [sum_range_sub', hM0, hMJ, sub_zero]
  -- the left side only sees `f` on `[0, |I|]`, where `f = f_K`
  have e1 : ∑ y : Pre X n, meas κ n y * f (I.filter fun i => memb n y (S i)).card =
      f 0 * ∑ y : Pre X n, meas κ n y + ∑ c ∈ range K, wt f c * ∑ y : Pre X n, meas κ n y *
        max (((I.filter fun i => memb n y (S i)).card : ℝ) - c) 0 := by
    have hN : ∀ y : Pre X n, f (I.filter fun i => memb n y (S i)).card =
        fK f K (I.filter fun i => memb n y (S i)).card := fun y =>
      (fK_eq f K hK _ (by have := card_filter_le I (fun i => memb n y (S i)); omega)).symm
    simp only [hN, fK, mul_add, sum_add_distrib, mul_sum]
    congr 1
    · exact sum_congr rfl fun y _ => by ring
    · rw [sum_comm]
      exact sum_congr rfl fun c _ => sum_congr rfl fun y _ => by ring
  -- each stop-loss term is `multi_stage`
  have hstop : ∀ c ∈ range K, ∑ y : Pre X n, meas κ n y *
      max (((I.filter fun i => memb n y (S i)).card : ℝ) - c) 0 ≤
        rhsF (fun z => max ((z : ℝ) - c) 0) M J n r := fun c _ => by
    rw [← rhs_eq_rhsF]
    exact multi_stage κ hκ M J hManti hMJ v S c (Nat.cast_nonneg c) n I r hlev hmass hr
  -- the right side is linear in `f`
  have e2 : rhsF (fK f K) M J n r =
      f 0 + ∑ c ∈ range K, wt f c * rhsF (fun z => max ((z : ℝ) - c) 0) M J n r := by
    have := rhsF_add (fun _ => f 0) (fun z => ∑ c ∈ range K, wt f c * max ((z : ℝ) - c) 0) M J n r
    rw [rhsF_const _ M J hsum, rhsF_sum] at this
    simp only [rhsF_smul] at this
    exact this
  rw [e1, meas_sum_one κ hκ1 n, mul_one]
  calc f 0 + ∑ c ∈ range K, wt f c * ∑ y : Pre X n, meas κ n y *
        max (((I.filter fun i => memb n y (S i)).card : ℝ) - c) 0
      ≤ f 0 + ∑ c ∈ range K, wt f c * rhsF (fun z => max ((z : ℝ) - c) 0) M J n r :=
        add_le_add le_rfl (sum_le_sum fun c hc =>
          mul_le_mul_of_nonneg_left (hstop c hc) (wt_nonneg f hmono hconv c))
    _ = rhsF (fK f K) M J n r := e2.symm
    _ ≤ rhsF f M J n r := rhsF_mono _ _ (fK_le f hconv K hK) M J hManti n r

/-- **Multi-stage comparison (Lemma B′, Comparison), as stated in the notes**: for every
`f : ℝ → ℝ` convex and nondecreasing on `[0, ∞)`, `E f(N) ≤ E f(r·D)`.

Notes (`search/odd-covering/floor/SUMMARY.md`, Comparison): "Let f be convex and nondecreasing.
… Then E f(N) ≤ E f(r·D), where D = ∏_{q<p}(1 + T_q), the T_q are independent, and
P(T_q ≥ j) = M_q(j)." Hypotheses as in `convex_comparison`; `N` and `r·D` take values in `ℕ`. -/
theorem convex_comparison_real {ι : Type*} [DecidableEq ι]
    (κ : ∀ k, Pre X k → X k → ℝ) (hκ : ∀ k y x, 0 ≤ κ k y x) (hκ1 : ∀ k y, ∑ x, κ k y x = 1)
    (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) (hMJ : ∀ k, M k (J k + 1) = 0) (hM0 : ∀ k, M k 0 = 1)
    (v : ι → ℕ → ℕ) (S : ι → ∀ k, Finset (X k))
    (f : ℝ → ℝ) (hf : ConvexOn ℝ (Set.Ici 0) f) (hfm : MonotoneOn f (Set.Ici 0))
    (n : ℕ) (I : Finset ι) (r : ℕ)
    (hlev : ∀ i ∈ I, ∀ k < n, v i k ≤ J k)
    (hmass : ∀ i ∈ I, ∀ k < n, ∀ y : Pre X k, ∑ x ∈ S i k, κ k y x ≤ M k (v i k))
    (hr : ∀ w : ℕ → ℕ, ((I.filter fun i => ∀ k < n, v i k = w k).card : ℝ) ≤ r) :
    ∑ y : Pre X n, meas κ n y * f ((I.filter fun i => memb n y (S i)).card : ℝ) ≤
      rhsF (fun z => f z) M J n r := by
  have hmono : ∀ z : ℕ, f z ≤ f ((z + 1 : ℕ) : ℝ) := fun z =>
    hfm (Set.mem_Ici.2 (Nat.cast_nonneg z)) (Set.mem_Ici.2 (Nat.cast_nonneg (z + 1)))
      (by push_cast; linarith)
  have hconv : ∀ z : ℕ, f ((z + 1 : ℕ) : ℝ) - f z ≤ f ((z + 2 : ℕ) : ℝ) - f ((z + 1 : ℕ) : ℝ) :=
    fun z => by
      have h := hf.2 (Set.mem_Ici.2 (Nat.cast_nonneg z))
        (Set.mem_Ici.2 (Nat.cast_nonneg (z + 2))) (show (0 : ℝ) ≤ 1 / 2 by norm_num)
        (show (0 : ℝ) ≤ 1 / 2 by norm_num) (by norm_num)
      simp only [smul_eq_mul] at h
      have e : (1 / 2 : ℝ) * (z : ℝ) + 1 / 2 * ((z + 2 : ℕ) : ℝ) = ((z + 1 : ℕ) : ℝ) := by
        push_cast; ring
      rw [e] at h
      linarith
  exact convex_comparison κ hκ hκ1 M J hManti hMJ hM0 v S (fun z : ℕ => f z) hmono hconv
    n I r hlev hmass hr

end OddCoveringConvex
