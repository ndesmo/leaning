import Proofs.OddCoveringCerts
import Proofs.OddCoveringDominate

/-!
# Odd coverings: the profile enumeration

Source: `search/odd-covering/floor/SUMMARY.md` (reviewed 2026-12-01), **Check**: "every abundant
profile with N_e ≤ X is dominated by an entry", and its **Profile reduction**: "it suffices to
certify every profile e with N_e ≤ X and σ(N_e) ≥ 2N_e". Issue #293 (part of #193): "the
per-profile certificates … with a proved profile enumeration".

## Results

- `tails X d i m`: every list of exponents `b_i, b_{i+1}, …` (each `≥ 1`, at most `d` of them) on
  the slot primes `p_i, p_{i+1}, …` with `3·m·∏ p_j^{b_j} ≤ X` (`mem_tails`).
- `enumAb X`: for each tail `t` on the slots `1, 2, …`, the profile `a :: t` whose first exponent
  `a` (at `p_0 = 3`) is the largest with `3^a·N_t ≤ X`, kept when it is abundant,
  `2·N ≤ σ(N)` (computed by `prodL`, `sigL`, proved equal to `profileN` and `σ`).
- `dominated_enumAb`: if `X < 2^47`, every profile `e′` (all `e′_i ≥ 1`) with `N_{e′} ≤ X` and
  `σ(N_{e′}) ≥ 2N_{e′}` is dominated by a listed profile of the same length (raise `e′_0` as far
  as `N ≤ X` allows; `σ(3^c·N) ≥ 3^c·σ(N)` keeps it abundant).
- `no_odd_covering_enum` (OC6 from the listed profiles): if `X < 2^47` and every profile of
  `enumAb X` is `Certified`, then no finite family of classes with distinct odd moduli `> 1` and
  lcm `≤ X` covers `ℤ`.
- For `X = 121,750,145,141,624` the list has 6,524 profiles (of 6,555 tails). They are exactly
  the maximal certified profiles of `search/odd-covering/floor/certs_all_floor.json.xz` (both
  checked in Python, 2026-12-03, not in Lean: see the progress note).

## Progress note (issue #293)

Proved: the evaluator and one certificate (`OddCoveringCerts`), domination (`OddCoveringDominate`),
and here the enumeration: OC6 now follows from `∀ P ∈ enumAb 121750145141624, Certified
P.length (profOf P)`, the 6,524 certificates.

Left: **the certificates**. Each listed profile `P` needs `Certified P.length (profOf P)`, by
kernel `decide` on `VsumMQ` as `OddCoveringCerts.certified_worst`, using the caps in
`certs_all_floor.json.xz`. Generate them in files of a few hundred each (so that `lake` checks
them in parallel), with one lemma per file of the form `∀ P ∈ chunk_j, Certified …`.

**Do not evaluate `enumAb 121750145141624` whole in the kernel.** A kernel `decide` of its length
(about 3 min locally) was killed in CI twice (exit 143, about 70 s into this file, 2026-12-03), so
it was removed. Instead split membership by the tail's first exponent (on slot 1, `p = 5`): prove
`P ∈ enumAb X ↔ ∃ b, P ∈ enumAbFrom X b` with `enumAbFrom` the part of `enumAb` whose tail starts
with `b` (or the empty tail), and evaluate one `enumAbFrom X b = chunk_b` per file; split further
by the second exponent if a part is still large. Time one file in CI first.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringEnum

open Finset ArithmeticFunction OddCoveringProfile OddCoveringFloor OddCoveringCerts
  OddCoveringDominate

/-- `Σ_{j ≤ a} p^j`, computed. -/
def sigPow (p : ℕ) : ℕ → ℕ
  | 0 => 1
  | a + 1 => sigPow p a + p ^ (a + 1)

lemma sigPow_eq (p : ℕ) : ∀ a, sigPow p a = ∑ j ∈ range (a + 1), p ^ j
  | 0 => by simp [sigPow]
  | a + 1 => by rw [sigPow, sigPow_eq p a, sum_range_succ _ (a + 1)]

/-- `∏_j f (i + j) (t_j)` over a list of exponents `t`, starting at slot `i`. -/
def foldL (f : ℕ → ℕ → ℕ) : ℕ → List ℕ → ℕ
  | _, [] => 1
  | i, b :: t => f i b * foldL f (i + 1) t

/-- `N = ∏_j p_{i+j}^{t_j}`, computed with the slot primes. -/
def prodL : ℕ → List ℕ → ℕ := foldL fun i b => slotP i ^ b

/-- `σ(N) = ∏_j σ(p_{i+j}^{t_j})`, computed with the slot primes. -/
def sigL : ℕ → List ℕ → ℕ := foldL fun i b => sigPow (slotP i) b

lemma foldL_eq (f g : ℕ → ℕ → ℕ) (hfg : ∀ i < 11, ∀ b, f i b = g i b) :
    ∀ (t : List ℕ) (i : ℕ), i + t.length ≤ 11 →
      foldL f i t = ∏ j ∈ range t.length, g (i + j) (t.getD j 0)
  | [], i, _ => by simp [foldL]
  | b :: t, i, h => by
    simp only [List.length_cons] at h
    rw [foldL, foldL_eq f g hfg t (i + 1) (by omega), List.length_cons, prod_range_succ',
      hfg i (by omega)]
    simp only [List.getD_cons_succ, List.getD_cons_zero, Nat.add_zero]
    rw [mul_comm]
    congr 1
    exact prod_congr rfl fun j _ => by rw [Nat.add_right_comm, Nat.add_assoc]

lemma prodL_eq (t : List ℕ) (i : ℕ) (h : i + t.length ≤ 11) :
    prodL i t = ∏ j ∈ range t.length, oddPrime (i + j) ^ t.getD j 0 :=
  foldL_eq _ (fun i b => oddPrime i ^ b) (fun i hi b => by rw [oddPrime_eq_slotP i hi]) t i h

lemma sigL_eq (t : List ℕ) (i : ℕ) (h : i + t.length ≤ 11) :
    sigL i t = ∏ j ∈ range t.length, sigma 1 (oddPrime (i + j) ^ t.getD j 0) :=
  foldL_eq _ (fun i b => sigma 1 (oddPrime i ^ b))
    (fun i hi b => by
      rw [sigma_one_apply_prime_pow (oddPrime_prime i), sigPow_eq, oddPrime_eq_slotP i hi]) t i h

/-- The computed `N` of a profile list is `profileN`. -/
lemma prodL_zero_eq (P : List ℕ) (h : P.length ≤ 11) :
    prodL 0 P = profileN P.length (profOf P) := by
  rw [prodL_eq P 0 (by omega), profileN]
  exact prod_congr rfl fun j _ => by rw [Nat.zero_add]; rfl

/-- The computed `σ(N)` of a profile list is `σ(profileN)`. -/
lemma sigL_zero_eq (P : List ℕ) (h : P.length ≤ 11) :
    sigL 0 P = sigma 1 (profileN P.length (profOf P)) := by
  rw [sigL_eq P 0 (by omega), profileN,
    sigma_prod_pow (fun i _ => oddPrime_prime i) (fun i j hij _ => (oddPrime_strictMono hij).ne)]
  exact prod_congr rfl fun j _ => by rw [Nat.zero_add]; rfl

lemma slotP_two_le : ∀ i < 11, 2 ≤ slotP i := fun i hi =>
  oddPrime_eq_slotP i hi ▸ (oddPrime_prime i).two_le

lemma prodL_pos : ∀ (t : List ℕ) (i : ℕ), i + t.length ≤ 11 → 0 < prodL i t
  | [], _, _ => by simp [prodL, foldL]
  | b :: t, i, h => by
    simp only [List.length_cons] at h
    have h1 := prodL_pos t (i + 1) (by omega)
    have h2 : 0 < slotP i ^ b := pow_pos (by have := slotP_two_le i (by omega); omega) b
    simp only [prodL, foldL] at h1 ⊢
    exact Nat.mul_pos h2 h1

/-- The tails: lists of exponents `b_i, b_{i+1}, …`, each in `[1, 47]`, at most `d` of them,
with `3·m·∏_j p_{i+j}^{b_j} ≤ X`. -/
def tails (X : ℕ) : ℕ → ℕ → ℕ → List (List ℕ)
  | 0, _, _ => [[]]
  | d + 1, i, m => [] :: ((List.range' 1 47).filter fun b => decide (3 * (m * slotP i ^ b) ≤ X)).flatMap
      fun b => (tails X d (i + 1) (m * slotP i ^ b)).map (b :: ·)

/-- Every admissible tail is listed. -/
lemma mem_tails {X : ℕ} (hX : X < 2 ^ 47) :
    ∀ (t : List ℕ) (d i m : ℕ), t.length ≤ d → i + t.length ≤ 11 → (∀ x ∈ t, 1 ≤ x) → 0 < m →
      3 * (m * prodL i t) ≤ X → t ∈ tails X d i m
  | [], d, i, m, _, _, _, _, _ => by cases d <;> simp [tails]
  | b :: t, d, i, m, hd, hi, h1, hm, hX' => by
    simp only [List.length_cons] at hd hi
    obtain ⟨d, rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
    have hp := slotP_two_le i (by omega)
    have hpt := prodL_pos t (i + 1) (by omega)
    have hdef : prodL i (b :: t) = slotP i ^ b * prodL (i + 1) t := rfl
    rw [hdef] at hX'
    have hb1 : 1 ≤ b := h1 b List.mem_cons_self
    have hpb : slotP i ^ b ≤ X := by
      calc slotP i ^ b ≤ 3 * (m * (slotP i ^ b * prodL (i + 1) t)) := by
            have : slotP i ^ b ≤ slotP i ^ b * prodL (i + 1) t := Nat.le_mul_of_pos_right _ hpt
            have : slotP i ^ b * prodL (i + 1) t ≤ m * (slotP i ^ b * prodL (i + 1) t) :=
              Nat.le_mul_of_pos_left _ hm
            omega
        _ ≤ X := hX'
    have hb47 : b < 47 := by
      have : 2 ^ b < 2 ^ 47 := (Nat.pow_le_pow_left hp b).trans_lt (hpb.trans_lt hX)
      exact (Nat.pow_lt_pow_iff_right (by norm_num)).1 this
    simp only [tails, List.mem_cons, reduceCtorEq, false_or, List.mem_flatMap, List.mem_filter,
      List.mem_range'_1, decide_eq_true_eq, List.mem_map, List.cons.injEq]
    refine ⟨b, ⟨⟨hb1, by omega⟩, ?_⟩, t, ?_, rfl, rfl⟩
    · calc 3 * (m * slotP i ^ b) ≤ 3 * (m * (slotP i ^ b * prodL (i + 1) t)) := by
            have := Nat.le_mul_of_pos_right (slotP i ^ b) hpt
            have := Nat.mul_le_mul_left m this
            omega
        _ ≤ X := hX'
    · exact mem_tails hX t d (i + 1) (m * slotP i ^ b) (by omega) (by omega)
        (fun x hx => h1 x (List.mem_cons_of_mem b hx))
        (Nat.mul_pos hm (pow_pos (by omega) b)) (by rw [Nat.mul_assoc]; exact hX')

/-- The largest `a ≤ 47` with `3^a·m ≤ X`. -/
def topA (X m : ℕ) : ℕ := Nat.findGreatest (fun a => 3 ^ a * m ≤ X) 47

/-- The listed profiles: each tail on the slots `1, 2, …` with the largest first exponent, kept
when abundant. -/
def enumAb (X : ℕ) : List (List ℕ) :=
  ((tails X 10 1 1).map fun t => topA X (prodL 1 t) :: t).filter
    fun P => decide (2 * prodL 0 P ≤ sigL 0 P)

/-- `x·σ(y) ≤ σ(x·y)`: the divisors of `y`, times `x`, divide `x·y`. -/
lemma mul_sigma_le {x y : ℕ} (hx : x ≠ 0) (hy : y ≠ 0) : x * sigma 1 y ≤ sigma 1 (x * y) := by
  simp only [sigma_one_apply, mul_sum]
  calc ∑ d ∈ y.divisors, x * d = ∑ d ∈ y.divisors.map ⟨(x * ·), mul_right_injective₀ hx⟩, d := by
        rw [sum_map]; rfl
    _ ≤ ∑ d ∈ (x * y).divisors, d := by
        apply sum_le_sum_of_subset
        intro z hz
        simp only [mem_map, Function.Embedding.coeFn_mk, Nat.mem_divisors] at hz ⊢
        obtain ⟨d, ⟨hd, -⟩, rfl⟩ := hz
        exact ⟨Nat.mul_dvd_mul_left x hd, Nat.mul_ne_zero hx hy⟩

/-- A profile with `N ≤ X` has at most eleven slots when `X < 2^47`
(`3·5·7·…·37·41 > 3·5·7·…·37·38 > 2^47`). -/
lemma length_le_eleven {X n : ℕ} {e : ℕ → ℕ} (hX : X < 2 ^ 47) (he1 : ∀ i < n, 1 ≤ e i)
    (hN : profileN n e ≤ X) : n ≤ 11 := by
  by_contra hn
  push Not at hn
  have h1 : ∏ i ∈ range n, oddPrime i ≤ profileN n e :=
    prod_le_prod fun i hi => Nat.le_self_pow (by have := he1 i (mem_range.1 hi); omega) _
  have h2 : ∏ i ∈ range 12, oddPrime i ≤ ∏ i ∈ range n, oddPrime i :=
    prod_le_prod_of_subset_of_one_le (range_subset_range.2 (by omega))
      fun i _ _ => (oddPrime_prime i).one_lt.le
  have h11 : ∏ i ∈ range 11, oddPrime i = 3710369067405 := by
    rw [prod_congr rfl fun i hi => oddPrime_eq_slotP i (mem_range.1 hi)]
    decide
  have h38 : 38 ≤ oddPrime 11 := by
    have := oddPrime_strictMono (show 10 < 11 by norm_num)
    rw [oddPrime_eq_slotP 10 (by norm_num)] at this
    exact this
  rw [prod_range_succ, h11] at h2
  omega

/-- **Every abundant profile is dominated by a listed one.** If `X < 2^47`, every profile `e′`
(with `n` slots, `e′ i ≥ 1`) with `N_{e′} ≤ X` and `σ(N_{e′}) ≥ 2N_{e′}` is dominated by a
profile `P` of `enumAb X` with `n` slots: `e′ i ≤ P_i` for `i < n`. -/
theorem dominated_enumAb {X : ℕ} (hX : X < 2 ^ 47) (n : ℕ) (e' : ℕ → ℕ)
    (he1 : ∀ i < n, 1 ≤ e' i) (hN : profileN n e' ≤ X)
    (hσ : 2 * profileN n e' ≤ sigma 1 (profileN n e')) :
    ∃ P ∈ enumAb X, P.length = n ∧ ∀ i < n, e' i ≤ profOf P i := by
  have hn11 := length_le_eleven hX he1 hN
  obtain ⟨n, rfl⟩ : ∃ n', n = n' + 1 := by
    rcases n with _ | n
    · simp [profileN] at hσ
    · exact ⟨n, rfl⟩
  set t : List ℕ := (List.range n).map fun j => e' (j + 1) with ht
  have htlen : t.length = n := by simp [ht]
  have htget : ∀ j < n, t.getD j 0 = e' (j + 1) := fun j hj => by
    simp [ht, List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hj]
  set m := prodL 1 t with hm
  have hmpos : 0 < m := prodL_pos t 1 (by omega)
  have hNm : profileN (n + 1) e' = 3 ^ e' 0 * m := by
    rw [hm, prodL_eq t 1 (by omega), profileN, prod_range_succ', oddPrime_zero, htlen, mul_comm]
    congr 1
    exact prod_congr rfl fun j hj => by
      rw [htget j (mem_range.1 hj), Nat.add_comm 1 j]
  have he0 : 1 ≤ e' 0 := he1 0 (by omega)
  have hP0 : 3 ^ e' 0 * m ≤ X := hNm ▸ hN
  have he47 : e' 0 ≤ 47 := by
    have : 2 ^ e' 0 < 2 ^ 47 :=
      calc 2 ^ e' 0 ≤ 3 ^ e' 0 := Nat.pow_le_pow_left (by norm_num) _
        _ ≤ 3 ^ e' 0 * m := Nat.le_mul_of_pos_right _ hmpos
        _ < 2 ^ 47 := hP0.trans_lt hX
    exact ((Nat.pow_lt_pow_iff_right (by norm_num)).1 this).le
  set a := topA X m with ha
  have hea : e' 0 ≤ a := Nat.le_findGreatest he47 hP0
  have haX : 3 ^ a * m ≤ X := Nat.findGreatest_spec (P := fun a => 3 ^ a * m ≤ X) he47 hP0
  refine ⟨a :: t, ?_, by simp [htlen], fun i hi => ?_⟩
  · simp only [enumAb, List.mem_filter, List.mem_map, decide_eq_true_eq]
    refine ⟨⟨t, mem_tails hX t 10 1 1 (by omega) (by omega) ?_ (by norm_num) ?_, rfl⟩, ?_⟩
    · intro x hx
      obtain ⟨j, hj, rfl⟩ := List.mem_map.1 hx
      exact he1 (j + 1) (by have := List.mem_range.1 hj; omega)
    · have : 3 ≤ 3 ^ e' 0 := Nat.le_self_pow (by omega) 3
      have := Nat.mul_le_mul_right m this
      omega
    · have hlen : (a :: t).length ≤ 11 := by simp [htlen]; omega
      rw [sigL_zero_eq _ hlen, ← prodL_zero_eq _ hlen]
      have hP : prodL 0 (a :: t) = 3 ^ (a - e' 0) * profileN (n + 1) e' := by
        show slotP 0 ^ a * prodL 1 t = _
        rw [hNm, ← hm, ← mul_assoc, ← pow_add, Nat.sub_add_cancel hea]
        rfl
      rw [hP]
      calc 2 * (3 ^ (a - e' 0) * profileN (n + 1) e')
          = 3 ^ (a - e' 0) * (2 * profileN (n + 1) e') := by ring
        _ ≤ 3 ^ (a - e' 0) * sigma 1 (profileN (n + 1) e') := Nat.mul_le_mul_left _ hσ
        _ ≤ _ := mul_sigma_le (by positivity) (by rw [hNm]; positivity)
  · rcases i with _ | j
    · exact hea
    · show e' (j + 1) ≤ (a :: t).getD (j + 1) 0
      rw [List.getD_cons_succ, htget j (by omega)]

/-- **OC6 from the listed profiles.** If `X < 2^47` and every profile `P` of `enumAb X` passes a
check (`Certified`), then every finite family of classes `r i mod d i` with distinct odd moduli
`d i > 1` and lcm `≤ X` misses some integer. -/
theorem no_odd_covering_enum {X : ℕ} (hX : X < 2 ^ 47)
    (hcert : ∀ P ∈ enumAb X, Certified P.length (profOf P))
    {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hodd : ∀ i ∈ I, Odd (d i)) (hdinj : Set.InjOn d I)
    (hlcm : I.lcm d ≤ X) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] := by
  refine no_odd_covering_dom (fun n e' he1 hN hσ => ?_) I d r hd1 hodd hdinj hlcm
  obtain ⟨P, hP, hlen, hle⟩ := dominated_enumAb hX n e' he1 hN hσ
  exact ⟨P.length, profOf P, hlen.ge, hle, hcert P hP⟩

end OddCoveringEnum
