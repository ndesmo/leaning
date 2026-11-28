import Mathlib
import Proofs.WeaklyConsecutiveSlice

/-!
# Weakly consecutive sequences: Conjecture 5.2 for `k = s^b·r` with `r > s^b`

Progress note (issue #110): A7.6 of `notes/weakly-consecutive.md` is proved: (i)
`conjecture_5_2_s_pow_mul_r` (`k = s^b·r`, `r > s^b`), (ii) `conjecture_5_2_24_40_56`, and the
combined form for every `k = 8r`, `r` an odd prime, `conjecture_5_2_eight_mul`. Nothing is left
in this unit.

Notation as in `Proofs/WeaklyConsecutive.lean`: `σ : Equiv.Perm (Fin k)`, the 0-indexed position
`i : Fin k` stands for the position `i + 1 ∈ [k]` and `σ i` for the value `σ i + 1 ∈ [k]`.
`pos(k)` is `σ.symm ⟨k - 1, _⟩ + 1`; with `P = σ.symm ⟨k - 1, _⟩` (0-indexed), the least element
`i_0` of `T_{s^b}` is the position `P % s^b + 1`, and the last one `i_0 + k − s^b` is
`P % s^b + k - s^b + 1`.

Route. Steps 1, 2, 4 and 5 follow the notes. Step 3 (`pos(k)` is an end of `T_{s^b}`) is proved
without building the slice `υ` and without A6.3: with `σ(i_0) = s^b·u` (class lemma), the
window lemma A6.1 at position `i_0` with modulus `s^b·u` gives `s^b·(r mod u) = k mod (s^b·u) < i_0 ≤ s^b`,
so `u ∣ r`, i.e. `u ∈ {1, r}` (`r` prime); the same at the last position `i_0 + k − s^b` (second
half of A6.1) gives `u′ ∈ {1, r}`. `u = u′ = 1` would put the value `s^b` at two positions, and
`u = r` (resp. `u′ = r`) puts the value `k` at `i_0` (resp. `i_0 + k − s^b`). In step 4 only
`s ∤ i_0` is needed, from the class of position 1 mod `s` (`s ∣ σ(1)`).

In (ii), step 7 is proved without building the slice `ω` of `T_r`: with `pos(k) = 7r`, the
class lemma for `T_{4r}` puts position `3r` in `T_{4r}`; the window lemma for `T_{3r}` (`k mod 3r = 2r`)
and `r ∣ pos(3r)` force `3r ∣ pos(3r)`, so position `3r` is in `T_{3r}` too and
`12r ∣ σ(3r) ≤ 8r`. In step 8 for `k = 56`, the count `|T_12| = 4` is replaced by the
window lemma: position 3 is in `T_3 ∩ T_4 ⊆ T_12`, but `56 mod 12 = 8 ≥ 3`. Each case ends with `omega`
on the divisibilities found at one concrete position.
-/

namespace WeaklyConsecutiveSBR

open WeaklyConsecutive WeaklyConsecutiveEnds WeaklyConsecutiveSlice

variable {k : ℕ} {σ : Equiv.Perm (Fin k)}

/-- Reduction (step 1 and reversal, A6.0 (b), of A7.6): for `k = s^b·r`, it suffices to rule out
an interior `1` with `σ(k) = r`. -/
lemma reduce {r s b : ℕ} (hr : r.Prime) (hs : s.Prime) (hk : k = s ^ b * r) (hk0 : 0 < k)
    (P : ∀ τ : Equiv.Perm (Fin k), IsWeaklyConsecutive τ →
      1 < (τ.symm ⟨0, hk0⟩ : ℕ) + 1 → (τ.symm ⟨0, hk0⟩ : ℕ) + 1 < k →
      (τ ⟨k - 1, by omega⟩ : ℕ) + 1 = r → False)
    (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, hk0⟩ = ⟨0, hk0⟩ ∨ σ ⟨k - 1, by omega⟩ = ⟨0, hk0⟩ := by
  by_contra hne
  rw [not_or] at hne
  have hp0 : (σ.symm ⟨0, hk0⟩ : ℕ) ≠ 0 := by
    intro e
    apply hne.1
    have : σ.symm ⟨0, hk0⟩ = ⟨0, hk0⟩ := Fin.ext e
    exact (congrArg σ this.symm).trans (σ.apply_symm_apply _)
  have hpk : (σ.symm ⟨0, hk0⟩ : ℕ) ≠ k - 1 := by
    intro e
    apply hne.2
    have : σ.symm ⟨0, hk0⟩ = ⟨k - 1, by omega⟩ := Fin.ext e
    exact (congrArg σ this.symm).trans (σ.apply_symm_apply _)
  have hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1 := by omega
  have hpk' : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k := by have := (σ.symm ⟨0, hk0⟩).isLt; omega
  obtain ⟨hd2, hd'2, hdk, hd'k, hcop, -⟩ := interior_ends h hk0 hp1 hpk'
  have hgcd1 : ∀ p : ℕ, p.Prime → p ∣ (σ ⟨0, hk0⟩ : ℕ) + 1 →
      p ∣ (σ ⟨k - 1, by omega⟩ : ℕ) + 1 → False := fun p hp h1 h2 =>
    hp.one_lt.ne' (Nat.dvd_one.mp (hcop ▸ Nat.dvd_gcd h1 h2))
  have hk' : k = r * s ^ b := hk.trans (mul_comm _ _)
  replace hdk := hdk.trans (dvd_of_eq hk')
  replace hd'k := hd'k.trans (dvd_of_eq hk')
  by_cases hrd' : r ∣ (σ ⟨k - 1, by omega⟩ : ℕ) + 1
  · have hrd : ¬ r ∣ (σ ⟨0, hk0⟩ : ℕ) + 1 := fun h1 => hgcd1 r hr h1 hrd'
    have hsd := s_dvd_of_not_r_dvd hr hs hd2 hdk hrd
    have hsd' : ¬ s ∣ (σ ⟨k - 1, by omega⟩ : ℕ) + 1 := fun h2 => hgcd1 s hs hsd h2
    exact P σ h hp1 hpk' (eq_r_of_not_s_dvd hs hd'k hrd' hsd')
  · have hsd' := s_dvd_of_not_r_dvd hr hs hd'2 hd'k hrd'
    have hsd : ¬ s ∣ (σ ⟨0, hk0⟩ : ℕ) + 1 := fun h1 => hgcd1 s hs h1 hsd'
    have hrd : r ∣ (σ ⟨0, hk0⟩ : ℕ) + 1 := by
      by_contra hrd
      exact hsd (s_dvd_of_not_r_dvd hr hs hd2 hdk hrd)
    have hdr := eq_r_of_not_s_dvd hs hdk hrd hsd
    have hrv := reversal h
    have hsymm : ((Fin.revPerm.trans σ).symm ⟨0, hk0⟩ : ℕ) = k - 1 - (σ.symm ⟨0, hk0⟩ : ℕ) := by
      simp [Fin.val_rev]
      omega
    have hlast : (Fin.revPerm.trans σ) ⟨k - 1, by omega⟩ = σ ⟨0, hk0⟩ := by
      simp only [Equiv.trans_apply, Fin.revPerm_apply]
      congr 1; ext; simp [Fin.val_rev]; omega
    exact P _ hrv (by rw [hsymm]; omega) (by rw [hsymm]; omega) (by rw [hlast]; exact hdr)

/-- If `S ∣ σ(i)` with `σ(i) ≤ k = S·r` (`r` prime), and the window lemma A6.1 bounds
`k mod σ(i)` by `S`, then `σ(i) ∈ {S, k}`. -/
lemma val_eq_of_window {r S x : ℕ} (hr : r.Prime) (hx : S ∣ x)
    (hw : (S * r) % x < S) : x = S ∨ x = S * r := by
  obtain ⟨u, rfl⟩ := hx
  rcases Nat.eq_zero_or_pos u with h0 | h0
  · subst h0
    rw [mul_zero, Nat.mod_zero] at hw
    exact absurd hw (not_lt.mpr (Nat.le_mul_of_pos_right S hr.pos))
  rw [Nat.mul_mod_mul_left] at hw
  have hru : r % u = 0 := by
    by_contra hne
    have : S * 1 ≤ S * (r % u) := Nat.mul_le_mul_left _ (by omega)
    omega
  rcases Nat.Prime.eq_one_or_self_of_dvd hr u (Nat.dvd_of_mod_eq_zero hru) with hu | hu
  · left; rw [hu, mul_one]
  · right; rw [hu]

/-- Steps 1–4 of A7.6 (`notes/weakly-consecutive.md`), for `k = s^b·r` (`r, s` prime, `b ≥ 1`)
with an interior `1` and `σ(k) = r`. With `P + 1 = pos(k)` and `i_0 = P % s^b + 1` the least
element of `T_{s^b}`: `r ∣ pos(k)` (step 2), `s ∤ i_0` (step 4), and `pos(k) ∈ {i_0,
i_0 + k − s^b}` (step 3). -/
lemma core {r s b : ℕ} (hr : r.Prime) (hs : s.Prime) (hb : 1 ≤ b) (hk : k = s ^ b * r)
    (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = r) :
    r ∣ (σ.symm ⟨k - 1, by omega⟩ : ℕ) + 1 ∧
      ¬ s ∣ (σ.symm ⟨k - 1, by omega⟩ : ℕ) % s ^ b + 1 ∧
      ((σ.symm ⟨k - 1, by omega⟩ : ℕ) = (σ.symm ⟨k - 1, by omega⟩ : ℕ) % s ^ b ∨
        (σ.symm ⟨k - 1, by omega⟩ : ℕ) = (σ.symm ⟨k - 1, by omega⟩ : ℕ) % s ^ b + k - s ^ b) := by
  have hs2 := hs.two_le
  have hr2 := hr.two_le
  set S := s ^ b with hS_def
  have hsS : s ∣ S := dvd_pow_self s (by omega)
  have hS2 : 2 ≤ S := le_trans hs2 (Nat.le_of_dvd (pow_pos hs.pos b) hsS)
  have hSk : S * 2 ≤ k := by rw [hk]; exact Nat.mul_le_mul_left _ hr2
  set p := σ.symm ⟨k - 1, by omega⟩ with hp_def
  have hpv : (σ p : ℕ) + 1 = k := by
    rw [hp_def, Equiv.apply_symm_apply]; simp only; omega
  have hrk : r ∣ k := hk ▸ dvd_mul_left r S
  -- Step 2: `T_r` is the class of position `k` mod `r`, so `r ∣ pos(k)`.
  have hrp : r ∣ (p : ℕ) + 1 := by
    have hcls := class_of_mem h (i := ⟨k - 1, by omega⟩) (m := r) (by omega)
      (by rw [← hd']; exact (σ _).isLt) (by rw [hd'])
    have hmod := (hcls p).mp (by rw [hpv]; exact hrk)
    have := (Nat.ModEq.add_right 1 hmod).trans
      ((Nat.modEq_zero_iff_dvd.mpr (show r ∣ k - 1 + 1 by rw [Nat.sub_add_cancel hk0]; exact hrk)))
    exact Nat.modEq_zero_iff_dvd.mp this
  -- Step 1: `s ∣ σ(1)`.
  obtain ⟨hd2, -, hdk, -, hcop, -⟩ := interior_ends h hk0 hp1 hpk
  rw [hd'] at hcop
  have hsd : s ∣ (σ ⟨0, hk0⟩ : ℕ) + 1 := by
    have hdS : (σ ⟨0, hk0⟩ : ℕ) + 1 ∣ s ^ b := hcop.dvd_of_dvd_mul_right (hk ▸ hdk)
    obtain ⟨c, -, hc⟩ := (Nat.dvd_prime_pow hs).mp hdS
    have hc0 : c ≠ 0 := by rintro rfl; rw [pow_zero] at hc; omega
    rw [hc]; exact dvd_pow_self s hc0
  -- Step 3: the two ends of `T_{s^b}`.
  set i0 := (p : ℕ) % S with hi0_def
  have hi0S : i0 < S := Nat.mod_lt _ (by omega)
  have hcls := class_of_mem h (i := p) (m := S) (by omega) (by omega) 
    (by rw [hpv, hk]; exact dvd_mul_right S r)
  have hT0 : S ∣ (σ ⟨i0, by omega⟩ : ℕ) + 1 := (hcls ⟨i0, by omega⟩).mpr (Nat.mod_modEq _ _)
  have hTL : S ∣ (σ ⟨i0 + k - S, by omega⟩ : ℕ) + 1 := by
    refine (hcls ⟨i0 + k - S, by omega⟩).mpr ?_
    refine Nat.ModEq.trans ?_ (Nat.mod_modEq (p : ℕ) S)
    refine ((Nat.modEq_iff_dvd' (show i0 ≤ i0 + k - S by omega)).mpr ?_).symm
    refine ⟨r - 1, ?_⟩
    rw [Nat.mul_sub, mul_one, ← hk]; omega
  have hv0 : (σ ⟨i0, by omega⟩ : ℕ) + 1 = S ∨ (σ ⟨i0, by omega⟩ : ℕ) + 1 = S * r := by
    refine val_eq_of_window hr hT0 ?_
    have hw := (window h ⟨i0, by omega⟩ (m := (σ ⟨i0, by omega⟩ : ℕ) + 1)
      (le_trans hS2 (Nat.le_of_dvd (by omega) hT0)) (σ _).isLt dvd_rfl).1
    rw [← hk]; simp only at hw; omega
  have hvL : (σ ⟨i0 + k - S, by omega⟩ : ℕ) + 1 = S ∨
      (σ ⟨i0 + k - S, by omega⟩ : ℕ) + 1 = S * r := by
    refine val_eq_of_window hr hTL ?_
    have hw := (window h ⟨i0 + k - S, by omega⟩ (m := (σ ⟨i0 + k - S, by omega⟩ : ℕ) + 1)
      (le_trans hS2 (Nat.le_of_dvd (by omega) hTL)) (σ _).isLt dvd_rfl).2
    rw [← hk]; simp only at hw; omega
  have hinj : ∀ a b : Fin k, (σ a : ℕ) + 1 = (σ b : ℕ) + 1 → (a : ℕ) = b := fun a b e =>
    congrArg Fin.val (σ.injective (Fin.ext (by omega)))
  refine ⟨hrp, ?_, ?_⟩
  · -- Step 4: `s ∣ σ(1)` and `s ∣ σ(i_0)`, so `i_0 ≡ 1 (mod s)`, i.e. `s ∤ i_0`.
    intro hsi
    have hcls1 := class_of_mem h (i := ⟨0, hk0⟩) (m := s) (by omega)
      (le_trans (Nat.le_of_dvd (by omega) hsS) (by omega)) hsd
    have h0 := (hcls1 ⟨i0, by omega⟩).mp (hsS.trans hT0)
    have hsi0 : s ∣ i0 := Nat.modEq_zero_iff_dvd.mp h0
    have := (Nat.dvd_add_right hsi0).mp hsi
    exact hs.one_lt.ne' (Nat.dvd_one.mp this)
  · rcases hv0 with hv0 | hv0
    · rcases hvL with hvL | hvL
      · exfalso
        have := hinj _ _ (hv0.trans hvL.symm)
        simp only at this
        omega
      · right
        have := hinj _ _ (hpv.trans (hk.trans hvL.symm))
        simp only at this
        exact this
    · left
      have := hinj _ _ (hpv.trans (hk.trans hv0.symm))
      exact this

/-- **A7.6 (i)** (`notes/weakly-consecutive.md`, Attack ideas A7.6). "Let r, s be distinct primes,
b ≥ 1 and k = s^b·r. (i) If r > s^b, every WCS of length k has σ(1) = 1 or σ(k) = 1."
(0-indexed: `σ 0 = 0` or `σ (k - 1) = 0`.) The hypothesis `r ≠ s` is stated as in the notes; it
follows from `r > s^b ≥ s`, and the proof does not use it. -/
theorem conjecture_5_2_s_pow_mul_r {r s b : ℕ} (hr : r.Prime) (hs : s.Prime) (_hrs : r ≠ s)
    (hb : 1 ≤ b) (hrb : s ^ b < r) (hk : k = s ^ b * r)
    (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, hk ▸ Nat.mul_pos (pow_pos hs.pos b) hr.pos⟩ =
        ⟨0, hk ▸ Nat.mul_pos (pow_pos hs.pos b) hr.pos⟩ ∨
      σ ⟨k - 1, by have := hk ▸ Nat.mul_pos (pow_pos hs.pos b) hr.pos; omega⟩ =
        ⟨0, hk ▸ Nat.mul_pos (pow_pos hs.pos b) hr.pos⟩ := by
  have hk0 : 0 < k := hk ▸ Nat.mul_pos (pow_pos hs.pos b) hr.pos
  refine reduce hr hs hk hk0 (fun τ hτ hp1 hpk hd' => ?_) σ h
  obtain ⟨hrp, hsi, hcase⟩ := core hr hs hb hk hτ hk0 hp1 hpk hd'
  set S := s ^ b with hS_def
  set P := (τ.symm ⟨k - 1, by omega⟩ : ℕ) with hP_def
  have hPk : P < k := (τ.symm _).isLt
  have hi0S : P % S < S := Nat.mod_lt _ (pow_pos hs.pos b)
  have hsS : s ∣ S := dvd_pow_self s (by omega)
  have hrk : r ∣ k := hk ▸ dvd_mul_left r S
  have hSk : S ≤ k := by rw [hk]; exact Nat.le_mul_of_pos_right S hr.pos
  -- Step 5.
  rcases hcase with hc | hc
  · -- `pos(k) = i_0 ≤ s^b < r`, but `r ∣ pos(k)`.
    rw [hc] at hrp
    have := Nat.le_of_dvd (by omega) hrp
    omega
  · -- `pos(k) = i_0 + k − s^b`: `r ∣ s^b − i_0 < r`, so `i_0 = s^b` and `s ∣ i_0`.
    rw [hc] at hrp
    have hsum : P % S + k - S + 1 + (S - (P % S + 1)) = k := by omega
    have hrk' : r ∣ P % S + k - S + 1 + (S - (P % S + 1)) := by rw [hsum]; exact hrk
    have hd : r ∣ S - (P % S + 1) := (Nat.dvd_add_right hrp).mp hrk'
    have hz : S - (P % S + 1) = 0 :=
      Nat.eq_zero_of_dvd_of_lt hd (by omega)
    have he : P % S + 1 = S := by omega
    exact hsi (by rw [he]; exact hsS)

/-! ### A7.6 (ii): `k = 24, 40, 56` -/

/-- The class lemma A6.0 (a) with the congruence written as an equality of remainders. -/
lemma cls (h : IsWeaklyConsecutive σ) {m : ℕ} (hm1 : 1 ≤ m) (hmk : m ≤ k) {i : Fin k}
    (hi : m ∣ (σ i : ℕ) + 1) (j : Fin k) (hj : (j : ℕ) % m = (i : ℕ) % m) :
    m ∣ (σ j : ℕ) + 1 :=
  (class_of_mem h hm1 hmk hi j).mpr hj

/-- The window lemma A6.1 (left half) at the least element of `T_m`: if `m ∣ σ(i)`, then
`k mod m < (i mod m) + 1` (0-indexed `i`). -/
lemma window_mod (h : IsWeaklyConsecutive σ) (i : Fin k) {m : ℕ} (hm2 : 2 ≤ m) (hmk : m ≤ k)
    (hdiv : m ∣ (σ i : ℕ) + 1) : k % m < (i : ℕ) % m + 1 := by
  have hlt : (i : ℕ) % m < k := lt_of_lt_of_le (Nat.mod_lt _ (by omega)) hmk
  have hd := cls h (by omega) hmk hdiv ⟨(i : ℕ) % m, hlt⟩ (Nat.mod_mod _ _)
  exact window_left h ⟨(i : ℕ) % m, hlt⟩ hm2 hmk hd

/-- The position of the value `v` carries the value `v`. -/
lemma val_symm (σ : Equiv.Perm (Fin k)) {v : ℕ} (hv1 : 1 ≤ v) (hvk : v ≤ k) :
    (σ (σ.symm ⟨v - 1, by omega⟩) : ℕ) + 1 = v := by
  rw [Equiv.apply_symm_apply]; simp only; omega

/-- Steps 6–8 of A7.6 for `k = 24` (`r = 3`): an interior `1` with `σ(24) = 3` is impossible. -/
lemma not_24 (hk : k = 24) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 3) : False := by
  obtain ⟨hrp, hsi, hcase⟩ := core (r := 3) (s := 2) (b := 3) Nat.prime_three Nat.prime_two
    (by norm_num) (by rw [hk]; norm_num) h hk0 hp1 hpk hd'
  subst hk
  obtain ⟨p, hp⟩ : ∃ p, p = σ.symm ⟨24 - 1, by omega⟩ := ⟨_, rfl⟩
  rw [← hp] at hrp hsi hcase
  rw [show (2 : ℕ) ^ 3 = 8 by norm_num] at hsi hcase
  have hpv : (σ p : ℕ) + 1 = 24 := by rw [hp]; exact val_symm σ (v := 24) (by norm_num) le_rfl
  have hpk' := p.isLt
  -- Step 6: `pos(24) ∈ {3, 21}`.
  have hP : (p : ℕ) = 2 ∨ (p : ℕ) = 20 := by omega
  -- `T_3` is the class of position 24 mod 3 (step 2).
  have hT3 := cls h (m := 3) (by norm_num) (by norm_num) (i := ⟨24 - 1, by omega⟩) (by rw [hd'])
  rcases hP with hP | hP
  · -- Step 8, `pos(24) = 3`: position 15 lies in `T_3`, `T_4` and `T_5`.
    have h4 := cls h (m := 4) (by norm_num) (by norm_num) (i := p) (by rw [hpv]; norm_num)
      ⟨14, by norm_num⟩ (by simp only; omega)
    have h3 := hT3 ⟨14, by norm_num⟩ (by norm_num)
    obtain ⟨q, hq⟩ : ∃ q, q = σ.symm ⟨5 - 1, by omega⟩ := ⟨_, rfl⟩
    have hqv : (σ q : ℕ) + 1 = 5 := by rw [hq]; exact val_symm σ (v := 5) (by norm_num) (by norm_num)
    have hw := window_mod h q (m := 5) (by norm_num) (by norm_num) (by rw [hqv])
    have h5 := cls h (m := 5) (by norm_num) (by norm_num) (i := q) (by rw [hqv])
      ⟨14, by norm_num⟩ (by simp only; omega)
    have := (σ ⟨14, by norm_num⟩).isLt
    omega
  · -- Step 7, `pos(24) = 21`: position 9 lies in `T_12` and `T_9`.
    have h12 := cls h (m := 12) (by norm_num) (by norm_num) (i := p) (by rw [hpv]; norm_num)
      ⟨8, by norm_num⟩ (by simp only; omega)
    obtain ⟨q, hq⟩ : ∃ q, q = σ.symm ⟨9 - 1, by omega⟩ := ⟨_, rfl⟩
    have hqv : (σ q : ℕ) + 1 = 9 := by rw [hq]; exact val_symm σ (v := 9) (by norm_num) (by norm_num)
    have hq3 := (class_of_mem h (m := 3) (by norm_num) (by norm_num)
      (i := ⟨24 - 1, by omega⟩) (by rw [hd']) q).mp (by rw [hqv]; norm_num)
    simp only [Nat.ModEq] at hq3
    have hw := window_mod h q (m := 9) (by norm_num) (by norm_num) (by rw [hqv])
    have h9 := cls h (m := 9) (by norm_num) (by norm_num) (i := q) (by rw [hqv])
      ⟨8, by norm_num⟩ (by simp only; omega)
    have := (σ ⟨8, by norm_num⟩).isLt
    omega

/-- Steps 6–8 of A7.6 for `k = 40` (`r = 5`): an interior `1` with `σ(40) = 5` is impossible. -/
lemma not_40 (hk : k = 40) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 5) : False := by
  obtain ⟨hrp, hsi, hcase⟩ := core (r := 5) (s := 2) (b := 3) (by norm_num) Nat.prime_two
    (by norm_num) (by rw [hk]; norm_num) h hk0 hp1 hpk hd'
  subst hk
  obtain ⟨p, hp⟩ : ∃ p, p = σ.symm ⟨40 - 1, by omega⟩ := ⟨_, rfl⟩
  rw [← hp] at hrp hsi hcase
  rw [show (2 : ℕ) ^ 3 = 8 by norm_num] at hsi hcase
  have hpv : (σ p : ℕ) + 1 = 40 := by rw [hp]; exact val_symm σ (v := 40) (by norm_num) le_rfl
  have hpk' := p.isLt
  -- Step 6: `pos(40) ∈ {5, 35}`.
  have hP : (p : ℕ) = 4 ∨ (p : ℕ) = 34 := by omega
  rcases hP with hP | hP
  · -- Step 8, `pos(40) = 5`: `T_8 = {5, 13, 21, 29, 37}` meets `T_7` in 13 or 21.
    obtain ⟨q, hq⟩ : ∃ q, q = σ.symm ⟨7 - 1, by omega⟩ := ⟨_, rfl⟩
    have hqv : (σ q : ℕ) + 1 = 7 := by rw [hq]; exact val_symm σ (v := 7) (by norm_num) (by norm_num)
    have hw := window_mod h q (m := 7) (by norm_num) (by norm_num) (by rw [hqv])
    have hq7 : (q : ℕ) % 7 = 5 ∨ (q : ℕ) % 7 = 6 := by omega
    rcases hq7 with hq7 | hq7
    · have h8 := cls h (m := 8) (by norm_num) (by norm_num) (i := p) (by rw [hpv]; norm_num)
        ⟨12, by norm_num⟩ (by simp only; omega)
      have h7 := cls h (m := 7) (by norm_num) (by norm_num) (i := q) (by rw [hqv])
        ⟨12, by norm_num⟩ (by simp only; omega)
      have := (σ ⟨12, by norm_num⟩).isLt
      omega
    · have h8 := cls h (m := 8) (by norm_num) (by norm_num) (i := p) (by rw [hpv]; norm_num)
        ⟨20, by norm_num⟩ (by simp only; omega)
      have h7 := cls h (m := 7) (by norm_num) (by norm_num) (i := q) (by rw [hqv])
        ⟨20, by norm_num⟩ (by simp only; omega)
      have := (σ ⟨20, by norm_num⟩).isLt
      omega
  · -- Step 7, `pos(40) = 35`: position 15 lies in `T_20` and `T_15`.
    have h20 := cls h (m := 20) (by norm_num) (by norm_num) (i := p) (by rw [hpv]; norm_num)
      ⟨14, by norm_num⟩ (by simp only; omega)
    obtain ⟨q, hq⟩ : ∃ q, q = σ.symm ⟨15 - 1, by omega⟩ := ⟨_, rfl⟩
    have hqv : (σ q : ℕ) + 1 = 15 := by
      rw [hq]; exact val_symm σ (v := 15) (by norm_num) (by norm_num)
    have hq5 := (class_of_mem h (m := 5) (by norm_num) (by norm_num)
      (i := ⟨40 - 1, by omega⟩) (by rw [hd']) q).mp (by rw [hqv]; norm_num)
    simp only [Nat.ModEq] at hq5
    have hw := window_mod h q (m := 15) (by norm_num) (by norm_num) (by rw [hqv])
    have h15 := cls h (m := 15) (by norm_num) (by norm_num) (i := q) (by rw [hqv])
      ⟨14, by norm_num⟩ (by simp only; omega)
    have := (σ ⟨14, by norm_num⟩).isLt
    omega

/-- Steps 6–8 of A7.6 for `k = 56` (`r = 7`): an interior `1` with `σ(56) = 7` is impossible. -/
lemma not_56 (hk : k = 56) (h : IsWeaklyConsecutive σ) (hk0 : 0 < k)
    (hp1 : 1 < (σ.symm ⟨0, hk0⟩ : ℕ) + 1) (hpk : (σ.symm ⟨0, hk0⟩ : ℕ) + 1 < k)
    (hd' : (σ ⟨k - 1, by omega⟩ : ℕ) + 1 = 7) : False := by
  obtain ⟨hrp, hsi, hcase⟩ := core (r := 7) (s := 2) (b := 3) (by norm_num) Nat.prime_two
    (by norm_num) (by rw [hk]; norm_num) h hk0 hp1 hpk hd'
  subst hk
  obtain ⟨p, hp⟩ : ∃ p, p = σ.symm ⟨56 - 1, by omega⟩ := ⟨_, rfl⟩
  rw [← hp] at hrp hsi hcase
  rw [show (2 : ℕ) ^ 3 = 8 by norm_num] at hsi hcase
  have hpv : (σ p : ℕ) + 1 = 56 := by rw [hp]; exact val_symm σ (v := 56) (by norm_num) le_rfl
  have hpk' := p.isLt
  -- Step 6: `pos(56) ∈ {7, 49}`.
  have hP : (p : ℕ) = 6 ∨ (p : ℕ) = 48 := by omega
  rcases hP with hP | hP
  · -- Step 8, `pos(56) = 7`: position 3 lies in `T_4` and `T_3`, so in `T_12`, against A6.1.
    have h4 := cls h (m := 4) (by norm_num) (by norm_num) (i := p) (by rw [hpv]; norm_num)
      ⟨2, by norm_num⟩ (by simp only; omega)
    obtain ⟨q, hq⟩ : ∃ q, q = σ.symm ⟨3 - 1, by omega⟩ := ⟨_, rfl⟩
    have hqv : (σ q : ℕ) + 1 = 3 := by rw [hq]; exact val_symm σ (v := 3) (by norm_num) (by norm_num)
    have hw := window_mod h q (m := 3) (by norm_num) (by norm_num) (by rw [hqv])
    have h3 := cls h (m := 3) (by norm_num) (by norm_num) (i := q) (by rw [hqv])
      ⟨2, by norm_num⟩ (by simp only; omega)
    have h12 : 12 ∣ (σ ⟨2, by norm_num⟩ : ℕ) + 1 := by omega
    have := window_mod h ⟨2, by norm_num⟩ (m := 12) (by norm_num) (by norm_num) h12
    simp only at this
    omega
  · -- Step 7, `pos(56) = 49`: position 21 lies in `T_28` and `T_21`.
    have h28 := cls h (m := 28) (by norm_num) (by norm_num) (i := p) (by rw [hpv]; norm_num)
      ⟨20, by norm_num⟩ (by simp only; omega)
    obtain ⟨q, hq⟩ : ∃ q, q = σ.symm ⟨21 - 1, by omega⟩ := ⟨_, rfl⟩
    have hqv : (σ q : ℕ) + 1 = 21 := by
      rw [hq]; exact val_symm σ (v := 21) (by norm_num) (by norm_num)
    have hq7 := (class_of_mem h (m := 7) (by norm_num) (by norm_num)
      (i := ⟨56 - 1, by omega⟩) (by rw [hd']) q).mp (by rw [hqv]; norm_num)
    simp only [Nat.ModEq] at hq7
    have hw := window_mod h q (m := 21) (by norm_num) (by norm_num) (by rw [hqv])
    have h21 := cls h (m := 21) (by norm_num) (by norm_num) (i := q) (by rw [hqv])
      ⟨20, by norm_num⟩ (by simp only; omega)
    have := (σ ⟨20, by norm_num⟩).isLt
    omega

/-- **A7.6 (ii)** (`notes/weakly-consecutive.md`, Attack ideas A7.6). "(ii) The same holds for
k = 24, 40 and 56": every WCS of length `k ∈ {24, 40, 56}` has σ(1) = 1 or σ(k) = 1. -/
theorem conjecture_5_2_24_40_56 (hk : k = 24 ∨ k = 40 ∨ k = 56)
    (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, by omega⟩ = ⟨0, by omega⟩ ∨ σ ⟨k - 1, by omega⟩ = ⟨0, by omega⟩ := by
  have hk0 : 0 < k := by omega
  rcases hk with hk | hk | hk
  · exact reduce (r := 3) (s := 2) (b := 3) Nat.prime_three Nat.prime_two
      (by rw [hk]; norm_num) hk0 (fun τ hτ hp1 hpk hd' => not_24 hk hτ hk0 hp1 hpk hd') σ h
  · exact reduce (r := 5) (s := 2) (b := 3) (by norm_num) Nat.prime_two
      (by rw [hk]; norm_num) hk0 (fun τ hτ hp1 hpk hd' => not_40 hk hτ hk0 hp1 hpk hd') σ h
  · exact reduce (r := 7) (s := 2) (b := 3) (by norm_num) Nat.prime_two
      (by rw [hk]; norm_num) hk0 (fun τ hτ hp1 hpk hd' => not_56 hk hτ hk0 hp1 hpk hd') σ h

/-- **A7.6, k = 8r** (`notes/weakly-consecutive.md`, Attack ideas A7.6). "Hence, with (i) for
r ≥ 11, Conjecture 5.2 holds for every k = 8r, r an odd prime." -/
theorem conjecture_5_2_eight_mul {r : ℕ} (hr : r.Prime) (hr2 : r ≠ 2) (hk : k = 8 * r)
    (σ : Equiv.Perm (Fin k)) (h : IsWeaklyConsecutive σ) :
    σ ⟨0, by have := hr.pos; omega⟩ = ⟨0, by have := hr.pos; omega⟩ ∨
      σ ⟨k - 1, by have := hr.pos; omega⟩ = ⟨0, by have := hr.pos; omega⟩ := by
  by_cases hr8 : r < 8
  · have hsmall : r = 3 ∨ r = 5 ∨ r = 7 := by
      have := hr.two_le
      interval_cases r <;> first | omega | (exfalso; norm_num at hr)
    exact conjecture_5_2_24_40_56 (by omega) σ h
  · have hr8' : 2 ^ 3 < r := by
      have : r ≠ 8 := by rintro rfl; norm_num at hr
      norm_num; omega
    exact conjecture_5_2_s_pow_mul_r hr Nat.prime_two hr2 (by norm_num) hr8'
      (by rw [hk]; norm_num) σ h

end WeaklyConsecutiveSBR
