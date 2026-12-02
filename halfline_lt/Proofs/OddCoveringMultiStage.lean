import Proofs.OddCoveringComparison

/-!
# Odd coverings, Lemma B′: the multi-stage comparison (stop-loss form)

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Comparison** (reviewed 2026-12-01, two independent
reviewers). Issue #264 (part of #193). The one-step (conditional) bound is
`OddCoveringComparison.one_step`.

Notes: "Let m range over all m | L_{<p}, including m = 1 (hence D ≥ 1), and allow at most r
classes per modulus, possibly coinciding … The hypothesis is stated for any prefix measure whose
conditional stage masses satisfy the M_q bounds. Then E f(N) ≤ E f(r·D), where
D = ∏_{q<p}(1 + T_q), the T_q are independent, and P(T_q ≥ j) = M_q(j). *Proof*, by induction on
the last prime q. … For fixed T = t, Σ_{j≤t} N_j counts r(t+1) classes per modulus of L_{<q}.
Apply the induction hypothesis."

## The model

- Stages `k = 0, 1, …` are the primes of `L_{<p}` in increasing order; `X k` is the (finite) set of
  values of `x_q` at stage `k`. A prefix of length `n` is an element of `Pre X n`
  (`Pre X 0 = Unit`, `Pre X (n+1) = Pre X n × X n`).
- The prefix measure is given by kernels: `κ k y x ≥ 0` is the conditional mass of `x_q = x` at
  stage `k` given the prefix `y : Pre X k`, and `meas κ n y = ∏_k κ k (y_{<k}) (y_k)`.
- A class `i` has a level vector `v i` (`v i k` is the exponent of the `k`-th prime in its modulus
  `m`; `v i k = 0` for every `k` is `m = 1`) and a set `S i k ⊆ X k` at each stage (its residue
  class mod `q^{v i k}`). It contains the prefix `y` when `y_k ∈ S i k` for every `k < n`.
- The **conditional mass hypothesis** is `Σ_{x ∈ S i k} κ k y x ≤ M k (v i k)` for every prefix
  `y`, and **at most `r` classes per modulus** is: for every level vector `w`, at most `r` classes
  of the family have `v i k = w k` for all `k < n`. Classes may coincide (the family is indexed).
- The levels are bounded, `v i k ≤ J k`, with `M k (J k + 1) = 0`, and `M k` is nonincreasing,
  so `P(T_k = t) = M k t − M k (t+1) ≥ 0` for `t ≤ J k` is the law with `P(T_k ≥ j) = M k j`
  (a probability law when `M k 0 = 1`; the theorem does not need this). Here `J k` is the exponent
  `e_q` of the `k`-th prime `q` in `L_{<p}`, and `M k (J k + 1) = 0` is the notes' implicit
  convention that no class mod `q^j` exists for `j > e_q` (the caps are `c_{q,1..e_q}`), so `T_q`
  lives on `[0, e_q]`. The notes' formula `M_q(l) = ∏_{i≤l} 1/(q − c_{q,i})` never vanishes when
  read literally; it is meant only for `l ≤ e_q`.
- `rhs M J n r c` is `E (r·D − c)_+` with `D = ∏_{k<n} (1 + T_k)`, the `T_k` independent, written
  as the iterated expectation over `T_{n−1}`, then `T_{n−2}`, …:
  `rhs (n+1) r c = Σ_{t ≤ J n} P(T_n = t) · rhs n (r·(t+1)) c`, `rhs 0 r c = (r − c)_+`.

## Results

- `multi_stage`: `E (N − c)_+ ≤ E (r·D − c)_+` for every `c ≥ 0`, where `N(y)` is the number of
  classes of the family containing `y`. This is the notes' Comparison for the stop-loss functions
  `f(z) = (z − c)_+`, which are the only `f` the notes' conclusion
  `V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+` uses.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271) and `multi_stage` (this file).

**Superseded:** Measure and the conditional Stage bound (items 2–3 below, tree form) are proved
in `Proofs/OddCoveringStage.lean`, whose module docstring holds the current progress note.

Left, in order (each a later unit):
1. The corollary of `multi_stage` for every convex nondecreasing `f` on `ℕ`, to match the notes'
   statement word for word: `f(z) = f(0) + Σ_{c ≥ 0} w_c (z − c)_+` with `w_c ≥ 0`; the constant
   term needs the normalisation (`M k 0 = 1`, each `κ k y` a probability). Optionally, the closed
   form of `rhs` as a sum over `t ∈ ∏_k [0, J k]` with weight `∏_k P(T_k = t_k)`.
2. **Measure**: the tree measure with caps `c_{p,l} ≤ p − 1` has class masses `≤ M_p(l)`; the
   `cond` first stage has `M(l) = min(1, p^{−l}/(1 − w))`. Neither formula vanishes at
   `l = e_q + 1`, so to apply `multi_stage` define `M' k l = M k l` for `l ≤ J k` and `0` above
   (truncation `T' = min(T, J)`); `M'` is still nonincreasing, every class level is `≤ J k`, and
   the right side with `M'` is at most the one with `M` because `(r·D − c)_+` is nondecreasing in
   each `T_k`.
3. **Stage bound**: `P(stage p covers at level l) ≤ M_p(l)·E(N_l − c_{p,l})_+`.
4. **Conclusion**: `P(covered) ≤ V`, so `V < 1` ⇒ no covering of `ℤ/L`.
5. **Profile reduction**: monotonicity of `V` in the primes, `V(Q) ≤ V_formal(e)`,
   `σ(Q)/Q ≤ σ(N_e)/N_e`, and the final implication.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringMultiStage

open Finset

variable {X : ℕ → Type} [∀ k, Fintype (X k)] [∀ k, DecidableEq (X k)]

/-- Prefixes of length `n`: `Pre X 0 = Unit`, `Pre X (n+1) = Pre X n × X n`. -/
def Pre (X : ℕ → Type) : ℕ → Type
  | 0 => Unit
  | n + 1 => Pre X n × X n

instance instFintypePre : ∀ n, Fintype (Pre X n)
  | 0 => inferInstanceAs (Fintype Unit)
  | n + 1 => @instFintypeProd (Pre X n) (X n) (instFintypePre n) inferInstance

/-- Membership of a prefix in a class with stage sets `S`: `y_k ∈ S k` for every `k < n`. -/
def memb : ∀ n, Pre X n → (∀ k, Finset (X k)) → Bool
  | 0, _, _ => true
  | n + 1, y, S => memb n (y : Pre X n × X n).1 S && decide ((y : Pre X n × X n).2 ∈ S n)

/-- The prefix measure built from the stage kernels `κ k : Pre X k → X k → ℝ`. -/
def meas (κ : ∀ k, Pre X k → X k → ℝ) : ∀ n, Pre X n → ℝ
  | 0, _ => 1
  | n + 1, y => meas κ n (y : Pre X n × X n).1 * κ n (y : Pre X n × X n).1 (y : Pre X n × X n).2

/-- `E (r·D − c)_+` with `D = ∏_{k<n} (1 + T_k)`, `T_k` independent with
`P(T_k = t) = M k t − M k (t+1)` for `t ≤ J k`, as an iterated expectation. -/
def rhs (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) : ℕ → ℝ → ℝ → ℝ
  | 0, r, c => max (r - c) 0
  | n + 1, r, c => ∑ t ∈ range (J n + 1), (M n t - M n (t + 1)) * rhs M J n (r * (t + 1)) c

lemma sum_pre_succ (n : ℕ) (f : Pre X (n + 1) → ℝ) :
    ∑ y, f y = ∑ y : Pre X n, ∑ x : X n, f (y, x) :=
  Fintype.sum_prod_type f

lemma meas_nonneg (κ : ∀ k, Pre X k → X k → ℝ) (hκ : ∀ k y x, 0 ≤ κ k y x) :
    ∀ n y, 0 ≤ meas κ n y
  | 0, _ => zero_le_one
  | n + 1, y => mul_nonneg (meas_nonneg κ hκ n _) (hκ _ _ _)

/-- **Multi-stage comparison (Lemma B′, Comparison), stop-loss form.**

Notes (`search/odd-covering/floor/SUMMARY.md`, Comparison): "allow at most r classes per modulus,
possibly coinciding … The hypothesis is stated for any prefix measure whose conditional stage
masses satisfy the M_q bounds. Then E f(N) ≤ E f(r·D), where D = ∏_{q<p}(1 + T_q), the T_q are
independent, and P(T_q ≥ j) = M_q(j)."

Here `f(z) = (z − c)_+` with `c ≥ 0`; the model is described in the module docstring. The left
side is `E (N − c)_+` under the prefix measure `meas κ n`, the right side `E (r·D − c)_+`. -/
theorem multi_stage {ι : Type*} [DecidableEq ι]
    (κ : ∀ k, Pre X k → X k → ℝ) (hκ : ∀ k y x, 0 ≤ κ k y x)
    (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) (hMJ : ∀ k, M k (J k + 1) = 0)
    (v : ι → ℕ → ℕ) (S : ι → ∀ k, Finset (X k)) (c : ℝ) (hc : 0 ≤ c) :
    ∀ (n : ℕ) (I : Finset ι) (r : ℝ),
      (∀ i ∈ I, ∀ k < n, v i k ≤ J k) →
      (∀ i ∈ I, ∀ k < n, ∀ y : Pre X k, ∑ x ∈ S i k, κ k y x ≤ M k (v i k)) →
      (∀ w : ℕ → ℕ, ((I.filter fun i => ∀ k < n, v i k = w k).card : ℝ) ≤ r) →
      ∑ y : Pre X n, meas κ n y * max (((I.filter fun i => memb n y (S i)).card : ℝ) - c) 0 ≤
        rhs M J n r c := by
  intro n
  induction n with
  | zero =>
    intro I r _ _ hr
    have h := hr (fun _ => 0)
    rw [filter_true_of_mem (fun i _ k hk => absurd hk (Nat.not_lt_zero k))] at h
    change ∑ y : Unit, meas κ 0 y * max (((I.filter fun i => memb 0 y (S i)).card : ℝ) - c) 0 ≤
      rhs M J 0 r c
    have h2 : (I.filter fun i => memb 0 () (S i) = true) = I := filter_true_of_mem fun i _ => rfl
    rw [Fintype.sum_eq_single () (fun y hy => absurd (Subsingleton.elim y ()) hy), h2]
    simp only [meas, one_mul, rhs]
    exact max_le_max (by linarith) le_rfl
  | succ n ih =>
    intro I r hlev hmass hr
    rw [sum_pre_succ]
    -- one step at stage `n`, for each prefix `y`
    have hstep : ∀ y : Pre X n,
        ∑ x : X n, meas κ (n + 1) (y, x) *
            max (((I.filter fun i => memb (n + 1) (y, x) (S i)).card : ℝ) - c) 0 ≤
          ∑ t ∈ range (J n + 1), (M n t - M n (t + 1)) * (meas κ n y *
            max ((((I.filter fun i => v i n ≤ t).filter fun i => memb n y (S i)).card : ℝ) - c)
              0) := by
      intro y
      have h1 := OddCoveringComparison.one_step (κ n y) (hκ n y)
        (I.filter fun i => memb n y (S i)) (fun i => S i n) (fun i => v i n) (M n) (J n)
        (fun i hi => hlev i (mem_filter.1 hi).1 n (Nat.lt_succ_self n))
        (fun i hi => hmass i (mem_filter.1 hi).1 n (Nat.lt_succ_self n) y) (hMJ n) c hc
      calc ∑ x : X n, meas κ (n + 1) (y, x) *
            max (((I.filter fun i => memb (n + 1) (y, x) (S i)).card : ℝ) - c) 0
          = meas κ n y * ∑ x : X n, κ n y x *
              max ((((I.filter fun i => memb n y (S i)).filter fun i => x ∈ S i n).card : ℝ) - c)
                0 := by
            rw [mul_sum]
            refine sum_congr rfl fun x _ => ?_
            have hf : (I.filter fun i => memb (n + 1) (y, x) (S i)) =
                (I.filter fun i => memb n y (S i)).filter fun i => x ∈ S i n := by
              ext i; simp [memb, and_assoc]
            rw [hf]
            show meas κ n y * κ n y x * _ = _
            ring
        _ ≤ meas κ n y * ∑ t ∈ range (J n + 1), (M n t - M n (t + 1)) *
              max ((((I.filter fun i => memb n y (S i)).filter fun i => v i n ≤ t).card : ℝ) - c)
                0 :=
            mul_le_mul_of_nonneg_left h1 (meas_nonneg κ hκ n y)
        _ = _ := by
            rw [mul_sum]
            refine sum_congr rfl fun t _ => ?_
            rw [filter_comm]
            ring
    refine (sum_le_sum fun y _ => hstep y).trans ?_
    rw [sum_comm]
    simp only [rhs]
    refine sum_le_sum fun t ht => ?_
    have hP : 0 ≤ M n t - M n (t + 1) := sub_nonneg.2 (hManti n t)
    have hih := ih (I.filter fun i => v i n ≤ t) (r * (t + 1))
      (fun i hi k hk => hlev i (mem_filter.1 hi).1 k (Nat.lt_succ_of_lt hk))
      (fun i hi k hk => hmass i (mem_filter.1 hi).1 k (Nat.lt_succ_of_lt hk))
      (by
        intro w
        rw [filter_filter]
        have hfib := card_eq_sum_card_fiberwise (s := I.filter fun i => v i n ≤ t ∧
          ∀ k < n, v i k = w k) (t := range (t + 1)) (f := fun i => v i n)
          (fun i hi => by
            simp only [coe_filter, Set.mem_setOf_eq] at hi
            simp only [coe_range, Set.mem_Iio]
            exact Nat.lt_succ_of_le hi.2.1)
        rw [hfib]
        push_cast
        calc ∑ j ∈ range (t + 1),
              (((I.filter fun i => v i n ≤ t ∧ ∀ k < n, v i k = w k).filter
                fun i => v i n = j).card : ℝ)
            ≤ ∑ j ∈ range (t + 1), r := by
              refine sum_le_sum fun j hj => ?_
              refine le_trans ?_ (hr (Function.update w n j))
              exact_mod_cast card_le_card (fun i hi => by
                simp only [mem_filter] at hi ⊢
                refine ⟨hi.1.1, fun k hk => ?_⟩
                rcases Nat.lt_succ_iff_lt_or_eq.1 hk with hk | rfl
                · rw [Function.update_of_ne (Nat.ne_of_lt hk)]; exact hi.1.2.2 k hk
                · rw [Function.update_self]; exact hi.2)
          _ = r * (t + 1) := by simp [mul_comm])
    calc ∑ y : Pre X n, (M n t - M n (t + 1)) * (meas κ n y *
            max ((((I.filter fun i => v i n ≤ t).filter fun i => memb n y (S i)).card : ℝ) - c) 0)
        = (M n t - M n (t + 1)) * ∑ y : Pre X n, meas κ n y *
            max ((((I.filter fun i => v i n ≤ t).filter fun i => memb n y (S i)).card : ℝ) - c)
              0 := by rw [mul_sum]
      _ ≤ (M n t - M n (t + 1)) * rhs M J n (r * (t + 1)) c :=
          mul_le_mul_of_nonneg_left hih hP

end OddCoveringMultiStage
