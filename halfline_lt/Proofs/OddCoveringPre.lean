import Proofs.OddCoveringEnum

/-!
# Odd coverings: splitting the profile list by a tail prefix

Source: `search/odd-covering/floor/SUMMARY.md` (reviewed 2026-12-01), **Check**. Issue #293 (part
of #193). The certificates of `OddCoveringEnum.enumAb X` are checked in parts small enough for one
kernel evaluation each. `OddCoveringEnum` splits the list by the first tail exponent; this file
splits it by any prefix of the tail, so that a part can be split again.

## Results

- `enumAbPre X pre`: the profiles of `enumAb X` whose tail (the exponents on the slots `1, 2, …`)
  starts with `pre`; `enumAbExact X pre`: the one whose tail is `pre`.
- `enumAb_eq_pre`, `enumAbFrom_eq_pre`, `enumAbNil_eq_exact`: `enumAb X`, `enumAbFrom X b` and
  `enumAbNil X` are the parts for the prefixes `[]`, `[b]` and the exact tail `[]`.
- `mem_enumAbPre_split`: a profile of the part `pre` (`pre` of length at most 9) lies in the exact
  part, or in the part `pre ++ [c]` for some `c ≥ 1` with `3·N_pre·p^c ≤ X`.
- `certs_pre`: the part `pre` is certified when its exact part and the parts `pre ++ [c]`,
  `1 ≤ c < K`, are, for any `K` with `X < 3·N_pre·p^K` (`p` the next slot prime).
- `certs_from`: a part `enumAbFrom X b`, certified in `OddCoveringCerts/B<b>.lean`, as the subpart
  `[] ++ [b]` of the root.
-/

set_option linter.unusedSectionVars false

namespace OddCoveringPre

open OddCoveringFloor OddCoveringCerts OddCoveringEnum

/-- The profiles of `enumAb X` whose tail starts with `pre`. -/
def enumAbPre (X : ℕ) (pre : List ℕ) : List (List ℕ) :=
  (((tails X (10 - pre.length) (1 + pre.length) (prodL 1 pre)).map (pre ++ ·)).map
    fun t => topA X (prodL 1 t) :: t).filter fun P => decide (2 * prodL 0 P ≤ sigL 0 P)

/-- The profile of `enumAb X` whose tail is `pre`, if it is abundant. -/
def enumAbExact (X : ℕ) (pre : List ℕ) : List (List ℕ) :=
  ([pre].map fun t => topA X (prodL 1 t) :: t).filter fun P => decide (2 * prodL 0 P ≤ sigL 0 P)

lemma enumAb_eq_pre (X : ℕ) : enumAb X = enumAbPre X [] := by
  simp [enumAb, enumAbPre, prodL, foldL]

lemma enumAbFrom_eq_pre (X b : ℕ) : enumAbFrom X b = enumAbPre X [b] := by
  simp [enumAbFrom, enumAbPre, prodL, foldL]

lemma enumAbNil_eq_exact (X : ℕ) : enumAbNil X = enumAbExact X [] := rfl

lemma foldL_append_single (f : ℕ → ℕ → ℕ) : ∀ (l : List ℕ) (i c : ℕ),
    foldL f i (l ++ [c]) = foldL f i l * f (i + l.length) c
  | [], i, c => by simp [foldL]
  | b :: l, i, c => by
    simp only [List.cons_append, foldL, List.length_cons]
    rw [foldL_append_single f l (i + 1) c, Nat.mul_assoc,
      show i + 1 + l.length = i + (l.length + 1) by omega]

/-- Every profile of the part `pre` lies in the exact part or in a part `pre ++ [c]`. -/
lemma mem_enumAbPre_split {X : ℕ} {pre : List ℕ} (hlen : pre.length ≤ 9) {P : List ℕ}
    (h : P ∈ enumAbPre X pre) :
    P ∈ enumAbExact X pre ∨ ∃ c, 1 ≤ c ∧
      3 * (prodL 1 pre * slotP (1 + pre.length) ^ c) ≤ X ∧ P ∈ enumAbPre X (pre ++ [c]) := by
  obtain ⟨d, hd⟩ : ∃ d, 10 - pre.length = d + 1 := ⟨9 - pre.length, by omega⟩
  unfold enumAbPre at h
  rw [hd] at h
  simp only [tails, List.mem_filter, List.mem_map, List.mem_cons, List.mem_flatMap,
    List.mem_range'_1, decide_eq_true_eq] at h
  obtain ⟨⟨t, ⟨u, hu, rfl⟩, rfl⟩, hab⟩ := h
  rcases hu with rfl | ⟨c, ⟨⟨hc1, -⟩, hc⟩, v, hv, rfl⟩
  · left
    simp only [enumAbExact, List.mem_filter, List.mem_map, List.mem_singleton,
      decide_eq_true_eq, List.append_nil] at hab ⊢
    exact ⟨⟨pre, rfl, rfl⟩, hab⟩
  · right
    refine ⟨c, hc1, hc, ?_⟩
    have hd' : 10 - (pre ++ [c]).length = d := by simp; omega
    have hi : 1 + (pre ++ [c]).length = 1 + pre.length + 1 := by simp; omega
    have hm : prodL 1 (pre ++ [c]) = prodL 1 pre * slotP (1 + pre.length) ^ c :=
      foldL_append_single _ pre 1 c
    unfold enumAbPre
    rw [hd', hi, hm]
    simp only [List.mem_filter, List.mem_map, decide_eq_true_eq]
    exact ⟨⟨pre ++ [c] ++ v, ⟨v, hv, rfl⟩, by simp⟩, by simpa using hab⟩

/-- **Assembling a part from its subparts.** If `X < 3·N_pre·p^K` (`p` the slot prime after
`pre`), the exact part and the parts `pre ++ [c]` for `1 ≤ c < K` are certified, then so is the
part `pre`. -/
theorem certs_pre {X : ℕ} (pre : List ℕ) (hlen : pre.length ≤ 9) (K : ℕ)
    (hK : X < 3 * (prodL 1 pre * slotP (1 + pre.length) ^ K))
    (hex : ∀ P ∈ enumAbExact X pre, Certified P.length (profOf P))
    (hsub : ∀ c, 1 ≤ c → c < K → ∀ P ∈ enumAbPre X (pre ++ [c]), Certified P.length (profOf P)) :
    ∀ P ∈ enumAbPre X pre, Certified P.length (profOf P) := by
  intro P hP
  rcases mem_enumAbPre_split hlen hP with h | ⟨c, hc1, hcX, h⟩
  · exact hex P h
  · refine hsub c hc1 ?_ P h
    by_contra hcK
    push Not at hcK
    have hp : 1 ≤ slotP (1 + pre.length) := by
      have := slotP_two_le (1 + pre.length) (by omega); omega
    have : slotP (1 + pre.length) ^ K ≤ slotP (1 + pre.length) ^ c := Nat.pow_le_pow_right hp hcK
    have := Nat.mul_le_mul_left (prodL 1 pre) this
    omega

/-- A part `enumAbFrom X b` of `OddCoveringEnum`, as the subpart `[] ++ [b]` of the root. -/
lemma certs_from {X b : ℕ} (h : ∀ P ∈ enumAbFrom X b, Certified P.length (profOf P)) :
    ∀ P ∈ enumAbPre X ([] ++ [b]), Certified P.length (profOf P) := by
  rw [List.nil_append, ← enumAbFrom_eq_pre]
  exact h

end OddCoveringPre
