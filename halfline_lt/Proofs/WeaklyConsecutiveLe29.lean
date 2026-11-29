import Mathlib
import Proofs.WeaklyConsecutiveS2R
import Proofs.WeaklyConsecutiveSBR

/-!
# Weakly consecutive sequences: Conjecture 5.2 for every `k ≤ 29`

Progress note (issue #59): proved, `conjecture_5_2_le_29`. Nothing is left in this unit. It
extends the kernel check `conjecture_5_2_le_16` past `k = 16` without a larger enumeration: every
`k` with `17 ≤ k ≤ 29` is covered by a structural theorem already in Lean.
* `k = 17, 19, 23, 25, 27, 29`: prime powers, `WeaklyConsecutiveEnds.conjecture_5_2_prime_pow`;
* `k = 21, 22, 26`: `p·q`, `WeaklyConsecutiveSlice.conjecture_5_2_mul_primes`;
* `k = 18 = 2·3²`: `WeaklyConsecutiveSlice.conjecture_5_2_r_mul_s_pow` (`r = 2`, `s = 3`);
* `k = 20, 28`: `4r`, `WeaklyConsecutiveS2R.conjecture_5_2_four_mul`;
* `k = 24`: `8r`, `WeaklyConsecutiveSBR.conjecture_5_2_eight_mul`.
`k = 30 = 2·3·5` is the first length with three distinct prime factors and is not covered.

Notation as in `Proofs/WeaklyConsecutive.lean`: `σ : Equiv.Perm (Fin k)`, the 0-indexed position
`i : Fin k` stands for the position `i + 1 ∈ [k]` and `σ i` for the value `σ i + 1 ∈ [k]`.
-/

namespace WeaklyConsecutiveLe29

open WeaklyConsecutive WeaklyConsecutiveEnds WeaklyConsecutiveSlice WeaklyConsecutiveS2R
  WeaklyConsecutiveSBR

/-- `conjecture_5_2_prime_pow` restated for a length `k` equal to a prime power. -/
theorem of_prime_pow {k q a : ℕ} (hq : q.Prime) (hk : k = q ^ a) (hk0 : 0 < k)
    (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, hk0⟩ = ⟨0, hk0⟩ ∨ σ ⟨k - 1, by omega⟩ = ⟨0, hk0⟩ := by
  subst hk
  exact conjecture_5_2_prime_pow hq σ h

/-- Conjecture 5.2 of [GSK24] for every length `1 ≤ k ≤ 29`: "every weakly consecutive sequence
`σ` of `[k]` has `σ(1) = 1` or `σ(k) = 1`" (0-indexed: `σ 0 = 0 ∨ σ (k - 1) = 0`). -/
theorem conjecture_5_2_le_29 (k : ℕ) (hk : 0 < k) (hk29 : k ≤ 29)
    (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, hk⟩ = ⟨0, hk⟩ ∨ σ ⟨k - 1, by omega⟩ = ⟨0, hk⟩ := by
  by_cases h16 : k ≤ 16
  · exact conjecture_5_2_le_16 k hk h16 σ h
  have hcases : k = 17 ∨ k = 18 ∨ k = 19 ∨ k = 20 ∨ k = 21 ∨ k = 22 ∨ k = 23 ∨ k = 24 ∨
      k = 25 ∨ k = 26 ∨ k = 27 ∨ k = 28 ∨ k = 29 := by omega
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact of_prime_pow (q := 17) (a := 1) (by norm_num) (by norm_num) hk σ h
  · exact conjecture_5_2_r_mul_s_pow (r := 2) (s := 3) (b := 2) Nat.prime_two Nat.prime_three
      (by norm_num) (by norm_num) (by norm_num) (by norm_num) σ h
  · exact of_prime_pow (q := 19) (a := 1) (by norm_num) (by norm_num) hk σ h
  · exact conjecture_5_2_four_mul (r := 5) (by norm_num) (by norm_num) (by norm_num) σ h
  · exact conjecture_5_2_mul_primes (p := 3) (q := 7) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) σ h
  · exact conjecture_5_2_mul_primes (p := 2) (q := 11) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) σ h
  · exact of_prime_pow (q := 23) (a := 1) (by norm_num) (by norm_num) hk σ h
  · exact conjecture_5_2_eight_mul (r := 3) (by norm_num) (by norm_num) (by norm_num) σ h
  · exact of_prime_pow (q := 5) (a := 2) (by norm_num) (by norm_num) hk σ h
  · exact conjecture_5_2_mul_primes (p := 2) (q := 13) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) σ h
  · exact of_prime_pow (q := 3) (a := 3) (by norm_num) (by norm_num) hk σ h
  · exact conjecture_5_2_four_mul (r := 7) (by norm_num) (by norm_num) (by norm_num) σ h
  · exact of_prime_pow (q := 29) (a := 1) (by norm_num) (by norm_num) hk σ h

end WeaklyConsecutiveLe29
