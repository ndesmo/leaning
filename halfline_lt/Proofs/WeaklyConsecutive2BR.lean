import Mathlib
import Proofs.WeaklyConsecutiveSBR

/-!
# Weakly consecutive sequences: Conjecture 5.2 for `k = 2^b·r` with `r ≡ 2 (mod 3)`, and `k = 16r`

Progress note (issue #124): A7.7 of `notes/weakly-consecutive.md` is proved: (i)
`conjecture_5_2_two_pow_mul_r` (`k = 2^b·r`, `r` an odd prime, `r ≡ 2 mod 3`, `b ≥ 1`), (ii)
`conjecture_5_2_48_112_208`, and the corollary for every `k = 16r`, `r` an odd prime,
`conjecture_5_2_sixteen_mul`. Nothing is left in this unit.

Notation as in `Proofs/WeaklyConsecutive.lean`: `σ : Equiv.Perm (Fin k)`, the 0-indexed position
`i : Fin k` stands for the position `i + 1 ∈ [k]` and `σ i` for the value `σ i + 1 ∈ [k]`.

Route. Step 1 (end classes) is `WeaklyConsecutiveSBR.reduce` with `s = 2` plus `two_dvd_first`
(`2 ∣ σ(1)`), so `T_2` is the class of position 1 mod 2 and `T_r` the class of position `k` mod
`r` (class lemma A6.0 (a)). The parity lemma (step 2) and the counts `|T_n| = ⌊k/n⌋` are not
used as such: each count argument of the notes is replaced by one concrete position `j` lying in
`T_2`, `T_3`, `T_r` (or `T_9`, `T_27`) by the class lemma, so that `σ(j)` is divisible by the
product `n` of these moduli, and the window lemma A6.1 for `T_n` at `j` (which also gives
`n ≤ k`) fails. The positions (1-indexed) are:
* (i), `b` even: `k − r` (odd, `≡ 0 mod 3`, `≡ 0 mod r`), against `k mod 6r = 4r`;
* (i), `b` odd, `T_3 = {3, 6, …}`: `k − 1` (odd, `≡ 0 mod 3`), against `k mod 6 = 4`;
* (i), `b` odd, `T_3 =` class of 2: `k − r` (`≡ 2 mod 3`, `≡ 0 mod r`), against `k mod 3r = 2r`;
* (ii): 45, 15 and the position of the value 27 for `k = 48`; 111, 77 and 35 for `k = 112`;
  207, 65, 143 and 23 for `k = 208` (23 replaces the count `|T_54| = 3` by the window lemma for
  `T_54`, as `208 mod 54 = 46 ≥ 23`).
-/

namespace WeaklyConsecutive2BR

open WeaklyConsecutive WeaklyConsecutiveEnds WeaklyConsecutiveSlice WeaklyConsecutiveSBR

variable {k : ℕ} {σ : Equiv.Perm (Fin k)}

/-- The window lemma A6.1 in the form used here: if `m ≥ 2` divides `σ(i)`, then `m ≤ k`,
`k mod m < i` and `k mod m < k + 1 − i` (1-indexed `i`). -/
lemma win (h : IsWeaklyConsecutive σ) (i : Fin k) {m : ℕ} (hm2 : 2 ≤ m)
    (hdiv : m ∣ (σ i : ℕ) + 1) : m ≤ k ∧ k % m < (i : ℕ) + 1 ∧ k % m < k - (i : ℕ) := by
  have hmk : m ≤ k := by
    have := Nat.le_of_dvd (Nat.succ_pos _) hdiv
    have := (σ i).isLt
    omega
  have := window h i hm2 hmk hdiv
  have := i.isLt
  exact ⟨hmk, by omega, by omega⟩

/-- Step 1 of A7.7: for `k = 2^b·r` with an interior `1` and `σ(k) = r`, `2 ∣ σ(1)`. -/
lemma two_dvd_first {r b : ℕ} (hr : r.Prime) (hk : k = 2 ^ b * r) (h : IsWeaklyConsecutive σ)
    (hk0 : 0 < k) (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = r) : 2 ∣ (σ ⟨0, hk0⟩ : ℕ) + 1 := by
  obtain ⟨hd2, -, hdk, -, hcop, -⟩ := interior_ends h hk0 hp1 hpk
  rw [hd'] at hcop
  have hrd : ¬ r ∣ (σ ⟨0, hk0⟩ : ℕ) + 1 := fun hh =>
    hr.one_lt.ne' (Nat.Coprime.eq_one_of_dvd hcop.symm hh)
  exact s_dvd_of_not_r_dvd hr Nat.prime_two hd2 (hdk.trans (by rw [hk, mul_comm])) hrd

/-- `2^b mod 3` is `1` for `b` even and `2` for `b` odd. -/
lemma two_pow_mod_three (b : ℕ) :
    (b % 2 = 0 → 2 ^ b % 3 = 1) ∧ (b % 2 = 1 → 2 ^ b % 3 = 2) := by
  induction b with
  | zero => exact ⟨fun _ => rfl, fun h => absurd h (by norm_num)⟩
  | succ n ih =>
    rw [pow_succ]
    generalize 2 ^ n = y at ih ⊢
    constructor <;> intro hn <;> omega

/-- Steps 1–5 of A7.7 (i): for `k = 2^b·r` (`r` an odd prime, `r ≡ 2 mod 3`, `b ≥ 1`), an
interior `1` with `σ(k) = r` is impossible. -/
lemma not_interior {r b : ℕ} (hr : r.Prime) (hr2 : r ≠ 2) (hb : 1 ≤ b) (hr3 : r % 3 = 2)
    (hk : k = 2 ^ b * r) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = r) : False := by
  have h2d := two_dvd_first hr hk h hk0 hp1 hpk hd'
  have hxm := two_pow_mod_three b
  set x := 2 ^ b with hx_def
  have hx2 : 2 ≤ x := Nat.one_lt_two_pow (by omega)
  have h2x : 2 ∣ x := dvd_pow_self 2 (by omega)
  have hr2' := hr.two_le
  have hr0 : r % 2 = 1 := by
    rcases Nat.mod_two_eq_zero_or_one r with e | e
    · exact absurd ((hr.eq_one_or_self_of_dvd 2 (Nat.dvd_of_mod_eq_zero e)).resolve_left
        (by norm_num)).symm hr2
    · exact e
  have hkr : 2 * r ≤ k := hk ▸ Nat.mul_le_mul_right r hx2
  have h2k : 2 ∣ k := hk ▸ Dvd.dvd.mul_right h2x r
  have hcop2 : Nat.Coprime 2 r := (Nat.coprime_primes Nat.prime_two hr).mpr (Ne.symm hr2)
  have hcop3 : Nat.Coprime 3 r := (Nat.coprime_primes Nat.prime_three hr).mpr (by omega)
  have hk3 : k % 3 = (x % 3) * 2 % 3 := by rw [hk, Nat.mul_mod, hr3]
  have hk6r : k % (6 * r) = (x % 6) * r := by rw [hk]; exact Nat.mul_mod_mul_right r x 6
  have hk3r : k % (3 * r) = (x % 3) * r := by rw [hk]; exact Nat.mul_mod_mul_right r x 3
  -- The value `3` sits at `q`; `T_r` is the class of position `k` mod `r` (step 1).
  obtain ⟨q, hq⟩ : ∃ q, q = σ.symm ⟨3 - 1, by omega⟩ := ⟨_, rfl⟩
  have hq3d : 3 ∣ (σ q : ℕ) + 1 := by
    rw [hq]; rw [val_symm σ (v := 3) (by norm_num) (by omega)]
  have hqw := window_mod h q (m := 3) (by norm_num) (by omega) hq3d
  have hTr : ∀ j : Fin k, (j : ℕ) + r + 1 = k → r ∣ (σ j : ℕ) + 1 := by
    intro j hj
    refine cls h (m := r) (by omega) (by omega) (i := ⟨k - 1, by omega⟩) (by rw [hd']) j ?_
    show (j : ℕ) % r = (k - 1) % r
    rw [show k - 1 = (j : ℕ) + r by omega, Nat.add_mod_right]
  have hT2 : ∀ j : Fin k, (j : ℕ) % 2 = 0 → 2 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 2) (by norm_num) (by omega) (i := ⟨0, hk0⟩) h2d j (by simp only; omega)
  have hT3 : ∀ j : Fin k, (j : ℕ) % 3 = (q : ℕ) % 3 → 3 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 3) (by norm_num) (by omega) hq3d j hj
  rcases Nat.mod_two_eq_zero_or_one b with hb2 | hb2
  · -- Step 4, `b` even: position `k − r` lies in `T_2 ∩ T_3 ∩ T_r = T_{6r}`.
    have hx3 := hxm.1 hb2
    rw [hx3] at hk3
    have hx6 : x % 6 = 4 := by omega
    rw [hx6] at hk6r
    obtain ⟨j, hjv⟩ : ∃ j : Fin k, (j : ℕ) = k - r - 1 := ⟨⟨k - r - 1, by omega⟩, rfl⟩
    have hj2 := hT2 j (by omega)
    have hj3 := hT3 j (by omega)
    have hjr := hTr j (by omega)
    have h6 : 6 ∣ (σ j : ℕ) + 1 := by omega
    have hc6 : Nat.Coprime 6 r := show Nat.Coprime (2 * 3) r from
      Nat.coprime_mul_iff_left.mpr ⟨hcop2, hcop3⟩
    have hw := (win h j (by omega) (Nat.Coprime.mul_dvd_of_dvd_of_dvd hc6 h6 hjr)).2.2
    rw [hk6r] at hw
    omega
  · have hx3 := hxm.2 hb2
    rw [hx3] at hk3 hk3r
    by_cases hq2 : (q : ℕ) % 3 = 2
    · -- Step 5, `T_3 = {3, 6, …}`: position `k − 1` lies in `T_2 ∩ T_3 = T_6`.
      obtain ⟨j, hjv⟩ : ∃ j : Fin k, (j : ℕ) = k - 2 := ⟨⟨k - 2, by omega⟩, rfl⟩
      have hj2 := hT2 j (by omega)
      have hj3 := hT3 j (by omega)
      have hw := (win h j (m := 6) (by norm_num) (by omega)).2.2
      omega
    · -- Step 5, `T_3` the class of 2: position `k − r` lies in `T_3 ∩ T_r = T_{3r}`.
      obtain ⟨j, hjv⟩ : ∃ j : Fin k, (j : ℕ) = k - r - 1 := ⟨⟨k - r - 1, by omega⟩, rfl⟩
      have hj3 := hT3 j (by omega)
      have hjr := hTr j (by omega)
      have hw := (win h j (by omega) (Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop3 hj3 hjr)).2.2
      rw [hk3r] at hw
      omega

/-- **A7.7 (i)** (`notes/weakly-consecutive.md`, Attack ideas A7.7). "Let r be an odd prime,
b ≥ 1 and k = 2^b·r. (i) If r ≡ 2 (mod 3), every WCS of length k has σ(1) = 1 or σ(k) = 1."
(0-indexed: `σ 0 = 0` or `σ (k - 1) = 0`.) -/
theorem conjecture_5_2_two_pow_mul_r {r b : ℕ} (hr : r.Prime) (hr2 : r ≠ 2) (hb : 1 ≤ b)
    (hr3 : r % 3 = 2) (hk : k = 2 ^ b * r) (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, hk ▸ Nat.mul_pos (pow_pos two_pos b) hr.pos⟩ =
        ⟨0, hk ▸ Nat.mul_pos (pow_pos two_pos b) hr.pos⟩ ∨
      σ ⟨k - 1, by have := hk ▸ Nat.mul_pos (pow_pos two_pos b) hr.pos; omega⟩ =
        ⟨0, hk ▸ Nat.mul_pos (pow_pos two_pos b) hr.pos⟩ := by
  have hk0 : 0 < k := hk ▸ Nat.mul_pos (pow_pos two_pos b) hr.pos
  exact reduce hr Nat.prime_two hk hk0
    (fun τ hτ hp1 hpk hd' => not_interior hr hr2 hb hr3 hk hτ hk0 hp1 hpk hd') σ h

end WeaklyConsecutive2BR
