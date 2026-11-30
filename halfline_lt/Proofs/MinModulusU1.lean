import Mathlib
import Proofs.MinModulusR1

/-!
# Minimum modulus for valid residue sets: the collision bound (U1)

Source: `notes/min-modulus.md`, "Attack on #171 (gap after R1), 2026-11-29", **U1 (collision
bound)**, reviewed 2026-11-30. Issue #229 (part of #23).

Notation of the notes (Attack on #129): `L = {c ∈ ℤ^n : Σ c_i = 0}` (`InL`),
`D = {c ∈ L ∖ {0} : min c ≥ −1 or max c ≤ 1}` (`InD`, from `MinModulusR1`),
`S = ⋃_{a ≥ 0} 2^a D` (`InS`), `φ : L → G`, `c ↦ Σ c_i g_i` (`val`), `K := ker φ` (`InK`).
For `f ≥ 0` finitely supported on `L` (a `Finsupp` with support in `L`),
`R_f(w) := Σ_c f(c) f(c + w)` (`R`).

Results:
- `collision_bound`: for a valid family `g` in a finite abelian group `G`,
  `(Σ f)² ≤ |G| · Σ_{w ∈ K} R_f(w)` (the sum over `K` is a `finsum`; it has finitely many nonzero
  terms).
- `kernel_disjoint_S`: `K ∩ S = ∅` when `|G|` is odd.
- `kernel_disjoint_D`: `K ∩ D = ∅` (validity; no hypothesis on `G`).
- `kernel_two_torsion`: if `|G[2]| ≤ 2`, `d, d′ ∈ D` and `2d, 2d′ ∈ K`, then `d − d′ ∈ K` and
  `d + d′ ∈ K`; `kernel_two_torsion_not_D` adds that, for `d ≠ ±d′`, `d − d′ ∉ D` and
  `d + d′ ∉ D`.

The notes' max-weight-`W` form, `|G| ≥ (Σ f)²/(R_f(0) + M)`, then follows by taking
`W := {0} ∪ (K ∩ supp R_f)` (paper step, as the issue says; not formalized here).

Progress note: complete for issue #229. Nothing left.
-/

set_option linter.unusedSectionVars false

namespace MinModulusU1

open Finset MinModulusR1

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {G : Type*} [AddCommGroup G]

/-- `L = {c ∈ ℤ^n : Σ c_i = 0}`. -/
def InL (c : ι → ℤ) : Prop := ∑ i, c i = 0

/-- `K := ker φ`, where `φ : L → G`, `c ↦ Σ c_i g_i`. -/
def InK (g : ι → G) (w : ι → ℤ) : Prop := InL w ∧ val g w = 0

/-- `S = ⋃_{a ≥ 0} 2^a D`. -/
def InS (w : ι → ℤ) : Prop := ∃ a : ℕ, ∃ d : ι → ℤ, InD d ∧ w = (2 ^ a : ℤ) • d

/-- `R_f(w) := Σ_c f(c) f(c + w)`. -/
noncomputable def R (f : (ι → ℤ) →₀ ℝ) (w : ι → ℤ) : ℝ :=
  f.sum fun c x => x * f (c + w)

/-- The kernel sum written over pairs of the support. -/
lemma finsum_R_eq [DecidableEq G] (g : ι → G) (f : (ι → ℤ) →₀ ℝ) (hfL : ∀ c ∈ f.support, InL c) :
    ∑ᶠ (w) (_ : InK g w), R f w =
      ∑ c ∈ f.support, ∑ c' ∈ f.support with val g c' = val g c, f c * f c' := by
  classical
  set F := f.support
  set t : Finset (ι → ℤ) := ((F ×ˢ F).image fun p => p.2 - p.1).filter (InK g)
  have hR : ∀ w, R f w ≠ 0 → ∃ c ∈ F, c + w ∈ F := by
    intro w hw
    by_contra h
    push Not at h
    apply hw
    unfold R Finsupp.sum
    refine Finset.sum_eq_zero fun c hc => ?_
    have := h c hc
    rw [Finsupp.notMem_support_iff] at this
    simp [this]
  rw [finsum_cond_eq_sum_of_cond_iff (t := t)]
  · simp only [R, Finsupp.sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun c hc => ?_
    refine Finset.sum_bij_ne_zero (fun w _ _ => c + w) ?_ ?_ ?_ ?_
    · intro w hw hne
      have hfc : f (c + w) ≠ 0 := right_ne_zero_of_mul hne
      have hw' := (Finset.mem_filter.mp hw).2
      refine Finset.mem_filter.mpr ⟨Finsupp.mem_support_iff.mpr hfc, ?_⟩
      have := hw'.2
      rw [val_add, this, add_zero]
    · intro a _ _ b _ _ h
      exact add_left_cancel h
    · intro c' hc' hne
      have hc'F := (Finset.mem_filter.mp hc').1
      refine ⟨c' - c, ?_, ?_, by abel⟩
      · refine Finset.mem_filter.mpr ⟨Finset.mem_image.mpr ⟨(c, c'), ?_, rfl⟩, ?_⟩
        · exact Finset.mem_product.mpr ⟨hc, hc'F⟩
        · refine ⟨?_, ?_⟩
          · have h1 := hfL c hc
            have h2 := hfL c' hc'F
            unfold InL at *
            simp [Finset.sum_sub_distrib, h1, h2]
          · rw [val_sub, (Finset.mem_filter.mp hc').2, sub_self]
      · simpa [add_sub_cancel] using hne
    · intro w _ _
      rfl
  · intro w hw
    constructor
    · intro hK
      obtain ⟨c, hc, hcw⟩ := hR w hw
      refine Finset.mem_filter.mpr ⟨Finset.mem_image.mpr ⟨(c, c + w), ?_, by simp⟩, hK⟩
      exact Finset.mem_product.mpr ⟨hc, hcw⟩
    · intro ht
      exact (Finset.mem_filter.mp ht).2

/-- **U1, collision bound** (`notes/min-modulus.md`, Attack on #171): let `g` be a valid
`n`-family in a finite abelian group `G`, and let `f ≥ 0` be finitely supported on `L`, with
`R_f(w) := Σ_c f(c) f(c + w)`. Then `|G| · Σ_{w ∈ K} R_f(w) ≥ (Σ f)²`. -/
theorem collision_bound [Fintype G] (g : ι → G) (_hv : ValidFamily g) (f : (ι → ℤ) →₀ ℝ)
    (_hf0 : ∀ c, 0 ≤ f c) (hfL : ∀ c ∈ f.support, InL c) :
    (f.sum fun _ x => x) ^ 2 ≤ (Fintype.card G : ℝ) * ∑ᶠ (w) (_ : InK g w), R f w := by
  classical
  set F := f.support
  -- `F_x`: the mass of the coset (fibre of `φ`) over `x ∈ G`.
  set Fx : G → ℝ := fun x => ∑ c ∈ F with val g c = x, f c
  have hsum : (f.sum fun _ x => x) = ∑ x, Fx x := by
    simp only [Fx, Finsupp.sum]
    exact (Finset.sum_fiberwise F (val g) f).symm
  have hsq : ∑ᶠ (w) (_ : InK g w), R f w = ∑ x, Fx x ^ 2 := by
    rw [finsum_R_eq g f hfL]
    have h1 : ∀ c ∈ F, ∑ c' ∈ F with val g c' = val g c, f c * f c' = f c * Fx (val g c) := by
      intro c _
      rw [← Finset.mul_sum]
    rw [Finset.sum_congr rfl h1, ← Finset.sum_fiberwise F (val g)]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [sq, Finset.sum_mul]
    refine Finset.sum_congr rfl fun c hc => ?_
    rw [(Finset.mem_filter.mp hc).2]
  rw [hsum, hsq]
  have := sq_sum_le_card_mul_sum_sq (s := (Finset.univ : Finset G)) (f := Fx)
  simpa [Finset.card_univ] using this

/-- **U1, odd order**: if `|G|` is odd, then `K ∩ S = ∅`. -/
theorem kernel_disjoint_S [Fintype G] (g : ι → G) (hv : ValidFamily g)
    (hodd : Odd (Fintype.card G)) (w : ι → ℤ) (hS : InS w) : ¬ InK g w := by
  obtain ⟨a, d, hd, rfl⟩ := hS
  rintro ⟨-, hK⟩
  apply hv.val_ne_zero hd
  set x := val g d
  have hx : (2 ^ a : ℕ) • x = 0 := by
    have : val g ((2 ^ a : ℤ) • d) = (2 ^ a : ℤ) • x := by
      simp [x, MinModulusR1.val, Finset.smul_sum, smul_smul]
    rw [this] at hK
    exact_mod_cast hK
  have h1 : addOrderOf x ∣ 2 ^ a := addOrderOf_dvd_of_nsmul_eq_zero hx
  have h2 : addOrderOf x ∣ Fintype.card G := addOrderOf_dvd_card
  have hcop : Nat.Coprime (2 ^ a) (Fintype.card G) :=
    Nat.Coprime.pow_left a ((Nat.coprime_two_left).mpr hodd)
  have : addOrderOf x = 1 := Nat.Coprime.eq_one_of_dvd (Nat.Coprime.coprime_dvd_left h1 hcop) h2
  exact AddMonoid.addOrderOf_eq_one_iff.mp this

/-- **U1**: `K ∩ D = ∅`, by validity. -/
theorem kernel_disjoint_D (g : ι → G) (hv : ValidFamily g) (d : ι → ℤ) (hd : InD d) :
    ¬ InK g d :=
  fun h => hv.val_ne_zero hd h.2

/-- **U1, `|G[2]| ≤ 2`**: if `d, d′ ∈ D` and `2d, 2d′ ∈ K`, then `d − d′ ∈ K` and `d + d′ ∈ K`. -/
theorem kernel_two_torsion [Fintype G] [DecidableEq G] (g : ι → G) (hv : ValidFamily g)
    (h2 : (Finset.univ.filter fun x : G => (2 : ℤ) • x = 0).card ≤ 2)
    (d d' : ι → ℤ) (hd : InD d) (hd' : InD d')
    (hK : InK g ((2 : ℤ) • d)) (hK' : InK g ((2 : ℤ) • d')) :
    InK g (d - d') ∧ InK g (d + d') := by
  have hval2 : ∀ c : ι → ℤ, val g ((2 : ℤ) • c) = (2 : ℤ) • val g c := by
    intro c; simp [MinModulusR1.val, Finset.smul_sum, smul_smul]
  set a := val g d
  set b := val g d'
  have ha : (2 : ℤ) • a = 0 := by rw [← hval2]; exact hK.2
  have hb : (2 : ℤ) • b = 0 := by rw [← hval2]; exact hK'.2
  have ha0 : a ≠ 0 := hv.val_ne_zero hd
  have hb0 : b ≠ 0 := hv.val_ne_zero hd'
  have hab : a = b := by
    by_contra hne
    have hsub : ({0, a, b} : Finset G) ⊆ Finset.univ.filter fun x : G => (2 : ℤ) • x = 0 := by
      intro x hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl | rfl <;> simp [ha, hb]
    have hcard : ({0, a, b} : Finset G).card = 3 := by
      rw [Finset.card_insert_of_notMem, Finset.card_pair hne]
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨ha0.symm, hb0.symm⟩
    have := Finset.card_le_card hsub
    omega
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · show ∑ i, (d - d') i = 0; simp [Finset.sum_sub_distrib, hd.2.1, hd'.2.1]
  · rw [val_sub]; exact sub_eq_zero.mpr hab
  · show ∑ i, (d + d') i = 0; simp [Finset.sum_add_distrib, hd.2.1, hd'.2.1]
  · rw [val_add]; change a + b = 0; rw [← hab, ← two_zsmul]; exact ha

/-- **U1, `|G[2]| ≤ 2`, as used for `W`**: if moreover `d ≠ ±d′`, then `d − d′ ∉ D` and
`d + d′ ∉ D`. -/
theorem kernel_two_torsion_not_D [Fintype G] [DecidableEq G] (g : ι → G) (hv : ValidFamily g)
    (h2 : (Finset.univ.filter fun x : G => (2 : ℤ) • x = 0).card ≤ 2)
    (d d' : ι → ℤ) (hd : InD d) (hd' : InD d')
    (hK : InK g ((2 : ℤ) • d)) (hK' : InK g ((2 : ℤ) • d')) :
    ¬ InD (d - d') ∧ ¬ InD (d + d') := by
  obtain ⟨h1, h2'⟩ := kernel_two_torsion g hv h2 d d' hd hd' hK hK'
  exact ⟨fun h => kernel_disjoint_D g hv _ h h1, fun h => kernel_disjoint_D g hv _ h h2'⟩

end MinModulusU1
