import Proofs.OddCoveringMultiStage

/-!
# Odd coverings, Lemma B′: the tree measure at one prime (Measure and Stage bound)

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraphs **Measure** and **Stage bound** (reviewed 2026-12-01, two
independent reviewers). Issue #264 (part of #193).

Notes, **Measure**: "At prime p, with caps c_{p,1..e}, each node of the residue tree mod p^{l−1}
zeroes c_{p,l} children (active ones first). Each remaining child gets mass/(p − c_{p,l}). So,
given any prefix, every class mod p^l has mass ≤ M_p(l) = ∏_{i≤l} 1/(p − c_{p,i})."

Notes, **Stage bound**: "Killing c children kills at least min(c, #active children) classes, so
the surviving active classes at a node v number at most (A_v − c)_+ … Also
Σ_v (A_v − c)_+ ≤ (Σ_v A_v − c)_+ for A_v ≥ 0, and Σ_v A_v ≤ N_l. So
P(stage p covers at level l) ≤ M_p(l)·E(N_l − c_{p,l})_+."

## The model

Everything here is for one prime `p` and a fixed prefix `y = x_{<p}` (the stage is conditional on
`y`; the expectation over `y` in the stage bound is then a sum of these bounds weighted by the
prefix measure).

- `x_p mod p^e` is written by its base-`p` digits, a prefix of length `e` in the sense of
  `OddCoveringMultiStage.Pre`, with digit sets `X k` of size `p`: a node of the residue tree mod
  `p^l` is a digit prefix `u : Pre X l`, its children are `(u, d)` for the `p` digits `d : X l`,
  and a class mod `p^l` is the set of `x` whose first `l` digits are `u` (`trunc l m x = u`).
- Indices are shifted by one: the digit at position `k` decides level `k + 1`, so `c k` is the
  notes' `c_{p,k+1}`, and `Mval p c l = ∏_{i<l} 1/(p − c i)` is the notes' `M_p(l)`.
- `K k u` is the set of children of node `u` that are zeroed (`card = c k`); "active ones first"
  is the hypothesis that `K k u` contains at least `min(c k, A)` of the `A` active children.
- The stage measure is `meas (treeK p c K) e`, the product of the kernels
  `treeK p c K k u d = 0` if `d ∈ K k u`, else `1/(p − c k)`.

## Results

- `treeK_sum`: each kernel is a probability on the children (needs `c k < p`, i.e.
  `c_{p,l} ≤ p − 1`), so the stage measure is a probability (`sum_meas_tree`).
- `class_mass_le` (**Measure**): every class mod `p^l` has mass `≤ M_p(l)`.
- `stage_bound` (**Stage bound**): if the active level-`(l+1)` classes are a family `I` with
  residues `a i` mod `p^{l+1}` (so `#I = N_{l+1}(y)`, classes may coincide), then
  `P(x_p mod p^{l+1} is an active residue) ≤ M_p(l+1)·(#I − c_{p,l+1})_+`, with `(·)_+` the
  truncated subtraction of `ℕ`.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
the arithmetic of the profile reduction (`OddCoveringProfile`, PR #276), and here the tree
**Measure** and the conditional **Stage bound** at one prime.

Left, in order (each a later unit):
1. The **cond** first stage: the uniform measure on the complement of the pure classes mod `p^l`
   (at most one per level) has class masses `≤ min(1, p^{−l}/(1 − w))`, `w = Σ_l p^{−l}`.
2. The corollary of `multi_stage` for every convex nondecreasing `f` (see `OddCoveringMultiStage`).
3. **Conclusion**: assemble the stages over the primes of `L` (CRT: `ℤ/L ≅ ∏_q ℤ/q^{e_q}`, digit
   expansion), take the expectation of `stage_bound` over the prefix, apply `multi_stage` with the
   truncated `M` (the truncation note in `OddCoveringMultiStage`), and get `P(covered) ≤ V`, so
   `V < 1` ⇒ no covering of `ℤ/L`.
4. **Profile reduction**, monotonicity half: `V(Q) ≤ V_formal(e)` (see `OddCoveringProfile`).
-/

namespace OddCoveringStage

open Finset OddCoveringMultiStage

variable {X : ℕ → Type} [∀ k, Fintype (X k)] [∀ k, DecidableEq (X k)]

instance instDecidableEqPre : ∀ n, DecidableEq (Pre X n)
  | 0 => inferInstanceAs (DecidableEq Unit)
  | n + 1 => @instDecidableEqProd (Pre X n) (X n) (instDecidableEqPre n) inferInstance

/-- The first `l` entries of a prefix of length `l + m`: the class mod `p^l` of a digit vector. -/
def trunc (l : ℕ) : ∀ m, Pre X (l + m) → Pre X l
  | 0, z => z
  | m + 1, z => trunc l m (z : Pre X (l + m) × X (l + m)).1

/-- Marginal of the prefix measure on the first `l` entries, when every kernel is a probability. -/
lemma sum_meas_trunc (κ : ∀ k, Pre X k → X k → ℝ) (hκ1 : ∀ k y, ∑ x, κ k y x = 1)
    (l : ℕ) (g : Pre X l → ℝ) :
    ∀ m, ∑ z : Pre X (l + m), meas κ (l + m) z * g (trunc l m z) =
      ∑ u : Pre X l, meas κ l u * g u
  | 0 => rfl
  | m + 1 => by
    rw [← sum_meas_trunc κ hκ1 l g m]
    have h := sum_pre_succ (X := X) (l + m)
      (fun z => meas κ (l + m + 1) z * g (trunc l m (z : Pre X (l + m) × X (l + m)).1))
    refine h.trans ?_
    refine sum_congr rfl fun y _ => ?_
    change ∑ x : X (l + m), meas κ (l + m) y * κ (l + m) y x * g (trunc l m y) = _
    rw [← sum_mul, ← mul_sum, hκ1, mul_one]

/-- The tree kernel: the zeroed children `K k u` get `0`, the others `1/(p − c k)`. -/
noncomputable def treeK (p : ℕ) (c : ℕ → ℕ) (K : ∀ k, Pre X k → Finset (X k)) :
    ∀ k, Pre X k → X k → ℝ :=
  fun k u d => if d ∈ K k u then 0 else 1 / ((p : ℝ) - c k)

/-- `M_p(l) = ∏_{i≤l} 1/(p − c_{p,i})` (index shifted: `c i` is `c_{p,i+1}`). -/
noncomputable def Mval (p : ℕ) (c : ℕ → ℕ) (l : ℕ) : ℝ :=
  ∏ i ∈ range l, 1 / ((p : ℝ) - c i)

section tree

variable (p : ℕ) (c : ℕ → ℕ) (K : ∀ k, Pre X k → Finset (X k))
  (hX : ∀ k, Fintype.card (X k) = p) (hc : ∀ k, c k < p) (hK : ∀ k u, (K k u).card = c k)
include hc

lemma gap_pos (k : ℕ) : 0 < (p : ℝ) - c k := by
  have := hc k
  have : (c k : ℝ) < p := by exact_mod_cast this
  linarith

omit [∀ k, Fintype (X k)] in
lemma treeK_nonneg : ∀ k u d, 0 ≤ treeK p c K k u d := by
  intro k u d
  unfold treeK
  split_ifs
  · exact le_refl 0
  · exact le_of_lt (one_div_pos.mpr (gap_pos p c hc k))

omit [∀ k, Fintype (X k)] in
lemma treeK_le : ∀ k u d, treeK p c K k u d ≤ 1 / ((p : ℝ) - c k) := by
  intro k u d
  unfold treeK
  split_ifs
  · exact le_of_lt (one_div_pos.mpr (gap_pos p c hc k))
  · exact le_refl _

include hX hK in
/-- Each tree kernel is a probability on the `p` children (needs `c_{p,l} ≤ p − 1`). -/
lemma treeK_sum : ∀ k u, ∑ d, treeK p c K k u d = 1 := by
  intro k u
  unfold treeK
  rw [sum_ite, sum_const_zero, zero_add, sum_const, nsmul_eq_mul]
  have hcard : (univ.filter fun d => d ∉ K k u).card = p - c k := by
    rw [filter_not, filter_mem_eq_inter, univ_inter, card_sdiff, inter_univ, card_univ,
      hX, hK]
  rw [hcard, Nat.cast_sub (le_of_lt (hc k))]
  exact mul_one_div_cancel (ne_of_gt (gap_pos p c hc k))

include hX hK in
/-- The stage measure is a probability. -/
lemma sum_meas_tree : ∀ e, ∑ z : Pre X e, meas (treeK p c K) e z = 1
  | 0 => by
    change ∑ _z : Unit, (1 : ℝ) = 1
    simp
  | e + 1 => by
    rw [sum_pre_succ]
    change ∑ y : Pre X e, ∑ x : X e, meas (treeK p c K) e y * treeK p c K e y x = 1
    simp_rw [← mul_sum, treeK_sum p c K hX hc hK, mul_one]
    exact sum_meas_tree e

omit [∀ k, Fintype (X k)] in
/-- Every node at depth `l` has mass `≤ M_p(l)`. -/
lemma meas_le_Mval : ∀ l (u : Pre X l), meas (treeK p c K) l u ≤ Mval p c l
  | 0, _ => by simp [meas, Mval]
  | l + 1, u => by
    change meas (treeK p c K) l u.1 * treeK p c K l u.1 u.2 ≤ Mval p c (l + 1)
    rw [Mval, prod_range_succ]
    exact mul_le_mul (meas_le_Mval l u.1) (treeK_le p c K hc l u.1 u.2)
      (treeK_nonneg p c K hc l u.1 u.2)
      (prod_nonneg fun i _ => le_of_lt (one_div_pos.mpr (gap_pos p c hc i)))

include hX hK in
/-- **Measure.** "Given any prefix, every class mod p^l has mass ≤ M_p(l) =
∏_{i≤l} 1/(p − c_{p,i})": the class of digit vectors `z` of length `l + m` (`= e`) whose first `l`
digits are `u` has mass `≤ M_p(l)` under the stage measure. -/
theorem class_mass_le (l m : ℕ) (u : Pre X l) :
    ∑ z : Pre X (l + m), meas (treeK p c K) (l + m) z * (if trunc l m z = u then 1 else 0) ≤
      Mval p c l := by
  rw [sum_meas_trunc (treeK p c K) (treeK_sum p c K hX hc hK) l (fun w => if w = u then 1 else 0)]
  simp only [mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ]
  exact meas_le_Mval p c K hc l u

end tree

/-- `Σ_v (A_v − c)_+ ≤ (Σ_v A_v − c)_+` in `ℕ`. -/
lemma sum_tsub_le {α : Type*} (s : Finset α) (A : α → ℕ) (c : ℕ) :
    ∑ v ∈ s, (A v - c) ≤ (∑ v ∈ s, A v) - c := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert x s hx ih =>
    rw [sum_insert hx, sum_insert hx]
    have := ih
    omega

open Classical in
/-- **Stage bound** (conditional on the prefix). Let the active classes of level `l + 1` be the
family `I` (so `#I = N_{l+1}(y)`; classes may coincide), the class `i` being the residue `a i`
mod `p^{l+1}` (a digit prefix of length `l + 1`). If every node `u` of depth `l` zeroes
`c_{p,l+1}` children, active ones first (at least `min(c_{p,l+1}, A_u)` of its `A_u` active
children), then the probability that `x_p` lies in an active class is
`≤ M_p(l+1)·(#I − c_{p,l+1})_+`. The digit vector has length `l + 1 + m` (`= e`). -/
theorem stage_bound (p : ℕ) (c : ℕ → ℕ) (K : ∀ k, Pre X k → Finset (X k))
    (hX : ∀ k, Fintype.card (X k) = p) (hc : ∀ k, c k < p) (hK : ∀ k u, (K k u).card = c k)
    {ι : Type*} (I : Finset ι) (a : ι → Pre X (l + 1))
    (hact : ∀ u : Pre X l,
      min (c l) (univ.filter fun d => ∃ i ∈ I, a i = (u, d)).card ≤
        (K l u ∩ univ.filter fun d => ∃ i ∈ I, a i = (u, d)).card)
    (m : ℕ) :
    ∑ z : Pre X (l + 1 + m), meas (treeK p c K) (l + 1 + m) z *
        (if ∃ i ∈ I, a i = trunc (l + 1) m z then 1 else 0) ≤
      Mval p c (l + 1) * ((I.card - c l : ℕ) : ℝ) := by
  rw [sum_meas_trunc (treeK p c K) (treeK_sum p c K hX hc hK) (l + 1)
    (fun w => if ∃ i ∈ I, a i = w then 1 else 0)]
  -- the active children of a node
  set A : Pre X l → Finset (X l) := fun u => univ.filter fun d => ∃ i ∈ I, a i = (u, d) with hA
  have hg : 0 < (p : ℝ) - c l := gap_pos p c hc l
  -- per node: the surviving active children carry mass `meas u · #(A u \ K)/(p − c)`
  have hnode : ∀ u : Pre X l,
      ∑ d : X l, meas (treeK p c K) l u * treeK p c K l u d *
          (if ∃ i ∈ I, a i = (u, d) then 1 else 0) ≤
        Mval p c l * (1 / ((p : ℝ) - c l)) * (((A u).card - c l : ℕ) : ℝ) := by
    intro u
    have hm0 : 0 ≤ meas (treeK p c K) l u := meas_nonneg _ (treeK_nonneg p c K hc) l u
    have hmle := meas_le_Mval p c K hc l u
    have hsum : ∑ d : X l, treeK p c K l u d * (if ∃ i ∈ I, a i = (u, d) then 1 else 0) =
        ((A u \ K l u).card : ℝ) * (1 / ((p : ℝ) - c l)) := by
      unfold treeK
      rw [← sum_filter_add_sum_filter_not univ (fun d => d ∈ A u \ K l u)]
      have h1 : ∑ d ∈ univ.filter (fun d => d ∈ A u \ K l u),
          (if d ∈ K l u then (0 : ℝ) else 1 / ((p : ℝ) - c l)) *
            (if ∃ i ∈ I, a i = (u, d) then 1 else 0) =
          ∑ d ∈ univ.filter (fun d => d ∈ A u \ K l u), 1 / ((p : ℝ) - c l) := by
        refine sum_congr rfl fun d hd => ?_
        rw [mem_filter, mem_sdiff, hA, mem_filter] at hd
        rw [ite_eq_right hd.2.2, ite_eq_left hd.2.1.2, mul_one]
      have h2 : ∑ d ∈ univ.filter (fun d => d ∉ A u \ K l u),
          (if d ∈ K l u then (0 : ℝ) else 1 / ((p : ℝ) - c l)) *
            (if ∃ i ∈ I, a i = (u, d) then 1 else 0) = 0 := by
        refine sum_eq_zero fun d hd => ?_
        rw [mem_filter, mem_sdiff, hA, mem_filter] at hd
        by_cases hk : d ∈ K l u
        · rw [ite_eq_left hk, zero_mul]
        · have : ¬ ∃ i ∈ I, a i = (u, d) := fun h => hd.2 ⟨⟨mem_univ _, h⟩, hk⟩
          rw [ite_eq_right this, mul_zero]
      rw [h1, h2, add_zero, sum_const, nsmul_eq_mul, filter_mem_eq_inter, univ_inter]
    have hcnt : (A u \ K l u).card ≤ (A u).card - c l := by
      have h1 := card_sdiff_add_card_inter (A u) (K l u)
      have h2 := hact u
      rw [inter_comm] at h2
      change min (c l) (A u).card ≤ (A u ∩ K l u).card at h2
      omega
    calc ∑ d : X l, meas (treeK p c K) l u * treeK p c K l u d *
            (if ∃ i ∈ I, a i = (u, d) then 1 else 0)
        = meas (treeK p c K) l u *
            ∑ d : X l, treeK p c K l u d * (if ∃ i ∈ I, a i = (u, d) then 1 else 0) := by
          rw [mul_sum]; exact sum_congr rfl fun d _ => by ring
      _ = meas (treeK p c K) l u * (1 / ((p : ℝ) - c l)) * ((A u \ K l u).card : ℝ) := by
          rw [hsum]; ring
      _ ≤ Mval p c l * (1 / ((p : ℝ) - c l)) * (((A u).card - c l : ℕ) : ℝ) := by
          apply mul_le_mul (mul_le_mul_of_nonneg_right hmle (le_of_lt (one_div_pos.mpr hg)))
            (by exact_mod_cast hcnt) (Nat.cast_nonneg _)
          exact mul_nonneg (prod_nonneg fun i _ => le_of_lt (one_div_pos.mpr (gap_pos p c hc i)))
            (le_of_lt (one_div_pos.mpr hg))
  -- the active children over all nodes are the distinct residues, at most `#I`
  have htot : ∑ u : Pre X l, (A u).card ≤ I.card := by
    have h1 : (∑ u : Pre X l, ((A u).card : ℝ)) = ((I.image a).card : ℝ) := by
      have e : ∀ u : Pre X l, ((A u).card : ℝ) =
          ∑ d : X l, (fun w : Pre X (l + 1) => if w ∈ I.image a then (1 : ℝ) else 0) (u, d) := by
        intro u
        rw [hA, card_filter]
        push_cast
        refine sum_congr rfl fun d _ => ?_
        by_cases h : ∃ i ∈ I, a i = (u, d)
        · rw [ite_eq_left h, ite_eq_left (mem_image.mpr h)]
        · rw [ite_eq_right h, ite_eq_right (fun h' => h (mem_image.mp h'))]
      rw [sum_congr rfl fun u _ => e u,
        ← sum_pre_succ l (fun w : Pre X (l + 1) => if w ∈ I.image a then (1 : ℝ) else 0),
        sum_boole, filter_mem_eq_inter, univ_inter]
    have h2 : ((∑ u : Pre X l, (A u).card : ℕ) : ℝ) ≤ I.card := by
      push_cast
      rw [h1]
      exact_mod_cast card_image_le
    exact_mod_cast h2
  have hM0 : 0 ≤ Mval p c l * (1 / ((p : ℝ) - c l)) :=
    mul_nonneg (prod_nonneg fun i _ => le_of_lt (one_div_pos.mpr (gap_pos p c hc i)))
      (le_of_lt (one_div_pos.mpr hg))
  calc ∑ w : Pre X (l + 1), meas (treeK p c K) (l + 1) w *
          (if ∃ i ∈ I, a i = w then 1 else 0)
      = ∑ u : Pre X l, ∑ d : X l, meas (treeK p c K) l u * treeK p c K l u d *
          (if ∃ i ∈ I, a i = (u, d) then 1 else 0) := by
        rw [sum_pre_succ l]
        refine sum_congr rfl fun u _ => sum_congr rfl fun d _ => ?_
        congr 1
        split_ifs <;> rfl
    _ ≤ ∑ u : Pre X l, Mval p c l * (1 / ((p : ℝ) - c l)) * (((A u).card - c l : ℕ) : ℝ) :=
        sum_le_sum fun u _ => hnode u
    _ = Mval p c l * (1 / ((p : ℝ) - c l)) * ((∑ u : Pre X l, ((A u).card - c l) : ℕ) : ℝ) := by
        rw [← mul_sum]; push_cast; rfl
    _ ≤ Mval p c l * (1 / ((p : ℝ) - c l)) * ((I.card - c l : ℕ) : ℝ) := by
        apply mul_le_mul_of_nonneg_left _ hM0
        exact_mod_cast (sum_tsub_le univ (fun u => (A u).card) (c l)).trans
          (Nat.sub_le_sub_right htot _)
    _ = Mval p c (l + 1) * ((I.card - c l : ℕ) : ℝ) := by
        rw [Mval, Mval, prod_range_succ]

end OddCoveringStage
