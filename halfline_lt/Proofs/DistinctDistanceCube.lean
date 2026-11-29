import Mathlib.Data.List.Basic

/-!
# Certificates: points of the Hamming cube with all pairwise distances distinct

Explorer journal, issue #170. Each certificate is a list of `m` bit strings of length `n`
(written as natural numbers; bit `i` of the number is coordinate `i`). `dists` lists the
`C(m,2)` Hamming distances, and `decide` checks that they are pairwise distinct.
-/

namespace DistinctDistanceCube

/-- The point with bitmask `x`, as a bit string of length `n`. -/
def toBits (n x : Nat) : List Bool := (List.range n).map (fun i => x.testBit i)

/-- Hamming distance of two bit strings. -/
def ham : List Bool → List Bool → Nat
  | a :: as, b :: bs => (if a = b then 0 else 1) + ham as bs
  | _, _ => 0

/-- All pairwise distances, one per unordered pair. -/
def dists : List (List Bool) → List Nat
  | [] => []
  | p :: ps => ps.map (ham p) ++ dists ps

/-- A good certificate: `m` points of length `n`, all `C(m,2)` distances distinct, in `1..n`. -/
def Good (m n : Nat) (pts : List (List Bool)) : Prop :=
  pts.length = m ∧ (∀ p ∈ pts, p.length = n) ∧ (dists pts).Nodup ∧ ∀ d ∈ dists pts, 1 ≤ d ∧ d ≤ n

instance (m n : Nat) (pts : List (List Bool)) : Decidable (Good m n pts) := by
  unfold Good; infer_instance

/-- The `m6n15` certificate (6 points in the 15-cube). -/
def m6n15 : List (List Bool) := ([0, 32767, 20464, 4080, 20479, 28672]).map (toBits 15)

theorem good_m6n15 : Good 6 15 m6n15 := by decide

/-- The `m7n22` certificate (7 points in the 22-cube). -/
def m7n22 : List (List Bool) := ([0, 4194303, 2097152, 4194207, 16352, 3678208, 4177920]).map (toBits 22)

theorem good_m7n22 : Good 7 22 m7n22 := by decide

/-- The `m8n29` certificate (8 points in the 29-cube). -/
def m8n29 : List (List Bool) := ([0, 536870911, 536862777, 536862783, 7936, 536747968, 536862782, 536870848]).map (toBits 29)

theorem good_m8n29 : Good 8 29 m8n29 := by decide

/-- The `m9n36` certificate (9 points in the 36-cube). -/
def m9n36 : List (List Bool) := ([0, 68719476735, 38913, 64424534016, 2147450369, 2147459070, 66571993088, 66572017664, 68719443968]).map (toBits 36)

theorem good_m9n36 : Good 9 36 m9n36 := by decide

/-- The `m10n47` certificate (10 points in the 47-cube). -/
def m10n47 : List (List Bool) := ([0, 140737488355327, 105570296070144, 8778913189887, 123162482143232, 34084860526576, 114366388666368, 123162482114560, 140720308551679, 140737488289792]).map (toBits 47)

theorem good_m10n47 : Good 10 47 m10n47 := by decide

/-- The m = 9 certificate is perfect: `dists m9n36` has length 36 and contains every value in
1..36 (so, by counting, each exactly once). -/
theorem perfect_m9n36 :
    (dists m9n36).length = 36 ∧ ∀ k ∈ List.range' 1 36, k ∈ dists m9n36 := by decide

/-- The `m11n55` certificate (11 points in the 55-cube; explorer pass 2, set 1 of
`search/distinct-distance-cube/obstruction/found_perfect_11_55_seed3.txt`). -/
def m11n55 : List (List Bool) := ([0, 36028797018963967, 11188630324280928, 36028797018963465, 70385924046833, 70437463654385, 8972014882651649, 70368744177171, 36028797018963464, 7, 511]).map (toBits 55)

theorem good_m11n55 : Good 11 55 m11n55 := by decide

/-- The m = 11 certificate is perfect: `dists m11n55` has length 55 and contains every value
in 1..55 (so, by counting, each exactly once). -/
theorem perfect_m11n55 :
    (dists m11n55).length = 55 ∧ ∀ k ∈ List.range' 1 55, k ∈ dists m11n55 := by decide

end DistinctDistanceCube
