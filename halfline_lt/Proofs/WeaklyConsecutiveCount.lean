import Mathlib
import Proofs.WeaklyConsecutive

/-!
# Weakly consecutive sequences: the counts `N(k)` for `k ≤ 16`

`N(k)` is the number of weakly consecutive permutations of `[k]` (Definition 1.1 of [GSK24],
`WeaklyConsecutive.IsWeaklyConsecutive`). The notes (`notes/weakly-consecutive.md`, claims ledger)
record `N(k)` for `k = 1, …, 16` as `1, 2, 2, 4, 4, 4, 4, 4, 8, 16, 16, 4, 4, 2, 2, 8`.

`WeaklyConsecutive.mem_level` proves that the enumerator `level k k` is complete. This file proves
the two other facts needed to read `N(k)` off it:
- soundness (`sound_of_mem_level`): every list in `level k n` has length `n`, values `< k`, and
  passes the pair test for every pair of positions, so each full list is the value list of a
  weakly consecutive permutation;
- no duplicates (`nodup_level`).
Hence `N(k) = (level k k).length` (`card_eq_length`), and a kernel evaluation (`decide +kernel`,
no `native_decide`) of those lengths gives `wcs_count_le_16`.

Progress note: complete (issue #58).
-/

namespace WeaklyConsecutiveCount

open WeaklyConsecutive

/-! ## Membership in the enumerator -/

lemma mem_extFrom_iff {l x : List ℕ} :
    ∀ (n : ℕ) {acc : List (List ℕ)}, x ∈ extFrom l n acc →
      x ∈ acc ∨ ∃ v, v < n ∧ compat v l 1 = true ∧ x = v :: l := by
  intro n
  induction n with
  | zero => intro acc h; exact Or.inl h
  | succ n ih =>
    intro acc h
    change x ∈ extFrom l n (bif compat n l 1 then (n :: l) :: acc else acc) at h
    rcases ih h with h | ⟨v, hv, hc, rfl⟩
    · cases hc : compat n l 1
      · rw [hc] at h; exact Or.inl h
      · rw [hc] at h
        rcases List.mem_cons.mp h with rfl | h
        · exact Or.inr ⟨n, Nat.lt_succ_self n, hc, rfl⟩
        · exact Or.inl h
    · exact Or.inr ⟨v, by omega, hc, rfl⟩

lemma mem_step_iff {k : ℕ} {x : List ℕ} :
    ∀ L : List (List ℕ), x ∈ step k L →
      ∃ l ∈ L, ∃ v, v < k ∧ compat v l 1 = true ∧ x = v :: l := by
  intro L
  induction L with
  | nil => intro h; exact absurd h List.not_mem_nil
  | cons l' L ih =>
    intro h
    change x ∈ extFrom l' k (step k L) at h
    rcases mem_extFrom_iff k h with h | ⟨v, hv, hc, rfl⟩
    · obtain ⟨l, hl, v, hv, hc, rfl⟩ := ih h
      exact ⟨l, List.mem_cons_of_mem _ hl, v, hv, hc, rfl⟩
    · exact ⟨l', List.mem_cons_self, v, hv, hc, rfl⟩

/-! ## No duplicates -/

lemma nodup_extFrom {l : List ℕ} :
    ∀ (n : ℕ) {acc : List (List ℕ)}, acc.Nodup → (∀ v, v < n → v :: l ∉ acc) →
      (extFrom l n acc).Nodup := by
  intro n
  induction n with
  | zero => intro acc h _; exact h
  | succ n ih =>
    intro acc h hn
    change (extFrom l n (bif compat n l 1 then (n :: l) :: acc else acc)).Nodup
    cases hc : compat n l 1
    · exact ih h (fun v hv => hn v (by omega))
    · refine ih (List.nodup_cons.mpr ⟨hn n (Nat.lt_succ_self n), h⟩) ?_
      intro v hv hm
      rcases List.mem_cons.mp hm with e | hm
      · have := List.head_eq_of_cons_eq e; omega
      · exact hn v (by omega) hm

lemma nodup_step {k : ℕ} : ∀ L : List (List ℕ), L.Nodup → (step k L).Nodup := by
  intro L
  induction L with
  | nil => intro _; exact List.nodup_nil
  | cons l' L ih =>
    intro h
    obtain ⟨hl', hL⟩ := List.nodup_cons.mp h
    change (extFrom l' k (step k L)).Nodup
    refine nodup_extFrom k (ih hL) ?_
    intro v _ hm
    obtain ⟨l, hl, _, _, _, e⟩ := mem_step_iff L hm
    exact hl' ((List.tail_eq_of_cons_eq e) ▸ hl)

/-- The enumerator never lists a partial sequence twice. -/
lemma nodup_level (k : ℕ) : ∀ n, (level k n).Nodup := by
  intro n
  induction n with
  | zero => exact List.nodup_singleton _
  | succ n ih => exact nodup_step _ ih

/-! ## Soundness -/

/-- The value at 0-indexed position `p` of a partial sequence stored last value first. -/
def at' (l : List ℕ) (p : ℕ) : ℕ := l.reverse.getD p 0

lemma at'_cons_lt {v : ℕ} {l : List ℕ} {p : ℕ} (hp : p < l.length) : at' (v :: l) p = at' l p := by
  simp only [at', List.reverse_cons]
  rw [List.getD_append _ _ _ _ (by simpa using hp)]

lemma at'_cons_len {v : ℕ} {l : List ℕ} : at' (v :: l) l.length = v := by
  simp [at', List.reverse_cons, List.getD_eq_getElem?_getD]

lemma at'_eq_getElem {l : List ℕ} {q : ℕ} (hq : q < l.length) :
    at' l q = l[l.length - 1 - q] := by
  simp only [at', List.getD_eq_getElem?_getD]
  rw [List.getElem?_eq_getElem (by simpa using hq), Option.getD_some, List.getElem_reverse]

lemma compat_spec {v : ℕ} : ∀ (l : List ℕ) (d : ℕ), compat v l d = true →
    ∀ j (hj : j < l.length), pairOK v l[j] (d + j) = true := by
  intro l
  induction l with
  | nil => intro d _ j hj; simp at hj
  | cons w l ih =>
    intro d h j hj
    change (pairOK v w d && compat v l (d + 1)) = true at h
    rw [Bool.and_eq_true] at h
    cases j with
    | zero => simpa using h.1
    | succ j =>
      have := ih (d + 1) h.2 j (by simpa using hj)
      simpa [show d + (j + 1) = d + 1 + j by omega] using this

/-- The invariant of `level k n`: length `n`, values `< k`, and the pair test for every pair of
positions `q < p`, at distance `p - q`. -/
def Inv (k n : ℕ) (l : List ℕ) : Prop :=
  l.length = n ∧ ∀ p, p < n → at' l p < k ∧ ∀ q, q < p → pairOK (at' l p) (at' l q) (p - q) = true

lemma inv_cons {k n v : ℕ} {l : List ℕ} (h : Inv k n l) (hv : v < k)
    (hc : compat v l 1 = true) : Inv k (n + 1) (v :: l) := by
  obtain ⟨hlen, hl⟩ := h
  refine ⟨by simp [hlen], ?_⟩
  intro p hp
  rcases Nat.lt_succ_iff_lt_or_eq.mp hp with hp | rfl
  · rw [at'_cons_lt (hlen ▸ hp)]
    refine ⟨(hl p hp).1, fun q hq => ?_⟩
    rw [at'_cons_lt (by omega)]
    exact (hl p hp).2 q hq
  · rw [← hlen, at'_cons_len]
    refine ⟨hv, fun q hq => ?_⟩
    rw [at'_cons_lt hq, at'_eq_getElem hq]
    have := compat_spec l 1 hc (l.length - 1 - q) (by omega)
    rwa [show 1 + (l.length - 1 - q) = l.length - q by omega] at this

/-- Soundness of the enumeration: every list in `level k n` satisfies `Inv k n`. -/
lemma sound_of_mem_level {k : ℕ} : ∀ n, ∀ l ∈ level k n, Inv k n l := by
  intro n
  induction n with
  | zero =>
    intro l hl
    rw [show level k 0 = [[]] from rfl, List.mem_singleton] at hl
    subst hl
    exact ⟨rfl, fun p hp => absurd hp (Nat.not_lt_zero _)⟩
  | succ n ih =>
    intro x hx
    obtain ⟨l, hl, v, hv, hc, rfl⟩ := mem_step_iff (level k n) hx
    exact inv_cons (ih l hl) hv hc

lemma pairOK_spec {a b d : ℕ} (h : pairOK a b d = true) :
    a ≠ b ∧ Nat.gcd d (a + 1) = Nat.gcd d (b + 1) := by
  simp only [pairOK, Bool.and_eq_true, Bool.not_eq_true'] at h
  refine ⟨fun e => ?_, Nat.eq_of_beq_eq_true h.2⟩
  subst e; rw [Nat.beq_refl] at h; exact Bool.noConfusion h.1

/-- The permutation of `Fin k` with value list `l`, for `l` satisfying `Inv k k`. -/
noncomputable def toPerm {k : ℕ} (l : List ℕ) (h : Inv k k l) : Equiv.Perm (Fin k) :=
  Equiv.ofBijective (fun i => ⟨at' l i, (h.2 i i.isLt).1⟩)
    (Finite.injective_iff_bijective.mp (by
      intro i j e
      have e' : at' l i = at' l j := congrArg Fin.val e
      by_contra hij
      rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hij) with hlt | hlt
      · exact (pairOK_spec ((h.2 j j.isLt).2 i hlt)).1 e'.symm
      · exact (pairOK_spec ((h.2 i i.isLt).2 j hlt)).1 e'))

lemma toPerm_apply {k : ℕ} (l : List ℕ) (h : Inv k k l) (i : Fin k) :
    ((toPerm l h i : Fin k) : ℕ) = at' l i := rfl

lemma toPerm_wc {k : ℕ} (l : List ℕ) (h : Inv k k l) : IsWeaklyConsecutive (toPerm l h) := by
  intro i j m hmi hmd
  rcases eq_or_ne i j with rfl | hij
  · exact hmi
  simp only [toPerm_apply] at hmi ⊢
  -- `g = gcd(d, ·)` with `d = |i - j|`.
  have hgcd : Nat.gcd (Int.natAbs ((i : ℤ) - j)) (at' l i + 1) =
      Nat.gcd (Int.natAbs ((i : ℤ) - j)) (at' l j + 1) := by
    rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hij) with hlt | hlt
    · have := (pairOK_spec ((h.2 j j.isLt).2 i hlt)).2
      rw [show Int.natAbs ((i : ℤ) - j) = (j : ℕ) - i by omega]
      exact this.symm
    · have := (pairOK_spec ((h.2 i i.isLt).2 j hlt)).2
      rw [show Int.natAbs ((i : ℤ) - j) = (i : ℕ) - j by omega]
      exact this
  have hd : m.natAbs ∣ Int.natAbs ((i : ℤ) - j) := by
    have : m ∣ (i : ℤ) - j := by simpa using hmd
    exact Int.natAbs_dvd_natAbs.mpr this
  have ha : m.natAbs ∣ at' l i + 1 := by
    have := Int.natAbs_dvd_natAbs.mpr hmi; rwa [Int.natAbs_natCast] at this
  have : m.natAbs ∣ at' l j + 1 :=
    (Nat.dvd_gcd hd ha).trans (hgcd ▸ Nat.gcd_dvd_right _ _)
  exact Int.natAbs_dvd_natAbs.mp (by rw [Int.natAbs_natCast]; exact this)

/-! ## The count -/

lemma reverse_pre {k : ℕ} (σ : Equiv.Perm (Fin k)) :
    ∀ n, (pre σ n).reverse = (List.range n).map (vals σ) := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih =>
    show (vals σ n :: pre σ n).reverse = _
    rw [List.reverse_cons, ih, List.range_succ, List.map_append, List.map_singleton]

lemma at'_pre {k : ℕ} (σ : Equiv.Perm (Fin k)) (i : Fin k) : at' (pre σ k) i = σ i := by
  simp only [at', reverse_pre, List.getD_eq_getElem?_getD, List.getElem?_map,
    List.getElem?_range i.isLt, Option.map_some, Option.getD_some, vals, i.isLt, ↓reduceDIte]

lemma eq_of_at' {k : ℕ} {l l' : List ℕ} (h : Inv k k l) (h' : Inv k k l')
    (e : ∀ i, i < k → at' l i = at' l' i) : l = l' := by
  apply List.reverse_injective
  apply List.ext_getElem (by simp [h.1, h'.1])
  intro i hi hi'
  have hik : i < k := by simpa [h.1] using hi
  have := e i hik
  simp only [at', List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hi,
    List.getElem?_eq_getElem hi', Option.getD_some] at this
  exact this

/-- The weakly consecutive permutations of `[k]` are in bijection with the lists of `level k k`.
-/
lemma card_eq_length (k : ℕ) :
    Nat.card {σ : Equiv.Perm (Fin k) // IsWeaklyConsecutive σ} = (level k k).length := by
  let g : {l // l ∈ level k k} → {σ : Equiv.Perm (Fin k) // IsWeaklyConsecutive σ} :=
    fun l => ⟨toPerm l.1 (sound_of_mem_level k l.1 l.2), toPerm_wc _ _⟩
  have hg : Function.Bijective g := by
    constructor
    · rintro ⟨l, hl⟩ ⟨l', hl'⟩ e
      have e' := congrArg (fun s => (s.1 : Equiv.Perm (Fin k))) e
      apply Subtype.ext
      apply eq_of_at' (sound_of_mem_level k l hl) (sound_of_mem_level k l' hl')
      intro i hi
      have := congrArg (fun σ : Equiv.Perm (Fin k) => ((σ ⟨i, hi⟩ : Fin k) : ℕ)) e'
      simpa [g, toPerm_apply] using this
    · rintro ⟨σ, hσ⟩
      have hm := mem_level hσ k le_rfl
      refine ⟨⟨pre σ k, hm⟩, Subtype.ext (Equiv.ext fun i => Fin.ext ?_)⟩
      simp only [g, toPerm_apply, at'_pre]
  rw [← Nat.card_eq_of_bijective g hg,
    Nat.card_congr (Equiv.subtypeEquivRight (fun x => (List.mem_toFinset (l := level k k)).symm)),
    Nat.card_eq_fintype_card, Fintype.card_coe, List.toFinset_card_of_nodup (nodup_level k k)]

/-! ## Kernel evaluation of the lengths -/

/-- `N(k)` for `k = 1, …, 16`, as recorded in the notes. -/
def countTable : List ℕ := [1, 2, 2, 4, 4, 4, 4, 4, 8, 16, 16, 4, 4, 2, 2, 8]

/-- List length by the recursor, for fast kernel reduction. -/
noncomputable def len (L : List (List ℕ)) : ℕ :=
  @List.rec (List ℕ) (fun _ => ℕ) 0 (fun _ _ ih => ih + 1) L

lemma len_eq (L : List (List ℕ)) : len L = L.length := by
  induction L with
  | nil => rfl
  | cons l L ih => show len L + 1 = _; rw [ih]; rfl

/-- `(level k k).length = countTable[k - 1]` for all `k ∈ [1, K]`. -/
noncomputable def countsUpTo (K : ℕ) : Bool :=
  @Nat.rec (fun _ => Bool) true
    (fun n ih => ih && Nat.beq (len (level (n + 1) (n + 1))) (countTable.getD n 0)) K

lemma count_of_countsUpTo {K : ℕ} (hK : countsUpTo K = true) {k : ℕ} (h1 : 1 ≤ k)
    (h2 : k ≤ K) : (level k k).length = countTable.getD (k - 1) 0 := by
  induction K with
  | zero => omega
  | succ K ih =>
    have hK' : countsUpTo K = true ∧
        Nat.beq (len (level (K + 1) (K + 1))) (countTable.getD K 0) = true := by
      simpa only [Bool.and_eq_true] using
        (show (countsUpTo K && Nat.beq (len (level (K + 1) (K + 1)))
          (countTable.getD K 0)) = true from hK)
    rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le h2) with h | rfl
    · exact ih hK'.1 (by omega)
    · rw [← len_eq, Nat.eq_of_beq_eq_true hK'.2]; rfl

/-- Kernel evaluation of the enumerator's lengths for every `k ∈ [1, 16]` (`decide +kernel`; no
`native_decide`). -/
lemma countsUpTo_16 : countsUpTo 16 = true := by decide +kernel

/-- **`N(k)` for `1 ≤ k ≤ 16`.** The number of weakly consecutive permutations of `[k]`
(Definition 1.1 of [GSK24]) is `1, 2, 2, 4, 4, 4, 4, 4, 8, 16, 16, 4, 4, 2, 2, 8` for
`k = 1, …, 16` (notes: "N(k) for k = 1..23 is 1, 2, 2, 4, 4, 4, 4, 4, 8, 16, 16, 4, 4, 2, 2, 8,
…"); here `countTable.getD (k - 1) 0` is the `k`-th entry of that list. -/
theorem wcs_count_le_16 (k : ℕ) (hk : 1 ≤ k) (hk16 : k ≤ 16) :
    Nat.card {σ : Equiv.Perm (Fin k) // IsWeaklyConsecutive σ} = countTable.getD (k - 1) 0 := by
  rw [card_eq_length, count_of_countsUpTo countsUpTo_16 hk hk16]

end WeaklyConsecutiveCount
