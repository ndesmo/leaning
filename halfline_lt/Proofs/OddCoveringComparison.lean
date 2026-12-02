import Mathlib

/-!
# Odd coverings, Lemma B′: the one-step comparison (comonotone stop-loss bound)

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Comparison** (reviewed 2026-12-01, two independent
reviewers). Issue #264 (part of #193).

The notes' comparison step: condition on the prefix `y′ = x_{<q}`; the active classes at the last
prime `q` that sit at level `j` are classes mod `q^j` of conditional mass `≤ M_q(j)`; the
comonotone bound in (increasing) convex order then gives, for `f` convex and nondecreasing,
`E[f(N) | y′] ≤ E_T f(Σ_{j≤T} N_j(y′))` with `P(T ≥ j) = M_q(j)`.

Here this step is proved directly, for the stop-loss functions `f(z) = (z − c)_+` (`c ≥ 0`), which
is the only `f` the notes' conclusion `V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+` uses. No convex
order theorem is needed: `one_step` is an elementary proof of the Bernoulli case of the
Meilijson–Nádas / Dhaene et al. comonotone bound. The law of `T` is `P(T = t) = M t − M (t+1)`,
with `M (J+1) = 0` (no level above `J`); this is a probability law when `M` is a nonincreasing
survival function with values in `[0, 1]` (mass `1 − M 0` on "no level"), as in the notes, but
the theorem does not need this.

Results:
- `one_step`: for nonnegative weights `κ` on a finite set `X` (the conditional law of `x_q`
  given `y′`), a finite family `I` of active classes `C i ⊆ X` with levels `lev i ≤ J` and
  `κ(C i) ≤ M (lev i)`, and `c ≥ 0`:
  `Σ_x κ x · (#{i | x ∈ C i} − c)_+ ≤ Σ_{t ≤ J} (M t − M (t+1)) · (#{i | lev i ≤ t} − c)_+`.
  The right side is `E_T (Σ_{j ≤ T} N_j(y′) − c)_+`.

## Progress note (issue #264)

Proved: `one_step` (the conditional comonotone step of **Comparison**).

**Superseded:** the multi-stage induction (item 1 below, stop-loss form) is proved as
`OddCoveringMultiStage.multi_stage` in `Proofs/OddCoveringMultiStage.lean`, whose module docstring
holds the current progress note.

Left, in order (each a later unit):
1. The multi-stage **Comparison** by induction on the last prime: a recursive prefix space
   (stage spaces, kernels with `κ(class at level j) ≤ M_q(j)`), families with at most `r`
   classes per level vector (modulus `m | L_{<p}`, `m = 1` included), and
   `E(N − c)_+ ≤ E(r·D − c)_+`, `D = ∏_{q<p}(1 + T_q)`, using `one_step` and Fubini over `T`.
   Then the corollary for every convex nondecreasing `f` on `ℕ`, to match the notes' statement:
   on `ℕ`, `f(z) = f(0) + Σ_{c ≥ 0} w_c (z − c)_+` with `w_c ≥ 0`. The stop-loss terms follow
   from `one_step`; the constant term `f(0)` needs `Σ κ ≤ 1 = Σ_t P(T = t)`, so this corollary
   needs the normalisation (`M` a nonincreasing survival function, `M 0 = 1`, `κ` a probability).
2. **Measure**: the tree measure with caps `c_{p,l} ≤ p − 1` has class masses `≤ M_p(l)`; the
   `cond` first stage has `M(l) = min(1, p^{−l}/(1 − w))`.
3. **Stage bound**: `P(stage p covers at level l) ≤ M_p(l)·E(N_l − c_{p,l})_+`.
4. **Conclusion**: `P(covered) ≤ V`, so `V < 1` ⇒ no covering of `ℤ/L`.
5. **Profile reduction**: monotonicity of `V` in the primes, `V(Q) ≤ V_formal(e)`,
   `σ(Q)/Q ≤ σ(N_e)/N_e`, and the final implication.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringComparison

open Finset

/-- Per-level arithmetic: if `0 ≤ K ≤ a` and `0 ≤ e ≤ a` then `K − a + e ≤ (e/a)·K`. -/
lemma term_bound {K a e : ℝ} (hK0 : 0 ≤ K) (hKa : K ≤ a) (he0 : 0 ≤ e) (hea : e ≤ a) :
    K - a + e ≤ e / a * K := by
  rcases eq_or_lt_of_le (hK0.trans hKa) with ha | ha
  · have hK : K = 0 := le_antisymm (ha ▸ hKa) hK0
    have he : e = 0 := le_antisymm (ha ▸ hea) he0
    subst hK he
    simp [← ha]
  · rw [div_mul_eq_mul_div, le_div_iff₀ ha]
    nlinarith [mul_nonneg (sub_nonneg.2 hKa) (sub_nonneg.2 hea)]

/-- Pointwise stop-loss bound: with `0 ≤ K t ≤ a t`, `0 ≤ e t ≤ a t` and
`Σ (a t − e t) ≤ c`, `(Σ K t − c)_+ ≤ Σ (e t / a t)·K t`. -/
lemma pointwise (n : ℕ) (K a e : ℕ → ℝ) (c : ℝ)
    (hK0 : ∀ t ∈ range n, 0 ≤ K t) (hKa : ∀ t ∈ range n, K t ≤ a t)
    (he0 : ∀ t ∈ range n, 0 ≤ e t) (hea : ∀ t ∈ range n, e t ≤ a t)
    (hsum : ∑ t ∈ range n, (a t - e t) ≤ c) :
    max (∑ t ∈ range n, K t - c) 0 ≤ ∑ t ∈ range n, e t / a t * K t := by
  apply max_le
  · have h1 : ∑ t ∈ range n, K t - c ≤ ∑ t ∈ range n, (K t - a t + e t) := by
      have : ∑ t ∈ range n, (K t - a t + e t) =
          ∑ t ∈ range n, K t - ∑ t ∈ range n, (a t - e t) := by
        rw [← sum_sub_distrib]; exact sum_congr rfl fun t _ => by ring
      linarith
    exact h1.trans (sum_le_sum fun t ht =>
      term_bound (hK0 t ht) (hKa t ht) (he0 t ht) (hea t ht))
  · exact sum_nonneg fun t ht =>
      mul_nonneg (div_nonneg (he0 t ht) ((he0 t ht).trans (hea t ht))) (hK0 t ht)

/-- Summation by parts used for the law of `T`. -/
lemma abel (M G : ℕ → ℝ) (n : ℕ) :
    ∑ t ∈ range n, (M t - M (t + 1)) * G (t + 1) =
      ∑ t ∈ range n, M t * (G (t + 1) - G t) - M n * G n + M 0 * G 0 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, sum_range_succ, ih]; ring

/-- Telescoping. -/
lemma telescope (F : ℕ → ℝ) (n : ℕ) :
    ∑ t ∈ range n, (F (t + 1) - F t) = F n - F 0 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, ih]; ring

/-- The stop-loss function `z ↦ (z − c)_+` is monotone and 1-Lipschitz from above. -/
lemma sl_step (c z a : ℝ) (ha : 0 ≤ a) :
    0 ≤ max (z + a - c) 0 - max (z - c) 0 ∧ max (z + a - c) 0 - max (z - c) 0 ≤ a := by
  constructor
  · have : max (z - c) 0 ≤ max (z + a - c) 0 := max_le_max (by linarith) le_rfl
    linarith
  · have : max (z + a - c) 0 ≤ max (z - c) 0 + a :=
      max_le (by linarith [le_max_left (z - c) 0]) (by linarith [le_max_right (z - c) 0])
    linarith

/-- **One-step comparison (Lemma B′, Comparison, conditional on the prefix).**

Notes (`search/odd-covering/floor/SUMMARY.md`, Comparison): "Condition on `y′ = x_{<q}`. The
level-`j` classes are classes mod `q^j` of conditional mass `≤ M_q(j)`. The comonotonic upper bound
in convex order … gives Σ indicators `≤_cx Σ 1[U ≤ π′_i]` with `π′_i ≤ M_q(j_i)` … so the bound
holds in increasing convex order. Because `M_q` is nonincreasing,
`Σ 1[U ≤ M_q(j_i)] = Σ_{j≤T} N_j(y′)` with `P(T ≥ j) = M_q(j)`."

Here `κ` is the conditional law of `x_q` (any nonnegative weights), `I` the active classes, `C i`
the set of values of `x_q` in class `i`, `lev i ≤ J` its level, and `κ(C i) ≤ M (lev i)`. With
`M (J+1) = 0`, `P(T = t) = M t − M (t+1)` for `t ≤ J` (a law when `M` is a nonincreasing survival
function, as in the notes; the theorem does not need this), the statement is
`E[(N − c)_+ | y′] ≤ E_T (Σ_{j≤T} N_j(y′) − c)_+` for the stop-loss function with `c ≥ 0`. -/
theorem one_step {X ι : Type*} [Fintype X] [DecidableEq X] [DecidableEq ι]
    (κ : X → ℝ) (hκ : ∀ x, 0 ≤ κ x)
    (I : Finset ι) (C : ι → Finset X) (lev : ι → ℕ) (M : ℕ → ℝ) (J : ℕ)
    (hlev : ∀ i ∈ I, lev i ≤ J) (hmass : ∀ i ∈ I, ∑ x ∈ C i, κ x ≤ M (lev i))
    (hMJ : M (J + 1) = 0) (c : ℝ) (hc : 0 ≤ c) :
    ∑ x, κ x * max (((I.filter fun i => x ∈ C i).card : ℝ) - c) 0 ≤
      ∑ t ∈ range (J + 1),
        (M t - M (t + 1)) * max (((I.filter fun i => lev i ≤ t).card : ℝ) - c) 0 := by
  classical
  -- notation
  set g : ℝ → ℝ := fun z => max (z - c) 0 with hg
  set h : ℕ → ℝ := fun t => ((I.filter fun i => lev i < t).card : ℝ) with hh
  set a : ℕ → ℝ := fun t => ((I.filter fun i => lev i = t).card : ℝ) with ha
  set e : ℕ → ℝ := fun t => g (h (t + 1)) - g (h t) with he
  set K : X → ℕ → ℝ := fun x t =>
    ((I.filter fun i => lev i = t ∧ x ∈ C i).card : ℝ) with hK
  have hh_succ : ∀ t, h (t + 1) = h t + a t := by
    intro t
    simp only [hh, ha]
    rw [← Nat.cast_add, ← card_union_of_disjoint]
    · congr 2; ext i
      simp only [mem_filter, mem_union, Nat.lt_succ_iff]
      rw [← and_or_left, le_iff_lt_or_eq]
    · rw [disjoint_filter]; intro i _ h1 h2; omega
  have hh0 : h 0 = 0 := by simp [hh]
  have hg0 : g 0 = 0 := by simp [hg, hc]
  have ha0 : ∀ t, 0 ≤ a t := fun t => Nat.cast_nonneg _
  have he_bounds : ∀ t, 0 ≤ e t ∧ e t ≤ a t := by
    intro t
    have := sl_step c (h t) (a t) (ha0 t)
    simp only [he, hg, hh_succ t]
    exact this
  -- the count at `x` splits by level
  have hsplit : ∀ x, ((I.filter fun i => x ∈ C i).card : ℝ) = ∑ t ∈ range (J + 1), K x t := by
    intro x
    rw [card_eq_sum_card_fiberwise (f := lev) (t := range (J + 1))]
    · push_cast
      refine sum_congr rfl fun t _ => ?_
      simp only [hK, filter_filter]
      congr 2; ext i; simp [and_comm]
    · intro i hi
      simp only [coe_filter, Set.mem_ofPred_eq] at hi
      simp only [coe_range, Set.mem_Iio]
      exact Nat.lt_succ_of_le (hlev i hi.1)
  have hK0 : ∀ x t, 0 ≤ K x t := fun x t => Nat.cast_nonneg _
  have hKa : ∀ x t, K x t ≤ a t := by
    intro x t
    simp only [hK, ha]
    exact_mod_cast card_le_card (fun i hi => by
      simp only [mem_filter] at hi ⊢; exact ⟨hi.1, hi.2.1⟩)
  have hsum : ∑ t ∈ range (J + 1), (a t - e t) ≤ c := by
    have : ∑ t ∈ range (J + 1), (a t - e t) =
        ∑ t ∈ range (J + 1), ((h (t + 1) - g (h (t + 1))) - (h t - g (h t))) := by
      refine sum_congr rfl fun t _ => ?_
      simp only [he, hh_succ t]; ring
    rw [this, telescope (fun t => h t - g (h t)), hh0, hg0]
    have : h (J + 1) - c ≤ g (h (J + 1)) := le_max_left _ _
    linarith
  -- step 1: pointwise bound, then sum against `κ`
  have step1 : ∑ x, κ x * g ((I.filter fun i => x ∈ C i).card) ≤
      ∑ x, κ x * ∑ t ∈ range (J + 1), e t / a t * K x t := by
    refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hκ x)
    rw [hsplit x]
    exact pointwise (J + 1) (K x) a e c (fun t _ => hK0 x t) (fun t _ => hKa x t)
      (fun t _ => (he_bounds t).1) (fun t _ => (he_bounds t).2) hsum
  -- step 2: exchange sums; the κ-mass at level `t` is at most `a t · M t`
  have hmassK : ∀ t ∈ range (J + 1), ∑ x, κ x * K x t ≤ a t * M t := by
    intro t _
    have : ∀ x, κ x * K x t =
        ∑ i ∈ I.filter (fun i => lev i = t), if x ∈ C i then κ x else 0 := by
      intro x
      simp only [hK, sum_ite, sum_const_zero, add_zero, sum_const, nsmul_eq_mul, filter_filter]
      ring
    simp_rw [this]
    rw [sum_comm]
    calc ∑ i ∈ I.filter (fun i => lev i = t), ∑ x, (if x ∈ C i then κ x else 0)
        = ∑ i ∈ I.filter (fun i => lev i = t), ∑ x ∈ C i, κ x := by
          refine sum_congr rfl fun i _ => ?_
          rw [← sum_filter]; congr 1; ext x; simp
      _ ≤ ∑ i ∈ I.filter (fun i => lev i = t), M t := by
          refine sum_le_sum fun i hi => ?_
          simp only [mem_filter] at hi
          exact hi.2 ▸ hmass i hi.1
      _ = a t * M t := by simp [ha]
  have step2 : ∑ x, κ x * ∑ t ∈ range (J + 1), e t / a t * K x t ≤
      ∑ t ∈ range (J + 1), e t * M t := by
    have : ∑ x, κ x * ∑ t ∈ range (J + 1), e t / a t * K x t =
        ∑ t ∈ range (J + 1), e t / a t * ∑ x, κ x * K x t := by
      simp_rw [mul_sum]; rw [sum_comm]
      exact sum_congr rfl fun t _ => sum_congr rfl fun x _ => by ring
    rw [this]
    refine sum_le_sum fun t ht => ?_
    rcases eq_or_lt_of_le (ha0 t) with h0 | hpos
    · have : e t = 0 := le_antisymm (h0 ▸ (he_bounds t).2) (he_bounds t).1
      simp [this]
    · calc e t / a t * ∑ x, κ x * K x t ≤ e t / a t * (a t * M t) :=
            mul_le_mul_of_nonneg_left (hmassK t ht)
              (div_nonneg (he_bounds t).1 hpos.le)
        _ = e t * M t := by field_simp
  -- step 3: summation by parts gives the law of `T`
  have step3 : ∑ t ∈ range (J + 1), e t * M t =
      ∑ t ∈ range (J + 1), (M t - M (t + 1)) * g (h (t + 1)) := by
    rw [abel M (fun t => g (h t)) (J + 1), hMJ, hh0, hg0]
    simp only [he, zero_mul, mul_zero, sub_zero, add_zero]
    exact sum_congr rfl fun t _ => by ring
  have hrhs : ∀ t, g (h (t + 1)) = max (((I.filter fun i => lev i ≤ t).card : ℝ) - c) 0 := by
    intro t
    simp only [hg, hh]
    congr 3
  calc ∑ x, κ x * max (((I.filter fun i => x ∈ C i).card : ℝ) - c) 0
      = ∑ x, κ x * g ((I.filter fun i => x ∈ C i).card) := rfl
    _ ≤ _ := step1.trans step2
    _ = _ := step3
    _ = _ := sum_congr rfl fun t _ => by rw [hrhs t]

end OddCoveringComparison
