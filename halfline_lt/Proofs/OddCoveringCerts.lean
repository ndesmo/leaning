import Proofs.OddCoveringFloor

/-!
# Odd coverings: checking a profile certificate in Lean

Source: `search/odd-covering/floor/SUMMARY.md` (reviewed 2026-12-01) and its checker `check.py`
(`value`: the distribution of `D` is built prime by prime, and
`V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+`). Issue #293 (part of #193): "the per-profile
certificates (`norm_num` on each V < 1)".

## Results

- `distQ`: the law of `D_{<n} = ∏_{k<n} (1 + T_k)` as a list of (value, probability) pairs over
  `ℚ`, built as in `check.py` (without merging equal values).
- `rhs_eq_dist`: `OddCoveringMultiStage.rhs`, the iterated expectation `E(r·D_{<n} − c)_+`, equals
  the sum over this list.
- `VsumQ`, `Vsum_eq_VsumQ`: a computable `V` over `ℚ` whose cast is `OddCoveringMonotone.Vsum`.
- `oddPrime_eq_slotP`: the first eleven odd primes, `3, 5, …, 37`.
- `certified_cond`, `certified_tree`: a profile is `OddCoveringFloor.Certified` as soon as its
  caps are below the slot primes and the computable `V` is `< 1`; both side conditions are
  decidable, so a certificate is checked by `decide`.
- `certified_worst`: the worst floor certificate, profile `(5,4,2,2,1,1,1,1)`
  (`N_e = 3⁵·5⁴·7²·11²·13·17·19·23`), cond at `3` and caps `[1,1,1,1],[2,2],[4,4],[6],[8],[9],[12]`,
  has `V = 66019241791/66284064000 < 1`.

## Progress note (issue #293)

Proved here: the evaluator and its soundness, and one certificate, the worst of the 27,887
(`worst_V` by kernel `decide`; no `native_decide`, standard axioms only). Its kernel check takes
about 14 s on a laptop, for a list of 6·5·3·3·2·2·2·2 = 4,320 (value, probability) pairs.

Left, in order:
1. **Merge equal values** in `distQ` (with a lemma that merging keeps every sum
   `Σ p·g(v)`): the values of `D` are products of small integers, so the lists shrink by a large
   factor. Without it, the 27,887 certificates sum to about 4.8·10⁸ pair-levels, roughly 6,000
   times this one, which is too slow for CI.
2. **Monotonicity in the profile**: `V` does not decrease when an exponent is raised or a slot
   is added (caps kept), so that only the maximal certified profiles (6,524 of the 27,887) need a
   kernel check, as `check.py` accepts dominating certificates.
3. **The enumeration**: a decidable check that every profile with `e_i ≥ 1`, `N_e ≤ X` and
   `σ(N_e) ≥ 2N_e` is dominated by a listed certificate, with its soundness, so that
   `OddCoveringFloor.no_odd_covering` gives OC6. The certificates go in generated files of a few
   hundred each, so that `lake` checks them in parallel.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringCerts

open Finset OddCoveringMultiStage OddCoveringMonotone OddCoveringTree OddCoveringCondStage
  OddCoveringProfile OddCoveringStage OddCoveringFloor

/-- The law of `D_{<n} = ∏_{k<n} (1 + T_k)`, `P(T_k = t) = M k t − M k (t+1)` for `t ≤ J k`, as a
list of (value, probability) pairs. -/
def distQ (M : ℕ → ℕ → ℚ) (J : ℕ → ℕ) : ℕ → List (ℚ × ℚ)
  | 0 => [(1, 1)]
  | n + 1 => (List.range (J n + 1)).flatMap fun (t : ℕ) =>
      (distQ M J n).map fun vp => (vp.1 * ((t : ℚ) + 1), vp.2 * (M n t - M n (t + 1)))

/-- `E(D − c)_+` for a law given as a list of (value, probability) pairs. -/
def stopQ (L : List (ℚ × ℚ)) (c : ℚ) : ℚ := (L.map fun vp => vp.2 * max (vp.1 - c) 0).sum

lemma sum_range_list (f : ℕ → ℝ) : ∀ m, ∑ t ∈ range m, f t = ((List.range m).map f).sum
  | 0 => by simp
  | m + 1 => by
    rw [sum_range_succ, sum_range_list f m, List.range_succ, List.map_append, List.sum_append]
    simp

lemma sum_flatMap' {α : Type*} (l : List α) (f : α → List ℝ) :
    (l.flatMap f).sum = (l.map fun a => (f a).sum).sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp [List.flatMap_cons, List.sum_append, ih]

/-- `rhs`, the iterated expectation `E(r·D_{<n} − c)_+`, is the sum over the list `distQ`. -/
theorem rhs_eq_dist (M : ℕ → ℕ → ℚ) (J : ℕ → ℕ) : ∀ n (r c : ℝ),
    rhs (fun k t => (M k t : ℝ)) J n r c =
      ((distQ M J n).map fun vp => (vp.2 : ℝ) * max (r * vp.1 - c) 0).sum
  | 0, r, c => by simp [rhs, distQ]
  | n + 1, r, c => by
    rw [rhs, sum_range_list, distQ, List.map_flatMap, sum_flatMap']
    congr 1
    refine List.map_congr_left fun t _ => ?_
    rw [rhs_eq_dist M J n, ← List.sum_map_mul_left, List.map_map]
    congr 1
    refine List.map_congr_left fun vp _ => ?_
    simp only [Function.comp, Rat.cast_mul, Rat.cast_sub, Rat.cast_add, Rat.cast_natCast,
      Rat.cast_one]
    ring_nf

/-- The computable `V = Σ_{n<k} Σ_{1≤l≤J n} M n l · E(D_{<n} − c n l)_+`. -/
def VsumQ (M : ℕ → ℕ → ℚ) (J : ℕ → ℕ) (c : ℕ → ℕ → ℚ) (k : ℕ) : ℚ :=
  ((List.range k).map fun n => (fun D : List (ℚ × ℚ) =>
    ((List.range (J n)).map fun l => M n (l + 1) * stopQ D (c n (l + 1))).sum) (distQ M J n)).sum

lemma sum_Icc_list (J : ℕ) (f : ℕ → ℝ) :
    ∑ l ∈ Icc 1 J, f l = ((List.range J).map fun l => f (l + 1)).sum := by
  rw [← sum_range_list]
  induction J with
  | zero => simp
  | succ J ih => rw [sum_Icc_succ_top (by omega), ih, sum_range_succ]

/-- **Soundness of the evaluator.** The cast of `VsumQ` is `Vsum`. -/
theorem Vsum_eq_VsumQ (M : ℕ → ℕ → ℚ) (J : ℕ → ℕ) (c : ℕ → ℕ → ℚ) (k : ℕ) :
    Vsum (fun n t => (M n t : ℝ)) J (fun n l => (c n l : ℝ)) k = (VsumQ M J c k : ℝ) := by
  unfold Vsum VsumQ
  rw [sum_range_list, Rat.cast_list_sum, List.map_map]
  congr 1
  refine List.map_congr_left fun n _ => ?_
  simp only [Function.comp]
  rw [sum_Icc_list, Rat.cast_list_sum, List.map_map]
  congr 1
  refine List.map_congr_left fun l _ => ?_
  simp only [Function.comp, stopQ, Rat.cast_mul, Rat.cast_list_sum, List.map_map]
  rw [rhs_eq_dist]
  congr 2
  refine List.map_congr_left fun vp _ => ?_
  simp [Rat.cast_max]

/-- `Vsum` only reads the survival vectors of the slots below `k`. -/
lemma rhs_congr (M M' : ℕ → ℕ → ℝ) (J : ℕ → ℕ) :
    ∀ n, (∀ m < n, ∀ t, M m t = M' m t) → ∀ r c, rhs M J n r c = rhs M' J n r c
  | 0, _, _, _ => rfl
  | n + 1, h, r, c => by
    simp only [rhs]
    refine sum_congr rfl fun t _ => ?_
    rw [h n (by omega), h n (by omega), rhs_congr M M' J n (fun m hm => h m (by omega))]

lemma Vsum_congr (M M' : ℕ → ℕ → ℝ) (J : ℕ → ℕ) (c : ℕ → ℕ → ℝ) (k : ℕ)
    (h : ∀ n < k, ∀ t, M n t = M' n t) : Vsum M J c k = Vsum M' J c k := by
  unfold Vsum
  refine sum_congr rfl fun n hn => sum_congr rfl fun l _ => ?_
  have hn := mem_range.1 hn
  rw [h n hn, rhs_congr M M' J n (fun m hm => h m (by omega))]

/-- The first eleven odd primes. -/
def slotP (i : ℕ) : ℕ := [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37].getD i 0

lemma oddPrime_of_count {i q : ℕ} (hq : q.Prime) (hc : Nat.count Nat.Prime q = i + 1) :
    oddPrime i = q := by
  rw [oddPrime, ← hc, Nat.nth_count hq]

/-- `oddPrime i` for `i < 11`: `3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37`. -/
theorem oddPrime_eq_slotP : ∀ i < 11, oddPrime i = slotP i := by
  intro i hi
  interval_cases i <;> exact oddPrime_of_count (by norm_num [slotP]) (by decide)

/-- The tree survival vector over `ℚ`: `∏_{i<t} 1/(p_k − c k i)` for `t ≤ e k`, else `0`. -/
def MtrQ (e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (k t : ℕ) : ℚ :=
  if t ≤ e k then ((List.range t).map fun i => 1 / ((slotP k : ℚ) - c k i)).prod else 0

/-- The cond survival vector at slot `0`, `min(1, p^{−t}/(1 − w))`, `w = Σ_{1≤l≤e} p^{−l}`, and
the tree vector at the other slots. -/
def condMtrQ (e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) : ℕ → ℕ → ℚ
  | 0, t => if t ≤ e 0 then
      min 1 (((slotP 0 : ℚ) ^ t)⁻¹ /
        (1 - ((List.range (e 0)).map fun l => ((slotP 0 : ℚ) ^ (l + 1))⁻¹).sum))
    else 0
  | k + 1, t => MtrQ e c (k + 1) t

lemma prod_range_list (f : ℕ → ℝ) : ∀ m, ∏ t ∈ range m, f t = ((List.range m).map f).prod
  | 0 => by simp
  | m + 1 => by
    rw [prod_range_succ, prod_range_list f m, List.range_succ, List.map_append, List.prod_append]
    simp

lemma Mtr_eq (e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) (k t : ℕ) :
    Mtr slotP e c k t = (MtrQ e c k t : ℝ) := by
  by_cases ht : t ≤ e k
  · simp only [Mtr, MtrQ, Mval, ht, ite_true]
    rw [prod_range_list, Rat.cast_list_prod, List.map_map]
    congr 1
    refine List.map_congr_left fun i _ => ?_
    simp
  · simp [Mtr, MtrQ, ht]

lemma condMtr_eq (e : ℕ → ℕ) (c : ℕ → ℕ → ℕ) :
    ∀ k t, condMtr slotP e c k t = (condMtrQ e c k t : ℝ)
  | 0, t => by
    simp only [condMtr, condMtrQ, OddCoveringMonotone.condM, OddCoveringCond.wcond]
    by_cases ht : t ≤ e 0
    · simp only [ht, ite_true]
      rw [sum_Icc_list]
      simp only [Rat.cast_min, Rat.cast_one, Rat.cast_div, Rat.cast_inv, Rat.cast_pow,
        Rat.cast_natCast, Rat.cast_sub, Rat.cast_list_sum, List.map_map]
      congr 4
      refine List.map_congr_left fun l _ => ?_
      simp
    · simp [ht]
  | k + 1, t => Mtr_eq e c (k + 1) t

/-- A list of caps per slot, read as `c k j` (`0` past the end of a list). -/
def capsOf (L : List (List ℕ)) (k j : ℕ) : ℕ := (L.getD k []).getD j 0

/-- Every listed cap is below its slot prime, and there are at most eleven slots. -/
def capsOK (L : List (List ℕ)) (from_ : ℕ) : Bool :=
  decide (L.length ≤ 11) && (List.range L.length).all fun k =>
    decide (k < from_) || (L.getD k []).all fun x => decide (x < slotP k)

lemma capsOf_lt {L : List (List ℕ)} {from_ : ℕ} (h : capsOK L from_ = true) :
    ∀ k, from_ ≤ k → ∀ j, capsOf L k j < oddPrime k := by
  intro k hk j
  simp only [capsOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, List.mem_range,
    Bool.or_eq_true] at h
  obtain ⟨hlen, hall⟩ := h
  have hpos : 0 < oddPrime k := (oddPrime_prime k).pos
  unfold capsOf
  rw [List.getD_eq_getElem?_getD (l := L)]
  cases hLk : L[k]? with
  | none => simpa [List.getD_eq_getElem?_getD] using hpos
  | some row =>
    obtain ⟨hkL, -⟩ := List.getElem?_eq_some_iff.1 hLk
    have hk11 : k < 11 := by omega
    have hrow : L.getD k [] = row := by rw [List.getD_eq_getElem?_getD, hLk, Option.getD_some]
    rw [Option.getD_some, List.getD_eq_getElem?_getD]
    rcases hall k hkL with h1 | h1
    · omega
    · rw [hrow] at h1
      cases hj : row[j]? with
      | none => simpa using hpos
      | some x =>
        obtain ⟨hjr, hx⟩ := List.getElem?_eq_some_iff.1 hj
        rw [Option.getD_some, oddPrime_eq_slotP k hk11]
        exact h1 x (hx ▸ List.getElem_mem hjr)

/-- **A cond certificate.** If the caps of the slots `k ≥ 1` are below their slot primes and the
computable `V` (cond at the first prime, with cost `c0 = 1` there, so that its term is `0`) is
`< 1`, the profile is certified. -/
theorem certified_cond (k : ℕ) (e : ℕ → ℕ) (L : List (List ℕ)) (hk : k ≤ 11)
    (hL : capsOK L 1 = true)
    (hV : VsumQ (condMtrQ e (capsOf L)) e (fun n l => if n = 0 then 1 else (capsOf L n (l - 1) : ℚ))
      k < 1) : Certified k e := by
  refine Or.inr ⟨capsOf L, fun _ => 1, capsOf_lt hL, fun _ => zero_le_one, ?_⟩
  have hcap : condCap (fun _ => (1 : ℝ)) (capsOf L) =
      fun n l => (((if n = 0 then 1 else (capsOf L n (l - 1) : ℚ)) : ℚ) : ℝ) := by
    funext n l
    cases n <;> simp [condCap, capR]
  rw [hcap, Vsum_congr _ (fun n t => (condMtrQ e (capsOf L) n t : ℝ)) _ _ _ ?_, Vsum_eq_VsumQ]
  · exact_mod_cast hV
  · intro n hn t
    rw [← condMtr_eq]
    cases n with
    | zero => simp only [condMtr, oddPrime_eq_slotP 0 (by omega)]
    | succ n => simp only [condMtr, Mtr, oddPrime_eq_slotP (n + 1) (by omega)]

/-- **A tree certificate.** If every cap is below its slot prime and the computable `V` is `< 1`,
the profile is certified. -/
theorem certified_tree (k : ℕ) (e : ℕ → ℕ) (L : List (List ℕ)) (hk : k ≤ 11)
    (hL : capsOK L 0 = true)
    (hV : VsumQ (MtrQ e (capsOf L)) e (fun n l => (capsOf L n (l - 1) : ℚ)) k < 1) :
    Certified k e := by
  refine Or.inl ⟨capsOf L, fun i j => capsOf_lt hL i (Nat.zero_le i) j, ?_⟩
  have hcap : capR (capsOf L) = fun n l => (((capsOf L n (l - 1) : ℚ)) : ℝ) := by
    funext n l; simp [capR]
  rw [hcap, Vsum_congr _ (fun n t => (MtrQ e (capsOf L) n t : ℝ)) _ _ _ ?_, Vsum_eq_VsumQ]
  · exact_mod_cast hV
  · intro n hn t
    rw [← Mtr_eq]
    simp only [Mtr, oddPrime_eq_slotP n (by omega)]

/-- A profile, read as `e i` (`0` past the end of the list). -/
def profOf (P : List ℕ) (i : ℕ) : ℕ := P.getD i 0

set_option maxRecDepth 100000 in
/-- The computable `V` of the worst floor certificate is `< 1` (kernel evaluation). -/
lemma worst_V : VsumQ (condMtrQ (profOf [5, 4, 2, 2, 1, 1, 1, 1])
      (capsOf [[], [1, 1, 1, 1], [2, 2], [4, 4], [6], [8], [9], [12]]))
    (profOf [5, 4, 2, 2, 1, 1, 1, 1])
    (fun n l => if n = 0 then 1 else
      (capsOf [[], [1, 1, 1, 1], [2, 2], [4, 4], [6], [8], [9], [12]] n (l - 1) : ℚ)) 8 < 1 := by
  decide +kernel

/-- **The worst floor certificate.** Profile `(5,4,2,2,1,1,1,1)`, cond at `3`, caps
`[1,1,1,1], [2,2], [4,4], [6], [8], [9], [12]` at `5, 7, …, 23`:
`V = 66019241791/66284064000 < 1` (`search/odd-covering/floor/certs_all_floor.json.xz`). -/
theorem certified_worst : Certified 8 (profOf [5, 4, 2, 2, 1, 1, 1, 1]) :=
  certified_cond 8 _ [[], [1, 1, 1, 1], [2, 2], [4, 4], [6], [8], [9], [12]] (by norm_num)
    (by decide) worst_V

end OddCoveringCerts
