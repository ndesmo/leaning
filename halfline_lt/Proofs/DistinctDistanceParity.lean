import Mathlib

/-!
# The parity lower bound for distinct Hamming distances in the cube

Issue #208 (part of #170), notes `notes/distinct-distance-cube.md`, LEDGER row DD1.

Progress note: complete. `L_le_of_distinct` proves N(m) ≥ L(m) for every m, and `L_values`
proves L = 1, 3, 6, 11, 15, 22, 29, 36, 47 for m = 2..10 (kernel `decide`); nothing is left.

From the notes (Statement):

> **Parity bound L(m)**: split the points by weight parity into classes of sizes a + b = m.
> Cross distances are odd, within-class distances even, so ab ≤ ⌈n/2⌉ and
> C(a,2) + C(b,2) ≤ ⌊n/2⌋. L(m) is the least n ≥ C(m,2) for which some a + b = m satisfies both.

Here `⌈n/2⌉ = (n + 1) / 2` and `⌊n/2⌋ = n / 2` in natural-number division, and `b = m - a`.
-/

namespace DistinctDistanceParity

/-- The condition defining `L(m)`: `n ≥ C(m,2)` and some split `a + b = m` has
`a b ≤ ⌈n/2⌉` and `C(a,2) + C(b,2) ≤ ⌊n/2⌋`. -/
def ParityOK (m n : ℕ) : Prop :=
  m.choose 2 ≤ n ∧ ∃ a ≤ m, a * (m - a) ≤ (n + 1) / 2 ∧ a.choose 2 + (m - a).choose 2 ≤ n / 2

theorem exists_parityOK (m : ℕ) : ∃ n, ParityOK m n := by
  refine ⟨2 * m.choose 2, by omega, m, le_rfl, by simp, ?_⟩
  have : (m - m).choose 2 = 0 := by simp
  omega

open Classical in
/-- `L(m)`: the least `n ≥ C(m,2)` for which some `a + b = m` satisfies `a b ≤ ⌈n/2⌉` and
`C(a,2) + C(b,2) ≤ ⌊n/2⌋` (notes, "Parity bound L(m)"). -/
noncomputable def L (m : ℕ) : ℕ := Nat.find (exists_parityOK m)

/-- Pairs `(i, j)` with `i < j` in `s ×ˢ s` number `C(|s|, 2)`. -/
theorem card_lt_pairs {α : Type*} [LinearOrder α] (s : Finset α) :
    ((s ×ˢ s).filter (fun x => x.1 < x.2)).card = s.card.choose 2 := by
  have h1 : s.offDiag = (s ×ˢ s).filter (fun x => x.1 < x.2) ∪
      (s ×ˢ s).filter (fun x => x.2 < x.1) := by
    ext ⟨a, b⟩
    simp only [Finset.mem_offDiag, Finset.mem_union, Finset.mem_filter, Finset.mem_product]
    constructor
    · rintro ⟨ha, hb, hab⟩
      rcases lt_or_gt_of_ne hab with h | h
      · exact Or.inl ⟨⟨ha, hb⟩, h⟩
      · exact Or.inr ⟨⟨ha, hb⟩, h⟩
    · rintro (⟨⟨ha, hb⟩, h⟩ | ⟨⟨ha, hb⟩, h⟩)
      · exact ⟨ha, hb, h.ne⟩
      · exact ⟨ha, hb, h.ne'⟩
  have h2 : Disjoint ((s ×ˢ s).filter (fun x => x.1 < x.2))
      ((s ×ˢ s).filter (fun x => x.2 < x.1)) :=
    Finset.disjoint_filter.2 (fun x _ h h' => lt_asymm h h')
  have h3 : ((s ×ˢ s).filter (fun x => x.2 < x.1)).card =
      ((s ×ˢ s).filter (fun x => x.1 < x.2)).card := by
    refine Finset.card_nbij' Prod.swap Prod.swap ?_ ?_ ?_ ?_
    · intro x hx
      simp only [Finset.coe_filter, Finset.mem_product, Set.mem_ofPred_eq] at hx ⊢
      exact ⟨⟨hx.1.2, hx.1.1⟩, hx.2⟩
    · intro x hx
      simp only [Finset.coe_filter, Finset.mem_product, Set.mem_ofPred_eq] at hx ⊢
      exact ⟨⟨hx.1.2, hx.1.1⟩, hx.2⟩
    · intro x _; simp
    · intro x _; simp
  have h4 := Finset.offDiag_card s
  rw [h1, Finset.card_union_of_disjoint h2, h3, ← Nat.mul_sub_one] at h4
  rw [Nat.choose_two_right]
  omega

/-- Number of `true` coordinates. -/
def wt {n : ℕ} (x : Fin n → Bool) : ℕ := (Finset.univ.filter fun k => x k = true).card

theorem hammingDist_add_two {n : ℕ} (x y : Fin n → Bool) :
    hammingDist x y + 2 * (Finset.univ.filter fun k => x k = true ∧ y k = true).card =
      wt x + wt y := by
  unfold hammingDist wt
  simp only [Finset.card_filter, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  cases x k <;> cases y k <;> simp

theorem hammingDist_mod_two {n : ℕ} (x y : Fin n → Bool) :
    hammingDist x y % 2 = (wt x + wt y) % 2 := by
  have := hammingDist_add_two x y
  omega

/-- **Parity bound** (notes, "Parity bound L(m)"; LEDGER DD1): if `{0,1}^n` contains `m`
distinct points whose `C(m,2)` pairwise Hamming distances are all distinct, then `n` satisfies
the defining condition of `L(m)`. -/
theorem parityOK_of_distinct {m n : ℕ} (p : Fin m → Fin n → Bool) (hinj : Function.Injective p)
    (hd : ∀ i j k l : Fin m, i < j → k < l →
      hammingDist (p i) (p j) = hammingDist (p k) (p l) → i = k ∧ j = l) :
    ParityOK m n := by
  unfold ParityOK
  classical
  set d : Fin m × Fin m → ℕ := fun x => hammingDist (p x.1) (p x.2) with hdef
  have hle : ∀ x : Fin m × Fin m, d x ≤ n := fun x => by
    have := hammingDist_le_card_fintype (x := p x.1) (y := p x.2)
    simpa [hdef] using this
  have hpos : ∀ x : Fin m × Fin m, x.1 ≠ x.2 → 1 ≤ d x := fun x h =>
    hammingDist_pos.2 (hinj.ne h)
  have hmod : ∀ x : Fin m × Fin m, d x % 2 = (wt (p x.1) + wt (p x.2)) % 2 := fun x =>
    hammingDist_mod_two _ _
  have hsymm : ∀ i j : Fin m, d (i, j) = d (j, i) := fun i j => hammingDist_comm _ _
  have hinjlt : ∀ x y : Fin m × Fin m, x.1 < x.2 → y.1 < y.2 → d x = d y → x = y :=
    fun x y hx hy h => by
      obtain ⟨h1, h2⟩ := hd x.1 x.2 y.1 y.2 hx hy h
      exact Prod.ext h1 h2
  set A := Finset.univ.filter fun i : Fin m => wt (p i) % 2 = 0 with hA
  set B := Finset.univ.filter fun i : Fin m => ¬ wt (p i) % 2 = 0 with hB
  have hAB : A.card + B.card = m := by
    rw [hA, hB, Finset.card_filter_add_card_filter_not, Finset.card_univ, Fintype.card_fin]
  have hBc : B.card = m - A.card := by omega
  refine ⟨?_, A.card, ?_, ?_, ?_⟩
  · -- all pairs
    have hc := card_lt_pairs (Finset.univ : Finset (Fin m))
    rw [Finset.card_univ, Fintype.card_fin] at hc
    rw [← hc]
    calc _ ≤ (Finset.Icc 1 n).card := by
          refine Finset.card_le_card_of_injOn d ?_ ?_
          · intro x hx
            simp only [Finset.coe_filter, Set.mem_ofPred_eq] at hx
            simp only [Finset.coe_Icc, Set.mem_Icc]
            exact ⟨hpos x hx.2.ne, hle x⟩
          · intro x hx y hy h
            simp only [Finset.coe_filter, Set.mem_ofPred_eq] at hx hy
            exact hinjlt x y hx.2 hy.2 h
      _ = n := by simp
  · exact Finset.card_le_univ _ |>.trans (by simp)
  · -- cross pairs
    rw [← hBc, ← Finset.card_product]
    calc _ ≤ (Finset.range ((n + 1) / 2)).card := by
          refine Finset.card_le_card_of_injOn (fun x => d x / 2) ?_ ?_
          · intro x hx
            simp only [Finset.coe_product, Set.mem_prod, Finset.coe_filter, Set.mem_ofPred_eq,
              Finset.mem_univ, true_and, hA, hB] at hx
            simp only [Finset.coe_range, Set.mem_Iio]
            have h1 := hmod x
            have h2 := hle x
            omega
          · intro x hx y hy h
            simp only [Finset.coe_product, Set.mem_prod, Finset.coe_filter, Set.mem_ofPred_eq,
              Finset.mem_univ, true_and, hA, hB] at hx hy h
            have hx1 := hmod x
            have hy1 := hmod y
            have hxy : d x = d y := by omega
            have hne : ∀ z : Fin m × Fin m, wt (p z.1) % 2 = 0 → ¬ wt (p z.2) % 2 = 0 →
                z.1 ≠ z.2 := fun z h1 h2 h3 => h2 (h3 ▸ h1)
            obtain ⟨x1, x2⟩ := x
            obtain ⟨y1, y2⟩ := y
            simp only at hx hy hne hxy ⊢
            rcases lt_or_gt_of_ne (hne (x1, x2) hx.1 hx.2) with hx' | hx' <;>
              rcases lt_or_gt_of_ne (hne (y1, y2) hy.1 hy.2) with hy' | hy'
            · exact hinjlt _ _ hx' hy' hxy
            · have := hinjlt (x1, x2) (y2, y1) hx' hy' (hxy.trans (hsymm _ _))
              simp only [Prod.mk.injEq] at this
              exact absurd (this.1 ▸ hx.1) hy.2
            · have := hinjlt (x2, x1) (y1, y2) hx' hy' ((hsymm _ _).symm.trans hxy)
              simp only [Prod.mk.injEq] at this
              exact absurd (this.2 ▸ hx.1) hy.2
            · have := hinjlt (x2, x1) (y2, y1) hx' hy'
                ((hsymm _ _).symm.trans (hxy.trans (hsymm _ _)))
              simp only [Prod.mk.injEq] at this
              rw [this.1, this.2]
      _ = (n + 1) / 2 := by simp
  · -- within-class pairs
    rw [← hBc, ← card_lt_pairs A, ← card_lt_pairs B, ← Finset.card_union_of_disjoint]
    · calc _ ≤ (Finset.Icc 1 (n / 2)).card := by
            refine Finset.card_le_card_of_injOn (fun x => d x / 2) ?_ ?_
            · intro x hx
              simp only [Finset.coe_union, Finset.coe_filter, Finset.mem_product, Set.mem_union,
                Set.mem_ofPred_eq, hA, hB, Finset.mem_filter, Finset.mem_univ, true_and] at hx
              simp only [Finset.coe_Icc, Set.mem_Icc]
              have h1 := hmod x
              have h2 := hle x
              have h3 : x.1 ≠ x.2 := by rcases hx with h | h <;> exact h.2.ne
              have h4 := hpos x h3
              omega
            · intro x hx y hy h
              simp only [Finset.coe_union, Finset.coe_filter, Finset.mem_product, Set.mem_union,
                Set.mem_ofPred_eq, hA, hB, Finset.mem_filter, Finset.mem_univ, true_and] at hx hy h
              have hx1 := hmod x
              have hy1 := hmod y
              have hxy : d x = d y := by omega
              have hx' : x.1 < x.2 := by rcases hx with h | h <;> exact h.2
              have hy' : y.1 < y.2 := by rcases hy with h | h <;> exact h.2
              exact hinjlt x y hx' hy' hxy
        _ = n / 2 := by simp
    · refine Finset.disjoint_filter_filter ?_
      rw [Finset.disjoint_product]
      left
      exact Finset.disjoint_filter_filter_not _ _ _


/-- **N(m) ≥ L(m)** (notes, "Parity bound L(m)"; LEDGER DD1): if `{0,1}^n` contains `m`
distinct points whose `C(m,2)` pairwise Hamming distances are all distinct, then `L(m) ≤ n`. -/
theorem L_le_of_distinct {m n : ℕ} (p : Fin m → Fin n → Bool) (hinj : Function.Injective p)
    (hd : ∀ i j k l : Fin m, i < j → k < l →
      hammingDist (p i) (p j) = hammingDist (p k) (p l) → i = k ∧ j = l) :
    L m ≤ n := by
  classical
  exact Nat.find_min' (exists_parityOK m) (parityOK_of_distinct p hinj hd)

/-- `L(m) = v` follows from `ParityOK m v` and `¬ ParityOK m k` for every `k < v`. -/
theorem L_eq_of {m v : ℕ} (h : ParityOK m v) (hmin : ∀ k < v, ¬ ParityOK m k) : L m = v := by
  classical
  exact (Nat.find_eq_iff (exists_parityOK m)).2 ⟨h, hmin⟩

instance (m n : ℕ) : Decidable (ParityOK m n) :=
  inferInstanceAs (Decidable (m.choose 2 ≤ n ∧
    ∃ a ≤ m, a * (m - a) ≤ (n + 1) / 2 ∧ a.choose 2 + (m - a).choose 2 ≤ n / 2))

/-- **The values of L** (notes, "Parity bound L(m)": "L = 1, 3, 6, 11, 15, 22, 29, 36, 47 for
m = 2..10"). Each value is checked by kernel evaluation (`decide +kernel`). -/
theorem L_values : L 2 = 1 ∧ L 3 = 3 ∧ L 4 = 6 ∧ L 5 = 11 ∧ L 6 = 15 ∧ L 7 = 22 ∧ L 8 = 29 ∧
    L 9 = 36 ∧ L 10 = 47 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    exact L_eq_of (by decide +kernel) (by decide +kernel)

end DistinctDistanceParity
