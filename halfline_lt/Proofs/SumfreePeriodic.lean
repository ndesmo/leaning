import Mathlib

/-!
# Conjecture 4′: the 3-sumfree sequences `S_{1,d−1,2d−1}` for `d ≥ 6`

Progress note (issue #182): this file formalizes the Theorem of "Proof of Conjecture 4′" in
`notes/sumfree-periodic.md` (steps P0–P7). See the progress list at the end of this docstring.

Notation, as in the notes. `m = 8d − 3`, `J = [2d − 2, 3d − 3]`, and
`Σ = {1, d − 1} ∪ [2d − 1, 3d − 2] ∪ {4d − 1} ∪ {z > m : z mod m ∈ J}` (`Sig d` below).
A "3-sum" of a set `X` is a sum of three *different* elements of `X`; we write it with the
summands in increasing order, `a < b < c` (`IsSum3`).

The greedy strict 3-sumfree sequence with initial values `f < g < h` ([vBB26] §1: "for n > t let
sn be the smallest integer exceeding sn−1 that is not equal to the sum of t different previous
elements in the sequence", with t = 3) is built by `terms f g h`: after `n` steps it holds the
finite set of the terms so far and the last term; the next term is `next X p`, the least `t > p`
that is not a 3-sum of `X`. `greedySet f g h` is the set of all terms (the range of the sequence).

Progress:
- P0 (`greedySet_eq`): the greedy set is the unique set with the given initial segment and the
  static property `z ∈ S ↔ z ∉ 3^∧(S ∩ [1, z − 1])` above `h`. Proved.
- P1–P3 (`not_isSum3_of_mem`): no element of `Σ` that is `≥ 2d` is a 3-sum of `Σ`. Proved.
- P4–P7 (`isSum3_of_not_mem`): every `z ≥ 2d` outside `Σ` is a 3-sum of `Σ`. Proved.
- Theorem (`greedySet_eq_sig`). Proved.
- Left: the Corollary ((k, p, m) = (d + 3, d, 8d − 3)), which issue #182 calls optional.
-/

namespace SumfreePeriodic

/-- `z` is a sum of three different elements of `X` (listed in increasing order). -/
def IsSum3 (X : Set ℕ) (z : ℕ) : Prop :=
  ∃ a b c, a ∈ X ∧ b ∈ X ∧ c ∈ X ∧ a < b ∧ b < c ∧ a + b + c = z

lemma IsSum3.mono {X Y : Set ℕ} (hXY : X ⊆ Y) {z : ℕ} (h : IsSum3 X z) : IsSum3 Y z := by
  obtain ⟨a, b, c, ha, hb, hc, hab, hbc, hs⟩ := h
  exact ⟨a, b, c, hXY ha, hXY hb, hXY hc, hab, hbc, hs⟩

/-- A finite set has only finitely many 3-sums, so some `t > p` is not one. -/
lemma exists_next (X : Finset ℕ) (p : ℕ) : ∃ t, p < t ∧ ¬ IsSum3 (X : Set ℕ) t := by
  refine ⟨p + ∑ x ∈ X, x + 1, by omega, ?_⟩
  rintro ⟨a, b, c, ha, hb, hc, hab, hbc, hs⟩
  have hsub : ({a, b, c} : Finset ℕ) ⊆ X := by
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl <;> assumption
  have h1 := Finset.sum_le_sum_of_subset (f := id) hsub
  rw [Finset.sum_insert (by simp; omega), Finset.sum_insert (by simp; omega),
    Finset.sum_singleton] at h1
  simp only [id] at h1
  omega

open Classical in
/-- The next term: the least integer exceeding `p` that is not a 3-sum of `X`. -/
noncomputable def next (X : Finset ℕ) (p : ℕ) : ℕ := Nat.find (exists_next X p)

lemma next_spec (X : Finset ℕ) (p : ℕ) : p < next X p ∧ ¬ IsSum3 (X : Set ℕ) (next X p) := by
  classical
  unfold next
  convert Nat.find_spec (exists_next X p)

lemma next_min (X : Finset ℕ) (p t : ℕ) (hpt : p < t) (ht : ¬ IsSum3 (X : Set ℕ) t) :
    next X p ≤ t := by
  classical
  unfold next
  convert Nat.find_min' (exists_next X p) ⟨hpt, ht⟩

/-- After `n` steps: the set of terms so far and the last term. Starts from `{f, g, h}`, `h`. -/
noncomputable def terms (f g h : ℕ) : ℕ → Finset ℕ × ℕ
  | 0 => ({f, g, h}, h)
  | n + 1 =>
    (insert (next (terms f g h n).1 (terms f g h n).2) (terms f g h n).1,
      next (terms f g h n).1 (terms f g h n).2)

/-- The range of the greedy strict 3-sumfree sequence `S_{f,g,h}`. -/
def greedySet (f g h : ℕ) : Set ℕ := {z | ∃ n, z ∈ (terms f g h n).1}

section P0

variable {f g h : ℕ} (S : Set ℕ)

lemma terms_inv (hfh : f ≤ h) (hgh : g ≤ h)
    (h0 : ∀ z, z ≤ h → (z ∈ S ↔ z = f ∨ z = g ∨ z = h))
    (hstep : ∀ z, h < z → (z ∈ S ↔ ¬ IsSum3 {y | y ∈ S ∧ y < z} z))
    (hunb : ∀ n, ∃ z ∈ S, n < z) (n : ℕ) :
    h + n ≤ (terms f g h n).2 ∧
      ∀ y, y ∈ (terms f g h n).1 ↔ (y ∈ S ∧ y ≤ (terms f g h n).2) := by
  classical
  induction n with
  | zero =>
    refine ⟨by simp [terms], fun y => ?_⟩
    simp only [terms, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · intro hy
      have hyh : y ≤ h := by omega
      exact ⟨(h0 y hyh).2 hy, hyh⟩
    · rintro ⟨hyS, hyh⟩
      exact (h0 y hyh).1 hyS
  | succ n ih =>
    obtain ⟨ihp, ihX⟩ := ih
    set X := (terms f g h n).1 with hX
    set p := (terms f g h n).2 with hp
    have hT : terms f g h (n + 1) = (insert (next X p) X, next X p) := rfl
    rw [hT]
    -- `u`: the least element of `S` above `p`.
    obtain ⟨u, hu, hmin⟩ : ∃ u, (u ∈ S ∧ p < u) ∧ ∀ y, y ∈ S → p < y → u ≤ y :=
      ⟨Nat.find (hunb p), Nat.find_spec (hunb p), fun y hyS hpy =>
        Nat.find_min' (hunb p) ⟨hyS, hpy⟩⟩
    have hbelow : ∀ y, y ∈ S → y < u → y ∈ X := fun y hyS hyu => by
      rw [ihX]
      refine ⟨hyS, ?_⟩
      by_contra hc
      have := hmin y hyS (by omega)
      omega
    have huX : ¬ IsSum3 (X : Set ℕ) u := by
      have h1 := (hstep u (by omega)).1 hu.1
      intro h2
      apply h1
      refine h2.mono fun y hy => ?_
      have := (ihX y).1 hy
      exact ⟨this.1, by omega⟩
    have ht := next_spec X p
    have htu : next X p ≤ u := next_min X p u hu.2 huX
    have hteq : next X p = u := by
      by_contra hne
      have hlt : next X p < u := lt_of_le_of_ne htu hne
      have htS : next X p ∉ S := fun hS => by
        have := hmin _ hS ht.1
        omega
      have h1 : IsSum3 {y | y ∈ S ∧ y < next X p} (next X p) := by
        by_contra hc
        exact htS ((hstep _ (by omega)).2 hc)
      exact ht.2 (h1.mono fun y (hy : y ∈ {y | y ∈ S ∧ y < next X p}) =>
        hbelow y hy.1 (by have := hy.2; omega))
    rw [hteq]
    refine ⟨by omega, fun y => ?_⟩
    simp only [Finset.mem_insert]
    constructor
    · rintro (rfl | hy)
      · exact ⟨hu.1, le_rfl⟩
      · have := (ihX y).1 hy
        exact ⟨this.1, by omega⟩
    · rintro ⟨hyS, hyu⟩
      rcases lt_or_eq_of_le hyu with hlt | rfl
      · exact Or.inr (hbelow y hyS hlt)
      · exact Or.inl rfl

/-- **P0** (`notes/sumfree-periodic.md`, "Proof of Conjecture 4′", P0): "S = S_{1,d−1,2d−1} is
the unique set with S ∩ [1, 2d − 1] = {1, d − 1, 2d − 1} and, for every z ≥ 2d,
z ∈ S ⟺ z ∉ 3^∧(S ∩ [1, z − 1])", here for general initial values `f, g ≤ h`, with `S`
unbounded. -/
theorem greedySet_eq (hfh : f ≤ h) (hgh : g ≤ h)
    (h0 : ∀ z, z ≤ h → (z ∈ S ↔ z = f ∨ z = g ∨ z = h))
    (hstep : ∀ z, h < z → (z ∈ S ↔ ¬ IsSum3 {y | y ∈ S ∧ y < z} z))
    (hunb : ∀ n, ∃ z ∈ S, n < z) :
    greedySet f g h = S := by
  ext z
  constructor
  · rintro ⟨n, hn⟩
    exact (((terms_inv S hfh hgh h0 hstep hunb n).2 z).1 hn).1
  · intro hz
    have := terms_inv S hfh hgh h0 hstep hunb z
    exact ⟨z, (this.2 z).2 ⟨hz, by omega⟩⟩

end P0

/-- `Σ = {1, d − 1} ∪ [2d − 1, 3d − 2] ∪ {4d − 1} ∪ {z > m : z mod m ∈ J}`, with `m = 8d − 3`
and `J = [2d − 2, 3d − 3]` (`notes/sumfree-periodic.md`, issue #182). -/
def Sig (d : ℕ) : Set ℕ :=
  {z | z = 1 ∨ z = d - 1 ∨ (2 * d - 1 ≤ z ∧ z ≤ 3 * d - 2) ∨ z = 4 * d - 1 ∨
    (8 * d - 3 < z ∧ 2 * d - 2 ≤ z % (8 * d - 3) ∧ z % (8 * d - 3) ≤ 3 * d - 3)}

section Sig

variable {d : ℕ}

lemma mem_weak {z : ℕ} (hz : z ∈ Sig d) :
    z = 1 ∨ z = d - 1 ∨ (2 * d - 1 ≤ z ∧ z ≤ 3 * d - 2) ∨ z = 4 * d - 1 ∨ 8 * d - 3 < z := by
  rcases hz with h | h | h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · exact Or.inr (Or.inr (Or.inl h))
  · exact Or.inr (Or.inr (Or.inr (Or.inl h)))
  · exact Or.inr (Or.inr (Or.inr (Or.inr h.1)))

lemma mem_A {z : ℕ} (hz : z = 1 ∨ z = d - 1 ∨ (2 * d - 1 ≤ z ∧ z ≤ 3 * d - 2) ∨ z = 4 * d - 1) :
    z ∈ Sig d := by
  rcases hz with h | h | h | h
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · exact Or.inr (Or.inr (Or.inl h))
  · exact Or.inr (Or.inr (Or.inr (Or.inl h)))

/-- An element `m·j + ρ` with `j ≥ 1` and `ρ ∈ J` is in `Σ`. -/
lemma mem_T (hd : 3 ≤ d) {j ρ : ℕ} (hj : 1 ≤ j) (hρ1 : 2 * d - 2 ≤ ρ) (hρ2 : ρ ≤ 3 * d - 3) :
    ρ + (8 * d - 3) * j ∈ Sig d := by
  have hmj : 8 * d - 3 ≤ (8 * d - 3) * j := Nat.le_mul_of_pos_right _ hj
  have hmod : (ρ + (8 * d - 3) * j) % (8 * d - 3) = ρ := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
  refine Or.inr (Or.inr (Or.inr (Or.inr ⟨by omega, ?_, ?_⟩))) <;> omega

/-- **P1** (residues): every `x ∈ Σ` is congruent mod `m` to some `ρ ∈ {1, d − 1, 4d − 1} ∪
[2d − 2, 3d − 2]`, and each of `1, d − 1, 3d − 2, 4d − 1` is the residue of itself only. -/
lemma residue (hd : 3 ≤ d) {x : ℕ} (hx : x ∈ Sig d) :
    ∃ ρ, x % (8 * d - 3) = ρ % (8 * d - 3) ∧
      ((ρ = 1 ∧ x = 1) ∨ (ρ = d - 1 ∧ x = d - 1) ∨ (ρ = 3 * d - 2 ∧ x = 3 * d - 2) ∨
        (ρ = 4 * d - 1 ∧ x = 4 * d - 1) ∨ (2 * d - 2 ≤ ρ ∧ ρ ≤ 3 * d - 3)) := by
  rcases hx with h | h | h | h | ⟨_, h1, h2⟩
  · exact ⟨x, rfl, by omega⟩
  · exact ⟨x, rfl, by omega⟩
  · exact ⟨x, rfl, by omega⟩
  · exact ⟨x, rfl, by omega⟩
  · exact ⟨x % (8 * d - 3), (Nat.mod_mod _ _).symm, by omega⟩

/-- A residue sum `s ∈ [3d − 2, 10d − 6]` is not in `J` mod `m`. -/
lemma mod_not_J (hd : 3 ≤ d) {s : ℕ} (h1 : 3 * d - 2 ≤ s) (h2 : s ≤ 10 * d - 6) :
    s % (8 * d - 3) < 2 * d - 2 ∨ 3 * d - 3 < s % (8 * d - 3) := by
  rcases lt_or_ge s (8 * d - 3) with hs | hs
  · rw [Nat.mod_eq_of_lt hs]; omega
  · rw [Nat.mod_eq_sub_mod hs, Nat.mod_eq_of_lt (by omega)]; omega

/-- **P1–P3** (survival): no element `z ≥ 2d` of `Σ` is a 3-sum of `Σ`. -/
theorem not_isSum3_of_mem (hd : 3 ≤ d) {z : ℕ} (hz : z ∈ Sig d) (hz2 : 2 * d ≤ z) :
    ¬ IsSum3 (Sig d) z := by
  rintro ⟨a, b, c, ha, hb, hc, hab, hbc, hs⟩
  by_cases hspecial : z = 3 * d - 2 ∨ z = 4 * d - 1
  · -- P3
    have := mem_weak ha
    have := mem_weak hb
    have := mem_weak hc
    omega
  · -- P2
    obtain ⟨ρa, hra, ha'⟩ := residue hd ha
    obtain ⟨ρb, hrb, hb'⟩ := residue hd hb
    obtain ⟨ρc, hrc, hc'⟩ := residue hd hc
    have hlo : 3 * d - 2 ≤ ρa + ρb + ρc := by omega
    have hhi : ρa + ρb + ρc ≤ 10 * d - 6 := by omega
    have hzmod : z % (8 * d - 3) = (ρa + ρb + ρc) % (8 * d - 3) := by
      have h := Nat.ModEq.add (Nat.ModEq.add (hra : a ≡ ρa [MOD 8 * d - 3])
        (hrb : b ≡ ρb [MOD 8 * d - 3])) (hrc : c ≡ ρc [MOD 8 * d - 3])
      rw [hs] at h
      exact h
    have hnot := mod_not_J hd hlo hhi
    rw [← hzmod] at hnot
    rcases hz with h | h | h | h | ⟨_, h1, h2⟩
    · omega
    · omega
    · have : z % (8 * d - 3) = z := Nat.mod_eq_of_lt (by omega)
      omega
    · omega
    · omega

/-- Two different elements of `I0 = [2d − 1, 3d − 2]` with a given sum in `[4d − 1, 6d − 5]`. -/
lemma pair_I0 {s : ℕ} (h1 : 4 * d - 1 ≤ s) (h2 : s ≤ 6 * d - 5) (hd : 1 ≤ d) :
    ∃ x y, 2 * d - 1 ≤ x ∧ x < y ∧ y ≤ 3 * d - 2 ∧ x + y = s := by
  refine ⟨(s - 1) / 2, s - (s - 1) / 2, ?_, ?_, ?_, ?_⟩ <;> omega

/-- **P5** (exclusion in the first block; uses `d ≥ 6`): every `z ∈ [3d − 1, 4d − 2] ∪
[4d, 10d − 6]` is a 3-sum of `Σ`. -/
theorem isSum3_first (hd : 6 ≤ d) {z : ℕ} (h1 : 3 * d - 1 ≤ z) (h2 : z ≤ 10 * d - 6)
    (h3 : z ≠ 4 * d - 1) : IsSum3 (Sig d) z := by
  have hI0 : ∀ x, 2 * d - 1 ≤ x → x ≤ 3 * d - 2 → x ∈ Sig d := fun x hx1 hx2 =>
    mem_A (Or.inr (Or.inr (Or.inl ⟨hx1, hx2⟩)))
  have h1S : (1 : ℕ) ∈ Sig d := mem_A (Or.inl rfl)
  have hdS : d - 1 ∈ Sig d := mem_A (Or.inr (Or.inl rfl))
  have h4S : 4 * d - 1 ∈ Sig d := mem_A (Or.inr (Or.inr (Or.inr rfl)))
  by_cases c1 : z ≤ 4 * d - 2
  · exact ⟨1, d - 1, z - d, h1S, hdS, hI0 _ (by omega) (by omega), by omega, by omega, by omega⟩
  by_cases c2 : z ≤ 6 * d - 4
  · obtain ⟨x, y, hx, hxy, hy, hs⟩ :=
      pair_I0 (d := d) (s := z - 1) (by omega) (by omega) (by omega)
    exact ⟨1, x, y, h1S, hI0 x hx (by omega), hI0 y (by omega) hy, by omega, hxy, by omega⟩
  by_cases c3 : z ≤ 7 * d - 6
  · obtain ⟨x, y, hx, hxy, hy, hs⟩ :=
      pair_I0 (d := d) (s := z - (d - 1)) (by omega) (by omega) (by omega)
    exact ⟨d - 1, x, y, hdS, hI0 x hx (by omega), hI0 y (by omega) hy, by omega, hxy, by omega⟩
  by_cases c4 : z ≤ 9 * d - 9
  · -- `x = ⌊(z − 3)/3⌋`, then split `z − x` as in `pair_I0`.
    obtain ⟨x, hx⟩ : ∃ x, x = (z - 3) / 3 := ⟨_, rfl⟩
    obtain ⟨y, hy⟩ : ∃ y, y = (z - x - 1) / 2 := ⟨_, rfl⟩
    refine ⟨x, y, z - x - y, hI0 _ (by omega) (by omega),
      hI0 _ (by omega) (by omega), hI0 _ (by omega) (by omega), by omega, by omega, by omega⟩
  · obtain ⟨x, y, hx, hxy, hy, hs⟩ :=
      pair_I0 (d := d) (s := z - (4 * d - 1)) (by omega) (by omega) (by omega)
    exact ⟨x, y, 4 * d - 1, hI0 x hx (by omega), hI0 y (by omega) hy, h4S, hxy, by omega,
      by omega⟩

/-- **P6** (pair sums of `A`): for `r ∈ [3d − 2, 10d − 6]` there are `a < b` in
`A = {1, d − 1} ∪ I0 ∪ {4d − 1}` with `a + b ∈ W_r = [r − 3d + 3, r − 2d + 2]`. -/
lemma conj4_window (hd : 6 ≤ d) {r : ℕ} (h1 : 3 * d - 2 ≤ r) (h2 : r ≤ 10 * d - 6) :
    ∃ a b, a ∈ Sig d ∧ b ∈ Sig d ∧ a < b ∧ b ≤ 4 * d - 1 ∧
      r + 3 ≤ a + b + 3 * d ∧ a + b + 2 * d ≤ r + 2 := by
  have hI0 : ∀ x, 2 * d - 1 ≤ x → x ≤ 3 * d - 2 → x ∈ Sig d := fun x hx1 hx2 =>
    mem_A (Or.inr (Or.inr (Or.inl ⟨hx1, hx2⟩)))
  have h1S : (1 : ℕ) ∈ Sig d := mem_A (Or.inl rfl)
  have hdS : d - 1 ∈ Sig d := mem_A (Or.inr (Or.inl rfl))
  have h4S : 4 * d - 1 ∈ Sig d := mem_A (Or.inr (Or.inr (Or.inr rfl)))
  by_cases c1 : r ≤ 4 * d - 3
  · exact ⟨1, d - 1, h1S, hdS, by omega, by omega, by omega, by omega⟩
  by_cases c2 : r ≤ 5 * d - 3
  · exact ⟨1, r - 2 * d + 1, h1S, hI0 _ (by omega) (by omega), by omega, by omega, by omega,
      by omega⟩
  by_cases c3 : r ≤ 6 * d - 3
  · exact ⟨d - 1, r - 3 * d + 1, hdS, hI0 _ (by omega) (by omega), by omega, by omega, by omega,
      by omega⟩
  by_cases c4 : r ≤ 9 * d - 8
  · obtain ⟨x, y, hx, hxy, hy, hs⟩ :=
      pair_I0 (d := d) (s := min (r - 2 * d + 1) (6 * d - 5)) (by omega) (by omega)
        (by omega)
    exact ⟨x, y, hI0 x hx (by omega), hI0 y (by omega) hy, hxy, by omega, by omega, by omega⟩
  · exact ⟨max (r - 3 * d + 3) (6 * d - 2) - (4 * d - 1), 4 * d - 1, hI0 _ (by omega) (by omega),
      h4S, by omega, le_rfl, by omega, by omega⟩

/-- **P7** (exclusion in every later block): for `j ≥ 1` and `r ∈ [3d − 2, 10d − 6]`,
`jm + r` is a 3-sum of `Σ`. -/
theorem isSum3_later (hd : 6 ≤ d) {j r : ℕ} (hj : 1 ≤ j) (h1 : 3 * d - 2 ≤ r)
    (h2 : r ≤ 10 * d - 6) : IsSum3 (Sig d) (r + (8 * d - 3) * j) := by
  obtain ⟨a, b, ha, hb, hab, hb4, hw1, hw2⟩ := conj4_window hd h1 h2
  have hmj : 8 * d - 3 ≤ (8 * d - 3) * j := Nat.le_mul_of_pos_right _ hj
  refine ⟨a, b, (r - (a + b)) + (8 * d - 3) * j, ha, hb,
    mem_T (by omega) hj (by omega) (by omega), hab, by omega, by omega⟩

/-- **P4 with P5 and P7** (exclusion): every `z ≥ 2d` outside `Σ` is a 3-sum of `Σ`. -/
theorem isSum3_of_not_mem (hd : 6 ≤ d) {z : ℕ} (hz : z ∉ Sig d) (hz2 : 2 * d ≤ z) :
    IsSum3 (Sig d) z := by
  have hA : ¬ (z = 1 ∨ z = d - 1 ∨ (2 * d - 1 ≤ z ∧ z ≤ 3 * d - 2) ∨ z = 4 * d - 1) :=
    fun h => hz (mem_A h)
  by_cases hsmall : z ≤ 10 * d - 6
  · exact isSum3_first hd (by omega) hsmall (by omega)
  have hJ : ¬ (2 * d - 2 ≤ z % (8 * d - 3) ∧ z % (8 * d - 3) ≤ 3 * d - 3) := fun h =>
    hz (Or.inr (Or.inr (Or.inr (Or.inr ⟨by omega, h⟩))))
  obtain ⟨q, r, hdm, hlt, hJ'⟩ : ∃ q r, r + (8 * d - 3) * q = z ∧ r < 8 * d - 3 ∧
      ¬ (2 * d - 2 ≤ r ∧ r ≤ 3 * d - 3) :=
    ⟨z / (8 * d - 3), z % (8 * d - 3), Nat.mod_add_div z _, Nat.mod_lt _ (by omega), hJ⟩
  rcases q with _ | q
  · rw [mul_zero] at hdm
    omega
  by_cases hr : 3 * d - 2 ≤ r
  · rw [← hdm]
    exact isSum3_later hd (by omega) hr (by omega)
  · -- `r < 2d − 2`, so `q ≥ 1` here and `z = (r + m) + m q`.
    rcases q with _ | k
    · rw [zero_add, mul_one] at hdm
      omega
    have hz' : z = (r + (8 * d - 3)) + (8 * d - 3) * (k + 1) := by
      rw [← hdm]; ring
    rw [hz']
    exact isSum3_later hd (by omega) (by omega) (by omega)

/-- **Theorem (Conjecture 4′)** (`notes/sumfree-periodic.md`, "Proof of Conjecture 4′"): "For
every d ≥ 6, S_{1,d−1,2d−1} = Σ", where `Σ = {1, d − 1} ∪ [2d − 1, 3d − 2] ∪ {4d − 1} ∪
{z > m : z mod m ∈ J}`, `m = 8d − 3`, `J = [2d − 2, 3d − 3]`, and `S_{1,d−1,2d−1}` is the range of
the greedy strict 3-sumfree sequence with initial values `1 < d − 1 < 2d − 1`. -/
theorem greedySet_eq_sig (d : ℕ) (hd : 6 ≤ d) : greedySet 1 (d - 1) (2 * d - 1) = Sig d := by
  apply greedySet_eq (Sig d) (by omega) (by omega)
  · intro z hz
    constructor
    · intro h
      have := mem_weak h
      omega
    · intro h
      exact mem_A (by omega)
  · intro z hz
    have hiff : IsSum3 {y | y ∈ Sig d ∧ y < z} z ↔ IsSum3 (Sig d) z := by
      constructor
      · exact fun h => h.mono fun y (hy : y ∈ {y | y ∈ Sig d ∧ y < z}) => hy.1
      · rintro ⟨a, b, c, ha, hb, hc, hab, hbc, hs⟩
        exact ⟨a, b, c, ⟨ha, by omega⟩, ⟨hb, by omega⟩, ⟨hc, by omega⟩, hab, hbc, hs⟩
    rw [hiff]
    constructor
    · exact fun h => not_isSum3_of_mem (by omega) h (by omega)
    · intro h
      by_contra hn
      exact h (isSum3_of_not_mem hd hn (by omega))
  · intro n
    refine ⟨(2 * d - 2) + (8 * d - 3) * (n + 1), mem_T (by omega) (by omega) le_rfl (by omega), ?_⟩
    have : n + 1 ≤ (8 * d - 3) * (n + 1) := Nat.le_mul_of_pos_left _ (by omega)
    omega

end Sig

end SumfreePeriodic
