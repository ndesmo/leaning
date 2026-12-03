import Proofs.OddCoveringConclusion

/-!
# Odd coverings, Lemma B′: the Conclusion with the tree measure at every prime

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraphs **Measure**, **Stage bound** and **Conclusion** (reviewed
2026-12-01, two independent reviewers). Issue #264 (part of #193).

Notes, **Measure**: "Process the primes of L in increasing order, and draw x_q one prime at a
time. … At prime p, with caps c_{p,1..e}, each node of the residue tree mod p^{l−1} zeroes c_{p,l}
children (active ones first). Each remaining child gets mass/(p − c_{p,l})."

Notes, **Conclusion**: "P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+. So V < 1 means no
covering of ℤ/L."

## The digit model

The primes of `L` are `q 0 < q 1 < …` (the proof does not use the order or primality), with
exponents `e k`. Stage `k` is `x mod q_k^{e_k}`, written by its base-`q_k` digits: a digit vector
`St q e k = Pre (Dig (q k)) (e k)` (`OddCoveringMultiStage.Pre`), its first digit the least
significant. A point of `ℤ/L` over the first `n` primes is a prefix `Pre (St q e) n`.

- A class `i` has a level vector `v i` (the exponents of its modulus `d = ∏_k q_k^{v i k}`) and
  residue digits `a i k` at each stage; its stage set at `k` is
  `digitCls (a i k) (v i k) (e k)`, the digit vectors whose first `v i k` digits are
  `a i k 0, a i k 1, …` (a class mod `q_k^{v i k}`).
- `top i` is the largest prime of `d`: `v i (top i) ≥ 1`, and `v i k = 0` above it.
- "Distinct moduli" is: two classes of the family with the same level vector are the same.
- Caps: `c k j` is the notes' `c_{q_k, j+1}` (index shifted by one, as in `OddCoveringStage`),
  with `c k j < q k` (`c_{p,l} ≤ p − 1`).
- The kernel of stage `k` given the prefix `y` is the tree measure `OddCoveringStage.treeK` in
  which every node `u` of depth `j` zeroes `c k j` children, **active ones first**: the children
  `d` such that `(u, d)` is the residue of a class of top stage `k` and level `j + 1` that is
  active at `y` (`zeroed`, chosen by `exists_zeroed`).
- `Mtr q e c k` is the notes' `M_{q_k}` truncated above `e k` (the truncation note in
  `OddCoveringMultiStage`), and `capR c k l = c_{q_k, l}`.

## Results

- `tree_no_covering`: if `V = Vsum (Mtr q e c) e (capR c) n < 1`, some point is in no class of
  the family (whose top stage is below `n`). The proof checks the hypotheses of
  `OddCoveringConclusion.no_covering`: the class masses by `OddCoveringStage.class_mass_le`, the
  stage bound by `OddCoveringStage.stage_bound`.

## Progress note (issue #264)

Proved: `one_step` (PR #271), `multi_stage` (PR #274), `OddCoveringProfile` (PR #276),
`OddCoveringStage` (PR #278), `OddCoveringCond` (PR #280), `OddCoveringConvex` (PR #282),
`OddCoveringMonotone` (PR #283), `OddCoveringConclusion` (PR #284), and here the Conclusion with
the tree measure at every prime, on the digit model.

**Superseded:** item 1 below is proved in `Proofs/OddCoveringCondStage.lean`, whose module
docstring holds the current progress note.

Left, in order:
1. The **cond** first stage in place of the tree at `k = 0` (cost 0: at the first prime only pure
   moduli occur, and the cond measure gives the pure classes mass 0; masses from
   `OddCoveringCond.cond_mass_le`).
2. The link to `ℤ`: by CRT and base-`q_k` digits every digit vector is `x mod L` for some
   integer `x`, and `x ≡ a (mod d)` with `d | L` is the `digitCls` condition at every stage; so
   `V < 1` ⇒ no covering of `ℤ` by classes with distinct moduli `d | L`, `d > 1`.
3. The final assembly of the profile reduction: `V(Q) ≤ V_formal(e)` by `Vsum_mono`,
   `Mval_anti`, `condM_anti`, combined with `OddCoveringProfile.profile_reduction`.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringTree

open Finset OddCoveringMultiStage OddCoveringStage OddCoveringMonotone OddCoveringConclusion

/-- The base-`b` digits: every position has digit set `Fin b`. -/
abbrev Dig (b : ℕ) : ℕ → Type := fun _ => Fin b

/-- Stage `k`: `x mod q_k^{e_k}` as its vector of `e k` base-`q_k` digits. -/
abbrev St (q e : ℕ → ℕ) (k : ℕ) : Type := Pre (Dig (q k)) (e k)

/-- The digit prefix `a 0, a 1, …, a (n−1)`. -/
def ofFun {b : ℕ} (a : ℕ → Fin b) : ∀ n, Pre (Dig b) n
  | 0 => ()
  | n + 1 => ((ofFun a n, a n) : Pre (Dig b) n × Fin b)

/-- `agree a l n z`: every digit of `z` at a position `j < min(l, n)` is `a j`. -/
def agree {b : ℕ} (a : ℕ → Fin b) (l : ℕ) : ∀ n, Pre (Dig b) n → Bool
  | 0, _ => true
  | n + 1, z => agree a l n (z : Pre (Dig b) n × Fin b).1 &&
      (decide (l ≤ n) || decide ((z : Pre (Dig b) n × Fin b).2 = a n))

/-- The class mod `b^l` with residue digits `a`, as a set of digit vectors of length `E`. -/
def digitCls {b : ℕ} (a : ℕ → Fin b) (l E : ℕ) : Finset (Pre (Dig b) E) :=
  univ.filter fun z => agree a l E z = true

lemma agree_le {b : ℕ} (a : ℕ → Fin b) (l : ℕ) :
    ∀ n (z : Pre (Dig b) n), n ≤ l → (agree a l n z = true ↔ z = ofFun a n)
  | 0, z, _ => by simp [agree]; rfl
  | n + 1, z, h => by
    have ih := agree_le a l n (z : Pre (Dig b) n × Fin b).1 (by omega)
    have hn : ¬ l ≤ n := by omega
    simp only [agree, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, hn, false_or, ih]
    exact (Prod.ext_iff (x := (z : Pre (Dig b) n × Fin b)) (y := (ofFun a n, a n))).symm

/-- A digit vector is in the class mod `b^l` iff its first `l` digits are the residue's. -/
lemma agree_iff {b : ℕ} (a : ℕ → Fin b) (l : ℕ) :
    ∀ m (z : Pre (Dig b) (l + m)), agree a l (l + m) z = true ↔ trunc l m z = ofFun a l
  | 0, z => agree_le a l l z le_rfl
  | m + 1, z => by
    have ih := agree_iff a l m (z : Pre (Dig b) (l + m) × Fin b).1
    change (agree a l (l + m) (z : Pre (Dig b) (l + m) × Fin b).1 &&
      (decide (l ≤ l + m) || decide ((z : Pre (Dig b) (l + m) × Fin b).2 = a (l + m)))) = true ↔
      trunc l m (z : Pre (Dig b) (l + m) × Fin b).1 = ofFun a l
    simp [ih]

/-- **Measure** for a class given by its residue digits: under the tree measure, the class mod
`b^l` has mass `≤ M_b(l)`. -/
lemma mass_cls {b : ℕ} (cc : ℕ → ℕ) (K : ∀ j, Pre (Dig b) j → Finset (Fin b))
    (hc : ∀ j, cc j < b) (hK : ∀ j u, (K j u).card = cc j) (a : ℕ → Fin b) {l E : ℕ}
    (hl : l ≤ E) : ∑ x ∈ digitCls a l E, meas (treeK b cc K) E x ≤ Mval b cc l := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hl
  have h := class_mass_le b cc K (fun _ => Fintype.card_fin b) hc hK l m (ofFun a l)
  rw [digitCls, sum_filter]
  refine le_of_eq_of_le (sum_congr rfl fun z _ => ?_) h
  by_cases hz : trunc l m z = ofFun a l
  · rw [ite_eq_left ((agree_iff a l m z).2 hz), ite_eq_left hz, mul_one]
  · rw [ite_eq_right (mt (agree_iff a l m z).1 hz), ite_eq_right hz, mul_zero]

/-- Zeroing `c` children, active ones first, is possible when there are at least `c` children:
a set `K` of `c` children containing at least `min(c, #A)` of the active children `A`. -/
lemma exists_zeroed {α : Type*} [Fintype α] [DecidableEq α] (A : Finset α) (c : ℕ)
    (hc : c ≤ Fintype.card α) : ∃ K : Finset α, K.card = c ∧ min c A.card ≤ (K ∩ A).card := by
  rcases le_total c A.card with h | h
  · obtain ⟨K, hKA, hK⟩ := exists_subset_card_eq h
    refine ⟨K, hK, ?_⟩
    rw [inter_eq_left.2 hKA, hK]
    exact min_le_left _ _
  · obtain ⟨K, hAK, -, hK⟩ := exists_subsuperset_card_eq (subset_univ A) h
      (by rwa [card_univ])
    refine ⟨K, hK, ?_⟩
    rw [inter_eq_right.2 hAK]
    exact min_le_right _ _

open Classical in
/-- **Stage bound** at level `l + 1` for classes given by residue digits: if every node of depth
`l` zeroes `cc l` children, active ones first, the probability that `x` lies in one of the
classes of the family `F` is `≤ M_b(l+1)·(#F − c)_+`. -/
lemma level_bound {b : ℕ} (cc : ℕ → ℕ) (K : ∀ j, Pre (Dig b) j → Finset (Fin b))
    (hc : ∀ j, cc j < b) (hK : ∀ j u, (K j u).card = cc j) {ι : Type*} (F : Finset ι)
    (a : ι → ℕ → Fin b) {l E : ℕ} (hlE : l + 1 ≤ E)
    (hact : ∀ u : Pre (Dig b) l,
      min (cc l) (univ.filter fun d => ∃ i ∈ F,
          ofFun (a i) (l + 1) = ((u, d) : Pre (Dig b) l × Fin b)).card ≤
        (K l u ∩ univ.filter fun d => ∃ i ∈ F,
          ofFun (a i) (l + 1) = ((u, d) : Pre (Dig b) l × Fin b)).card) :
    ∑ x, meas (treeK b cc K) E x * (if ∃ i ∈ F, x ∈ digitCls (a i) (l + 1) E then 1 else 0) ≤
      Mval b cc (l + 1) * max ((F.card : ℝ) - cc l) 0 := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hlE
  have h := stage_bound b cc K (fun _ => Fintype.card_fin b) hc hK F
    (fun i => ofFun (a i) (l + 1)) hact m
  have hM0 : 0 ≤ Mval b cc (l + 1) :=
    prod_nonneg fun i _ => le_of_lt (one_div_pos.mpr (gap_pos b cc hc i))
  have hsub : (((F.card - cc l : ℕ)) : ℝ) ≤ max ((F.card : ℝ) - cc l) 0 := by
    rcases le_total (cc l) F.card with h' | h'
    · rw [Nat.cast_sub h']; exact le_max_left _ _
    · rw [Nat.sub_eq_zero_of_le h', Nat.cast_zero]; exact le_max_right _ _
  refine le_trans (le_of_eq (sum_congr rfl fun z _ => ?_)) (h.trans
    (mul_le_mul_of_nonneg_left hsub hM0))
  have hiff : (∃ i ∈ F, z ∈ digitCls (a i) (l + 1) (l + 1 + m)) ↔
      ∃ i ∈ F, ofFun (a i) (l + 1) = trunc (l + 1) m z := by
    simp only [digitCls, mem_filter, mem_univ, true_and, agree_iff]
    exact exists_congr fun i => and_congr_right fun _ => eq_comm
  by_cases hz : ∃ i ∈ F, z ∈ digitCls (a i) (l + 1) (l + 1 + m)
  · rw [ite_eq_left hz, ite_eq_left (hiff.1 hz)]
  · rw [ite_eq_right hz, ite_eq_right (mt hiff.2 hz)]

section model

variable {ι : Type*} [DecidableEq ι]

/-- The stage sets of class `i`: at stage `k`, the class mod `q_k^{v i k}` of residue digits
`a i k`. -/
def stages (q e : ℕ → ℕ) (v : ι → ℕ → ℕ) (a : ι → ∀ k, ℕ → Fin (q k)) (i : ι) :
    ∀ k, Finset (St q e k) :=
  fun k => digitCls (a i k) (v i k) (e k)

open Classical in
/-- The active children of the node `u` of depth `j` at stage `k`, given the prefix `y`: the
digits `d` such that `(u, d)` is the residue of a class of top stage `k` and level `j + 1` that is
active at `y`. -/
noncomputable def act (q e : ℕ → ℕ) (I : Finset ι) (v : ι → ℕ → ℕ)
    (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ) (k : ℕ) (y : Pre (St q e) k) (j : ℕ)
    (u : Pre (Dig (q k)) j) : Finset (Fin (q k)) :=
  univ.filter fun d => ∃ i ∈ I, top i = k ∧ v i k = j + 1 ∧ memb k y (stages q e v a i) = true ∧
    ofFun (a i k) (j + 1) = ((u, d) : Pre (Dig (q k)) j × Fin (q k))

/-- The zeroed children (`c k j` of them, active ones first). -/
noncomputable def zeroed (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (I : Finset ι) (v : ι → ℕ → ℕ)
    (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ) (k : ℕ) (y : Pre (St q e) k) :
    ∀ j, Pre (Dig (q k)) j → Finset (Fin (q k)) :=
  fun j u => if h : c k j ≤ q k then
    Classical.choose (exists_zeroed (act q e I v a top k y j u) (c k j)
      (by rwa [Fintype.card_fin]))
  else ∅

/-- The stage kernels: the tree measure at every prime. -/
noncomputable def kern (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (I : Finset ι) (v : ι → ℕ → ℕ)
    (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ) : ∀ k, Pre (St q e) k → St q e k → ℝ :=
  fun k y => meas (treeK (q k) (c k) (zeroed q e c I v a top k y)) (e k)

end model

/-- The notes' `M_{q_k}(t) = ∏_{i≤t} 1/(q_k − c_{q_k,i})`, truncated to `0` above `e k`. -/
noncomputable def Mtr (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (k t : ℕ) : ℝ :=
  if t ≤ e k then Mval (q k) (c k) t else 0

/-- The caps `c_{q_k, l}` (`c k (l − 1)` in the shifted indexing). -/
noncomputable def capR (c : ℕ → ℕ → ℕ) (k l : ℕ) : ℝ := (c k (l - 1) : ℝ)

/-- **Conclusion with the tree measure (Lemma B′).** Notes: "P(covered) ≤ V =
Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+. So V < 1 means no covering of ℤ/L."

On the digit model of the module docstring, with caps `c k j < q k` at every prime: for a family
`I` of classes with distinct moduli (level vectors) dividing `∏_k q_k^{e_k}`, if
`V = Vsum (Mtr q e c) e (capR c) n < 1`, then some point `z` lies in no class of the family
whose top stage is below `n`. -/
theorem tree_no_covering {ι : Type*} [DecidableEq ι] (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ)
    (hc : ∀ k j, c k j < q k)
    (I : Finset ι) (v : ι → ℕ → ℕ) (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ)
    (htop : ∀ i ∈ I, 1 ≤ v i (top i))
    (hvJ : ∀ i ∈ I, ∀ k ≤ top i, v i k ≤ e k)
    (hv0 : ∀ i ∈ I, ∀ k, top i < k → v i k = 0)
    (hinj : ∀ i ∈ I, ∀ i' ∈ I, (∀ k, v i k = v i' k) → i = i')
    (n : ℕ) (hV : Vsum (Mtr q e c) e (capR c) n < 1) :
    ∃ z : Pre (St q e) n, ∀ i ∈ I, top i < n → memb n z (stages q e v a i) = false := by
  classical
  have hK : ∀ k (y : Pre (St q e) k) j u, (zeroed q e c I v a top k y j u).card = c k j := by
    intro k y j u
    unfold zeroed
    split_ifs with h
    · exact (Classical.choose_spec (exists_zeroed (act q e I v a top k y j u) (c k j)
        (by rw [Fintype.card_fin]; exact h))).1
    · exact absurd (hc k j).le h
  have hKact : ∀ k (y : Pre (St q e) k) j u,
      min (c k j) (act q e I v a top k y j u).card ≤
        (zeroed q e c I v a top k y j u ∩ act q e I v a top k y j u).card := by
    intro k y j u
    unfold zeroed
    split_ifs with h
    · exact (Classical.choose_spec (exists_zeroed (act q e I v a top k y j u) (c k j)
        (by rw [Fintype.card_fin]; exact h))).2
    · exact absurd (hc k j).le h
  have hκ : ∀ k y x, 0 ≤ kern q e c I v a top k y x := fun k y x =>
    meas_nonneg _ (treeK_nonneg (q k) (c k) _ (hc k)) _ _
  have hκ1 : ∀ k y, ∑ x, kern q e c I v a top k y x = 1 := fun k y =>
    sum_meas_tree (q k) (c k) _ (fun _ => Fintype.card_fin _) (hc k) (hK k y) (e k)
  have hMval : ∀ k t, 0 ≤ Mval (q k) (c k) t := fun k t =>
    prod_nonneg fun i _ => le_of_lt (one_div_pos.mpr (gap_pos (q k) (c k) (hc k) i))
  have hManti : ∀ k t, Mtr q e c k (t + 1) ≤ Mtr q e c k t := by
    intro k t
    unfold Mtr
    by_cases h1 : t + 1 ≤ e k
    · rw [ite_eq_left h1, ite_eq_left (by omega : t ≤ e k), Mval, Mval, prod_range_succ]
      have hf : 1 / ((q k : ℝ) - c k t) ≤ 1 := by
        have : (c k t : ℝ) + 1 ≤ q k := by exact_mod_cast hc k t
        rw [div_le_one (by linarith)]; linarith
      exact mul_le_of_le_one_right (hMval k t) hf
    · rw [ite_eq_right h1]
      split_ifs
      · exact hMval k t
      · exact le_rfl
  have hMJ : ∀ k, Mtr q e c k (e k + 1) = 0 := fun k => by simp [Mtr]
  have hc0 : ∀ k l, 0 ≤ capR c k l := fun k l => Nat.cast_nonneg _
  refine no_covering (kern q e c I v a top) hκ hκ1 (Mtr q e c) e hManti hMJ (capR c) hc0 I v
    (stages q e v a) top htop hvJ hv0 hinj ?_ ?_ n hV
  · -- the class masses (Measure)
    intro i hi k hk y
    have hle := hvJ i hi k hk.le
    rw [Mtr, ite_eq_left hle]
    exact mass_cls (c k) _ (hc k) (hK k y) (a i k) hle
  · -- the stage bound
    intro k l y hl1 hlJ
    obtain ⟨l, rfl⟩ : ∃ l', l = l' + 1 := ⟨l - 1, by omega⟩
    set F := (I.filter fun i => top i = k ∧ v i k = l + 1).filter
      fun i => memb k y (stages q e v a i) = true with hF
    have hact : ∀ u : Pre (Dig (q k)) l,
        min (c k l) (univ.filter fun d => ∃ i ∈ F,
            ofFun (a i k) (l + 1) = ((u, d) : Pre (Dig (q k)) l × Fin (q k))).card ≤
          (zeroed q e c I v a top k y l u ∩ univ.filter fun d => ∃ i ∈ F,
            ofFun (a i k) (l + 1) = ((u, d) : Pre (Dig (q k)) l × Fin (q k))).card := by
      intro u
      have e1 : (univ.filter fun d => ∃ i ∈ F,
          ofFun (a i k) (l + 1) = ((u, d) : Pre (Dig (q k)) l × Fin (q k))) =
            act q e I v a top k y l u := by
        ext d
        simp [act, hF, and_assoc]
      rw [e1]
      exact hKact k y l u
    have h := level_bound (c k) (zeroed q e c I v a top k y) (hc k) (hK k y) F
      (fun i => a i k) hlJ hact
    rw [Mtr, ite_eq_left hlJ, capR, Nat.add_sub_cancel]
    refine le_trans (le_of_eq (sum_congr rfl fun x _ => ?_)) h
    have hiff : (∃ i ∈ I, top i = k ∧ v i k = l + 1 ∧ memb k y (stages q e v a i) = true ∧
        x ∈ stages q e v a i k) ↔ ∃ i ∈ F, x ∈ digitCls (a i k) (l + 1) (e k) := by
      constructor
      · rintro ⟨i, hi, ht, hv, hm, hx⟩
        refine ⟨i, by simp [hF, hi, ht, hv, hm], ?_⟩
        simpa [stages, hv] using hx
      · rintro ⟨i, hiF, hx⟩
        simp only [hF, mem_filter] at hiF
        obtain ⟨⟨hi, ht, hv⟩, hm⟩ := hiF
        exact ⟨i, hi, ht, hv, hm, by simpa [stages, hv] using hx⟩
    by_cases hz : ∃ i ∈ I, top i = k ∧ v i k = l + 1 ∧ memb k y (stages q e v a i) = true ∧
        x ∈ stages q e v a i k
    · rw [ite_eq_left hz, ite_eq_left (hiff.1 hz)]
      rfl
    · rw [ite_eq_right hz, ite_eq_right (mt hiff.2 hz)]
      rfl

end OddCoveringTree
