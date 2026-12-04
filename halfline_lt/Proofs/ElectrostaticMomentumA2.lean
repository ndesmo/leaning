import Mathlib

/-!
# Loophole map row A2: Maxwell stress algebra (EM-A2.4, EM-A2.6, EM-A2.7)

Progress note (issue #322): this file formalizes the "Lean target" section of
`notes/electrostatic-momentum-a2.md`, i.e. Lemma A2.4 items 1, 3 and 4 (ledger EM-A2.4, EM-A2.6,
EM-A2.7), in squared form on `Fin 3 → ℝ` with the dot product `⬝ᵥ` and Mathlib's cross product
`⨯₃` (written `×₃` in the notes).
- Item 1 (`stress_bound`, `stress_apply_of_perp`): proved.
- Item 2 (`poynting_bound`): proved.
- Item 3 (`outgoing_null_field`, and the variant `outgoing_null_field_of_eq_cross`): proved.
- Left: nothing for #322. The analysis target (Theorem A2.1.2 on cubes) is optional and not part
  of this issue.

Setting, as in the notes: parameters `ε₀ μ₀ c : ℝ` with `0 < ε₀`, `0 < μ₀`, `0 < c`,
`c ^ 2 * ε₀ * μ₀ = 1`; for `E B : Fin 3 → ℝ`
- `u := ε₀ / 2 * (E ⬝ᵥ E) + 1 / (2 * μ₀) * (B ⬝ᵥ B)` (`energy`),
- `T v := (ε₀ * (E ⬝ᵥ v)) • E + (μ₀⁻¹ * (B ⬝ᵥ v)) • B - u • v` (`stress`),
- `S := μ₀⁻¹ • (E ×₃ B)` (`poynting`).
-/

namespace ElectrostaticMomentumA2

open Matrix

/-- The field energy density `u := ε₀ / 2 * (E ⬝ᵥ E) + 1 / (2 * μ₀) * (B ⬝ᵥ B)`. -/
noncomputable def energy (ε₀ μ₀ : ℝ) (E B : Fin 3 → ℝ) : ℝ :=
  ε₀ / 2 * (E ⬝ᵥ E) + 1 / (2 * μ₀) * (B ⬝ᵥ B)

/-- The Maxwell stress tensor acting on `v`:
`T v := (ε₀ * (E ⬝ᵥ v)) • E + (μ₀⁻¹ * (B ⬝ᵥ v)) • B - u • v`. -/
noncomputable def stress (ε₀ μ₀ : ℝ) (E B v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (ε₀ * (E ⬝ᵥ v)) • E + (μ₀⁻¹ * (B ⬝ᵥ v)) • B - energy ε₀ μ₀ E B • v

/-- The Poynting vector `S := μ₀⁻¹ • (E ×₃ B)`. -/
noncomputable def poynting (μ₀ : ℝ) (E B : Fin 3 → ℝ) : Fin 3 → ℝ :=
  μ₀⁻¹ • (E ⨯₃ B)

lemma dot_self_nonneg (v : Fin 3 → ℝ) : 0 ≤ v ⬝ᵥ v := by
  unfold dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

/-- `T v ⬝ᵥ T v`, expanded in the scalar products. -/
lemma stress_dot_stress (ε₀ μ₀ : ℝ) (E B v : Fin 3 → ℝ) :
    stress ε₀ μ₀ E B v ⬝ᵥ stress ε₀ μ₀ E B v =
      (ε₀ * (E ⬝ᵥ v)) ^ 2 * (E ⬝ᵥ E) + (μ₀⁻¹ * (B ⬝ᵥ v)) ^ 2 * (B ⬝ᵥ B)
      + energy ε₀ μ₀ E B ^ 2 * (v ⬝ᵥ v)
      + 2 * (ε₀ * (E ⬝ᵥ v)) * (μ₀⁻¹ * (B ⬝ᵥ v)) * (E ⬝ᵥ B)
      - 2 * energy ε₀ μ₀ E B * (ε₀ * (E ⬝ᵥ v)) * (E ⬝ᵥ v)
      - 2 * energy ε₀ μ₀ E B * (μ₀⁻¹ * (B ⬝ᵥ v)) * (B ⬝ᵥ v) := by
  unfold stress
  simp only [sub_dotProduct, add_dotProduct, dotProduct_sub, dotProduct_add, smul_dotProduct,
    dotProduct_smul, smul_eq_mul, dotProduct_comm v E, dotProduct_comm v B, dotProduct_comm B E]
  ring

/-- **Lemma A2.4.1, bound** (EM-A2.4): `∀ v, T v ⬝ᵥ T v ≤ u ^ 2 * (v ⬝ᵥ v)`.
(Notes: "The bound does not use dimension 3 or c".) -/
theorem stress_bound {ε₀ μ₀ : ℝ} (hε₀ : 0 < ε₀) (hμ₀ : 0 < μ₀) (E B v : Fin 3 → ℝ) :
    stress ε₀ μ₀ E B v ⬝ᵥ stress ε₀ μ₀ E B v ≤ energy ε₀ μ₀ E B ^ 2 * (v ⬝ᵥ v) := by
  rw [stress_dot_stress]
  set a := E ⬝ᵥ v
  set b := B ⬝ᵥ v
  -- `u ^ 2 * (v ⬝ᵥ v) - T v ⬝ᵥ T v = ε₀ μ₀⁻¹ |b E - a B|²`
  have hw : (b • E - a • B) ⬝ᵥ (b • E - a • B)
      = b ^ 2 * (E ⬝ᵥ E) - 2 * a * b * (E ⬝ᵥ B) + a ^ 2 * (B ⬝ᵥ B) := by
    simp only [sub_dotProduct, dotProduct_sub, smul_dotProduct, dotProduct_smul, smul_eq_mul,
      dotProduct_comm B E]
    ring
  have h0 := dot_self_nonneg (b • E - a • B)
  have hm : 0 < ε₀ * μ₀⁻¹ := mul_pos hε₀ (inv_pos.2 hμ₀)
  have key : energy ε₀ μ₀ E B ^ 2 * (v ⬝ᵥ v) - ((ε₀ * a) ^ 2 * (E ⬝ᵥ E)
      + (μ₀⁻¹ * b) ^ 2 * (B ⬝ᵥ B) + energy ε₀ μ₀ E B ^ 2 * (v ⬝ᵥ v)
      + 2 * (ε₀ * a) * (μ₀⁻¹ * b) * (E ⬝ᵥ B) - 2 * energy ε₀ μ₀ E B * (ε₀ * a) * a
      - 2 * energy ε₀ μ₀ E B * (μ₀⁻¹ * b) * b)
      = ε₀ * μ₀⁻¹ * ((b • E - a • B) ⬝ᵥ (b • E - a • B)) := by
    rw [hw, energy]
    field_simp
    ring
  nlinarith [mul_nonneg hm.le h0]

/-- **Lemma A2.4.1, attainment** (EM-A2.4): `E ⬝ᵥ v = 0 → B ⬝ᵥ v = 0 → T v = -u • v`. -/
theorem stress_apply_of_perp (ε₀ μ₀ : ℝ) {E B v : Fin 3 → ℝ} (hE : E ⬝ᵥ v = 0)
    (hB : B ⬝ᵥ v = 0) : stress ε₀ μ₀ E B v = -energy ε₀ μ₀ E B • v := by
  simp [stress, hE, hB, neg_smul]

/-- **Lemma A2.4.3** (EM-A2.6, Poynting bound): `S ⬝ᵥ S ≤ c ^ 2 * u ^ 2`. -/
theorem poynting_bound {ε₀ μ₀ c : ℝ} (_hε₀ : 0 < ε₀) (hμ₀ : 0 < μ₀) (_hc : 0 < c)
    (hcε : c ^ 2 * ε₀ * μ₀ = 1) (E B : Fin 3 → ℝ) :
    poynting μ₀ E B ⬝ᵥ poynting μ₀ E B ≤ c ^ 2 * energy ε₀ μ₀ E B ^ 2 := by
  have hS : poynting μ₀ E B ⬝ᵥ poynting μ₀ E B
      = μ₀⁻¹ ^ 2 * ((E ⬝ᵥ E) * (B ⬝ᵥ B) - (E ⬝ᵥ B) ^ 2) := by
    simp only [poynting, smul_dotProduct, dotProduct_smul, smul_eq_mul, cross_dot_cross,
      dotProduct_comm B E]
    ring
  have hm : μ₀⁻¹ = ε₀ * c ^ 2 := by
    field_simp
    linarith
  -- `c² u² - μ₀⁻² |E|²|B|² = c² (ε₀ |E|² - μ₀⁻¹ |B|²)² / 4`
  have key : c ^ 2 * energy ε₀ μ₀ E B ^ 2 - μ₀⁻¹ ^ 2 * ((E ⬝ᵥ E) * (B ⬝ᵥ B))
      = c ^ 2 * (ε₀ * (E ⬝ᵥ E) - μ₀⁻¹ * (B ⬝ᵥ B)) ^ 2 / 4 := by
    have he : energy ε₀ μ₀ E B = ε₀ / 2 * (E ⬝ᵥ E) + μ₀⁻¹ / 2 * (B ⬝ᵥ B) := by
      rw [energy]; field_simp
    rw [he]
    have : μ₀⁻¹ ^ 2 = c ^ 2 * (ε₀ * μ₀⁻¹) := by rw [hm]; ring
    rw [this]
    ring
  rw [hS]
  nlinarith [sq_nonneg (E ⬝ᵥ B), sq_nonneg (c * (ε₀ * (E ⬝ᵥ E) - μ₀⁻¹ * (B ⬝ᵥ B))),
    inv_pos.2 hμ₀, sq_nonneg μ₀⁻¹, mul_nonneg (sq_nonneg μ₀⁻¹) (sq_nonneg (E ⬝ᵥ B))]

/-- **Lemma A2.4.4** (EM-A2.7, outgoing null field). For `n ⬝ᵥ n = 1`:
`E ⬝ᵥ n = 0 → B ⬝ᵥ n = 0 → T n = -u • n`; and if moreover `E ⬝ᵥ B = 0`,
`E ⬝ᵥ E = c ^ 2 * (B ⬝ᵥ B)` and `0 ≤ S ⬝ᵥ n`, then `S = (c * u) • n`, hence `S ⬝ᵥ n = c * u` and
`T n = -((S ⬝ᵥ n) / c) • n`. -/
theorem outgoing_null_field {ε₀ μ₀ c : ℝ} (_hε₀ : 0 < ε₀) (hμ₀ : 0 < μ₀) (hc : 0 < c)
    (hcε : c ^ 2 * ε₀ * μ₀ = 1) {E B n : Fin 3 → ℝ} (hn : n ⬝ᵥ n = 1)
    (hEn : E ⬝ᵥ n = 0) (hBn : B ⬝ᵥ n = 0) :
    stress ε₀ μ₀ E B n = -energy ε₀ μ₀ E B • n ∧
      (E ⬝ᵥ B = 0 → E ⬝ᵥ E = c ^ 2 * (B ⬝ᵥ B) → 0 ≤ poynting μ₀ E B ⬝ᵥ n →
        poynting μ₀ E B = (c * energy ε₀ μ₀ E B) • n ∧
        poynting μ₀ E B ⬝ᵥ n = c * energy ε₀ μ₀ E B ∧
        stress ε₀ μ₀ E B n = -((poynting μ₀ E B ⬝ᵥ n) / c) • n) := by
  have hT := stress_apply_of_perp ε₀ μ₀ hEn hBn
  refine ⟨hT, fun hEB hEE hSn => ?_⟩
  set w := E ⨯₃ B with hw_def
  -- `n ⨯₃ w = 0`, hence `w = (n ⬝ᵥ w) • n`
  have hnw : n ⨯₃ w = 0 := by
    rw [hw_def, cross_cross_eq_smul_sub_smul', dotProduct_comm n B, hBn, hEn]
    simp
  have hw : w = (n ⬝ᵥ w) • n := by
    have h := cross_cross_eq_smul_sub_smul' n n w
    rw [hnw, map_zero, hn, one_smul] at h
    rw [eq_comm, ← sub_eq_zero]
    exact h.symm
  -- `|w|² = |E|²|B|²`
  have hww : w ⬝ᵥ w = (E ⬝ᵥ E) * (B ⬝ᵥ B) := by
    rw [hw_def, cross_dot_cross, hEB, dotProduct_comm B E, hEB]; ring
  have hww' : w ⬝ᵥ w = (n ⬝ᵥ w) ^ 2 := by
    conv_lhs => rw [hw]
    rw [smul_dotProduct, dotProduct_smul, hn, smul_eq_mul, smul_eq_mul]; ring
  have hm : μ₀⁻¹ = ε₀ * c ^ 2 := by
    field_simp
    linarith
  have hSdef : poynting μ₀ E B = μ₀⁻¹ • w := rfl
  have hSn' : 0 ≤ n ⬝ᵥ w := by
    rw [hSdef, smul_dotProduct, smul_eq_mul, dotProduct_comm] at hSn
    exact (mul_nonneg_iff_of_pos_left (inv_pos.2 hμ₀)).1 hSn
  have hnw2 : (n ⬝ᵥ w) ^ 2 = (c * (B ⬝ᵥ B)) ^ 2 := by
    rw [← hww', hww, hEE]; ring
  have hnwv : n ⬝ᵥ w = c * (B ⬝ᵥ B) :=
    (pow_left_inj₀ hSn' (mul_nonneg hc.le (dot_self_nonneg B)) two_ne_zero).1 hnw2
  have hu : energy ε₀ μ₀ E B = μ₀⁻¹ * (B ⬝ᵥ B) := by
    rw [energy, hEE, hm]; field_simp; linear_combination -(B ⬝ᵥ B) * hcε
  have hS : poynting μ₀ E B = (c * energy ε₀ μ₀ E B) • n := by
    rw [hSdef, hw, hnwv, smul_smul, hu]; ring_nf
  have hSn2 : poynting μ₀ E B ⬝ᵥ n = c * energy ε₀ μ₀ E B := by
    rw [hS, smul_dotProduct, hn, smul_eq_mul, mul_one]
  refine ⟨hS, hSn2, ?_⟩
  rw [hT, hSn2, mul_div_cancel_left₀ _ hc.ne']

/-- **Lemma A2.4.4, variant** (EM-A2.7): for `n ⬝ᵥ n = 1`, `B ⬝ᵥ n = 0` and
`E = c • (B ×₃ n)` (so `E ⬝ᵥ n = 0`, `E ⬝ᵥ B = 0`, `E ⬝ᵥ E = c ^ 2 * (B ⬝ᵥ B)` and `0 ≤ S ⬝ᵥ n`):
`S = (c * u) • n`, `S ⬝ᵥ n = c * u` and `T n = -((S ⬝ᵥ n) / c) • n`. -/
theorem outgoing_null_field_of_eq_cross {ε₀ μ₀ c : ℝ} (hε₀ : 0 < ε₀) (hμ₀ : 0 < μ₀) (hc : 0 < c)
    (hcε : c ^ 2 * ε₀ * μ₀ = 1) {E B n : Fin 3 → ℝ} (hn : n ⬝ᵥ n = 1)
    (hBn : B ⬝ᵥ n = 0) (hE : E = c • (B ⨯₃ n)) :
    poynting μ₀ E B = (c * energy ε₀ μ₀ E B) • n ∧
      poynting μ₀ E B ⬝ᵥ n = c * energy ε₀ μ₀ E B ∧
      stress ε₀ μ₀ E B n = -((poynting μ₀ E B ⬝ᵥ n) / c) • n := by
  have hEn : E ⬝ᵥ n = 0 := by
    rw [hE, smul_dotProduct, dotProduct_comm, dot_cross_self, smul_zero]
  have hEB : E ⬝ᵥ B = 0 := by
    rw [hE, smul_dotProduct, dotProduct_comm, dot_self_cross, smul_zero]
  have hEE : E ⬝ᵥ E = c ^ 2 * (B ⬝ᵥ B) := by
    rw [hE, smul_dotProduct, dotProduct_smul, cross_dot_cross, hn, hBn, dotProduct_comm n B, hBn,
      smul_eq_mul, smul_eq_mul]
    ring
  have hSn : 0 ≤ poynting μ₀ E B ⬝ᵥ n := by
    have hx : E ⨯₃ B = (c * (B ⬝ᵥ B)) • n := by
      rw [hE, LinearMap.map_smul₂, cross_cross_eq_smul_sub_smul, dotProduct_comm n B, hBn, zero_smul, sub_zero,
        smul_smul]
    rw [poynting, hx, smul_dotProduct, smul_dotProduct, hn, smul_eq_mul, smul_eq_mul, mul_one]
    exact mul_nonneg (inv_pos.2 hμ₀).le (mul_nonneg hc.le (dot_self_nonneg B))
  exact (outgoing_null_field hε₀ hμ₀ hc hcε hn hEn hBn).2 hEB hEE hSn

end ElectrostaticMomentumA2
