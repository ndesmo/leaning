import Proofs.OddCoveringCondStage

/-!
# Odd coverings, Lemma B′: the link from digit vectors to ℤ

Source: `search/odd-covering/floor/SUMMARY.md`, section "Lemma B′ (the tree/cond form of
`../adaptive` Lemma B)", paragraph **Conclusion** (reviewed 2026-12-01, two independent
reviewers). Issue #264 (part of #193).

Notes, **Conclusion**: "P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+. So V < 1 means no
covering of ℤ/L."

## The link

`OddCoveringTree.tree_no_covering` and `OddCoveringCondStage.cond_no_covering` give, when
`V < 1`, a tuple `z` of digit vectors (stage `k`: `e k` base-`q k` digits) that lies in no stage
set of the family. Here, for distinct primes `q 0, …, q (n−1)` and `L = ∏_{k<n} q_k^{e_k}`:

- a class `r mod d` with `1 < d ∣ L` becomes the digit-model class with level vector
  `v k = ν_{q_k}(d)` (`0` for `k ≥ n`), top stage the last `k < n` with `q_k ∣ d`, and residue
  digits at stage `k` the base-`q_k` digits of `r mod q_k^{e_k}` (`clsV`, `clsTop`, `clsA`);
  distinct moduli give distinct level vectors, since `d` is determined by its valuations at the
  `q_k` (`d ∣ L`);
- by CRT there is an integer `x` with `x ≡ digitVal (e k) z_k (mod q_k^{e_k})` for every `k < n`;
  if `x ≡ r (mod d)` then `x ≡ r (mod q_k^{v k})` at every stage, which is the `digitCls`
  condition (`OddCoveringCondStage.mem_digitCls_iff`), so `z` would be in the class.

## Results

- `int_of_digits`: an uncovered digit tuple gives an uncovered integer.
- `clsV`, `clsTop`, `clsA`: the digit-model class of `r mod d`; `cls_hyps` (from `clsV_le`,
  `clsTop_spec`, `clsV_top`, `clsV_inj`, via `factorization_L`): it meets the hypotheses of
  `tree_no_covering` and `cond_no_covering_three`.
- `digitVal_ofFun_digits`: the first `l` base-`b` digits of `R` have value `R mod b^l`.
- `exists_crt`: by CRT, an integer `x ≡ digitVal z_k (mod q_k^{e_k})` at every stage.
- `tree_int_no_covering`, `cond_int_no_covering`: `V < 1` (tree measure at every prime, or the
  cond measure at the first prime, `q 0 ≥ 3`) ⇒ some integer lies in no class `r_i mod d_i` of a
  finite family with distinct moduli `1 < d_i ∣ ∏_{k<n} q_k^{e_k}`.

## Progress note (issue #264)

Proved: `OddCoveringComparison.one_step` (PR #271), `OddCoveringMultiStage.multi_stage` (PR #274),
`OddCoveringProfile` (PR #276), `OddCoveringStage` (PR #278), `OddCoveringCond` (PR #280),
`OddCoveringConvex` (PR #282), `OddCoveringMonotone` (PR #283), `OddCoveringConclusion`
(PR #284), `OddCoveringTree` (PR #285), `OddCoveringCondStage` (PR #289), and here the link to `ℤ`.

Left: the final assembly of the profile reduction: `V(Q) ≤ V_formal(e)` by `Vsum_mono`,
`Mval_anti`, `condM_anti`, combined with `OddCoveringProfile.profile_reduction`.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringInt

open Finset OddCoveringMultiStage OddCoveringStage OddCoveringMonotone OddCoveringConclusion
  OddCoveringCond OddCoveringTree OddCoveringCondStage

section link

/-- The level vector of a modulus `d`: `ν_{q_k}(d)` at the first `n` stages, `0` above. -/
noncomputable def clsV (q : ℕ → ℕ) (n d : ℕ) (k : ℕ) : ℕ :=
  if k < n then d.factorization (q k) else 0

/-- The top stage of a modulus `d`: the last `k < n` with `q_k ∣ d` (`0` if there is none). -/
noncomputable def clsTop (q : ℕ → ℕ) (n d : ℕ) : ℕ :=
  ((range n).filter fun k => 0 < d.factorization (q k)).sup id

/-- The residue digits of `r`: at stage `k`, the base-`q_k` digits of `r mod q_k^{e_k}`. -/
def clsA (q e : ℕ → ℕ) (hq : ∀ k, 0 < q k) (r : ℤ) : ∀ k, ℕ → Fin (q k) :=
  fun k j => ⟨((r % ((q k ^ e k : ℕ) : ℤ)).toNat / q k ^ j) % q k, Nat.mod_lt _ (hq k)⟩

/-- The value of the first `l` base-`b` digits of `R` is `R mod b^l`. -/
lemma digitVal_ofFun_digits (b R : ℕ) (hb : 0 < b) : ∀ l,
    digitVal l (ofFun (fun j => (⟨(R / b ^ j) % b, Nat.mod_lt _ hb⟩ : Fin b)) l) = R % b ^ l
  | 0 => by simp [digitVal, Nat.mod_one]
  | l + 1 => by
    change digitVal l (ofFun _ l) + (R / b ^ l % b) * b ^ l = _
    rw [digitVal_ofFun_digits b R hb l, Nat.mod_pow_succ, mul_comm]

/-- `ν_p(∏_{k<n} q_k^{e_k}) = Σ_{k<n, q_k = p} e_k`. -/
lemma factorization_L (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime) (p : ℕ) :
    (∏ k ∈ range n, q k ^ e k).factorization p = ∑ k ∈ range n, if q k = p then e k else 0 := by
  rw [Nat.factorization_prod fun k hk => pow_ne_zero _ (hq k (mem_range.1 hk)).ne_zero,
    Finsupp.finsetSum_apply]
  refine sum_congr rfl fun k hk => ?_
  rw [Nat.factorization_pow, (hq k (mem_range.1 hk)).factorization]
  simp [Finsupp.single_apply]

lemma L_ne_zero (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime) :
    ∏ k ∈ range n, q k ^ e k ≠ 0 :=
  prod_ne_zero_iff.2 fun k hk => pow_ne_zero _ (hq k (mem_range.1 hk)).ne_zero

/-- A divisor `d ≠ 0` of `L` has `ν_p(d) ≤ ν_p(L)`. -/
lemma factorization_le_L (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime) {d : ℕ}
    (hd : d ≠ 0) (hdL : d ∣ ∏ k ∈ range n, q k ^ e k) (p : ℕ) :
    d.factorization p ≤ ∑ k ∈ range n, if q k = p then e k else 0 := by
  rw [← factorization_L q e n hq p]
  exact (Nat.factorization_le_iff_dvd hd (L_ne_zero q e n hq)).2 hdL p

/-- The level vector of a divisor of `L` is at most `e`. -/
lemma clsV_le (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime)
    (hqinj : ∀ k < n, ∀ k' < n, q k = q k' → k = k') {d : ℕ} (hd : d ≠ 0)
    (hdL : d ∣ ∏ k ∈ range n, q k ^ e k) (k : ℕ) : clsV q n d k ≤ e k := by
  unfold clsV
  split_ifs with hk
  · refine (factorization_le_L q e n hq hd hdL (q k)).trans (le_of_eq ?_)
    rw [sum_eq_single k]
    · simp
    · intro j hj hjk
      rw [if_neg]
      exact fun h => hjk (hqinj j (mem_range.1 hj) k hk h)
    · intro h
      exact absurd (mem_range.2 hk) h
  · exact Nat.zero_le _

/-- A divisor `d > 1` of `L` has a top stage below `n`, where its level is `≥ 1`. -/
lemma clsTop_spec (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime) {d : ℕ} (hd1 : 1 < d)
    (hdL : d ∣ ∏ k ∈ range n, q k ^ e k) :
    clsTop q n d < n ∧ 1 ≤ clsV q n d (clsTop q n d) := by
  obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd (show d ≠ 1 by omega)
  have hpos := hp.factorization_pos_of_dvd (by omega) hpd
  have hle := factorization_le_L q e n hq (by omega) hdL p
  have hne : ((range n).filter fun k => 0 < d.factorization (q k)).Nonempty := by
    by_contra h
    rw [not_nonempty_iff_eq_empty, filter_eq_empty_iff] at h
    have : ∑ k ∈ range n, (if q k = p then e k else 0) = 0 := by
      refine sum_eq_zero fun k hk => ?_
      rw [if_neg]
      rintro rfl
      exact h hk hpos
    omega
  obtain ⟨k, hk, hks⟩ := exists_mem_eq_sup _ hne id
  rw [mem_filter, mem_range] at hk
  have ht : clsTop q n d = k := hks
  rw [ht]
  refine ⟨hk.1, ?_⟩
  unfold clsV
  rw [if_pos hk.1]
  exact hk.2

/-- The level vector vanishes above the top stage. -/
lemma clsV_top (q : ℕ → ℕ) (n d k : ℕ) (hk : clsTop q n d < k) : clsV q n d k = 0 := by
  unfold clsV
  split_ifs with hkn
  · by_contra h
    have hmem : k ∈ (range n).filter fun k => 0 < d.factorization (q k) :=
      mem_filter.2 ⟨mem_range.2 hkn, Nat.pos_of_ne_zero h⟩
    have := le_sup (f := id) hmem
    exact absurd this (not_le.2 hk)
  · rfl

/-- Divisors of `L` with the same level vector are equal. -/
lemma clsV_inj (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime) {d d' : ℕ} (hd : d ≠ 0)
    (hd' : d' ≠ 0) (hdL : d ∣ ∏ k ∈ range n, q k ^ e k) (hdL' : d' ∣ ∏ k ∈ range n, q k ^ e k)
    (h : ∀ k, clsV q n d k = clsV q n d' k) : d = d' := by
  refine Nat.eq_of_factorization_eq hd hd' fun p => ?_
  by_cases hp : ∃ k < n, q k = p
  · obtain ⟨k, hk, rfl⟩ := hp
    have := h k
    unfold clsV at this
    rwa [if_pos hk, if_pos hk] at this
  · push_neg at hp
    have h0 : ∑ k ∈ range n, (if q k = p then e k else 0) = 0 :=
      sum_eq_zero fun k hk => if_neg (hp k (mem_range.1 hk))
    have h1 := factorization_le_L q e n hq hd hdL p
    have h2 := factorization_le_L q e n hq hd' hdL' p
    omega

/-- **CRT.** For every digit tuple `z` there is an `x` with `x ≡ digitVal z_k (mod q_k^{e_k})` at
every stage, in the form: `z` lies in every class whose stage sets contain each `w` with
`x ≡ digitVal w (mod q_k^{e_k})`. -/
lemma exists_crt (q e : ℕ → ℕ) : ∀ n, (∀ k < n, (q k).Prime) →
    (∀ k < n, ∀ k' < n, q k = q k' → k = k') →
    ∀ z : Pre (St q e) n, ∃ x : ℕ, ∀ S : ∀ k, Finset (St q e k),
      (∀ k < n, ∀ w : St q e k, x ≡ digitVal (e k) w [MOD q k ^ e k] → w ∈ S k) →
        memb n z S = true
  | 0, _, _, _ => ⟨0, fun _ _ => rfl⟩
  | n + 1, hq, hqinj, z => by
    obtain ⟨x0, hx0⟩ := exists_crt q e n (fun k hk => hq k (by omega))
      (fun k hk k' hk' h => hqinj k (by omega) k' (by omega) h) (z : Pre (St q e) n × St q e n).1
    have hco : Nat.Coprime (∏ k ∈ range n, q k ^ e k) (q n ^ e n) := by
      refine Nat.Coprime.prod_left fun k hk => Nat.Coprime.pow _ _
        ((Nat.coprime_primes (hq k (by simp at hk; omega)) (hq n (by omega))).2 fun h => ?_)
      have := hqinj k (by simp at hk; omega) n (by omega) h
      simp at hk
      omega
    obtain ⟨x, hx1, hx2⟩ :=
      Nat.chineseRemainder hco x0 (digitVal (e n) (z : Pre (St q e) n × St q e n).2)
    refine ⟨x, fun S hS => ?_⟩
    refine (memb_succ n (z : Pre (St q e) n × St q e n).1 (z : Pre (St q e) n × St q e n).2 S).2
      ⟨hx0 S fun k hk w hw => hS k (by omega) w ?_, hS n (by omega) _ hx2⟩
    exact (Nat.ModEq.of_dvd (dvd_prod_of_mem (fun k => q k ^ e k) (mem_range.2 hk)) hx1).trans hw

/-- **The link.** An uncovered digit tuple (for the classes `clsV`, `clsA`, `clsTop` of a family
`r_i mod d_i` with `1 < d_i ∣ L`) gives an integer in none of the classes. -/
lemma int_of_digits (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime)
    (hqinj : ∀ k < n, ∀ k' < n, q k = q k' → k = k') (hqpos : ∀ k, 0 < q k)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdL : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (z : Pre (St q e) n)
    (hz : ∀ i ∈ I, clsTop q n (d i) < n → memb n z
      (stages q e (fun i => clsV q n (d i)) (fun i => clsA q e hqpos (r i)) i) = false) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  obtain ⟨x, hx⟩ := exists_crt q e n hq hqinj z
  refine ⟨x, fun i hi hxr => ?_⟩
  have hd0 : d i ≠ 0 := by have := hd1 i hi; omega
  have hmem : memb n z
      (stages q e (fun i => clsV q n (d i)) (fun i => clsA q e hqpos (r i)) i) = true := by
    apply hx
    intro k hk w hw
    change w ∈ digitCls (clsA q e hqpos (r i) k) (clsV q n (d i) k) (e k)
    rw [mem_digitCls_iff _ (clsV_le q e n hq hqinj hd0 (hdL i hi) k)]
    have hVE := clsV_le q e n hq hqinj hd0 (hdL i hi) k
    have hv : clsV q n (d i) k = (d i).factorization (q k) := if_pos hk
    rw [hv] at hVE ⊢
    set V := (d i).factorization (q k) with hV
    set R := (r i % ((q k ^ e k : ℕ) : ℤ)).toNat with hRdef
    have hdig : digitVal V (ofFun (clsA q e hqpos (r i) k) V) = R % q k ^ V :=
      digitVal_ofFun_digits (q k) R (hqpos k) V
    rw [hdig]
    have hR : (R : ℤ) = r i % ((q k ^ e k : ℕ) : ℤ) :=
      Int.toNat_of_nonneg (Int.emod_nonneg _ (by
        have := pow_pos (hqpos k) (e k)
        omega))
    have hdvdE : ((q k ^ V : ℕ) : ℤ) ∣ ((q k ^ e k : ℕ) : ℤ) :=
      Int.natCast_dvd_natCast.2 (pow_dvd_pow _ hVE)
    have hdvdd : ((q k ^ V : ℕ) : ℤ) ∣ (d i : ℤ) := Int.natCast_dvd_natCast.2 (Nat.ordProj_dvd _ _)
    rw [← Int.natCast_modEq_iff]
    have h1 : (digitVal (e k) w : ℤ) ≡ x [ZMOD ((q k ^ V : ℕ) : ℤ)] :=
      ((Int.natCast_modEq_iff.2 hw).symm).of_dvd hdvdE
    have h2 : (x : ℤ) ≡ r i [ZMOD ((q k ^ V : ℕ) : ℤ)] := hxr.of_dvd hdvdd
    have h3 : r i ≡ (R : ℤ) [ZMOD ((q k ^ V : ℕ) : ℤ)] := by
      rw [hR]
      exact (Int.mod_modEq _ _).symm.of_dvd hdvdE
    have h4 : (R : ℤ) ≡ ((R % q k ^ V : ℕ) : ℤ) [ZMOD ((q k ^ V : ℕ) : ℤ)] :=
      Int.natCast_modEq_iff.2 (Nat.mod_modEq _ _).symm
    exact h1.trans (h2.trans (h3.trans h4))
  rw [hz i hi (clsTop_spec q e n hq (hd1 i hi) (hdL i hi)).1] at hmem
  exact Bool.false_ne_true hmem

/-- The digit-model hypotheses for the classes `clsV`, `clsTop` of a family with distinct moduli
`1 < d_i ∣ L`. -/
lemma cls_hyps (q e : ℕ → ℕ) (n : ℕ) (hq : ∀ k < n, (q k).Prime)
    (hqinj : ∀ k < n, ∀ k' < n, q k = q k' → k = k')
    {ι : Type*} (I : Finset ι) (d : ι → ℕ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdL : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (hdinj : Set.InjOn d I) :
    (∀ i ∈ I, 1 ≤ clsV q n (d i) (clsTop q n (d i))) ∧
    (∀ i ∈ I, ∀ k ≤ clsTop q n (d i), clsV q n (d i) k ≤ e k) ∧
    (∀ i ∈ I, ∀ k, clsTop q n (d i) < k → clsV q n (d i) k = 0) ∧
    (∀ i ∈ I, ∀ i' ∈ I, (∀ k, clsV q n (d i) k = clsV q n (d i') k) → i = i') := by
  have hd0 : ∀ i ∈ I, d i ≠ 0 := fun i hi => by have := hd1 i hi; omega
  refine ⟨fun i hi => (clsTop_spec q e n hq (hd1 i hi) (hdL i hi)).2,
    fun i hi k _ => clsV_le q e n hq hqinj (hd0 i hi) (hdL i hi) k,
    fun i _ k hk => clsV_top q n (d i) k hk,
    fun i hi i' hi' h => hdinj hi hi'
      (clsV_inj q e n hq (hd0 i hi) (hd0 i' hi') (hdL i hi) (hdL i' hi') h)⟩

end link

/-- **Conclusion on ℤ, tree measure (Lemma B′).** Notes: "V < 1 means no covering of ℤ/L."

For distinct primes `q 0, …, q (n−1)`, caps `c k j < q k` and
`V = Vsum (Mtr q e c) e (capR c) n < 1`: for every finite family of classes `r i mod d i` with
distinct moduli `1 < d i ∣ ∏_{k<n} q_k^{e_k}`, some integer lies in none of them. -/
theorem tree_int_no_covering (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (n : ℕ)
    (hq : ∀ k < n, (q k).Prime) (hqinj : ∀ k < n, ∀ k' < n, q k = q k' → k = k')
    (hc : ∀ k j, c k j < q k)
    (hV : Vsum (Mtr q e c) e (capR c) n < 1)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdL : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (hdinj : Set.InjOn d I) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  classical
  have hqpos : ∀ k, 0 < q k := fun k => lt_of_le_of_lt (Nat.zero_le _) (hc k 0)
  obtain ⟨h1, h2, h3, h4⟩ := cls_hyps q e n hq hqinj I d hd1 hdL hdinj
  obtain ⟨z, hz⟩ := tree_no_covering q e c hc I (fun i => clsV q n (d i))
    (fun i => clsA q e hqpos (r i)) (fun i => clsTop q n (d i)) h1 h2 h3 h4 n hV
  exact int_of_digits q e n hq hqinj hqpos I d r hd1 hdL z hz

/-- **Conclusion on ℤ, cond measure at the first prime (Lemma B′).** Notes: "The first prime may
instead use "cond" … V < 1 means no covering of ℤ/L."

For distinct primes `q 0, …, q (n−1)` with `q 0 ≥ 3`, caps `c0 l ≥ 0` at the first prime and
`c k j < q k` at the others, and `V = Vsum (condMtr q e c) e (condCap c0 c) n < 1`: for every
finite family of classes `r i mod d i` with distinct moduli `1 < d i ∣ ∏_{k<n} q_k^{e_k}`, some
integer lies in none of them. -/
theorem cond_int_no_covering (q e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (n : ℕ)
    (hq : ∀ k < n, (q k).Prime) (hqinj : ∀ k < n, ∀ k' < n, q k = q k' → k = k')
    (hc : ∀ k, 1 ≤ k → ∀ j, c k j < q k) (hq0 : 3 ≤ q 0)
    (c0 : ℕ → ℝ) (hc0 : ∀ l, 0 ≤ c0 l)
    (hV : Vsum (condMtr q e c) e (condCap c0 c) n < 1)
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hdL : ∀ i ∈ I, d i ∣ ∏ k ∈ range n, q k ^ e k)
    (hdinj : Set.InjOn d I) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  classical
  have hqpos : ∀ k, 0 < q k := fun k => by
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · omega
    · exact lt_of_le_of_lt (Nat.zero_le _) (hc k hk 0)
  obtain ⟨h1, h2, h3, h4⟩ := cls_hyps q e n hq hqinj I d hd1 hdL hdinj
  obtain ⟨z, hz⟩ := cond_no_covering_three q e c hc hq0 c0 hc0 I (fun i => clsV q n (d i))
    (fun i => clsA q e hqpos (r i)) (fun i => clsTop q n (d i)) h1 h2 h3 h4 n hV
  exact int_of_digits q e n hq hqinj hqpos I d r hd1 hdL z hz

end OddCoveringInt
