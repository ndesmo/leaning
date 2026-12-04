import Proofs.OddCoveringCerts.All

/-!
# Odd coverings: no odd distinct covering has lcm ≤ 121,750,145,141,624 (OC6)

Source: `LEDGER.md` row OC6, "No odd distinct covering has lcm ≤ 121,750,145,141,624 (via OC5;
27,887 profiles)", and `search/odd-covering/floor/SUMMARY.md` (reviewed 2026-12-01). Issue #293
(part of #193).

## Results

- `no_odd_distinct_covering` (OC6): every finite family of residue classes `r i mod d i` with
  distinct odd moduli `d i > 1` and lcm at most `121,750,145,141,624` misses some integer.

The proof is `OddCoveringEnum.no_odd_covering_enum` (OC5, the density step, the domination of
every abundant profile by a listed one) with `OddCoveringCertsAll.certs_all`: each of the 6,524
listed profiles is certified by kernel evaluation of `OddCoveringCertsNat.VsumN`, with the
certificates of `search/odd-covering/floor/certs_all_floor.json.xz`, generated into
`Proofs/OddCoveringCerts/` by `search/odd-covering/floor/lean_certs.py`.

## Progress note (issue #293)

Done: OC6 in full, with no hypotheses beyond its statement.
-/

namespace OddCoveringOC6

/-- **OC6.** Notes (`LEDGER.md`): "No odd distinct covering has lcm ≤ 121,750,145,141,624".

Every finite family of classes `r i mod d i` (`i ∈ I`) with distinct odd moduli `d i > 1` and
`lcm_{i ∈ I} d i ≤ 121750145141624` misses some integer `x`. -/
theorem no_odd_distinct_covering {ι : Type*} (I : Finset ι) (d : ι → ℕ) (r : ι → ℤ)
    (hd1 : ∀ i ∈ I, 1 < d i) (hodd : ∀ i ∈ I, Odd (d i)) (hdinj : Set.InjOn d I)
    (hlcm : I.lcm d ≤ 121750145141624) :
    ∃ x : ℤ, ∀ i ∈ I, ¬ x ≡ r i [ZMOD (d i : ℤ)] :=
  OddCoveringEnum.no_odd_covering_enum (by norm_num) OddCoveringCertsAll.certs_all I d r hd1 hodd
    hdinj hlcm

end OddCoveringOC6
