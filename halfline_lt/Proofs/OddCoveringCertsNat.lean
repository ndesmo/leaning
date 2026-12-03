import Proofs.OddCoveringCerts

/-!
# Odd coverings: a fast certificate check over `ℕ`

Source: `search/odd-covering/floor/SUMMARY.md` (reviewed 2026-12-01) and its checker `check.py`.
Issue #293 (part of #193): "the per-profile certificates (`norm_num` on each V < 1)".

The kernel check of `OddCoveringCerts.VsumMQ` over `ℚ` takes 2 to 15 s per certificate, too slow
for the 6,524 listed profiles. Here the same `V` is computed over `ℕ`: every survival value is
`M n t = A n t / B n` with `A n t, B n ∈ ℕ`, so the law of `D_{<n}` has natural weights over the
common denominator `∏_{j<n} B j`, and `V < 1` becomes one inequality between natural numbers.
Equal values are merged by a sorted merge (`mergeS`), which keeps every sum `Σ w·g(v)` whatever
its input. On three certificates the check takes about 0.2 s each instead of about 9 s.

## Results

- `distN`, `VsumN`, `PB`: the law of `D_{<n}` with natural weights, and `V` times `∏_{j<k} B j`.
- `VsumMQ_eq_N`: if `M n t = A n t / B n` with `B n > 0` and `A n` nonincreasing on the levels
  used, then `VsumMQ M J c k = VsumN A B J c k / PB B k`.
- `treeA`, `MtrQ_eq`: the tree survival vector as `A/B`, with `A t = ∏_{t≤i<e} (p − c_i)`.
- `condA`, `condMtrQ_eq`: the cond survival vector at slot `0` as `A/B`, with
  `B = p^e − Σ_{1≤l≤e} p^{e−l}` and `A t = min(B, p^{e−t})`.
- `certified_treeN`, `certified_condN`: a profile is `OddCoveringFloor.Certified` as soon as its
  caps are below the slot primes and `VsumN < PB` (both decidable over `ℕ`).

## Progress note (issue #293)

Used by the generated files `Proofs/OddCoveringCerts/*.lean`; see the progress note of
`OddCoveringEnum` for what is left.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringCertsNat

open Finset OddCoveringCerts OddCoveringFloor

/-! ### Laws with natural weights -/

/-- Merge two lists of (value, weight) pairs, adding the weights of equal values at the heads
(with `f` steps of fuel). On sorted inputs the result is sorted with distinct values; whatever
the input, it keeps every sum `Σ w·g(v)` (`wsumN_mergeS`). -/
def mergeS : ℕ → List (ℕ × ℕ) → List (ℕ × ℕ) → List (ℕ × ℕ)
  | 0, L, M => L ++ M
  | _ + 1, [], M => M
  | _ + 1, a :: L, [] => a :: L
  | f + 1, a :: L, b :: M =>
    bif Nat.blt a.1 b.1 then a :: mergeS f L (b :: M)
    else bif Nat.blt b.1 a.1 then b :: mergeS f (a :: L) M
    else (a.1, a.2 + b.2) :: mergeS f L M

/-- `Σ w·g(v)` over a list of (value, weight) pairs. -/
def wsumN (L : List (ℕ × ℕ)) (g : ℕ → ℚ) : ℚ := (L.map fun vp => (vp.2 : ℚ) * g vp.1).sum

lemma wsumN_cons (vp : ℕ × ℕ) (L : List (ℕ × ℕ)) (g : ℕ → ℚ) :
    wsumN (vp :: L) g = vp.2 * g vp.1 + wsumN L g := by
  simp [wsumN]

lemma wsumN_append (L M : List (ℕ × ℕ)) (g : ℕ → ℚ) :
    wsumN (L ++ M) g = wsumN L g + wsumN M g := by
  simp [wsumN, List.sum_append]

lemma wsumN_mergeS (g : ℕ → ℚ) :
    ∀ f L M, wsumN (mergeS f L M) g = wsumN L g + wsumN M g
  | 0, L, M => by rw [mergeS, wsumN_append]
  | _ + 1, [], M => by simp [mergeS, wsumN]
  | _ + 1, a :: L, [] => by simp [mergeS, wsumN]
  | f + 1, a :: L, b :: M => by
    simp only [mergeS]
    cases h1 : Nat.blt a.1 b.1
    · cases h2 : Nat.blt b.1 a.1
      · have hab : a.1 = b.1 := by
          have h1' : ¬ a.1 < b.1 := fun h => by rw [← Nat.blt_eq] at h; simp [h] at h1
          have h2' : ¬ b.1 < a.1 := fun h => by rw [← Nat.blt_eq] at h; simp [h] at h2
          omega
        simp only [Bool.cond_false, wsumN_cons, wsumN_mergeS g f L M, hab]
        push_cast
        ring
      · simp only [Bool.cond_false, Bool.cond_true, wsumN_cons, wsumN_mergeS g f (a :: L) M]
        ring
    · simp only [Bool.cond_true, wsumN_cons, wsumN_mergeS g f L (b :: M)]
      ring

/-- One step: from the law of `D_{<n}` to that of `D_{<n+1}`, with `P(T = t) ∝ A t − A (t+1)`
for `t ≤ J`. -/
def stepN (A : ℕ → ℕ) (J : ℕ) (D : List (ℕ × ℕ)) : List (ℕ × ℕ) :=
  (List.range (J + 1)).foldl (fun acc t => mergeS (acc.length + D.length) acc
    (D.map fun vp => (vp.1 * (t + 1), vp.2 * (A t - A (t + 1))))) []

lemma wsumN_foldl (D : List (ℕ × ℕ)) (A : ℕ → ℕ) (g : ℕ → ℚ) :
    ∀ (ts : List ℕ) (acc : List (ℕ × ℕ)),
      wsumN (ts.foldl (fun acc t => mergeS (acc.length + D.length) acc
        (D.map fun vp => (vp.1 * (t + 1), vp.2 * (A t - A (t + 1))))) acc) g =
      wsumN acc g + (ts.map fun t => wsumN
        (D.map fun vp => (vp.1 * (t + 1), vp.2 * (A t - A (t + 1)))) g).sum
  | [], acc => by simp
  | t :: ts, acc => by
    rw [List.foldl_cons, wsumN_foldl D A g ts, wsumN_mergeS, List.map_cons, List.sum_cons]
    ring

lemma wsumN_row (D : List (ℕ × ℕ)) (g : ℕ → ℚ) (t d : ℕ) :
    wsumN (D.map fun vp => (vp.1 * (t + 1), vp.2 * d)) g =
      d * wsumN D fun v => g (v * (t + 1)) := by
  unfold wsumN
  rw [← List.sum_map_mul_left, List.map_map]
  congr 1
  refine List.map_congr_left fun vp _ => ?_
  simp only [Function.comp, Nat.cast_mul]
  ring

/-- The law of `D_{<n}` with natural weights (over the denominator `∏_{j<n} B j`). -/
def distN (A : ℕ → ℕ → ℕ) (J : ℕ → ℕ) : ℕ → List (ℕ × ℕ)
  | 0 => [(1, 1)]
  | n + 1 => stepN (A n) (J n) (distN A J n)

/-- `E(D − c)_+` times the denominator. -/
def stopN (D : List (ℕ × ℕ)) (c : ℕ) : ℕ := (D.map fun vp => vp.2 * (vp.1 - c)).sum

/-- `∏_{j<n} B j`. -/
def PB (B : ℕ → ℕ) (n : ℕ) : ℕ := ((List.range n).map B).prod

/-- `V` times `∏_{j<k} B j`: the term of slot `n` is `Σ_l A n (l+1)·stopN`, times `∏_{n<j<k} B j`. -/
def VsumN (A : ℕ → ℕ → ℕ) (B : ℕ → ℕ) (J : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (k : ℕ) : ℕ :=
  ((List.range k).map fun n => (fun D : List (ℕ × ℕ) =>
    ((List.range (J n)).map fun l => A n (l + 1) * stopN D (c n (l + 1))).sum) (distN A J n) *
      ((List.range' (n + 1) (k - (n + 1))).map B).prod).sum

/-! ### Soundness -/

lemma list_sum_div {α : Type*} (l : List α) (f : α → ℚ) (r : ℚ) :
    (l.map f).sum / r = (l.map fun a => f a / r).sum := by
  simp [div_eq_mul_inv, List.sum_map_mul_right]

lemma wsumN_nil (g : ℕ → ℚ) : wsumN [] g = 0 := by simp [wsumN]

section Sound

variable {M : ℕ → ℕ → ℚ} {A : ℕ → ℕ → ℕ} {B : ℕ → ℕ} {J : ℕ → ℕ} {k : ℕ}

lemma PB_succ (n : ℕ) : PB B (n + 1) = PB B n * B n := by
  simp [PB, List.range_succ, List.prod_append]

lemma PB_pos (hB : ∀ n < k, 0 < B n) : ∀ n ≤ k, 0 < PB B n
  | 0, _ => by simp [PB]
  | n + 1, h => by rw [PB_succ]; exact Nat.mul_pos (PB_pos hB n (by omega)) (hB n (by omega))

/-- `∏_{j<k} B j = ∏_{j<n+1} B j · ∏_{n<j<k} B j`. -/
lemma PB_split {n : ℕ} (hn : n < k) :
    PB B k = PB B (n + 1) * ((List.range' (n + 1) (k - (n + 1))).map B).prod := by
  unfold PB
  have h : List.range' 0 (n + 1) ++ List.range' (0 + (n + 1)) (k - (n + 1)) =
      List.range' 0 (n + 1 + (k - (n + 1))) := List.range'_append_1
  rw [Nat.zero_add, show n + 1 + (k - (n + 1)) = k by omega] at h
  rw [List.range_eq_range', List.range_eq_range', ← List.prod_append, ← List.map_append, h]

/-- **The natural law is the law of `D`.** For every `g`, `Σ p·g(v)` over `distMQ` is
`Σ w·g(v)` over `distN`, divided by `∏_{j<n} B j`. -/
theorem wsum_distMQ_N (hB : ∀ n < k, 0 < B n)
    (hA : ∀ n < k, ∀ t ≤ J n + 1, M n t = A n t / B n)
    (hmono : ∀ n < k, ∀ t ≤ J n, A n (t + 1) ≤ A n t) (g : ℚ → ℚ) :
    ∀ n ≤ k, wsum (distMQ M J n) g = wsumN (distN A J n) (fun v => g v) / PB B n
  | 0, _ => by simp [wsum, wsumN, distMQ, distN, PB]
  | n + 1, hn => by
    have hBn : (B n : ℚ) ≠ 0 := by have := hB n (by omega); positivity
    have hPn : (PB B n : ℚ) ≠ 0 := by have := PB_pos hB n (by omega); positivity
    rw [distMQ, wsum_mergeL, wsum_stepQ, distN, stepN, wsumN_foldl, PB_succ, wsumN_nil,
      zero_add, Nat.cast_mul, list_sum_div]
    congr 1
    refine List.map_congr_left fun t ht => ?_
    have ht' : t ≤ J n := by have := List.mem_range.1 ht; omega
    rw [wsumN_row, wsum_distMQ_N hB hA hmono (fun v => g (v * ((t : ℚ) + 1))) n (by omega),
      hA n (by omega) t (by omega), hA n (by omega) (t + 1) (by omega),
      Nat.cast_sub (hmono n (by omega) t ht')]
    simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_one]
    generalize (wsumN (distN A J n) fun v => g (↑v * (↑t + 1))) = W
    field_simp

lemma cast_tsub_eq_max (v c : ℕ) : ((v - c : ℕ) : ℚ) = max ((v : ℚ) - c) 0 := by
  rcases le_total c v with h | h
  · rw [Nat.cast_sub h, max_eq_left (by rw [sub_nonneg]; exact_mod_cast h)]
  · rw [Nat.sub_eq_zero_of_le h, max_eq_right (by rw [sub_nonpos]; exact_mod_cast h)]
    simp

lemma stopQ_eq (D : List (ℕ × ℕ)) (c : ℕ) :
    wsumN D (fun v => max ((v : ℚ) - c) 0) = stopN D c := by
  simp only [wsumN, stopN, Nat.cast_list_sum, List.map_map]
  congr 1
  refine List.map_congr_left fun vp _ => ?_
  simp [cast_tsub_eq_max]

/-- **The natural `V`.** `VsumMQ M J c k = VsumN A B J c k / ∏_{j<k} B j`. -/
theorem VsumMQ_eq_N (hB : ∀ n < k, 0 < B n)
    (hA : ∀ n < k, ∀ t ≤ J n + 1, M n t = A n t / B n)
    (hmono : ∀ n < k, ∀ t ≤ J n, A n (t + 1) ≤ A n t) (c : ℕ → ℕ → ℕ) :
    VsumMQ M J (fun n l => (c n l : ℚ)) k = VsumN A B J c k / PB B k := by
  have hPk : (PB B k : ℚ) ≠ 0 := by have := PB_pos hB k le_rfl; positivity
  unfold VsumMQ VsumN
  rw [Nat.cast_list_sum, List.map_map, list_sum_div]
  congr 1
  refine List.map_congr_left fun n hn => ?_
  have hn' := List.mem_range.1 hn
  have hBn : (B n : ℚ) ≠ 0 := by have := hB n hn'; positivity
  have hPn : (PB B n : ℚ) ≠ 0 := by have := PB_pos hB n hn'.le; positivity
  simp only [Function.comp]
  rw [PB_split hn', PB_succ]
  have hQ : (((List.range' (n + 1) (k - (n + 1))).map B).prod : ℚ) ≠ 0 := by
    have : 0 < ((List.range' (n + 1) (k - (n + 1))).map B).prod := by
      apply List.prod_pos
      intro x hx
      obtain ⟨j, hj, rfl⟩ := List.mem_map.1 hx
      have := List.mem_range'_1.1 hj
      exact hB j (by omega)
    positivity
  rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_mul, mul_div_mul_right _ _ hQ, Nat.cast_list_sum,
    List.map_map, list_sum_div]
  congr 1
  refine List.map_congr_left fun l hl => ?_
  have hl' := List.mem_range.1 hl
  simp only [Function.comp]
  rw [hA n hn' (l + 1) (by omega), show stopQ (distMQ M J n) (c n (l + 1) : ℚ) =
      wsum (distMQ M J n) (fun v => max (v - c n (l + 1)) 0) from rfl,
    wsum_distMQ_N hB hA hmono _ n hn'.le, stopQ_eq, Nat.cast_mul]
  field_simp

end Sound

/-! ### The tree and cond survival vectors over `ℕ` -/

/-- `A t = ∏_{t ≤ i < e} (p − c i)` for `t ≤ e`, else `0`; the tree vector is `A t / A 0`. -/
def treeA (p e : ℕ) (cs : ℕ → ℕ) (t : ℕ) : ℕ :=
  if t ≤ e then ((List.range' t (e - t)).map fun i => p - cs i).prod else 0

lemma prod_one_div {f : ℕ → ℚ} : ∀ l : List ℕ,
    (l.map fun i => 1 / f i).prod = 1 / (l.map f).prod
  | [] => by simp
  | i :: l => by rw [List.map_cons, List.prod_cons, prod_one_div l, List.map_cons, List.prod_cons,
      div_mul_div_comm, one_mul]

lemma treeA_pos {p e : ℕ} {cs : ℕ → ℕ} (hc : ∀ i, cs i < p) {t : ℕ} (ht : t ≤ e) :
    0 < treeA p e cs t := by
  simp only [treeA, ht, ↓reduceIte]
  apply List.prod_pos
  intro x hx
  obtain ⟨i, -, rfl⟩ := List.mem_map.1 hx
  have := hc i
  omega

lemma treeA_succ {p e : ℕ} {cs : ℕ → ℕ} {t : ℕ} (ht : t < e) :
    treeA p e cs t = (p - cs t) * treeA p e cs (t + 1) := by
  simp only [treeA, show t ≤ e from ht.le, show t + 1 ≤ e from ht, ↓reduceIte]
  rw [show e - t = (e - (t + 1)) + 1 by omega, List.range'_succ, List.map_cons, List.prod_cons]

lemma treeA_mono {p e : ℕ} {cs : ℕ → ℕ} (hc : ∀ i, cs i < p) {t : ℕ} (ht : t ≤ e) :
    treeA p e cs (t + 1) ≤ treeA p e cs t := by
  rcases Nat.lt_or_ge t e with h | h
  · rw [treeA_succ h]
    have := hc t
    exact Nat.le_mul_of_pos_left _ (by omega)
  · simp only [treeA, show ¬ t + 1 ≤ e by omega, ↓reduceIte]
    exact Nat.zero_le _

/-- **The tree vector over `ℕ`.** `MtrQ e c k t = A t / A 0` with `A = treeA`, when every cap is
below the slot prime. -/
lemma MtrQ_eq (e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (k : ℕ) (hc : ∀ i, c k i < slotP k) (t : ℕ) :
    MtrQ e c k t = treeA (slotP k) (e k) (c k) t / treeA (slotP k) (e k) (c k) 0 := by
  have hcast : ∀ i, (((slotP k - c k i : ℕ)) : ℚ) = (slotP k : ℚ) - c k i := fun i =>
    Nat.cast_sub (hc i).le
  rw [MtrQ]
  split_ifs with ht
  · have hsplit : List.range' 0 (e k) = List.range' 0 t ++ List.range' t (e k - t) := by
      have h : List.range' 0 t ++ List.range' (0 + t) (e k - t) = List.range' 0 (t + (e k - t)) :=
        List.range'_append_1
      rw [Nat.zero_add, show t + (e k - t) = e k by omega] at h
      exact h.symm
    have hQ := treeA_pos (cs := c k) hc ht
    have hT : (treeA (slotP k) (e k) (c k) 0 : ℚ) =
        (((List.range t).map fun i => slotP k - c k i).prod : ℕ) * treeA (slotP k) (e k) (c k) t := by
      simp only [treeA, Nat.zero_le, ht, ↓reduceIte]
      rw [Nat.sub_zero, hsplit, List.map_append, List.prod_append, Nat.cast_mul,
        List.range_eq_range']
    have hP : 0 < ((List.range t).map fun i => slotP k - c k i).prod := by
      apply List.prod_pos
      intro x hx
      obtain ⟨i, -, rfl⟩ := List.mem_map.1 hx
      have := hc i
      omega
    rw [hT, prod_one_div, Nat.cast_list_prod, List.map_map]
    have : (List.map (Nat.cast ∘ fun i => slotP k - c k i) (List.range t)) =
        (List.range t).map fun i => (slotP k : ℚ) - c k i :=
      List.map_congr_left fun i _ => hcast i
    rw [this]
    have hQ' : (treeA (slotP k) (e k) (c k) t : ℚ) ≠ 0 := by positivity
    have hP' : ((List.range t).map fun i => (slotP k : ℚ) - c k i).prod ≠ 0 := by
      rw [← this, ← List.map_map, ← Nat.cast_list_prod]
      positivity
    field_simp
  · simp [treeA, ht]

/-- `S = Σ_{1≤l≤e} p^{e−l}`. -/
def condS (p e : ℕ) : ℕ := ((List.range e).map fun l => p ^ (e - (l + 1))).sum

/-- `B = p^e − S`, the denominator of the cond vector. -/
def condB (p e : ℕ) : ℕ := p ^ e - condS p e

/-- `A t = min(B, p^{e−t})` for `t ≤ e`, else `0`; the cond vector is `A t / B`. -/
def condA (p e t : ℕ) : ℕ := if t ≤ e then min (condB p e) (p ^ (e - t)) else 0

lemma condA_mono {p e t : ℕ} (hp : 0 < p) (ht : t ≤ e) : condA p e (t + 1) ≤ condA p e t := by
  rcases Nat.lt_or_ge t e with h | h
  · simp only [condA, show t + 1 ≤ e from h, ht, ↓reduceIte]
    exact min_le_min_left _ (Nat.pow_le_pow_right hp (by omega))
  · simp only [condA, show ¬ t + 1 ≤ e by omega, ↓reduceIte]
    exact Nat.zero_le _

/-- **The cond vector over `ℕ`.** At slot `0`, `condMtrQ e c 0 t = A t / B` with `A = condA`,
`B = condB`, when `S < p^e`. -/
lemma condMtrQ_zero_eq (e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (hS : condS (slotP 0) (e 0) < slotP 0 ^ e 0)
    (t : ℕ) : condMtrQ e c 0 t = condA (slotP 0) (e 0) t / condB (slotP 0) (e 0) := by
  set p := slotP 0 with hp
  set E := e 0 with hE
  have hp0 : (p : ℚ) ≠ 0 := by rw [hp]; simp [slotP]
  have hB : (condB p E : ℚ) = (p : ℚ) ^ E - ((List.range E).map fun l => (p : ℚ) ^ (E - (l + 1))).sum := by
    rw [condB, Nat.cast_sub hS.le, condS, Nat.cast_list_sum, List.map_map, Nat.cast_pow]
    congr 2
    exact List.map_congr_left fun l _ => by simp
  have hw : ((List.range E).map fun l => ((p : ℚ) ^ (l + 1))⁻¹).sum =
      ((List.range E).map fun l => (p : ℚ) ^ (E - (l + 1))).sum / (p : ℚ) ^ E := by
    rw [list_sum_div]
    congr 1
    refine List.map_congr_left fun l hl => ?_
    have hl' := List.mem_range.1 hl
    have hpow : (p : ℚ) ^ E = (p : ℚ) ^ (E - (l + 1)) * (p : ℚ) ^ (l + 1) := by
      rw [← pow_add]; congr 1; omega
    rw [hpow]
    field_simp
  have hB0 : (0 : ℚ) < condB p E := by
    have : 0 < condB p E := Nat.sub_pos_of_lt hS
    exact_mod_cast this
  have h1w : 1 - ((List.range E).map fun l => ((p : ℚ) ^ (l + 1))⁻¹).sum = condB p E / (p : ℚ) ^ E := by
    rw [hw, hB]
    field_simp
  simp only [condMtrQ]
  rw [← hp, ← hE, h1w]
  by_cases ht : t ≤ E
  · simp only [ht, ↓reduceIte, condA]
    rw [Nat.cast_min, ← min_div_div_right hB0.le, div_self hB0.ne', Nat.cast_pow]
    congr 1
    have hpow : (p : ℚ) ^ E = (p : ℚ) ^ (E - t) * (p : ℚ) ^ t := by
      rw [← pow_add]; congr 1; omega
    rw [hpow]
    field_simp
  · simp [ht, condA]

/-! ### Certificates checked over `ℕ` -/

/-- **A tree certificate, checked over `ℕ`.** If every cap is below its slot prime and
`VsumN < PB` for the tree vectors, the profile is certified. -/
theorem certified_treeN (k : ℕ) (e : ℕ → ℕ) (L : List (List ℕ)) (hk : k ≤ 11)
    (hL : capsOK L 0 = true)
    (hV : VsumN (fun n => treeA (slotP n) (e n) (capsOf L n))
      (fun n => treeA (slotP n) (e n) (capsOf L n) 0) e (fun n l => capsOf L n (l - 1)) k <
      PB (fun n => treeA (slotP n) (e n) (capsOf L n) 0) k) : Certified k e := by
  have hc : ∀ n < k, ∀ i, capsOf L n i < slotP n := fun n hn i => by
    rw [← oddPrime_eq_slotP n (by omega)]
    exact capsOf_lt hL n (Nat.zero_le n) i
  have hB : ∀ n < k, 0 < treeA (slotP n) (e n) (capsOf L n) 0 := fun n hn =>
    treeA_pos (hc n hn) (Nat.zero_le _)
  apply certified_tree k e L hk hL
  rw [VsumMQ_eq_N (A := fun n => treeA (slotP n) (e n) (capsOf L n)) hB
    (fun n hn t _ => MtrQ_eq e (capsOf L) n (hc n hn) t)
    (fun n hn t ht => treeA_mono (hc n hn) ht) (fun n l => capsOf L n (l - 1)),
    div_lt_one (by have := PB_pos hB k le_rfl; positivity)]
  exact_mod_cast hV

/-- **A cond certificate, checked over `ℕ`.** If the caps of the slots `k ≥ 1` are below their
slot primes, `S < 3^{e_0}`, and `VsumN < PB` for the cond vector at slot `0` (cost `1` there) and
the tree vectors at the others, the profile is certified. -/
theorem certified_condN (k : ℕ) (e : ℕ → ℕ) (L : List (List ℕ)) (hk : k ≤ 11)
    (hL : capsOK L 1 = true) (hS : condS (slotP 0) (e 0) < slotP 0 ^ e 0)
    (hV : VsumN
      (fun n => if n = 0 then condA (slotP 0) (e 0) else treeA (slotP n) (e n) (capsOf L n))
      (fun n => if n = 0 then condB (slotP 0) (e 0) else treeA (slotP n) (e n) (capsOf L n) 0) e
      (fun n l => if n = 0 then 1 else capsOf L n (l - 1)) k <
      PB (fun n => if n = 0 then condB (slotP 0) (e 0) else treeA (slotP n) (e n) (capsOf L n) 0)
        k) : Certified k e := by
  have hc : ∀ n < k, 1 ≤ n → ∀ i, capsOf L n i < slotP n := fun n hn h1 i => by
    rw [← oddPrime_eq_slotP n (by omega)]
    exact capsOf_lt hL n h1 i
  have hB : ∀ n < k, 0 < (if n = 0 then condB (slotP 0) (e 0)
      else treeA (slotP n) (e n) (capsOf L n) 0) := fun n hn => by
    rcases n with _ | n
    · exact Nat.sub_pos_of_lt hS
    · exact treeA_pos (hc (n + 1) hn (by omega)) (Nat.zero_le _)
  have hcast : (fun n l => if n = 0 then 1 else (capsOf L n (l - 1) : ℚ)) =
      fun n l => (((if n = 0 then 1 else capsOf L n (l - 1) : ℕ)) : ℚ) := by
    funext n l
    split_ifs <;> simp
  apply certified_cond k e L hk hL
  rw [hcast, VsumMQ_eq_N hB (fun n hn t _ => ?_) (fun n hn t ht => ?_),
    div_lt_one (by have := PB_pos hB k le_rfl; positivity)]
  · exact_mod_cast hV
  · rcases n with _ | n
    · exact condMtrQ_zero_eq e (capsOf L) hS t
    · exact MtrQ_eq e (capsOf L) (n + 1) (hc (n + 1) hn (by omega)) t
  · rcases n with _ | n
    · exact condA_mono (by simp [slotP]) ht
    · exact treeA_mono (hc (n + 1) hn (by omega)) ht

end OddCoveringCertsNat
