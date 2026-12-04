import Proofs.OddCoveringTree

/-!
# Odd coverings, Lemma B′: the Conclusion with the cond measure at the first prime

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Measure**, last item (reviewed 2026-12-01, two independent
reviewers), and the certificate checker `search/odd-covering/floor/check.py`. Issue #264 (part of
#193).

Notes, **Measure**: "The first prime may instead use "cond": the uniform measure on the complement
of its pure classes (the classes whose modulus is p^l, at most one per level since the moduli are
distinct). Their union has density ≤ w = Σ_l p^{−l} < 1/2, so the complement has size ≥ (1−w)p^e,
and by a union bound M(l) = min(1, p^{−l}/(1−w)). The stage costs 0, because at the first prime
only pure moduli occur."

`check.py`: "V = sum_i sum_l M_i(l) E(D_i - c_{i,l})_+ (cond slot contributes 0)".

## The model

The digit model of `OddCoveringTree`: stage `k` is `x mod q_k^{e_k}` as a vector of `e k`
base-`q_k` digits (`St q e k`), a class `i` has level vector `v i`, residue digits `a i k` and top
stage `top i`, and its stage set at `k` is `digitCls (a i k) (v i k) (e k)`.

- `digitVal n z = Σ_{j<n} z_j b^j` is the value of a digit vector (first digit least
  significant). It is a bijection onto `[0, b^n)` (`digitEquiv`), and a digit vector is in the
  class of residue digits `a` mod `b^l` iff its value is `≡ digitVal l (ofFun a l) [MOD b^l]`
  (`mem_digitCls_iff`). So `digitCls` is the class `{x | x ≡ r [MOD b^l]}` of
  `OddCoveringCond`, read through `digitVal`.
- The pure classes at the first prime are the classes of top stage `0` (modulus `q_0^l`). Their
  levels are `pureLv I v top`; the residue at level `l` is `pureRes`, the value of the residue
  digits of the class of top stage `0` and level `l` (unique, since the moduli are distinct).
- The stage kernels `condKern`: at `k = 0` the cond measure `OddCoveringCond.condK` on the values
  `digitVal (e 0) x`, at `k ≥ 1` the tree measure `OddCoveringTree.kern`.
- `condMtr`: at `k = 0` the notes' `M(l) = min(1, p^{−l}/(1−w))` (`OddCoveringMonotone.condM`),
  truncated to `0` above `e 0`; at `k ≥ 1` the tree `Mtr`. `condCap c0 c`: caps `c0 l ≥ 0` at
  the first prime (any), `capR c` at `k ≥ 1`. The tree caps need `c k j < q k` only for `k ≥ 1`.

## Results

- `digitVal_lt`, `digitVal_injective`, `digitEquiv`, `sum_digitVal`, `mem_digitCls_iff`,
  `sum_digitCls`: the value of a digit vector.
- `cond_no_covering`: with the cond measure at the first prime (`w < 1`) and the tree measure at
  the others, if `V = Vsum (condMtr q e c) e (condCap c0 c) n < 1`, some point is in no class of
  the family whose top stage is below `n`. The stage bound at the first prime holds because its
  left side is `0`: every class of top stage `0` is pure, and the cond measure gives the pure
  classes mass 0 (`OddCoveringCond.condK_pure`).
- `cond_no_covering_three`: the same for `q 0 ≥ 3` (then `w < 1/2`, `wcond_lt_half`).
- `slot_zero`, `Vsum_eq_Ico`, `cond_slot_zero`: with caps `c 0 l ≥ 1` at the first prime, its
  term of `V` is `0` (`D_{<p} = 1` there, so `(1 − c)_+ = 0`): "the stage costs 0", "cond slot
  contributes 0". With `c0 = 1`, `V` is the sum over the primes after the first.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
`OddCoveringProfile` (PR #276), `OddCoveringStage` (PR #278), `OddCoveringCond` (PR #280),
`OddCoveringConvex` (PR #282), `OddCoveringMonotone` (PR #283), `OddCoveringConclusion`
(PR #284), `OddCoveringTree` (PR #285), and here the cond first stage on the digit model, with the
value map `digitVal`.

Left, in order:
1. The link to `ℤ`: by CRT and `digitVal` (`digitEquiv`) every tuple of digit vectors is
   `x mod L` for some integer `x`, and `x ≡ a (mod d)` with `d | L` is the `digitCls` condition at
   every stage (`mem_digitCls_iff`); so `V < 1` ⇒ no covering of `ℤ` by classes with distinct
   moduli `d | L`, `d > 1`.
2. The final assembly of the profile reduction: `V(Q) ≤ V_formal(e)` by `Vsum_mono`, `Mval_anti`,
   `condM_anti`, combined with `OddCoveringProfile.profile_reduction`.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringCondStage

open Finset OddCoveringMultiStage OddCoveringStage OddCoveringMonotone OddCoveringConclusion
  OddCoveringCond OddCoveringTree

section digits

/-- The value `Σ_{j<n} z_j b^j` of a digit vector (first digit least significant). -/
def digitVal {b : ℕ} : ∀ n, Pre (Dig b) n → ℕ
  | 0, _ => 0
  | n + 1, z => digitVal n (z : Pre (Dig b) n × Fin b).1 +
      ((z : Pre (Dig b) n × Fin b).2 : ℕ) * b ^ n

/-- The value of a digit vector of length `n` is `< b^n`. -/
lemma digitVal_lt {b : ℕ} : ∀ n (z : Pre (Dig b) n), digitVal n z < b ^ n
  | 0, _ => by simp [digitVal]
  | n + 1, z => by
    have h1 := digitVal_lt n (z : Pre (Dig b) n × Fin b).1
    have h2 := Nat.succ_le_of_lt (z : Pre (Dig b) n × Fin b).2.isLt
    have h3 := Nat.mul_le_mul_right (b ^ n) h2
    change digitVal n _ + _ * b ^ n < b ^ (n + 1)
    rw [Nat.succ_mul] at h3
    rw [pow_succ, mul_comm (b ^ n) b]
    omega

/-- The value map is injective. -/
lemma digitVal_injective {b : ℕ} : ∀ n, Function.Injective (digitVal (b := b) n)
  | 0 => fun _ _ _ => rfl
  | n + 1 => by
    rintro (⟨y, d⟩ : Pre (Dig b) n × Fin b) (⟨y', d'⟩ : Pre (Dig b) n × Fin b) h
    change digitVal n y + (d : ℕ) * b ^ n = digitVal n y' + (d' : ℕ) * b ^ n at h
    have hy1 := digitVal_lt n y
    have hy2 := digitVal_lt n y'
    have hv : digitVal n y = digitVal n y' := by
      have := congrArg (· % b ^ n) h
      simp only [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hy1, Nat.mod_eq_of_lt hy2] at this
      exact this
    have hd : (d : ℕ) = d' := by
      rw [hv] at h
      exact Nat.eq_of_mul_eq_mul_right (by omega) (Nat.add_left_cancel h)
    change ((y, d) : Pre (Dig b) n × Fin b) = (y', d')
    rw [digitVal_injective n hv, Fin.ext hd]

/-- There are `b^n` digit vectors of length `n`. -/
lemma card_pre_dig (b : ℕ) : ∀ n, Fintype.card (Pre (Dig b) n) = b ^ n
  | 0 => rfl
  | n + 1 => by
    rw [show Fintype.card (Pre (Dig b) (n + 1)) = Fintype.card (Pre (Dig b) n × Fin b) from rfl,
      Fintype.card_prod, card_pre_dig b n, Fintype.card_fin, pow_succ]

/-- The value map is a bijection from the digit vectors of length `n` onto `[0, b^n)`. -/
noncomputable def digitEquiv (b n : ℕ) : Pre (Dig b) n ≃ Fin (b ^ n) :=
  Equiv.ofBijective (fun z => ⟨digitVal n z, digitVal_lt n z⟩)
    ((Fintype.bijective_iff_injective_and_card _).2
      ⟨fun z z' h => digitVal_injective n (Fin.mk.inj_iff.1 h),
        by rw [card_pre_dig, Fintype.card_fin]⟩)

/-- The values of the digit vectors of length `n` are exactly `[0, b^n)`. -/
lemma image_digitVal (b n : ℕ) : univ.image (digitVal (b := b) n) = range (b ^ n) := by
  refine eq_of_subset_of_card_le (fun x hx => ?_) ?_
  · obtain ⟨z, -, rfl⟩ := mem_image.1 hx
    exact mem_range.2 (digitVal_lt n z)
  · rw [card_range, card_image_of_injective _ (digitVal_injective n), card_univ, card_pre_dig]

/-- A sum over the digit vectors is the sum over their values in `[0, b^n)`. -/
lemma sum_digitVal {b n : ℕ} {β : Type*} [AddCommMonoid β] (g : ℕ → β) :
    ∑ z : Pre (Dig b) n, g (digitVal n z) = ∑ x ∈ range (b ^ n), g x := by
  rw [← image_digitVal, sum_image fun z _ z' _ h => digitVal_injective n h]

/-- `v + d·b^(l+m) ≡ v [MOD b^l]`. -/
lemma add_mul_pow_modEq (v d b l m : ℕ) : v + d * b ^ (l + m) ≡ v [MOD b ^ l] := by
  show (v + d * b ^ (l + m)) % b ^ l = v % b ^ l
  rw [show d * b ^ (l + m) = b ^ l * (d * b ^ m) by ring, Nat.add_mul_mod_self_left]

/-- The value of a digit vector is `≡` the value of its first `l` digits, mod `b^l`. -/
lemma digitVal_trunc {b l : ℕ} :
    ∀ m (z : Pre (Dig b) (l + m)), digitVal (l + m) z ≡ digitVal l (trunc l m z) [MOD b ^ l]
  | 0, _ => Nat.ModEq.refl _
  | m + 1, z => by
    have ih := digitVal_trunc m (z : Pre (Dig b) (l + m) × Fin b).1
    change digitVal (l + m) _ + _ * b ^ (l + m) ≡ digitVal l (trunc l m _) [MOD b ^ l]
    exact (add_mul_pow_modEq _ _ b l m).trans ih

/-- **Digit classes are residue classes.** For `l ≤ n`, a digit vector is in the class mod `b^l`
with residue digits `a` iff its value is `≡ digitVal l (ofFun a l)` mod `b^l`. -/
theorem mem_digitCls_iff {b : ℕ} (a : ℕ → Fin b) {l n : ℕ} (hl : l ≤ n) (z : Pre (Dig b) n) :
    z ∈ digitCls a l n ↔ digitVal n z ≡ digitVal l (ofFun a l) [MOD b ^ l] := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hl
  simp only [digitCls, mem_filter, mem_univ, true_and, agree_iff]
  constructor
  · intro h
    rw [← h]
    exact digitVal_trunc m z
  · intro h
    exact digitVal_injective l (Nat.ModEq.eq_of_lt_of_lt ((digitVal_trunc m z).symm.trans h)
      (digitVal_lt _ _) (digitVal_lt _ _))

/-- A sum over a digit class is the sum over the residue class of the values in `[0, b^n)`. -/
lemma sum_digitCls {b : ℕ} {β : Type*} [AddCommMonoid β] (a : ℕ → Fin b) {l n : ℕ} (hl : l ≤ n)
    (g : ℕ → β) :
    ∑ z ∈ digitCls a l n, g (digitVal n z) =
      ∑ x ∈ (range (b ^ n)).filter (fun x => x ≡ digitVal l (ofFun a l) [MOD b ^ l]), g x := by
  rw [sum_filter]
  refine Eq.trans ?_
    (sum_digitVal (fun x => if x ≡ digitVal l (ofFun a l) [MOD b ^ l] then g x else 0))
  rw [digitCls, sum_filter]
  refine sum_congr rfl fun z _ => ?_
  have h := mem_digitCls_iff a hl z
  simp only [digitCls, mem_filter, mem_univ, true_and] at h
  by_cases hz : agree a l n z = true
  · rw [ite_eq_left hz, ite_eq_left (h.1 hz)]
  · rw [ite_eq_right hz, ite_eq_right (mt h.2 hz)]

end digits

section model

variable {ι : Type*} [DecidableEq ι]

/-- The levels of the pure classes at the first prime (the classes of top stage `0`). -/
def pureLv (I : Finset ι) (v : ι → ℕ → ℕ) (top : ι → ℕ) : Finset ℕ :=
  (I.filter fun i => top i = 0).image fun i => v i 0

open Classical in
/-- The residue of the pure class of level `l`: the value of the residue digits of a class of top
stage `0` and level `l` (unique when the moduli are distinct; `0` if there is none). -/
noncomputable def pureRes (q : ℕ → ℕ) (I : Finset ι) (v : ι → ℕ → ℕ)
    (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ) (l : ℕ) : ℕ :=
  if h : ∃ i ∈ I, top i = 0 ∧ v i 0 = l then digitVal l (ofFun (a (Classical.choose h) 0) l)
  else 0

/-- The stage kernels: the cond measure at the first prime, the tree measure at the others. -/
noncomputable def condKern (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (I : Finset ι) (v : ι → ℕ → ℕ)
    (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ) : ∀ k, Pre (St q e) k → St q e k → ℝ
  | 0 => fun _ x =>
      condK (q 0) (e 0) (pureLv I v top) (pureRes q I v a top) (digitVal (e 0) x)
  | k + 1 => kern q e c I v a top (k + 1)

end model

/-- The survival vectors: the cond bound `min(1, p^{−l}/(1−w))` at the first prime, truncated to
`0` above `e 0`, and the tree bound `Mtr` at the others. -/
noncomputable def condMtr (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) : ℕ → ℕ → ℝ
  | 0, t => if t ≤ e 0 then condM (q 0) (e 0) t else 0
  | k + 1, t => Mtr q e c (k + 1) t

/-- The caps: `c0 l` at the first prime, `c_{q_k, l}` (`capR c`) at the others. -/
noncomputable def condCap (c0 : ℕ → ℝ) (c : ℕ → ℕ → ℕ) : ℕ → ℕ → ℝ
  | 0, l => c0 l
  | k + 1, l => capR c (k + 1) l

lemma condM_nonneg {p e : ℕ} (hw : wcond p e < 1) (t : ℕ) : 0 ≤ condM p e t :=
  le_min zero_le_one (div_nonneg (inv_nonneg.2 (pow_nonneg (Nat.cast_nonneg _) t))
    (by linarith))

/-- **Conclusion with the cond first stage (Lemma B′).** Notes: "The first prime may instead use
"cond" … M(l) = min(1, p^{−l}/(1−w)). The stage costs 0, because at the first prime only pure
moduli occur."

On the digit model of `OddCoveringTree`, with the cond measure at the first prime (`w < 1`, caps
`c0 l ≥ 0` there) and the tree measure with caps `c k j < q k` at the others: for a family `I` of
classes with distinct moduli (level vectors) dividing `∏_k q_k^{e_k}`, if
`V = Vsum (condMtr q e c) e (condCap c0 c) n < 1`, then some point `z` lies in no class of the
family whose top stage is below `n`. -/
theorem cond_no_covering {ι : Type*} [DecidableEq ι] (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ)
    (hc : ∀ k, 1 ≤ k → ∀ j, c k j < q k) (hq0 : 0 < q 0) (hw : wcond (q 0) (e 0) < 1)
    (c0 : ℕ → ℝ) (hc0 : ∀ l, 0 ≤ c0 l)
    (I : Finset ι) (v : ι → ℕ → ℕ) (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ)
    (htop : ∀ i ∈ I, 1 ≤ v i (top i))
    (hvJ : ∀ i ∈ I, ∀ k ≤ top i, v i k ≤ e k)
    (hv0 : ∀ i ∈ I, ∀ k, top i < k → v i k = 0)
    (hinj : ∀ i ∈ I, ∀ i' ∈ I, (∀ k, v i k = v i' k) → i = i')
    (n : ℕ) (hV : Vsum (condMtr q e c) e (condCap c0 c) n < 1) :
    ∃ z : Pre (St q e) n, ∀ i ∈ I, top i < n → memb n z (stages q e v a i) = false := by
  classical
  -- the tree stages `k ≥ 1`
  have hK : ∀ k, 1 ≤ k → ∀ (y : Pre (St q e) k) j u,
      (zeroed q e c I v a top k y j u).card = c k j := by
    intro k hk y j u
    unfold zeroed
    split_ifs with h
    · exact (Classical.choose_spec (exists_zeroed (act q e I v a top k y j u) (c k j)
        (by rw [Fintype.card_fin]; exact h))).1
    · exact absurd (hc k hk j).le h
  have hKact : ∀ k, 1 ≤ k → ∀ (y : Pre (St q e) k) j u,
      min (c k j) (act q e I v a top k y j u).card ≤
        (zeroed q e c I v a top k y j u ∩ act q e I v a top k y j u).card := by
    intro k hk y j u
    unfold zeroed
    split_ifs with h
    · exact (Classical.choose_spec (exists_zeroed (act q e I v a top k y j u) (c k j)
        (by rw [Fintype.card_fin]; exact h))).2
    · exact absurd (hc k hk j).le h
  have hMval : ∀ k, 1 ≤ k → ∀ t, 0 ≤ Mval (q k) (c k) t := fun k hk t =>
    prod_nonneg fun i _ => le_of_lt (one_div_pos.mpr (gap_pos (q k) (c k) (hc k hk) i))
  have hmass1 : ∀ i ∈ I, ∀ k, 1 ≤ k → k < top i → ∀ y : Pre (St q e) k,
      ∑ x ∈ stages q e v a i k, kern q e c I v a top k y x ≤ Mtr q e c k (v i k) := by
    intro i hi k hk1 hk y
    have hle := hvJ i hi k hk.le
    rw [Mtr, ite_eq_left hle]
    exact mass_cls (c k) _ (hc k hk1) (hK k hk1 y) (a i k) hle
  have hstage1 : ∀ k, 1 ≤ k → ∀ l (y : Pre (St q e) k), 1 ≤ l → l ≤ e k →
      ∑ x, kern q e c I v a top k y x *
          (if ∃ i ∈ I, top i = k ∧ v i k = l ∧ memb k y (stages q e v a i) = true ∧
            x ∈ stages q e v a i k then 1 else 0) ≤
        Mtr q e c k l * max ((((I.filter fun i => top i = k ∧ v i k = l).filter
          fun i => memb k y (stages q e v a i) = true).card : ℝ) - capR c k l) 0 := by
    intro k hk1 l y hl1 hlJ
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
      exact hKact k hk1 y l u
    have h := level_bound (c k) (zeroed q e c I v a top k y) (hc k hk1) (hK k hk1 y) F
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
  -- the cond stage `k = 0`
  set P := pureLv I v top with hPdef
  set R := pureRes q I v a top with hRdef
  have hP : P ⊆ Icc 1 (e 0) := by
    intro l hl
    obtain ⟨i, hi', rfl⟩ := mem_image.1 hl
    obtain ⟨hi, ht⟩ := mem_filter.1 hi'
    exact mem_Icc.2 ⟨by simpa [ht] using htop i hi, hvJ i hi 0 (by omega)⟩
  have hcondK0 : ∀ x, 0 ≤ condK (q 0) (e 0) P R x := fun x => by
    unfold condK
    split_ifs <;> positivity
  -- a point of a class of top stage `0` has cond mass `0`
  have hpure : ∀ i ∈ I, top i = 0 → ∀ x : St q e 0, x ∈ stages q e v a i 0 →
      condK (q 0) (e 0) P R (digitVal (e 0) x) = 0 := by
    intro i hi ht x hx
    have hex : ∃ j ∈ I, top j = 0 ∧ v j 0 = v i 0 := ⟨i, hi, ht, rfl⟩
    have hR : R (v i 0) = digitVal (v i 0) (ofFun (a i 0) (v i 0)) := by
      simp only [hRdef, pureRes]
      rw [dite_eq_left hex]
      obtain ⟨hjI, hjt, hjv⟩ := Classical.choose_spec hex
      have hj : Classical.choose hex = i := hinj _ hjI i hi fun k => by
        rcases Nat.eq_zero_or_pos k with rfl | hk
        · exact hjv
        · rw [hv0 _ hjI k (by omega), hv0 i hi k (by omega)]
      rw [hj]
    have hmem : v i 0 ∈ P := mem_image.2 ⟨i, mem_filter.2 ⟨hi, ht⟩, rfl⟩
    refine condK_pure R hmem ?_
    rw [hR]
    exact (mem_digitCls_iff (a i 0) (hvJ i hi 0 (by omega)) x).1 hx
  refine no_covering (condKern q e c I v a top) ?_ ?_ (condMtr q e c) e ?_ ?_ (condCap c0 c) ?_ I v
    (stages q e v a) top htop hvJ hv0 hinj ?_ ?_ n hV
  · -- the kernels are nonnegative
    rintro (_ | k) y x
    · exact hcondK0 _
    · exact meas_nonneg _ (treeK_nonneg (q (k + 1)) (c (k + 1)) _ (hc (k + 1) (by omega))) _ _
  · -- the kernels are probabilities
    rintro (_ | k) y
    · exact (sum_digitVal (b := q 0) (n := e 0) (condK (q 0) (e 0) P R)).trans
        (condK_sum hq0 hP R hw)
    · exact sum_meas_tree (q (k + 1)) (c (k + 1)) _ (fun _ => Fintype.card_fin _)
        (hc (k + 1) (by omega)) (hK (k + 1) (by omega) y) (e (k + 1))
  · -- the survival vectors are nonincreasing
    rintro (_ | k) t
    · show (if t + 1 ≤ e 0 then condM (q 0) (e 0) (t + 1) else 0) ≤
        (if t ≤ e 0 then condM (q 0) (e 0) t else 0)
      by_cases h1 : t + 1 ≤ e 0
      · rw [ite_eq_left h1, ite_eq_left (by omega)]
        have hq1 : (1 : ℝ) ≤ q 0 := by exact_mod_cast hq0
        refine min_le_min le_rfl (div_le_div_of_nonneg_right ?_ (by linarith))
        exact inv_anti₀ (pow_pos (by linarith) t) (pow_le_pow_right₀ hq1 (Nat.le_succ t))
      · rw [ite_eq_right h1]
        split_ifs
        · exact condM_nonneg hw t
        · exact le_rfl
    · show Mtr q e c (k + 1) (t + 1) ≤ Mtr q e c (k + 1) t
      have hk : 1 ≤ k + 1 := by omega
      unfold Mtr
      by_cases h1 : t + 1 ≤ e (k + 1)
      · rw [ite_eq_left h1, ite_eq_left (by omega : t ≤ e (k + 1)), Mval, Mval, prod_range_succ]
        have hf : 1 / ((q (k + 1) : ℝ) - c (k + 1) t) ≤ 1 := by
          have : (c (k + 1) t : ℝ) + 1 ≤ q (k + 1) := by exact_mod_cast hc (k + 1) hk t
          rw [div_le_one (by linarith)]; linarith
        exact mul_le_of_le_one_right (hMval (k + 1) hk t) hf
      · rw [ite_eq_right h1]
        split_ifs
        · exact hMval (k + 1) hk t
        · exact le_rfl
  · -- truncation above `e k`
    rintro (_ | k)
    · show (if e 0 + 1 ≤ e 0 then condM (q 0) (e 0) (e 0 + 1) else 0) = 0
      simp
    · show Mtr q e c (k + 1) (e (k + 1) + 1) = 0
      simp [Mtr]
  · -- the caps are nonnegative
    rintro (_ | k) l
    · exact hc0 l
    · exact Nat.cast_nonneg _
  · -- the class masses (Measure)
    intro i hi k hk y
    rcases k with _ | k
    · have hle := hvJ i hi 0 (by omega)
      show ∑ x ∈ digitCls (a i 0) (v i 0) (e 0), condK (q 0) (e 0) P R (digitVal (e 0) x) ≤
        (if v i 0 ≤ e 0 then condM (q 0) (e 0) (v i 0) else 0)
      rw [ite_eq_left hle, sum_digitCls (a i 0) hle (condK (q 0) (e 0) P R)]
      exact cond_mass_le hq0 hP R hw hle _
    · exact hmass1 i hi (k + 1) (by omega) hk y
  · -- the stage bound
    intro k l y hl1 hlJ
    rcases k with _ | k
    · -- the cond stage covers nothing: its left side is `0`
      have hM : 0 ≤ condMtr q e c 0 l := by
        show 0 ≤ (if l ≤ e 0 then condM (q 0) (e 0) l else 0)
        rw [ite_eq_left hlJ]
        exact condM_nonneg hw l
      refine le_trans (le_of_eq (sum_eq_zero fun x _ => ?_))
        (mul_nonneg hM (le_max_right _ _))
      by_cases hz : ∃ i ∈ I, top i = 0 ∧ v i 0 = l ∧ memb 0 y (stages q e v a i) = true ∧
          x ∈ stages q e v a i 0
      · obtain ⟨i, hi, ht, -, -, hx⟩ := hz
        show condK (q 0) (e 0) P R (digitVal (e 0) x) * _ = 0
        rw [hpure i hi ht x hx, zero_mul]
      · rw [ite_eq_right hz, mul_zero]
    · exact hstage1 (k + 1) (by omega) l y hl1 hlJ

/-- **Conclusion with the cond first stage, `q_0 ≥ 3`.** Then `w < 1/2` (`wcond_lt_half`), so
`cond_no_covering` applies. -/
theorem cond_no_covering_three {ι : Type*} [DecidableEq ι] (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ)
    (hc : ∀ k, 1 ≤ k → ∀ j, c k j < q k) (hq : 3 ≤ q 0)
    (c0 : ℕ → ℝ) (hc0 : ∀ l, 0 ≤ c0 l)
    (I : Finset ι) (v : ι → ℕ → ℕ) (a : ι → ∀ k, ℕ → Fin (q k)) (top : ι → ℕ)
    (htop : ∀ i ∈ I, 1 ≤ v i (top i))
    (hvJ : ∀ i ∈ I, ∀ k ≤ top i, v i k ≤ e k)
    (hv0 : ∀ i ∈ I, ∀ k, top i < k → v i k = 0)
    (hinj : ∀ i ∈ I, ∀ i' ∈ I, (∀ k, v i k = v i' k) → i = i')
    (n : ℕ) (hV : Vsum (condMtr q e c) e (condCap c0 c) n < 1) :
    ∃ z : Pre (St q e) n, ∀ i ∈ I, top i < n → memb n z (stages q e v a i) = false :=
  cond_no_covering q e c hc (by omega) ((wcond_lt_half hq (e 0)).trans (by norm_num)) c0 hc0
    I v a top htop hvJ hv0 hinj n hV

/-- **The first stage costs 0.** With caps `c 0 l ≥ 1` at the first prime, its term of `V` is `0`:
there `D_{<p} = 1`, so `E(D_{<p} − c_{p,l})_+ = (1 − c_{p,l})_+ = 0`. -/
theorem slot_zero (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) (c : ℕ → ℕ → ℝ) (hc1 : ∀ l, 1 ≤ c 0 l) :
    ∑ l ∈ Icc 1 (J 0), M 0 l * rhs M J 0 1 (c 0 l) = 0 :=
  sum_eq_zero fun l _ => by
    show M 0 l * max (1 - c 0 l) 0 = 0
    rw [max_eq_right (by linarith [hc1 l]), mul_zero]

/-- With caps `c 0 l ≥ 1` at the first prime, `V` is the sum over the primes after the first. -/
theorem Vsum_eq_Ico (M : ℕ → ℕ → ℝ) (J : ℕ → ℕ) (c : ℕ → ℕ → ℝ) (hc1 : ∀ l, 1 ≤ c 0 l) :
    ∀ n, Vsum M J c n = ∑ k ∈ Ico 1 n, ∑ l ∈ Icc 1 (J k), M k l * rhs M J k 1 (c k l)
  | 0 => by simp [Vsum]
  | n + 1 => by
    rw [Vsum, range_eq_Ico, sum_eq_sum_Ico_succ_bot (Nat.succ_pos n), slot_zero M J c hc1,
      zero_add]

/-- **"Cond slot contributes 0".** With the caps `c0 l = 1` at the first prime, the cond stage's
term of `V` is `0`, so `V` is the sum over the tree stages `k ≥ 1`. -/
theorem cond_slot_zero (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (n : ℕ) :
    Vsum (condMtr q e c) e (condCap (fun _ => 1) c) n =
      ∑ k ∈ Ico 1 n, ∑ l ∈ Icc 1 (e k),
        condMtr q e c k l * rhs (condMtr q e c) e k 1 (condCap (fun _ => 1) c k l) :=
  Vsum_eq_Ico _ e _ (fun _ => le_rfl) n

end OddCoveringCondStage
