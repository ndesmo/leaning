import Mathlib

/-!
# Odd coverings, Lemma B′: the "cond" first stage

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Measure**, last item (reviewed 2026-12-01, two independent
reviewers). Issue #264 (part of #193).

Notes: "The first prime may instead use "cond": the uniform measure on the complement of its pure
classes (the classes whose modulus is p^l, at most one per level since the moduli are distinct).
Their union has density ≤ w = Σ_l p^{−l} < 1/2, so the complement has size ≥ (1−w)p^e, and by a
union bound M(l) = min(1, p^{−l}/(1−w)). The stage costs 0, because at the first prime only pure
moduli occur."

## The model

- `x_p mod p^e` is a number `x ∈ [0, p^e)`; a class mod `p^l` (`l ≤ e`) is
  `{x | x ≡ b [MOD p^l]}`.
- The pure classes are given by a set of levels `P ⊆ [1, e]` and one residue `a l` per level
  `l ∈ P` (at most one per level). `comp p e P a` is the complement of their union in `[0, p^e)`.
- `w = wcond p e = Σ_{l=1}^{e} p^{−l}`, the sum the certificate checker `check.py` uses.
- The cond measure is `condK p e P a x = 1/#comp` on `comp`, `0` elsewhere.

## Results

- `card_class`: a class mod `p^l` has exactly `p^{e−l}` elements in `[0, p^e)`.
- `wcond_lt_half`: `w < 1/2` for `p ≥ 3`.
- `card_comp_ge`: `#comp ≥ (1 − w)·p^e` (union bound), so `comp` is nonempty when `w < 1`.
- `cond_mass_le`: every class mod `p^l` has cond mass `≤ min(1, p^{−l}/(1 − w))` (the notes' `M(l)`).
- `condK_sum`: the cond measure is a probability on `[0, p^e)`.
- `condK_pure`: it gives mass 0 to every pure class ("the stage costs 0").

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
the arithmetic of the profile reduction (`OddCoveringProfile`, PR #276), the tree **Measure** and
the conditional **Stage bound** (`OddCoveringStage`, PR #278), and here the **cond** first stage.

**Superseded:** item 1 below is proved in `Proofs/OddCoveringConvex.lean`, whose module
docstring holds the current progress note.

Left, in order (each a later unit):
1. The corollary of `multi_stage` for every convex nondecreasing `f` (see `OddCoveringMultiStage`).
2. **Conclusion**: assemble the stages over the primes of `L` (CRT, digit expansion), take the
   expectation of the stage bound over the prefix, apply `multi_stage` with the truncated `M`, and
   get `P(covered) ≤ V`, so `V < 1` ⇒ no covering of `ℤ/L`.
3. **Profile reduction**, monotonicity half: `V(Q) ≤ V_formal(e)` (see `OddCoveringProfile`).
-/

namespace OddCoveringCond

open Finset

/-- `w = Σ_{l=1}^{e} p^{−l}`. -/
noncomputable def wcond (p e : ℕ) : ℝ := ∑ l ∈ Icc 1 e, ((p : ℝ) ^ l)⁻¹

/-- The complement in `[0, p^e)` of the pure classes `a l mod p^l`, `l ∈ P`. -/
def comp (p e : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) : Finset ℕ :=
  (range (p ^ e)).filter fun x => ∀ l ∈ P, ¬ x ≡ a l [MOD p ^ l]

lemma comp_subset (p e : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) : comp p e P a ⊆ range (p ^ e) :=
  filter_subset _ _

/-- The cond measure: uniform on `comp`. -/
noncomputable def condK (p e : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) : ℝ :=
  if x ∈ comp p e P a then ((comp p e P a).card : ℝ)⁻¹ else 0

/-- A class mod `p^l` has `p^{e−l}` elements in `[0, p^e)` when `l ≤ e`. -/
theorem card_class {p e l : ℕ} (hp : 0 < p) (hl : l ≤ e) (b : ℕ) :
    ((range (p ^ e)).filter fun x => x ≡ b [MOD p ^ l]).card = p ^ (e - l) := by
  rw [← Nat.count_eq_card_filter_range, Nat.count_modEq_card _ (pow_pos hp l)]
  rw [Nat.mod_eq_zero_of_dvd (pow_dvd_pow p hl), Nat.pow_div hl hp]
  simp

/-- `(p − 1)·w = 1 − p^{−e}`. -/
lemma wcond_mul {p : ℕ} (hp : 0 < p) : ∀ e, ((p : ℝ) - 1) * wcond p e = 1 - ((p : ℝ) ^ e)⁻¹
  | 0 => by simp [wcond]
  | e + 1 => by
    have ih := wcond_mul hp e
    have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne'
    simp only [wcond] at ih ⊢
    rw [sum_Icc_succ_top (by omega : 1 ≤ e + 1), mul_add, ih]
    field_simp
    ring

/-- `w < 1/2` for `p ≥ 3`. -/
theorem wcond_lt_half {p : ℕ} (hp : 3 ≤ p) (e : ℕ) : wcond p e < 1 / 2 := by
  have hp' : (3 : ℝ) ≤ p := by exact_mod_cast hp
  have h := wcond_mul (by omega : 0 < p) e
  have hpos : 0 < ((p : ℝ) ^ e)⁻¹ := inv_pos.2 (pow_pos (by linarith) e)
  by_contra hc
  replace hc := not_lt.1 hc
  nlinarith [mul_nonneg (sub_nonneg.2 hp') (sub_nonneg.2 hc)]

/-- Union bound: `#comp ≥ (1 − w)·p^e`. -/
theorem card_comp_ge {p e : ℕ} (hp : 0 < p) {P : Finset ℕ} (hP : P ⊆ Icc 1 e) (a : ℕ → ℕ) :
    (1 - wcond p e) * (p : ℝ) ^ e ≤ (comp p e P a).card := by
  have hp0 : (0 : ℝ) < p := by exact_mod_cast hp
  have hsub : range (p ^ e) \ comp p e P a ⊆
      P.biUnion fun l => (range (p ^ e)).filter fun x => x ≡ a l [MOD p ^ l] := by
    intro x hx
    simp only [mem_sdiff, comp, mem_filter, not_and, not_forall, not_not] at hx
    obtain ⟨hxr, hx2⟩ := hx
    obtain ⟨l, hl, hxl⟩ := hx2 hxr
    exact mem_biUnion.2 ⟨l, hl, mem_filter.2 ⟨hxr, hxl⟩⟩
  have h1 := card_le_card hsub
  have h2 := card_biUnion_le (s := P)
    (t := fun l => (range (p ^ e)).filter fun x => x ≡ a l [MOD p ^ l])
  have h3 : ∑ l ∈ P, ((range (p ^ e)).filter fun x => x ≡ a l [MOD p ^ l]).card =
      ∑ l ∈ P, p ^ (e - l) :=
    sum_congr rfl fun l hl => card_class hp (mem_Icc.1 (hP hl)).2 _
  have h4 : (range (p ^ e) \ comp p e P a).card + (comp p e P a).card = p ^ e := by
    rw [card_sdiff_add_card_eq_card (comp_subset p e P a), card_range]
  have h5 : ((∑ l ∈ P, p ^ (e - l) : ℕ) : ℝ) ≤ wcond p e * (p : ℝ) ^ e := by
    push_cast
    calc ∑ l ∈ P, (p : ℝ) ^ (e - l) = ∑ l ∈ P, ((p : ℝ) ^ l)⁻¹ * (p : ℝ) ^ e :=
          sum_congr rfl fun l hl => by
            rw [pow_sub₀ _ hp0.ne' (mem_Icc.1 (hP hl)).2]; ring
      _ ≤ ∑ l ∈ Icc 1 e, ((p : ℝ) ^ l)⁻¹ * (p : ℝ) ^ e :=
          sum_le_sum_of_subset_of_nonneg hP fun l _ _ =>
            mul_nonneg (inv_nonneg.2 (pow_nonneg hp0.le l)) (pow_nonneg hp0.le e)
      _ = wcond p e * (p : ℝ) ^ e := by rw [wcond, sum_mul]
  have h6 : ((range (p ^ e) \ comp p e P a).card : ℝ) ≤ ((∑ l ∈ P, p ^ (e - l) : ℕ) : ℝ) := by
    exact_mod_cast h1.trans (h2.trans h3.le)
  have h7 : ((range (p ^ e) \ comp p e P a).card : ℝ) + (comp p e P a).card = (p : ℝ) ^ e := by
    exact_mod_cast h4
  rw [sub_mul, one_mul]
  linarith

/-- **Cond stage (Lemma B′, Measure).** Under the uniform measure on the complement of the pure
classes, every class mod `p^l` (`l ≤ e`) has mass `≤ M(l) = min(1, p^{−l}/(1 − w))`.

Notes: "The first prime may instead use "cond": the uniform measure on the complement of its pure
classes … Their union has density ≤ w = Σ_l p^{−l} …, so the complement has size ≥ (1−w)p^e, and
by a union bound M(l) = min(1, p^{−l}/(1−w))." -/
theorem cond_mass_le {p e l : ℕ} (hp : 0 < p) {P : Finset ℕ} (hP : P ⊆ Icc 1 e) (a : ℕ → ℕ)
    (hw : wcond p e < 1) (hl : l ≤ e) (b : ℕ) :
    ∑ x ∈ (range (p ^ e)).filter (fun x => x ≡ b [MOD p ^ l]), condK p e P a x ≤
      min 1 (((p : ℝ) ^ l)⁻¹ / (1 - wcond p e)) := by
  have hp0 : (0 : ℝ) < p := by exact_mod_cast hp
  have hC := card_comp_ge hp hP a
  set C := comp p e P a
  set F := (range (p ^ e)).filter fun x => x ≡ b [MOD p ^ l]
  have hn : (0 : ℝ) < C.card :=
    lt_of_lt_of_le (mul_pos (by linarith) (pow_pos hp0 e)) hC
  have hsum : ∑ x ∈ F, condK p e P a x = ((F ∩ C).card : ℝ) * (C.card : ℝ)⁻¹ := by
    simp only [condK]
    rw [sum_ite_mem, sum_const, nsmul_eq_mul]
  rw [hsum, le_min_iff, ← div_eq_mul_inv]
  constructor
  · rw [div_le_one hn]
    exact_mod_cast card_le_card inter_subset_right
  · have hFC : ((F ∩ C).card : ℝ) ≤ (p : ℝ) ^ (e - l) := by
      exact_mod_cast (card_le_card inter_subset_left).trans (card_class hp hl b).le
    rw [div_le_div_iff₀ hn (by linarith)]
    calc ((F ∩ C).card : ℝ) * (1 - wcond p e) ≤ (p : ℝ) ^ (e - l) * (1 - wcond p e) :=
          mul_le_mul_of_nonneg_right hFC (by linarith)
      _ = ((p : ℝ) ^ l)⁻¹ * ((1 - wcond p e) * (p : ℝ) ^ e) := by
          rw [pow_sub₀ _ hp0.ne' hl]; ring
      _ ≤ ((p : ℝ) ^ l)⁻¹ * C.card :=
          mul_le_mul_of_nonneg_left hC (inv_nonneg.2 (pow_nonneg hp0.le l))

/-- The cond measure is a probability on `[0, p^e)` when `w < 1`. -/
theorem condK_sum {p e : ℕ} (hp : 0 < p) {P : Finset ℕ} (hP : P ⊆ Icc 1 e) (a : ℕ → ℕ)
    (hw : wcond p e < 1) : ∑ x ∈ range (p ^ e), condK p e P a x = 1 := by
  have hp0 : (0 : ℝ) < p := by exact_mod_cast hp
  have hn : (0 : ℝ) < (comp p e P a).card :=
    lt_of_lt_of_le (mul_pos (by linarith) (pow_pos hp0 e)) (card_comp_ge hp hP a)
  simp only [condK]
  rw [sum_ite_mem, inter_eq_right.2 (comp_subset p e P a), sum_const, nsmul_eq_mul,
    mul_inv_cancel₀ hn.ne']

/-- The cond measure gives mass 0 to the pure classes: the stage costs 0. -/
theorem condK_pure {p e : ℕ} {P : Finset ℕ} (a : ℕ → ℕ) {l : ℕ} (hl : l ∈ P) {x : ℕ}
    (hx : x ≡ a l [MOD p ^ l]) : condK p e P a x = 0 := by
  unfold condK
  split_ifs with hc
  · exact absurd hx ((mem_filter.1 hc).2 l hl)
  · rfl

end OddCoveringCond
