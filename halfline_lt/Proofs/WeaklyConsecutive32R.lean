import Mathlib
import Proofs.WeaklyConsecutive2BR

/-!
# Weakly consecutive sequences: Conjecture 5.2 for `k = 32r`

Progress note (issue #142): A7.8 of `notes/weakly-consecutive.md` is proved: the five hand
certificates, `conjecture_5_2_32r` (`k = 32r`, `r ∈ {3, 7, 13, 19, 31}`), and the corollary for
every `k = 32r`, `r` an odd prime, `conjecture_5_2_thirty_two_mul`. Nothing is left in this unit.

Notation as in `Proofs/WeaklyConsecutive.lean`: `σ : Equiv.Perm (Fin k)`, the 0-indexed position
`i : Fin k` stands for the position `i + 1 ∈ [k]` and `σ i` for the value `σ i + 1 ∈ [k]`.

Route. Step 1 (input) is `WeaklyConsecutiveSBR.reduce` with `s = 2`, `b = 5`, plus
`WeaklyConsecutive2BR.two_dvd_first`: `T_2` is the class of position 1 mod 2 and `T_r` the class
of position `k` mod `r`. For each `T_Q` of the notes, `val_pos` gives the position `q` of the
value `Q`, the window lemma at `q` and the class lemma for `T_Q`; the candidates `c` of step 2
are the residues `q mod Q` allowed by the window and by `mod_eq_of_val` (nesting). A *hit*
witness `i` is used as in the notes: the class lemmas put `σ(i)` in every class, so the product
of the moduli divides `σ(i) ≤ k`. A *count* witness is replaced, as in `Proofs/
WeaklyConsecutive2BR.lean`, by the least point `j` of the intersection: the class lemmas put
`σ(j)` in `T_M` (`M` the product), and since the intersection has `⌊k/M⌋ + 1` points,
`j ≤ k mod M`, against the window lemma for `T_M` at `j`. The positions (1-indexed) are:
* `k = 224`: 63 (`M = 126`);
* `k = 416`: 39 (`M = 117`), 117 (`M = 234`), 15 (`M = 54`), 51 (`M = 162`), hit 78; then
  hits 105, 267, 78 and the count point 9 (`M = 15`);
* `k = 608`: 171 (`M = 342`); hits 285, 114;
* `k = 992`: 93 (`M = 279`), 279 (`M = 558`); hits 465, 744; hit 93 and count point 23
  (`M = 50`);
* `k = 96`: 27 (`M = 54`); hits 45, 72, 18; hits 49, 27.
-/

namespace WeaklyConsecutive32R

open WeaklyConsecutive WeaklyConsecutiveEnds WeaklyConsecutiveSlice WeaklyConsecutiveSBR
  WeaklyConsecutive2BR

variable {k : ℕ} {σ : Equiv.Perm (Fin k)}

/-- A *hit* witness: `n ∣ σ(j)` with `n > k` is impossible. -/
lemma hit (j : Fin k) {n : ℕ} (hn : k < n) (hd : n ∣ (σ j : ℕ) + 1) : False := by
  have := Nat.le_of_dvd (Nat.succ_pos _) hd
  have := (σ j).isLt
  omega

/-- A *count* witness, in window form: `n ∣ σ(j)` with `j ≤ k mod n` (1-indexed `j`) contradicts
the window lemma A6.1 for `T_n`. -/
lemma early (h : IsWeaklyConsecutive σ) (j : Fin k) {n : ℕ} (hn2 : 2 ≤ n)
    (hd : n ∣ (σ j : ℕ) + 1) (hj : (j : ℕ) + 1 ≤ k % n) : False := by
  have := (win h j hn2 hd).2.1
  omega

/-- Coprime moduli multiply (`T_a ∩ T_b ⊆ T_{ab}`). -/
lemma cmul {a b x : ℕ} (hab : Nat.Coprime a b) (ha : a ∣ x) (hb : b ∣ x) : a * b ∣ x :=
  Nat.Coprime.mul_dvd_of_dvd_of_dvd hab ha hb

/-- Step 4 of A7.8, `k = 224` (`r = 7`): an interior `1` with `σ(224) = 7` is impossible. -/
lemma not_224 (hk : k = 224) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 7) : False := by
  have h2d := two_dvd_first (r := 7) (b := 5) (by norm_num) (by rw [hk]; norm_num) h hk0 hp1 hpk hd'
  subst hk
  have hT2 : ∀ j : Fin 224, (j : ℕ) % 2 = 0 → 2 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 2) (by norm_num) (by norm_num) (i := ⟨0, hk0⟩) h2d j (by simp only; omega)
  have hT7 : ∀ j : Fin 224, (j : ℕ) % 7 = 6 → 7 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 7) (by norm_num) (by norm_num) (i := ⟨224 - 1, by omega⟩) (by rw [hd']) j
      (by simp only; omega)
  -- `T_9`: the window `(8, 9]` leaves only `c = 9`.
  obtain ⟨q9, -, hq9w, hT9⟩ := val_pos h (v := 9) (by norm_num) (by norm_num)
  have e9 : (q9 : ℕ) % 9 = 8 := by omega
  -- Position 63 is an odd multiple of 63, so lies in `T_126`; but `224 mod 126 = 98 ≥ 63`.
  exact early h ⟨62, by norm_num⟩ (n := 2 * 9 * 7) (by norm_num)
    (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨62, by norm_num⟩ (by simp only))
      (hT9 ⟨62, by norm_num⟩ (by simp [e9]))) (hT7 ⟨62, by norm_num⟩ (by simp only)))
    (by norm_num)

/-- Step 5 of A7.8, `k = 416` (`r = 13`): an interior `1` with `σ(416) = 13` is impossible. -/
lemma not_416 (hk : k = 416) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 13) : False := by
  have h2d := two_dvd_first (r := 13) (b := 5) (by norm_num) (by rw [hk]; norm_num) h hk0 hp1 hpk
    hd'
  subst hk
  have hT2 : ∀ j : Fin 416, (j : ℕ) % 2 = 0 → 2 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 2) (by norm_num) (by norm_num) (i := ⟨0, hk0⟩) h2d j (by simp only; omega)
  have hT13 : ∀ j : Fin 416, (j : ℕ) % 13 = 12 → 13 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 13) (by norm_num) (by norm_num) (i := ⟨416 - 1, by omega⟩) (by rw [hd']) j
      (by simp only; omega)
  -- `T_3 = 0 mod 3` (window `(2, 3]`).
  obtain ⟨q3, hq3v, hq3w, hT3⟩ := val_pos h (v := 3) (by norm_num) (by norm_num)
  have e3 : (q3 : ℕ) % 3 = 2 := by omega
  -- `T_9`: candidates 3, 6, 9.
  obtain ⟨q9, hq9v, hq9w, hT9⟩ := val_pos h (v := 9) (by norm_num) (by norm_num)
  have hq93 := mod_eq_of_val h (m := 3) (by norm_num) (by norm_num) (i := q3) (by rw [hq3v])
    (by rw [hq9v]; norm_num)
  have e9 : (q9 : ℕ) % 9 = 5 := by
    rcases (show (q9 : ℕ) % 9 = 2 ∨ (q9 : ℕ) % 9 = 5 ∨ (q9 : ℕ) % 9 = 8 by omega) with e | e | e
    · -- Kill 3: position 39 lies in `T_9 ∩ T_13 = T_117`, but `416 mod 117 = 65 ≥ 39`.
      exact (early h ⟨38, by norm_num⟩ (n := 9 * 13) (by norm_num)
        (cmul (by norm_num) (hT9 ⟨38, by norm_num⟩ (by simp [e]))
          (hT13 ⟨38, by norm_num⟩ (by simp only))) (by norm_num)).elim
    · exact e
    · -- Kill 9: position 117 lies in `T_234`, but `416 mod 234 = 182 ≥ 117`.
      exact (early h ⟨116, by norm_num⟩ (n := 2 * 9 * 13) (by norm_num)
        (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨116, by norm_num⟩ (by simp only))
          (hT9 ⟨116, by norm_num⟩ (by simp [e]))) (hT13 ⟨116, by norm_num⟩ (by simp only)))
        (by norm_num)).elim
  -- `T_9 = 6 mod 9`. `T_27`: candidates 15, 24.
  obtain ⟨q27, hq27v, hq27w, hT27⟩ := val_pos h (v := 27) (by norm_num) (by norm_num)
  have hq279 := mod_eq_of_val h (m := 9) (by norm_num) (by norm_num) (i := q9) (by rw [hq9v])
    (by rw [hq27v]; norm_num)
  have e27 : (q27 : ℕ) % 27 = 23 := by
    rcases (show (q27 : ℕ) % 27 = 14 ∨ (q27 : ℕ) % 27 = 23 by omega) with e | e
    · -- Kill 15: position 15 lies in `T_54`, but `416 mod 54 = 38 ≥ 15`.
      exact (early h ⟨14, by norm_num⟩ (n := 2 * 27) (by norm_num)
        (cmul (by norm_num) (hT2 ⟨14, by norm_num⟩ (by simp only))
          (hT27 ⟨14, by norm_num⟩ (by simp [e]))) (by norm_num)).elim
    · exact e
  -- `T_27 = 24 mod 27`. `T_81`: candidates 24, 51, 78.
  obtain ⟨q81, hq81v, hq81w, hT81⟩ := val_pos h (v := 81) (by norm_num) (by norm_num)
  have hq8127 := mod_eq_of_val h (m := 27) (by norm_num) (by norm_num) (i := q27) (by rw [hq27v])
    (by rw [hq81v]; norm_num)
  have e81 : (q81 : ℕ) % 81 = 23 := by
    rcases (show (q81 : ℕ) % 81 = 23 ∨ (q81 : ℕ) % 81 = 50 ∨ (q81 : ℕ) % 81 = 77 by omega)
      with e | e | e
    · exact e
    · -- Kill 51: position 51 lies in `T_162`, but `416 mod 162 = 92 ≥ 51`.
      exact (early h ⟨50, by norm_num⟩ (n := 2 * 81) (by norm_num)
        (cmul (by norm_num) (hT2 ⟨50, by norm_num⟩ (by simp only))
          (hT81 ⟨50, by norm_num⟩ (by simp [e]))) (by norm_num)).elim
    · -- Kill 78 (hit): position 78 lies in `T_81 ∩ T_13`, and `1053 > 416`.
      exact (hit ⟨77, by norm_num⟩ (n := 81 * 13) (by norm_num)
        (cmul (by norm_num) (hT81 ⟨77, by norm_num⟩ (by simp [e]))
          (hT13 ⟨77, by norm_num⟩ (by simp only)))).elim
  -- `T_81 = 24 mod 81`. `T_5`: every candidate 2, 3, 4, 5 is killed.
  obtain ⟨q5, -, hq5w, hT5⟩ := val_pos h (v := 5) (by norm_num) (by norm_num)
  rcases (show (q5 : ℕ) % 5 = 1 ∨ (q5 : ℕ) % 5 = 2 ∨ (q5 : ℕ) % 5 = 3 ∨ (q5 : ℕ) % 5 = 4 by
    omega) with e5 | e5 | e5 | e5
  · -- Kill 2 (hit): 267 ∈ `T_2 ∩ T_5 ∩ T_81`, `810 > 416`.
    exact hit ⟨266, by norm_num⟩ (n := 2 * 5 * 81) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨266, by norm_num⟩ (by simp only))
        (hT5 ⟨266, by norm_num⟩ (by simp [e5]))) (hT81 ⟨266, by norm_num⟩ (by simp [e81])))
  · -- Kill 3 (hit): 78 ∈ `T_5 ∩ T_27 ∩ T_13`, `1755 > 416`.
    exact hit ⟨77, by norm_num⟩ (n := 5 * 27 * 13) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (hT5 ⟨77, by norm_num⟩ (by simp [e5]))
        (hT27 ⟨77, by norm_num⟩ (by simp [e27]))) (hT13 ⟨77, by norm_num⟩ (by simp only)))
  · -- Kill 4: position 9 lies in `T_5 ∩ T_3 = T_15`, but `416 mod 15 = 11 ≥ 9`.
    exact early h ⟨8, by norm_num⟩ (n := 5 * 3) (by norm_num)
      (cmul (by norm_num) (hT5 ⟨8, by norm_num⟩ (by simp [e5]))
        (hT3 ⟨8, by norm_num⟩ (by simp [e3]))) (by norm_num)
  · -- Kill 5 (hit): 105 ∈ `T_2 ∩ T_5 ∩ T_81`, `810 > 416`.
    exact hit ⟨104, by norm_num⟩ (n := 2 * 5 * 81) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨104, by norm_num⟩ (by simp only))
        (hT5 ⟨104, by norm_num⟩ (by simp [e5]))) (hT81 ⟨104, by norm_num⟩ (by simp [e81])))

/-- Step 6 of A7.8, `k = 608` (`r = 19`): an interior `1` with `σ(608) = 19` is impossible. -/
lemma not_608 (hk : k = 608) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 19) : False := by
  have h2d := two_dvd_first (r := 19) (b := 5) (by norm_num) (by rw [hk]; norm_num) h hk0 hp1 hpk
    hd'
  subst hk
  have hT2 : ∀ j : Fin 608, (j : ℕ) % 2 = 0 → 2 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 2) (by norm_num) (by norm_num) (i := ⟨0, hk0⟩) h2d j (by simp only; omega)
  have hT19 : ∀ j : Fin 608, (j : ℕ) % 19 = 18 → 19 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 19) (by norm_num) (by norm_num) (i := ⟨608 - 1, by omega⟩) (by rw [hd']) j
      (by simp only; omega)
  -- `T_3 = 0 mod 3`.
  obtain ⟨q3, hq3v, hq3w, -⟩ := val_pos h (v := 3) (by norm_num) (by norm_num)
  -- `T_9`: candidates 6, 9.
  obtain ⟨q9, hq9v, hq9w, hT9⟩ := val_pos h (v := 9) (by norm_num) (by norm_num)
  have hq93 := mod_eq_of_val h (m := 3) (by norm_num) (by norm_num) (i := q3) (by rw [hq3v])
    (by rw [hq9v]; norm_num)
  have e9 : (q9 : ℕ) % 9 = 5 := by
    rcases (show (q9 : ℕ) % 9 = 5 ∨ (q9 : ℕ) % 9 = 8 by omega) with e | e
    · exact e
    · -- Kill 9: position 171 lies in `T_342`, but `608 mod 342 = 266 ≥ 171`.
      exact (early h ⟨170, by norm_num⟩ (n := 2 * 9 * 19) (by norm_num)
        (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨170, by norm_num⟩ (by simp only))
          (hT9 ⟨170, by norm_num⟩ (by simp [e]))) (hT19 ⟨170, by norm_num⟩ (by simp only)))
        (by norm_num)).elim
  -- `T_9 = 6 mod 9`. `T_5`: candidates 4, 5, both killed.
  obtain ⟨q5, -, hq5w, hT5⟩ := val_pos h (v := 5) (by norm_num) (by norm_num)
  rcases (show (q5 : ℕ) % 5 = 3 ∨ (q5 : ℕ) % 5 = 4 by omega) with e5 | e5
  · -- Kill 4 (hit): 114 ∈ `T_5 ∩ T_9 ∩ T_19`, `855 > 608`.
    exact hit ⟨113, by norm_num⟩ (n := 5 * 9 * 19) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (hT5 ⟨113, by norm_num⟩ (by simp [e5]))
        (hT9 ⟨113, by norm_num⟩ (by simp [e9]))) (hT19 ⟨113, by norm_num⟩ (by simp only)))
  · -- Kill 5 (hit): 285 ∈ `T_2 ∩ T_5 ∩ T_9 ∩ T_19`, `1710 > 608`.
    exact hit ⟨284, by norm_num⟩ (n := 2 * 5 * 9 * 19) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (cmul (by norm_num)
        (hT2 ⟨284, by norm_num⟩ (by simp only)) (hT5 ⟨284, by norm_num⟩ (by simp [e5])))
        (hT9 ⟨284, by norm_num⟩ (by simp [e9]))) (hT19 ⟨284, by norm_num⟩ (by simp only)))

/-- Step 7 of A7.8, `k = 992` (`r = 31`): an interior `1` with `σ(992) = 31` is impossible. -/
lemma not_992 (hk : k = 992) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 31) : False := by
  have h2d := two_dvd_first (r := 31) (b := 5) (by norm_num) (by rw [hk]; norm_num) h hk0 hp1 hpk
    hd'
  subst hk
  have hT2 : ∀ j : Fin 992, (j : ℕ) % 2 = 0 → 2 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 2) (by norm_num) (by norm_num) (i := ⟨0, hk0⟩) h2d j (by simp only; omega)
  have hT31 : ∀ j : Fin 992, (j : ℕ) % 31 = 30 → 31 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 31) (by norm_num) (by norm_num) (i := ⟨992 - 1, by omega⟩) (by rw [hd']) j
      (by simp only; omega)
  -- `T_3 = 0 mod 3`.
  obtain ⟨q3, hq3v, hq3w, hT3⟩ := val_pos h (v := 3) (by norm_num) (by norm_num)
  have e3 : (q3 : ℕ) % 3 = 2 := by omega
  -- `T_9`: candidates 3, 6, 9.
  obtain ⟨q9, hq9v, hq9w, hT9⟩ := val_pos h (v := 9) (by norm_num) (by norm_num)
  have hq93 := mod_eq_of_val h (m := 3) (by norm_num) (by norm_num) (i := q3) (by rw [hq3v])
    (by rw [hq9v]; norm_num)
  have e9 : (q9 : ℕ) % 9 = 5 := by
    rcases (show (q9 : ℕ) % 9 = 2 ∨ (q9 : ℕ) % 9 = 5 ∨ (q9 : ℕ) % 9 = 8 by omega) with e | e | e
    · -- Kill 3: position 93 lies in `T_9 ∩ T_31 = T_279`, but `992 mod 279 = 155 ≥ 93`.
      exact (early h ⟨92, by norm_num⟩ (n := 9 * 31) (by norm_num)
        (cmul (by norm_num) (hT9 ⟨92, by norm_num⟩ (by simp [e]))
          (hT31 ⟨92, by norm_num⟩ (by simp only))) (by norm_num)).elim
    · exact e
    · -- Kill 9: position 279 lies in `T_558`, but `992 mod 558 = 434 ≥ 279`.
      exact (early h ⟨278, by norm_num⟩ (n := 2 * 9 * 31) (by norm_num)
        (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨278, by norm_num⟩ (by simp only))
          (hT9 ⟨278, by norm_num⟩ (by simp [e]))) (hT31 ⟨278, by norm_num⟩ (by simp only)))
        (by norm_num)).elim
  -- `T_9 = 6 mod 9`. `T_5`: candidates 3, 4, 5.
  obtain ⟨q5, hq5v, hq5w, hT5⟩ := val_pos h (v := 5) (by norm_num) (by norm_num)
  have e5 : (q5 : ℕ) % 5 = 2 := by
    rcases (show (q5 : ℕ) % 5 = 2 ∨ (q5 : ℕ) % 5 = 3 ∨ (q5 : ℕ) % 5 = 4 by omega) with e | e | e
    · exact e
    · -- Kill 4 (hit): 744 ∈ `T_5 ∩ T_9 ∩ T_31`, `1395 > 992`.
      exact (hit ⟨743, by norm_num⟩ (n := 5 * 9 * 31) (by norm_num)
        (cmul (by norm_num) (cmul (by norm_num) (hT5 ⟨743, by norm_num⟩ (by simp [e]))
          (hT9 ⟨743, by norm_num⟩ (by simp [e9]))) (hT31 ⟨743, by norm_num⟩ (by simp only)))).elim
    · -- Kill 5 (hit): 465 ∈ `T_2 ∩ T_5 ∩ T_9 ∩ T_31`, `2790 > 992`.
      exact (hit ⟨464, by norm_num⟩ (n := 2 * 5 * 9 * 31) (by norm_num)
        (cmul (by norm_num) (cmul (by norm_num) (cmul (by norm_num)
          (hT2 ⟨464, by norm_num⟩ (by simp only)) (hT5 ⟨464, by norm_num⟩ (by simp [e])))
          (hT9 ⟨464, by norm_num⟩ (by simp [e9]))) (hT31 ⟨464, by norm_num⟩ (by simp only)))).elim
  -- `T_5 = 3 mod 5`. `T_25`: candidates 18, 23, both killed.
  obtain ⟨q25, hq25v, hq25w, hT25⟩ := val_pos h (v := 25) (by norm_num) (by norm_num)
  have hq255 := mod_eq_of_val h (m := 5) (by norm_num) (by norm_num) (i := q5) (by rw [hq5v])
    (by rw [hq25v]; norm_num)
  rcases (show (q25 : ℕ) % 25 = 17 ∨ (q25 : ℕ) % 25 = 22 by omega) with e | e
  · -- Kill 18 (hit): 93 ∈ `T_2 ∩ T_3 ∩ T_25 ∩ T_31`, `4650 > 992`.
    exact hit ⟨92, by norm_num⟩ (n := 2 * 3 * 25 * 31) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (cmul (by norm_num)
        (hT2 ⟨92, by norm_num⟩ (by simp only)) (hT3 ⟨92, by norm_num⟩ (by simp [e3])))
        (hT25 ⟨92, by norm_num⟩ (by simp [e]))) (hT31 ⟨92, by norm_num⟩ (by simp only)))
  · -- Kill 23: position 23 lies in `T_50`, but `992 mod 50 = 42 ≥ 23`.
    exact early h ⟨22, by norm_num⟩ (n := 2 * 25) (by norm_num)
      (cmul (by norm_num) (hT2 ⟨22, by norm_num⟩ (by simp only))
        (hT25 ⟨22, by norm_num⟩ (by simp [e]))) (by norm_num)

/-- Step 8 of A7.8, `k = 96` (`r = 3`): an interior `1` with `σ(96) = 3` is impossible. -/
lemma not_96 (hk : k = 96) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 3) : False := by
  have h2d := two_dvd_first (r := 3) (b := 5) Nat.prime_three (by rw [hk]; norm_num) h hk0 hp1 hpk
    hd'
  subst hk
  have hT2 : ∀ j : Fin 96, (j : ℕ) % 2 = 0 → 2 ∣ (σ j : ℕ) + 1 := fun j hj =>
    cls h (m := 2) (by norm_num) (by norm_num) (i := ⟨0, hk0⟩) h2d j (by simp only; omega)
  have hl3 : 3 ∣ (σ ⟨96 - 1, by omega⟩ : ℕ) + 1 := by rw [hd']
  -- `T_9`: window `(6, 9]` and `T_9 ⊆ T_3 = 0 mod 3` leave `c = 9`.
  obtain ⟨q9, hq9v, hq9w, hT9⟩ := val_pos h (v := 9) (by norm_num) (by norm_num)
  have hq93 := mod_eq_of_val h (m := 3) (by norm_num) (by norm_num) hl3 (by rw [hq9v]; norm_num)
  simp only at hq93
  have e9 : (q9 : ℕ) % 9 = 8 := by omega
  -- `T_27`: candidates 18, 27.
  obtain ⟨q27, hq27v, hq27w, hT27⟩ := val_pos h (v := 27) (by norm_num) (by norm_num)
  have hq279 := mod_eq_of_val h (m := 9) (by norm_num) (by norm_num) (i := q9) (by rw [hq9v])
    (by rw [hq27v]; norm_num)
  have e27 : (q27 : ℕ) % 27 = 17 := by
    rcases (show (q27 : ℕ) % 27 = 17 ∨ (q27 : ℕ) % 27 = 26 by omega) with e | e
    · exact e
    · -- Kill 27: position 27 lies in `T_54`, but `96 mod 54 = 42 ≥ 27`.
      exact (early h ⟨26, by norm_num⟩ (n := 2 * 27) (by norm_num)
        (cmul (by norm_num) (hT2 ⟨26, by norm_num⟩ (by simp only))
          (hT27 ⟨26, by norm_num⟩ (by simp [e]))) (by norm_num)).elim
  -- `T_27 = {18, 45, 72}`. `T_5`: candidates 2, 3, 5 are killed, so `c = 4`.
  obtain ⟨q5, hq5v, hq5w, hT5⟩ := val_pos h (v := 5) (by norm_num) (by norm_num)
  have e5 : (q5 : ℕ) % 5 = 3 := by
    rcases (show (q5 : ℕ) % 5 = 1 ∨ (q5 : ℕ) % 5 = 2 ∨ (q5 : ℕ) % 5 = 3 ∨ (q5 : ℕ) % 5 = 4 by
      omega) with e | e | e | e
    · -- Kill 2 (hit): 72 ∈ `T_5 ∩ T_27`, `135 > 96`.
      exact (hit ⟨71, by norm_num⟩ (n := 5 * 27) (by norm_num)
        (cmul (by norm_num) (hT5 ⟨71, by norm_num⟩ (by simp [e]))
          (hT27 ⟨71, by norm_num⟩ (by simp [e27])))).elim
    · -- Kill 3 (hit): 18 ∈ `T_5 ∩ T_27`, `135 > 96`.
      exact (hit ⟨17, by norm_num⟩ (n := 5 * 27) (by norm_num)
        (cmul (by norm_num) (hT5 ⟨17, by norm_num⟩ (by simp [e]))
          (hT27 ⟨17, by norm_num⟩ (by simp [e27])))).elim
    · exact e
    · -- Kill 5 (hit): 45 ∈ `T_2 ∩ T_5 ∩ T_27`, `270 > 96`.
      exact (hit ⟨44, by norm_num⟩ (n := 2 * 5 * 27) (by norm_num)
        (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨44, by norm_num⟩ (by simp only))
          (hT5 ⟨44, by norm_num⟩ (by simp [e]))) (hT27 ⟨44, by norm_num⟩ (by simp [e27])))).elim
  -- `T_5 = 4 mod 5`. `T_25`: window `(21, 25]` and nesting leave `c = 24`.
  obtain ⟨q25, hq25v, hq25w, hT25⟩ := val_pos h (v := 25) (by norm_num) (by norm_num)
  have hq255 := mod_eq_of_val h (m := 5) (by norm_num) (by norm_num) (i := q5) (by rw [hq5v])
    (by rw [hq25v]; norm_num)
  have e25 : (q25 : ℕ) % 25 = 23 := by omega
  -- `T_7`: candidates 6, 7, both killed.
  obtain ⟨q7, -, hq7w, hT7⟩ := val_pos h (v := 7) (by norm_num) (by norm_num)
  rcases (show (q7 : ℕ) % 7 = 5 ∨ (q7 : ℕ) % 7 = 6 by omega) with e | e
  · -- Kill 6 (hit): 27 ∈ `T_2 ∩ T_7 ∩ T_9`, `126 > 96`.
    exact hit ⟨26, by norm_num⟩ (n := 2 * 7 * 9) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨26, by norm_num⟩ (by simp only))
        (hT7 ⟨26, by norm_num⟩ (by simp [e]))) (hT9 ⟨26, by norm_num⟩ (by simp [e9])))
  · -- Kill 7 (hit): 49 ∈ `T_2 ∩ T_7 ∩ T_25`, `350 > 96`.
    exact hit ⟨48, by norm_num⟩ (n := 2 * 7 * 25) (by norm_num)
      (cmul (by norm_num) (cmul (by norm_num) (hT2 ⟨48, by norm_num⟩ (by simp only))
        (hT7 ⟨48, by norm_num⟩ (by simp [e]))) (hT25 ⟨48, by norm_num⟩ (by simp [e25])))

/-- **A7.8** (`notes/weakly-consecutive.md`, Attack ideas A7.8). "Let k = 32r with
r ∈ {3, 7, 13, 19, 31}. Every WCS of length k has σ(1) = 1 or σ(k) = 1."
(0-indexed: `σ 0 = 0` or `σ (k - 1) = 0`.) -/
theorem conjecture_5_2_32r {r : ℕ} (hr : r = 3 ∨ r = 7 ∨ r = 13 ∨ r = 19 ∨ r = 31)
    (hk : k = 32 * r) (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, by omega⟩ = ⟨0, by omega⟩ ∨ σ ⟨k - 1, by omega⟩ = ⟨0, by omega⟩ := by
  have hk0 : 0 < k := by omega
  rcases hr with rfl | rfl | rfl | rfl | rfl
  · exact reduce (r := 3) (s := 2) (b := 5) Nat.prime_three Nat.prime_two
      (by rw [hk]; norm_num) hk0
      (fun τ hτ hp1 hpk hd' => not_96 (by omega) hτ hk0 hp1 hpk hd') σ h
  · exact reduce (r := 7) (s := 2) (b := 5) (by norm_num) Nat.prime_two
      (by rw [hk]; norm_num) hk0
      (fun τ hτ hp1 hpk hd' => not_224 (by omega) hτ hk0 hp1 hpk hd') σ h
  · exact reduce (r := 13) (s := 2) (b := 5) (by norm_num) Nat.prime_two
      (by rw [hk]; norm_num) hk0
      (fun τ hτ hp1 hpk hd' => not_416 (by omega) hτ hk0 hp1 hpk hd') σ h
  · exact reduce (r := 19) (s := 2) (b := 5) (by norm_num) Nat.prime_two
      (by rw [hk]; norm_num) hk0
      (fun τ hτ hp1 hpk hd' => not_608 (by omega) hτ hk0 hp1 hpk hd') σ h
  · exact reduce (r := 31) (s := 2) (b := 5) (by norm_num) Nat.prime_two
      (by rw [hk]; norm_num) hk0
      (fun τ hτ hp1 hpk hd' => not_992 (by omega) hτ hk0 hp1 hpk hd') σ h

/-- **A7.8, Corollary** (`notes/weakly-consecutive.md`, Attack ideas A7.8). "Conjecture 5.2 holds
for every k = 32r, r an odd prime: r ≥ 37 by A7.6 (i) (r > 32 = 2^5), r ∈ {5, 11, 17, 23, 29}
by A7.7 (i) (b = 5), r ∈ {3, 7, 13, 19, 31} by A7.8." -/
theorem conjecture_5_2_thirty_two_mul {r : ℕ} (hr : r.Prime) (hr2 : r ≠ 2) (hk : k = 32 * r)
    (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, by have := hr.pos; omega⟩ = ⟨0, by have := hr.pos; omega⟩ ∨
      σ ⟨k - 1, by have := hr.pos; omega⟩ = ⟨0, by have := hr.pos; omega⟩ := by
  by_cases hr32 : r < 32
  · have hsmall : r = 3 ∨ r = 7 ∨ r = 13 ∨ r = 19 ∨ r = 31 ∨
        r = 5 ∨ r = 11 ∨ r = 17 ∨ r = 23 ∨ r = 29 := by
      have := hr.two_le
      interval_cases r <;> first | omega | (exfalso; norm_num at hr)
    rcases hsmall with h3 | h3 | h3 | h3 | h3 | h3 | h3 | h3 | h3 | h3
    all_goals first
      | exact conjecture_5_2_32r (by omega) hk σ h
      | exact conjecture_5_2_two_pow_mul_r (b := 5) hr hr2 (by norm_num) (by omega)
          (by rw [hk]; norm_num) σ h
  · have hr32' : 2 ^ 5 < r := by
      have : r ≠ 32 := by rintro rfl; norm_num at hr
      norm_num; omega
    exact conjecture_5_2_s_pow_mul_r hr Nat.prime_two hr2 (by norm_num) hr32'
      (by rw [hk]; norm_num) σ h

end WeaklyConsecutive32R
