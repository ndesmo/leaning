import Mathlib

/-!
# The parity lower bound for distinct Hamming distances in the cube

Issue #208 (part of #170), notes `notes/distinct-distance-cube.md`, LEDGER row DD1.

Progress note: statement written; proof in progress.

From the notes (Statement):

> **Parity bound L(m)**: split the points by weight parity into classes of sizes a + b = m.
> Cross distances are odd, within-class distances even, so ab ≤ ⌈n/2⌉ and
> C(a,2) + C(b,2) ≤ ⌊n/2⌋. L(m) is the least n ≥ C(m,2) for which some a + b = m satisfies both.

Here `⌈n/2⌉ = (n + 1) / 2` and `⌊n/2⌋ = n / 2` in natural-number division, and `b = m - a`.
-/

namespace DistinctDistanceParity

/-- The condition defining `L(m)`: `n ≥ C(m,2)` and some split `a + b = m` has
`a b ≤ ⌈n/2⌉` and `C(a,2) + C(b,2) ≤ ⌊n/2⌋`. -/
def ParityOK (m n : ℕ) : Prop :=
  m.choose 2 ≤ n ∧ ∃ a ≤ m, a * (m - a) ≤ (n + 1) / 2 ∧ a.choose 2 + (m - a).choose 2 ≤ n / 2

theorem exists_parityOK (m : ℕ) : ∃ n, ParityOK m n := by
  sorry

open Classical in
/-- `L(m)`: the least `n ≥ C(m,2)` for which some `a + b = m` satisfies `a b ≤ ⌈n/2⌉` and
`C(a,2) + C(b,2) ≤ ⌊n/2⌋` (notes, "Parity bound L(m)"). -/
noncomputable def L (m : ℕ) : ℕ := Nat.find (exists_parityOK m)

/-- **Parity bound** (notes, "Parity bound L(m)"; LEDGER DD1): if `{0,1}^n` contains `m`
distinct points whose `C(m,2)` pairwise Hamming distances are all distinct, then `n` satisfies
the defining condition of `L(m)`. -/
theorem parityOK_of_distinct {m n : ℕ} (p : Fin m → Fin n → Bool) (hinj : Function.Injective p)
    (hd : ∀ i j k l : Fin m, i < j → k < l →
      hammingDist (p i) (p j) = hammingDist (p k) (p l) → i = k ∧ j = l) :
    ParityOK m n := by
  sorry

/-- **N(m) ≥ L(m)** (notes, "Parity bound L(m)"; LEDGER DD1): if `{0,1}^n` contains `m`
distinct points whose `C(m,2)` pairwise Hamming distances are all distinct, then `L(m) ≤ n`. -/
theorem L_le_of_distinct {m n : ℕ} (p : Fin m → Fin n → Bool) (hinj : Function.Injective p)
    (hd : ∀ i j k l : Fin m, i < j → k < l →
      hammingDist (p i) (p j) = hammingDist (p k) (p l) → i = k ∧ j = l) :
    L m ≤ n := by
  classical
  exact Nat.find_min' (exists_parityOK m) (parityOK_of_distinct p hinj hd)

end DistinctDistanceParity
