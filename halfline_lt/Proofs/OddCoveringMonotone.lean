import Proofs.OddCoveringStage
import Proofs.OddCoveringCond

/-!
# Odd coverings, profile reduction: monotonicity of `V` in the survival vectors

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraphs **Conclusion** and **Profile reduction** (reviewed 2026-12-01,
two independent reviewers). Issue #264 (part of #193).

Notes, **Conclusion**: "P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+."

Notes, **Profile reduction**: "For componentwise-ordered valid (nonincreasing) survival vectors
M_q, T_q is stochastically ordered, so D and V are monotone; the tree and cond bounds decrease in
q. So V(Q) ≤ V_formal(e), computed with slot primes p_i and Q's exponent profile e."

## The model

As in `OddCoveringMultiStage`: stage `k` is the `k`-th prime, `M k` its survival vector
(`P(T_k ≥ j) = M k j`), nonincreasing, with `M k (J k + 1) = 0` (`J k` is the exponent `e_k`).
`rhs M J n r c` is `E (r·D_{<n} − c)_+`, `D_{<n} = ∏_{k<n} (1 + T_k)`.

- `Vsum M J c k = Σ_{n<k} Σ_{1 ≤ l ≤ J n} M n l · E(D_{<n} − c n l)_+` is the notes' `V`, with
  `c n l` the cap `c_{p,l}` of the `n`-th prime `p`. (A cond first stage costs 0; it enters with
  `c 0 l ≥ 1`, so that its term `M 0 l · (1 − c 0 l)_+` is 0.)

## Results

- `rhs_mono_M`: if `M ≤ M'` componentwise (both valid), then `rhs M J n r c ≤ rhs M' J n r c`
  for `r ≥ 0` ("T_q is stochastically ordered, so D … monotone").
- `Vsum_mono`: the same for `V` ("so … V are monotone").
- `Mval_anti`: the tree bound `M_p(l) = ∏_{i≤l} 1/(p − c_{p,i})` decreases in `p` for fixed caps
  `c_{p,i} < p`; `condM_anti`: the cond bound `min(1, p^{−l}/(1 − w_p))`,
  `w_p = Σ_{1≤l≤e} p^{−l}`, decreases in `p ≥ 3` ("the tree and cond bounds decrease in q").

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
the arithmetic of the profile reduction (`OddCoveringProfile`, PR #276), the tree Measure and
conditional Stage bound (`OddCoveringStage`, PR #278), the cond first stage (`OddCoveringCond`,
PR #280), the convex-`f` corollary (`OddCoveringConvex`, PR #282), and here the monotonicity of
`E(r·D − c)_+` and `V` in the survival vectors, and of the tree and cond bounds in the prime.

Left, in order:
1. **Conclusion**: assemble the stages over the primes of `L` (CRT, digit expansion), take the
   expectation of `stage_bound` over the prefix, apply `multi_stage` with the truncated `M`, and
   get `P(covered) ≤ Vsum`, so `Vsum < 1` ⇒ no covering of `ℤ/L`.
2. The final assembly of the profile reduction: with the actual primes `q_i ≥ p_i`
   (`OddCoveringProfile.oddPrime_le`) and the same caps, the truncated survival vectors of `Q`
   are componentwise `≤` those of the slot primes (`Mval_anti`, `condM_anti`), so
   `V(Q) ≤ V_formal(e)` by `Vsum_mono`; combine with `OddCoveringProfile.profile_reduction`.
-/

namespace OddCoveringMonotone

open Finset OddCoveringMultiStage

section rhs

variable (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ)

lemma rhs_nonneg (hManti : ∀ k t, M k (t + 1) ≤ M k t) :
    ∀ n r c, 0 ≤ rhs M J n r c
  | 0, _, _ => le_max_right _ _
  | n + 1, _, c => sum_nonneg fun t _ =>
      mul_nonneg (sub_nonneg.2 (hManti n t)) (rhs_nonneg hManti n _ c)

/-- `E (r·D − c)_+` is nondecreasing in `r`. -/
lemma rhs_mono_r (hManti : ∀ k t, M k (t + 1) ≤ M k t) :
    ∀ n c {r r' : ℝ}, r ≤ r' → rhs M J n r c ≤ rhs M J n r' c
  | 0, c, _, _, h => max_le_max (sub_le_sub_right h c) le_rfl
  | n + 1, c, r, r', h => sum_le_sum fun t _ =>
      mul_le_mul_of_nonneg_left
        (rhs_mono_r hManti n c (mul_le_mul_of_nonneg_right h (by positivity)))
        (sub_nonneg.2 (hManti n t))

end rhs

/-- Summation by parts: `Σ_{t ≤ J} (m t − m (t+1)) g t
= m 0 · g 0 + Σ_{t < J} m (t+1) · (g (t+1) − g t) − m (J+1) · g J`. -/
lemma abel (m g : ℕ → ℝ) : ∀ J : ℕ,
    ∑ t ∈ range (J + 1), (m t - m (t + 1)) * g t =
      m 0 * g 0 + ∑ t ∈ range J, m (t + 1) * (g (t + 1) - g t) - m (J + 1) * g J
  | 0 => by simp; ring
  | J + 1 => by
    rw [sum_range_succ, abel m g J, sum_range_succ]
    ring

/-- Stochastic order: if `m ≤ m'` pointwise, `m (J+1) = m' (J+1) = 0`, and `g ≥ 0` is
nondecreasing on `[0, J]`, then `E_m g(T) ≤ E_{m'} g(T)`. -/
lemma sum_law_mono {m m' g : ℕ → ℝ} (J : ℕ) (hm : ∀ t, m t ≤ m' t) (hmJ : m (J + 1) = 0)
    (hm'J : m' (J + 1) = 0) (hg0 : 0 ≤ g 0) (hg : ∀ t, g t ≤ g (t + 1)) :
    ∑ t ∈ range (J + 1), (m t - m (t + 1)) * g t ≤
      ∑ t ∈ range (J + 1), (m' t - m' (t + 1)) * g t := by
  rw [abel m g J, abel m' g J]
  simp only [hmJ, hm'J, zero_mul, sub_zero]
  gcongr with t ht
  · exact hm 0
  · exact sub_nonneg.2 (hg t)
  · exact hm (t + 1)

/-- A valid survival vector is nonnegative up to `J + 1`. -/
lemma M_nonneg {m : ℕ → ℝ} {J : ℕ} (hanti : ∀ t, m (t + 1) ≤ m t) (hJ : m (J + 1) = 0)
    {l : ℕ} (hl : l ≤ J + 1) : 0 ≤ m l := by
  have : Antitone m := antitone_nat_of_succ_le hanti
  rw [← hJ]
  exact this hl

/-- **Monotonicity of `E(r·D − c)_+` in the survival vectors.** Notes: "For componentwise-ordered
valid (nonincreasing) survival vectors M_q, T_q is stochastically ordered, so D … monotone". -/
theorem rhs_mono_M (M M' : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) (hM'anti : ∀ k t, M' k (t + 1) ≤ M' k t)
    (hMJ : ∀ k, M k (J k + 1) = 0) (hM'J : ∀ k, M' k (J k + 1) = 0)
    (hle : ∀ k t, M k t ≤ M' k t) (c : ℝ) :
    ∀ n {r : ℝ}, 0 ≤ r → rhs M J n r c ≤ rhs M' J n r c
  | 0, _, _ => le_rfl
  | n + 1, r, hr => by
    have hr' : ∀ t : ℕ, 0 ≤ r * ((t : ℝ) + 1) := fun t => mul_nonneg hr (by positivity)
    calc rhs M J (n + 1) r c
        = ∑ t ∈ range (J n + 1), (M n t - M n (t + 1)) * rhs M J n (r * (t + 1)) c := rfl
      _ ≤ ∑ t ∈ range (J n + 1), (M n t - M n (t + 1)) * rhs M' J n (r * (t + 1)) c :=
          sum_le_sum fun t _ => mul_le_mul_of_nonneg_left
            (rhs_mono_M M M' J hManti hM'anti hMJ hM'J hle c n (hr' t))
            (sub_nonneg.2 (hManti n t))
      _ ≤ ∑ t ∈ range (J n + 1), (M' n t - M' n (t + 1)) * rhs M' J n (r * (t + 1)) c := by
          refine sum_law_mono (g := fun t : ℕ => rhs M' J n (r * ((t : ℝ) + 1)) c) (J n)
            (hle n) (hMJ n) (hM'J n) (rhs_nonneg M' J hM'anti n _ c) fun t => ?_
          refine rhs_mono_r M' J hM'anti n c ?_
          push_cast
          nlinarith
      _ = rhs M' J (n + 1) r c := rfl

/-- The notes' `V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+` over the first `k` primes, with
`l = 1, …, e_p` (`e_p = J n`) and `c n l` the cap `c_{p,l}`. -/
noncomputable def Vsum (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) (c : ℕ → ℕ → ℝ) (k : ℕ) : ℝ :=
  ∑ n ∈ range k, ∑ l ∈ Icc 1 (J n), M n l * rhs M J n 1 (c n l)

/-- **Monotonicity of `V`.** Notes: "For componentwise-ordered valid (nonincreasing) survival
vectors M_q, T_q is stochastically ordered, so D and V are monotone". -/
theorem Vsum_mono (M M' : ℕ → ℕ → ℝ) (J : ℕ → ℕ)
    (hManti : ∀ k t, M k (t + 1) ≤ M k t) (hM'anti : ∀ k t, M' k (t + 1) ≤ M' k t)
    (hMJ : ∀ k, M k (J k + 1) = 0) (hM'J : ∀ k, M' k (J k + 1) = 0)
    (hle : ∀ k t, M k t ≤ M' k t) (c : ℕ → ℕ → ℝ) (k : ℕ) :
    Vsum M J c k ≤ Vsum M' J c k := by
  unfold Vsum
  refine sum_le_sum fun n _ => sum_le_sum fun l hl => ?_
  have hlJ : l ≤ J n + 1 := (mem_Icc.1 hl).2.trans (Nat.le_succ _)
  exact mul_le_mul (hle n l) (rhs_mono_M M M' J hManti hM'anti hMJ hM'J hle _ n zero_le_one)
    (rhs_nonneg M J hManti n 1 _) (M_nonneg (hM'anti n) (hM'J n) hlJ)

/-- **The tree bound decreases in the prime.** Notes: "the tree and cond bounds decrease in q".
For fixed caps `c i < p` and `p ≤ q`, `M_q(l) ≤ M_p(l)`, with
`M_p(l) = ∏_{i≤l} 1/(p − c_{p,i})` (`OddCoveringStage.Mval`). -/
theorem Mval_anti {p q : ℕ} (c : ℕ → ℕ) (hc : ∀ i, c i < p) (hpq : p ≤ q) (l : ℕ) :
    OddCoveringStage.Mval q c l ≤ OddCoveringStage.Mval p c l := by
  unfold OddCoveringStage.Mval
  have hpq' : (p : ℝ) ≤ q := by exact_mod_cast hpq
  apply prod_le_prod₀ <;> intro i _ <;> have : (c i : ℝ) < p := by exact_mod_cast hc i
  · exact (one_div_pos.2 (by linarith)).le
  · exact one_div_le_one_div_of_le (by linarith) (by linarith)

/-- The cond bound `M(l) = min(1, p^{−l}/(1 − w))`, `w = Σ_{1≤l≤e} p^{−l}`. -/
noncomputable def condM (p e l : ℕ) : ℝ :=
  min 1 (((p : ℝ) ^ l)⁻¹ / (1 - OddCoveringCond.wcond p e))

lemma wcond_anti {p q : ℕ} (hp : 0 < p) (hpq : p ≤ q) (e : ℕ) :
    OddCoveringCond.wcond q e ≤ OddCoveringCond.wcond p e := by
  unfold OddCoveringCond.wcond
  have hp0 : (0 : ℝ) < p := by exact_mod_cast hp
  have hpq' : (p : ℝ) ≤ q := by exact_mod_cast hpq
  exact sum_le_sum fun l _ =>
    inv_anti₀ (pow_pos hp0 l) (pow_le_pow_left₀ hp0.le hpq' l)

/-- **The cond bound decreases in the prime.** Notes: "the tree and cond bounds decrease in q".
For `3 ≤ p ≤ q`, `min(1, q^{−l}/(1 − w_q)) ≤ min(1, p^{−l}/(1 − w_p))`. -/
theorem condM_anti {p q : ℕ} (hp : 3 ≤ p) (hpq : p ≤ q) (e l : ℕ) :
    condM q e l ≤ condM p e l := by
  unfold condM
  have hp0 : (0 : ℝ) < p := by exact_mod_cast (by omega : 0 < p)
  have hpq' : (p : ℝ) ≤ q := by exact_mod_cast hpq
  have hwp := OddCoveringCond.wcond_lt_half hp e
  have hw := wcond_anti (by omega : 0 < p) hpq e
  refine min_le_min le_rfl ?_
  exact div_le_div₀ (inv_nonneg.2 (pow_nonneg hp0.le l))
    (inv_anti₀ (pow_pos hp0 l) (pow_le_pow_left₀ hp0.le hpq' l)) (by linarith) (by linarith)

end OddCoveringMonotone
