import Mathlib

/-!
# Minimum modulus for valid residue sets: reflected doubling (R1)

Source: `notes/min-modulus.md`, "Attack on #129 (refined gap), 2026-11-29", R1, with T1 (difference
lemma, its Count) and T2's disjointness argument from "Attack on #23 (cyclicity), 2026-11-28".
Issue #172.

Setting (notes, "Attack on #88"): `G` is a finite abelian group. A family `g_0, …, g_{n−1} ∈ G` is
*valid* if no `c ∈ ℤ^n`, `c ≠ 0`, `c_i ≥ −1`, `Σ c_i = 0` has `Σ c_i g_i = 0` (`ValidFamily`).
`D = {c ∈ L ∖ {0} : min c ≥ −1 or max c ≤ 1}` (`InD`), `val c = Σ c_i g_i` (`val`).

Results:
- `ValidFamily.diff_eq` (T1): `g_a − g_b = g_c − g_d` with `a ≠ b`, `c ≠ d` forces
  `(a, b) = (c, d)`, or `(a, b) = (d, c)` and `2(g_a − g_b) = 0`.
- `card_le_card_two_mul_add` (T1, Count, first bound): `n ≤ k + (|G[2]| − 1)`, `k = #{2g_i}`,
  that is `k ≥ n − |G[2]| + 1`. The notes' second bound `k ≥ ⌈n/|G[2]|⌉` is not formalized (R1's
  cyclic corollary does not need it).
- `r1_card` (R1): for `n ≥ 4`, `2^{n−1} + 2(k − 1) ≤ |G|`.
- `min_modulus_r1` (R1, cyclic corollary): a valid `n`-set mod `N` (the Statement's definition,
  `Valid`) with `n ≥ 4` has `N ≥ 2^{n−1} + 2n − 2` for odd `N` and `N ≥ 2^{n−1} + 2n − 4` for
  even `N`.

Progress note: complete (issue #172). Proved: T1 (difference lemma and Count), T2's and L3's
disjointness steps, R1 for any finite abelian group, and the cyclic corollary. Nothing left.
-/

set_option linter.unusedSectionVars false

namespace MinModulusR1

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ## Vectors, `D`, `val` and validity -/

/-- `D`: nonzero integer vectors with zero sum and `min ≥ −1` or `max ≤ 1`. -/
def InD (c : ι → ℤ) : Prop :=
  c ≠ 0 ∧ ∑ i, c i = 0 ∧ ((∀ i, -1 ≤ c i) ∨ (∀ i, c i ≤ 1))

variable {G : Type*} [AddCommGroup G]

/-- `val c = Σ c_i g_i`. -/
def val (g : ι → G) (c : ι → ℤ) : G := ∑ i, c i • g i

/-- The notes' validity of a family in an abelian group: no `c ≠ 0` with `c_i ≥ −1`,
`Σ c_i = 0` and `Σ c_i g_i = 0`. -/
def ValidFamily (g : ι → G) : Prop :=
  ∀ c : ι → ℤ, c ≠ 0 → ∑ i, c i = 0 → (∀ i, -1 ≤ c i) → val g c ≠ 0

lemma val_sub (g : ι → G) (c d : ι → ℤ) : val g (c - d) = val g c - val g d := by
  simp [val, sub_smul, Finset.sum_sub_distrib]

lemma val_add (g : ι → G) (c d : ι → ℤ) : val g (c + d) = val g c + val g d := by
  simp [val, add_smul, Finset.sum_add_distrib]

lemma val_neg (g : ι → G) (c : ι → ℤ) : val g (-c) = -val g c := by
  simp [val, neg_smul, Finset.sum_neg_distrib]

lemma val_zero (g : ι → G) : val g 0 = 0 := by simp [val]

/-- Indicator vector `e_a`. -/
def ind (a : ι) : ι → ℤ := fun m => if m = a then 1 else 0

lemma val_ind (g : ι → G) (a : ι) : val g (ind a) = g a := by
  simp [val, ind, ite_smul]

lemma sum_ind (a : ι) : ∑ m, ind a m = 1 := by simp [ind]

lemma inD_of (c : ι → ℤ) (m : ι) (hm : c m ≠ 0) (hs : ∑ i, c i = 0)
    (hb : (∀ i, -1 ≤ c i) ∨ (∀ i, c i ≤ 1)) : InD c :=
  ⟨fun h => hm (by rw [h]; rfl), hs, hb⟩

lemma ValidFamily.val_ne_zero {g : ι → G} (hv : ValidFamily g) {c : ι → ℤ} (hc : InD c) :
    val g c ≠ 0 := by
  obtain ⟨h0, hs, h | h⟩ := hc
  · exact hv c h0 hs h
  · intro hz
    refine hv (-c) (neg_ne_zero.mpr h0) (by simp [hs]) (fun i => ?_) ?_
    · have := h i; simp only [Pi.neg_apply]; omega
    · rw [val_neg, hz, neg_zero]

lemma ValidFamily.val_ne {g : ι → G} (hv : ValidFamily g) {c d : ι → ℤ} (h : InD (c - d)) :
    val g c ≠ val g d := by
  intro he; exact hv.val_ne_zero h (by rw [val_sub, he, sub_self])

/-- A valid family has distinct members. -/
lemma ValidFamily.injective {g : ι → G} (hv : ValidFamily g) : Function.Injective g := by
  intro a b hab
  by_contra hne
  have hD : InD (ind a - ind b) := by
    refine inD_of _ a ?_ ?_ (Or.inl fun m => ?_)
    · simp [ind, hne]
    · simp [Finset.sum_sub_distrib, sum_ind]
    · simp only [Pi.sub_apply, ind]; split_ifs <;> omega
  exact hv.val_ne hD (by rw [val_ind, val_ind, hab])

/-! ## T1: the difference lemma and its Count -/

/-- The index part of T1: `(a, b) = (c, d)` or `(a, b) = (d, c)`. -/
theorem ValidFamily.diff_eq_aux {g : ι → G} (hv : ValidFamily g) {a b c d : ι} (hab : a ≠ b)
    (hcd : c ≠ d) (h : g a - g b = g c - g d) : (a = c ∧ b = d) ∨ (a = d ∧ b = c) := by
  by_contra hn
  push Not at hn
  set v : ι → ℤ := ind a - ind b - ind c + ind d with hvdef
  have hval : val g v = 0 := by
    rw [hvdef, val_add, val_sub, val_sub, val_ind, val_ind, val_ind, val_ind, h]; abel
  have hent : ∀ m, v m = (if m = a then 1 else 0) - (if m = b then 1 else 0)
      - (if m = c then 1 else 0) + (if m = d then 1 else 0) := fun m => rfl
  have hsum : ∑ m, v m = 0 := by
    simp only [hvdef, Pi.add_apply, Pi.sub_apply, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      sum_ind]; ring
  have hD : InD v := by
    have hnz : v a ≠ 0 ∨ v b ≠ 0 := by
      by_cases hac : a = c
      · right; have hbd := hn.1 hac; rw [hent]; subst hac
        simp [Ne.symm hab, hbd]
      · left; rw [hent]; simp [hab, hac]; split_ifs <;> omega
    have hb : (∀ m, -1 ≤ v m) ∨ (∀ m, v m ≤ 1) := by
      by_cases had : a = d
      · left; have hbc := hn.2 had; intro m; rw [hent]
        split_ifs <;> simp_all
      · right; intro m; rw [hent]
        split_ifs <;> simp_all
    rcases hnz with h1 | h1
    · exact inD_of v a h1 hsum hb
    · exact inD_of v b h1 hsum hb
  exact hv.val_ne_zero hD hval

/-- **T1 (difference lemma).** "Let g_0, …, g_{n−1} be a valid family in G, and (a, b), (c, d)
ordered pairs of indices with a ≠ b, c ≠ d and g_a − g_b = g_c − g_d. Then (a, b) = (c, d), or
(a, b) = (d, c) and 2(g_a − g_b) = 0." -/
theorem ValidFamily.diff_eq {g : ι → G} (hv : ValidFamily g) {a b c d : ι} (hab : a ≠ b)
    (hcd : c ≠ d) (h : g a - g b = g c - g d) :
    (a = c ∧ b = d) ∨ (a = d ∧ b = c ∧ (2 : ℤ) • (g a - g b) = 0) := by
  rcases hv.diff_eq_aux hab hcd h with h1 | ⟨rfl, rfl⟩
  · exact Or.inl h1
  · refine Or.inr ⟨rfl, rfl, ?_⟩
    rw [two_zsmul]; nth_rewrite 2 [h]; abel

/-- **T1, Count.** With `k = #{2g_i}` and `G[2] = {x : 2x = 0}`, `n ≤ k + (|G[2]| − 1)`, that is,
`n − k ≤ |G[2]| − 1`. -/
theorem card_le_card_two_mul_add [Fintype G] [DecidableEq G] {g : ι → G} (hv : ValidFamily g) :
    Fintype.card ι ≤ (univ.image fun i => (2 : ℤ) • g i).card
      + ((univ.filter fun x : G => (2 : ℤ) • x = 0).card - 1) := by
  rcases isEmpty_or_nonempty ι with hι | hι
  · simp [Fintype.card_eq_zero]
  set f : ι → G := fun i => (2 : ℤ) • g i with hf
  set rep : ι → ι := fun i => Function.invFun f (f i) with hrepdef
  have hrep : ∀ i, f (rep i) = f i := fun i => Function.invFun_eq ⟨i, rfl⟩
  have hrep2 : ∀ i, rep (rep i) = rep i := fun i => by
    show Function.invFun f (f (rep i)) = Function.invFun f (f i); rw [hrep]
  set P := univ.filter fun i => rep i = i
  set Q := univ.filter fun i => ¬ rep i = i
  set T := univ.filter fun x : G => (2 : ℤ) • x = 0
  have hPQ : P.card + Q.card = Fintype.card ι := by
    rw [card_filter_add_card_filter_not, card_univ]
  have hP : P.card = (univ.image f).card := by
    have himg : P.image f = univ.image f := by
      ext u; simp only [mem_image, mem_univ, true_and, P, mem_filter]
      constructor
      · rintro ⟨i, -, rfl⟩; exact ⟨i, rfl⟩
      · rintro ⟨i, rfl⟩; exact ⟨rep i, hrep2 i, hrep i⟩
    rw [← himg, card_image_of_injOn]
    intro i hi i' hi' hii
    simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq, P] at hi hi'
    rw [← hi, ← hi']
    show Function.invFun f (f i) = Function.invFun f (f i'); rw [hii]
  have h0T : (0 : G) ∈ T := by simp [T]
  have hQ : Q.card ≤ (T.erase 0).card := by
    refine card_le_card_of_injOn (fun i => g (rep i) - g i) ?_ ?_
    · intro i hi
      simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq, Q] at hi
      simp only [coe_erase, coe_filter, mem_univ, true_and, Set.mem_sdiff, Set.mem_ofPred_eq,
        Set.mem_singleton_iff, T]
      refine ⟨?_, sub_ne_zero.mpr (hv.injective.ne hi)⟩
      rw [smul_sub]; exact sub_eq_zero.mpr (hrep i)
    · intro i hi i' hi' hii
      simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq, Q] at hi hi'
      rcases hv.diff_eq_aux hi hi' hii with ⟨-, h2⟩ | ⟨h1, h2⟩
      · exact h2
      · exact absurd (by rw [← h1, hrep2]) hi'
  rw [card_erase_of_mem h0T] at hQ
  change Fintype.card ι ≤ (univ.image f).card + (T.card - 1)
  omega

/-! ## T2 and R1: the anchor vectors -/

/-- `x_S = |S| e_j − 1_S` (for `S` not containing the anchor `j`). -/
def xv (j : ι) (S : Finset ι) : ι → ℤ := fun m => if m = j then (S.card : ℤ) else if m ∈ S then -1 else 0

/-- `y_i = 2e_j − 2e_i`. -/
def yv (j i : ι) : ι → ℤ := fun m => if m = j then 2 else if m = i then -2 else 0

lemma xv_empty (j : ι) : xv j ∅ = 0 := by funext m; simp [xv]

lemma sum_xv {j : ι} {S : Finset ι} (hj : j ∉ S) : ∑ m, xv j S m = 0 := by
  have : ∀ m, xv j S m = (if m = j then (S.card : ℤ) else 0) + (if m ∈ S then -1 else 0) := by
    intro m; unfold xv; by_cases h : m = j
    · subst h; simp [hj]
    · simp [h]
  simp only [this, sum_add_distrib, sum_ite_eq', mem_univ, ite_true]
  simp [Finset.sum_ite_mem]

lemma sum_yv {j i : ι} (hij : i ≠ j) : ∑ m, yv j i m = 0 := by
  have : ∀ m, yv j i m = (if m = j then (2 : ℤ) else 0) + (if m = i then -2 else 0) := by
    intro m; unfold yv; by_cases h : m = j
    · subst h; simp [Ne.symm hij]
    · simp [h]
  simp only [this, sum_add_distrib, sum_ite_eq', mem_univ, ite_true]; norm_num

lemma val_yv (g : ι → G) {j i : ι} (hij : i ≠ j) :
    val g (yv j i) = (2 : ℤ) • g j - (2 : ℤ) • g i := by
  have : yv j i = (2 : ℤ) • ind j - (2 : ℤ) • ind i := by
    funext m; simp only [yv, ind, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    by_cases h : m = j
    · subst h; simp [Ne.symm hij]
    · by_cases h' : m = i <;> simp [h, h', hij]
  rw [this, val_sub]
  simp [val, ind, ite_smul]

/-- Reflection: `x_all − x_S = x_{S^c}`. -/
lemma xv_reflect {j : ι} {S : Finset ι} (hS : S ⊆ univ.erase j) :
    xv j (univ.erase j) - xv j S = xv j (univ.erase j \ S) := by
  funext m
  have hc : ((univ.erase j \ S).card : ℤ) = ((univ.erase j).card : ℤ) - S.card := by
    rw [card_sdiff_of_subset hS, Nat.cast_sub (card_le_card hS)]
  simp only [Pi.sub_apply, xv]
  by_cases h : m = j
  · simp [h, hc]
  · by_cases hm : m ∈ S
    · simp [h, hm]
    · simp [h, hm]

/-- `x_S − x_T ∈ D` for distinct `S, T` missing the anchor (L3's anchor argument). -/
lemma inD_xv_sub {j : ι} {S T : Finset ι} (hS : j ∉ S) (hT : j ∉ T) (hST : S ≠ T) :
    InD (xv j S - xv j T) := by
  obtain ⟨m, hm⟩ : ∃ m, ¬ (m ∈ S ↔ m ∈ T) := by
    by_contra h; push Not at h; exact hST (Finset.ext h)
  have hmj : m ≠ j := by rintro rfl; exact hm ⟨fun h => absurd h hS, fun h => absurd h hT⟩
  refine inD_of _ m ?_ ?_ ?_
  · simp only [Pi.sub_apply, xv, hmj, if_false]
    by_cases h1 : m ∈ S <;> by_cases h2 : m ∈ T <;> simp_all
  · simp [Finset.sum_sub_distrib, sum_xv hS, sum_xv hT]
  · rcases le_total T.card S.card with h | h
    · left; intro i; simp only [Pi.sub_apply, xv]; split_ifs <;> omega
    · right; intro i; simp only [Pi.sub_apply, xv]; split_ifs <;> omega

/-- T2: `y_i − x_T ∈ D` for nonempty `T` missing the anchor. -/
lemma inD_yv_sub_xv {j i : ι} {T : Finset ι} (hij : i ≠ j) (hT : j ∉ T) (hne : T.Nonempty) :
    InD (yv j i - xv j T) := by
  have hc : (1 : ℤ) ≤ T.card := by exact_mod_cast hne.card_pos
  refine inD_of _ i ?_ ?_ (Or.inr fun m => ?_)
  · simp only [Pi.sub_apply, yv, xv, hij, if_false, ite_true]; split_ifs <;> omega
  · simp [Finset.sum_sub_distrib, sum_xv hT, sum_yv hij]
  · simp only [Pi.sub_apply, yv, xv]; split_ifs <;> omega

/-- R1 (2), cross terms: `x_all − y_l − y_i = z_l − y_i ∈ D` for `n ≥ 4`. -/
lemma inD_cross {j i l : ι} (hn : 4 ≤ Fintype.card ι) (hij : i ≠ j) (hlj : l ≠ j) :
    InD (xv j (univ.erase j) - yv j l - yv j i) := by
  have hc : (3 : ℤ) ≤ (univ.erase j).card := by
    rw [card_erase_of_mem (mem_univ _), card_univ]; omega
  have hjE : j ∉ univ.erase j := by simp
  refine inD_of _ i ?_ ?_ (Or.inl fun m => ?_)
  · simp only [Pi.sub_apply, yv, xv, hij, if_false, if_true, mem_erase, mem_univ, and_true,
      ne_eq, not_false_eq_true]
    split_ifs <;> omega
  · simp [Finset.sum_sub_distrib, sum_xv hjE, sum_yv hij, sum_yv hlj]
  · simp only [Pi.sub_apply, yv, xv, mem_erase, mem_univ, and_true, ne_eq]
    split_ifs <;> omega

/-! ## R1 -/

/-- **R1 (reflected doubling).** For a valid family of `n ≥ 4` members in a finite abelian group
`G`, `|G| ≥ 2^{n−1} + 2(k − 1)` with `k = #{2g_i}`: the sets `val(X)`, `val(Y) ∖ {0}` and
`val(Z) ∖ {val(x_all)}` are disjoint, of sizes `2^{n−1}`, `k − 1`, `k − 1`. -/
theorem r1_card [Fintype G] [DecidableEq G] {g : ι → G} (hv : ValidFamily g)
    (hn : 4 ≤ Fintype.card ι) :
    2 ^ (Fintype.card ι - 1) + 2 * ((univ.image fun i => (2 : ℤ) • g i).card - 1)
      ≤ Fintype.card G := by
  obtain ⟨j⟩ : Nonempty ι := Fintype.card_pos_iff.mp (by omega)
  set E := univ.erase j with hE
  set X := E.powerset.image (fun S => val g (xv j S))
  set W := univ.image (fun i => (2 : ℤ) • g j - (2 : ℤ) • g i)
  set Y := W.erase 0
  set Z := Y.image (fun w => val g (xv j E) - w)
  set k := (univ.image fun i => (2 : ℤ) • g i).card
  have hjS : ∀ S ∈ E.powerset, j ∉ S := fun S hS h => by
    have := mem_powerset.mp hS h; simp [E] at this
  have hX : X.card = 2 ^ (Fintype.card ι - 1) := by
    rw [card_image_of_injOn, card_powerset, hE, card_erase_of_mem (mem_univ _), card_univ]
    intro S hS T hT hST
    by_contra h
    exact hv.val_ne (inD_xv_sub (hjS S hS) (hjS T hT) h) hST
  have hW : W.card = k := by
    have : W = (univ.image fun i => (2 : ℤ) • g i).image (fun u => (2 : ℤ) • g j - u) := by
      rw [image_image]; rfl
    rw [this, card_image_of_injective _ (sub_right_injective)]
  have h0W : (0 : G) ∈ W := mem_image.mpr ⟨j, mem_univ _, sub_self _⟩
  have hY : Y.card = k - 1 := by rw [card_erase_of_mem h0W, hW]
  have hZ : Z.card = k - 1 := by rw [card_image_of_injective _ (sub_right_injective), hY]
  have memY : ∀ w ∈ Y, w ≠ 0 ∧ ∃ i, i ≠ j ∧ w = val g (yv j i) := by
    intro w hw
    obtain ⟨hw0, hwW⟩ := mem_erase.mp hw
    obtain ⟨i, -, rfl⟩ := mem_image.mp hwW
    have hij : i ≠ j := by rintro rfl; exact hw0 (sub_self _)
    exact ⟨hw0, i, hij, (val_yv g hij).symm⟩
  have core : ∀ i, i ≠ j → ∀ S ∈ E.powerset, val g (yv j i) = val g (xv j S) →
      val g (yv j i) = 0 := by
    intro i hij S hS h
    rcases S.eq_empty_or_nonempty with rfl | hne
    · rw [h, xv_empty, val_zero]
    · exact absurd h (hv.val_ne (inD_yv_sub_xv hij (hjS S hS) hne))
  have dXY : Disjoint X Y := by
    rw [disjoint_left]; intro x hx hy
    obtain ⟨S, hS, rfl⟩ := mem_image.mp hx
    obtain ⟨hw0, i, hij, hi⟩ := memY _ hy
    exact hw0 (hi.trans (core i hij S hS hi.symm))
  have dXZ : Disjoint X Z := by
    rw [disjoint_left]; intro x hx hz
    obtain ⟨S, hS, rfl⟩ := mem_image.mp hx
    obtain ⟨w, hw, hwx⟩ := mem_image.mp hz
    obtain ⟨hw0, i, hij, rfl⟩ := memY _ hw
    have hSE : S ⊆ E := mem_powerset.mp hS
    have h2 : val g (yv j i) = val g (xv j (E \ S)) := by
      rw [← xv_reflect hSE, val_sub, ← hwx]; abel
    exact hw0 (core i hij _ (mem_powerset.mpr sdiff_subset) h2)
  have dYZ : Disjoint Y Z := by
    rw [disjoint_left]; intro w hw hz
    obtain ⟨-, i, hij, rfl⟩ := memY _ hw
    obtain ⟨w', hw', hwx⟩ := mem_image.mp hz
    obtain ⟨-, l, hlj, rfl⟩ := memY _ hw'
    have := (inD_cross hn hij hlj)
    refine hv.val_ne_zero this ?_
    rw [val_sub, val_sub, ← hwx]; abel
  have hcard : (X ∪ Y ∪ Z).card = 2 ^ (Fintype.card ι - 1) + (k - 1) + (k - 1) := by
    rw [card_union_of_disjoint (disjoint_union_left.mpr ⟨dXZ, dYZ⟩),
      card_union_of_disjoint dXY, hX, hY, hZ]
  have := card_le_univ (X ∪ Y ∪ Z)
  omega

/-! ## The cyclic case -/

lemma zmod_two_torsion {N : ℕ} [NeZero N] (x : ZMod N) (hx : (2 : ℤ) • x = 0) :
    x = 0 ∨ x = ((N / 2 : ℕ) : ZMod N) := by
  have h2 : ((2 * x.val : ℕ) : ZMod N) = 0 := by
    push_cast; rw [ZMod.natCast_zmod_val]; rw [zsmul_eq_mul] at hx; exact_mod_cast hx
  rw [ZMod.natCast_eq_zero_iff] at h2
  obtain ⟨q, hq⟩ := h2
  have hlt := ZMod.val_lt x
  have hq2 : q < 2 := by
    by_contra h; push Not at h
    have : N * 2 ≤ N * q := Nat.mul_le_mul_left N h
    omega
  rw [← ZMod.natCast_zmod_val x]
  interval_cases q
  · left; have : x.val = 0 := by omega
    rw [this, Nat.cast_zero]
  · right; congr 1; omega

lemma zmod_two_torsion_odd {N : ℕ} [NeZero N] (hN : Odd N) (x : ZMod N)
    (hx : (2 : ℤ) • x = 0) : x = 0 := by
  have hu : IsUnit (2 : ZMod N) := by
    have := (ZMod.unitOfCoprime 2 (Nat.coprime_two_left.mpr hN)).isUnit
    simpa using this
  rw [zsmul_eq_mul] at hx
  exact (hu.mul_right_eq_zero).mp (by exact_mod_cast hx)

/-- The Statement's definition: `A` is valid mod `N` if the only `k ∈ ℤ_{≥0}^A` with
`Σ k_a = |A|` and `Σ k_a a ≡ Σ a (mod N)` is `k = (1, …, 1)`. -/
def Valid {N : ℕ} (A : Finset (ZMod N)) : Prop :=
  ∀ k : A → ℕ, ∑ a, k a = A.card → ∑ a, k a • (a : ZMod N) = ∑ a ∈ A, a → ∀ a, k a = 1

lemma Valid.validFamily {N : ℕ} {A : Finset (ZMod N)} (hv : Valid A) :
    ValidFamily (fun a : A => (a : ZMod N)) := by
  intro c hc0 hcs hcb hval
  set k : A → ℕ := fun a => (c a + 1).toNat
  have hk : ∀ a, (k a : ℤ) = c a + 1 := fun a => Int.toNat_of_nonneg (by have := hcb a; omega)
  have h1 : ∑ a, k a = A.card := by
    have : ((∑ a, k a : ℕ) : ℤ) = A.card := by
      push_cast; simp only [hk, sum_add_distrib, hcs]; simp
    exact_mod_cast this
  have h2 : ∑ a, k a • (a : ZMod N) = ∑ a ∈ A, a := by
    have : ∀ a : A, k a • (a : ZMod N) = c a • (a : ZMod N) + (a : ZMod N) := by
      intro a; rw [← natCast_zsmul, hk, add_smul, one_smul]
    simp only [this, sum_add_distrib]
    rw [show (∑ a : A, c a • (a : ZMod N)) = 0 from hval, zero_add]
    exact Finset.sum_coe_sort A (fun a => a)
  have h3 := hv k h1 h2
  apply hc0; funext a; have := hk a; rw [h3 a] at this; simp at this ⊢; omega

/-- **R1, cyclic corollary** (`notes/min-modulus.md`, Attack on #129, Corollaries): "For
`G = ℤ_N` and `n ≥ 4`: `N ≥ 2^{n−1} + 2n − 2` if `N` is odd (`k = n`), and
`N ≥ 2^{n−1} + 2n − 4` if `N` is even (`k ≥ n − 1`)." Here `N ≥ 1` (`NeZero N`) and `A` is a
valid set of `n` residues mod `N` in the Statement's sense (`Valid`). -/
theorem min_modulus_r1 (N n : ℕ) [NeZero N] (hn : 4 ≤ n) (A : Finset (ZMod N))
    (hA : A.card = n) (hv : Valid A) :
    (Odd N → 2 ^ (n - 1) + 2 * n - 2 ≤ N) ∧ (Even N → 2 ^ (n - 1) + 2 * n - 4 ≤ N) := by
  have hF := hv.validFamily
  have hcard : Fintype.card A = n := by rw [Fintype.card_coe, hA]
  have hR := r1_card hF (by omega)
  have hC := card_le_card_two_mul_add hF
  rw [hcard, ZMod.card] at hR
  rw [hcard] at hC
  set k := (univ.image fun i : A => (2 : ℤ) • (i : ZMod N)).card
  set T := univ.filter fun x : ZMod N => (2 : ℤ) • x = 0
  constructor
  · intro hN
    have hT : T.card ≤ 1 := by
      rw [card_le_one]; intro a ha b hb
      simp only [T, mem_filter, mem_univ, true_and] at ha hb
      rw [zmod_two_torsion_odd hN a ha, zmod_two_torsion_odd hN b hb]
    omega
  · intro _
    have hT : T.card ≤ 2 := by
      refine (card_le_card (show T ⊆ {0, ((N / 2 : ℕ) : ZMod N)} from ?_)).trans card_le_two
      intro x hx
      simp only [T, mem_filter, mem_univ, true_and] at hx
      rcases zmod_two_torsion x hx with h | h <;> simp [h]
    omega

end MinModulusR1
