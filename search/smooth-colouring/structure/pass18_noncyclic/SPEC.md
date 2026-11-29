# Pass 18: the finite system for mixed m_π = 15 with non-cyclic H

Status: written 2026-11-28 by a pass-18 subagent. §1 (the setting) was refereed in pass 22
(`../pass22_review/REFEREE_DILATION.md`, verdict "Correct", no blocker) and read by the pass-21
referee (`../pass21_review/REFEREE_NONCYCLIC.md`); the rest is not reviewed [status updated pass
24]. Everything is
[own argument, unreviewed] unless labelled otherwise. Notation as in `../pass13_mixed.md`,
`../pass14_struct/NOTE.md` and `../pass16_R/SPEC.md`.

## 1. Setting

By Lemma A (`../pass2.md` §2) and the dilation step of pass 13, a periodic tiling with m_π = 15
gives:
- G = H × Z13, with H = G_3 × G_5, |G_3| = 9 and |G_5| = 25;
- ψ: Z^44 → G, injective on T = T_195;
- B' ⊆ H × {0}, |B'| = 15, with ψ(T) ⊕ B' = G.

The dilation step: Z13 is the 13-Sylow subgroup, and multiplying B by k ≡ 0 (mod 13), k ≡ 1
(mod 225) keeps the tiling, by dilation D for finite abelian groups (argued in `prime_B_reduction.md` §1; secondary
sources: Zhou arXiv:2412.18132 Prop. 1, attributing it to Sands 2000 Prop. 3; Zhao–Yuan
arXiv:2002.11872 Prop. 2.1), since gcd(k, |B|) = gcd(k, 15) = 1. This needs 13 ∤ m_π. (Pass-22
correction: Horak–Kim dilates the tile, not B; see `pass22_review/REFEREE_DILATION.md`.)

Pass-23 additions (`../pass22_review/REFEREE_DILATION.md` MINOR 3–6):
- **Notation.** In `../pass2.md` Lemma A, "H" is the whole π-group, of order 2925 here; in this
  file, `../pass13_mixed.md` and `../pass20_noncyclic/`, that group is called G and
  H = G_3 × G_5 is its Hall {3,5}-subgroup. The ψ of the setting is ψ = k0·φ from Lemma A step 2–3
  (φ the quotient map Z^44 → Z^44/Λ, k0 ≡ 1 mod exp of the π-part, k0 ≡ 0 mod exp of the π'-part),
  not φ itself.
- **Orders.** |G| = 195·15 = 3²·5²·13, so G = G_3 × G_5 × G_13 with G_13 ≅ Z13, and
  gcd(k, |B|) = gcd(k, 15) = 1. This is where m_π = 15 exactly (13 ∤ m_π) is used; for
  m_π ∈ {39, 65, 195, …} the step fails and is not claimed.
- **Which dilation.** Pass 13 dilates by t = 13 and gets B' = 13·π_H(B) × {0}; this file uses
  k ≡ 0 (mod 13), k ≡ 1 (mod 225) and gets B' = π_H(B) × {0}. Both are valid by D
  (gcd(13, 15) = gcd(k, 15) = 1). This file and `../pass20_noncyclic/` use k. In both cases B'
  lies literally in H × {0}, and ψ is unchanged. Then B' is translated so that 0 ∈ B'.
- **Direction.** The step *gives* a factorisation ψ(T) ⊕ B' = G; it does not say that L has this
  shape. The new factorisation corresponds to a different periodic tiling L' = ψ^{-1}(B') of Z^44,
  with period lattice ker ψ. This is harmless: the setting is only used as a necessary condition
  (a tiling with m_π = 15 ⇒ an object of this shape ⇒ contradiction).

There are four choices of H. The cyclic one, Z9 × Z25, is pass 16 and 17. The non-cyclic ones are
Z3² × Z25, Z9 × Z5² and Z3² × Z5².

## 2. Theorem 4 and Σ_R do not carry over

Theorem 4 (pass 14) rests on three things that need H cyclic:
1. Coven–Meyerowitz B1/B2. These are statements about tiles of Z and cyclotomic divisors
   Φ_s | A(x). They apply to finite cyclic groups via A ⊕ B = Z_M. They have no analogue for
   Z3² or Z5², where characters of the same order are not Galois-conjugate in the needed way.
   For example, in Z3² the four order-3 subgroups give independent conditions.
2. Lemma 3, which is specific to Z25.
3. The goodness of Z225 and Z75 (Sands). By `../pass15_sands/CITATION.md` [cited, secondary
   sources only], Z3²×Z25, Z9×Z5² and Z3²×Z5² are **not** good groups.

In the order-36 analogues Z4×Z3² and Z2²×Z3², pairs of aperiodic factors exist (pass 13,
`exp1_order36.out`). The shapes C_s/D_t are also defined through the canonical subgroups 3Z9
and 5Z25, which have no canonical replacement in Z3² or Z5².

So there is **no known analogue of Σ_R** for non-cyclic H. Writing down shape families would need
a classification of size-15 factorisations of these non-good groups, and I do not have one. The
correct finite system is therefore the general one below. It makes no structural assumption about
B'.

## 3. The general system Σ_H (what ncsat.py decides)

**Unknowns:**
- ψ(l) ∈ G for each of the 44 primes l ≤ 195, with ψ extended additively and ψ(1) = 0;
- B' ⊆ H.

**Constraints:**
- (S0) 0 ∈ B' and |B'| = 15.
- (S1) For all a ≠ b in [195] with ψ_13(a) = ψ_13(b): ψ_H(a) − ψ_H(b) ∉ B' − B'. Since 0 ∈ B' − B',
  this includes injectivity.
- Optional (S2) "aper": B' + g ≠ B' for every g ∈ H of prime order.

**Lemma 1.** (S0)+(S1) ⇔ ψ([195]) ⊕ (B' × {0}) = G with 0 ∈ B'.

*Proof.*
1. The sums ψ(a) + (β, 0) are pairwise distinct iff ψ(a) − ψ(a') ∉ (B' − B') × {0} for a ≠ a'.
2. A difference with nonzero Z13-part is never in (B' − B') × {0}. So the distinctness condition is
   exactly (S1).
3. There are 195 · 15 = 2925 = |G| distinct sums, so the packing is a tiling.
4. Conversely, a tiling is a packing, and a translate of B' contains 0. ∎

**Soundness (every periodic m_π = 15 tiling gives a solution).** Section 1 gives ψ and B'. Translate
B' by −β₀ for some β₀ ∈ B'. Lemma 1 then gives (S0)+(S1).
- No property of H or B' is used, so Σ_H covers every H, **including the cyclic one, without
  Theorem 4**.
- (S2) is sound only together with pass-13 Prop 1: periodic B' reduces to m_π ∈ {1, 3, 5}, which
  are excluded by CCP/FP90 and the (b_1) NONEs. A NONE obtained with `--aper` inherits those
  dependencies. Without `--aper`, it depends only on Lemma A and the dilation step.

**Converse (a solution is meaningful).** Lemma 1 gives a tiling, and Lemma A (3) turns it into a
195-colouring. `check_nc.py` checks this from the definition.

## 4. Encoding facts used (proofs)

**(E1) Injectivity on coprime pairs suffices.** Let g = gcd(a, b). Then ψ(a) − ψ(b) = ψ(a/g) − ψ(b/g),
and a/g ≠ b/g are coprime and ≤ 195. So the per-coordinate equality clauses are needed only for
coprime pairs. The packing (S1) is encoded through occupancy variables, not through pairs.

**(E2) Occupancy.** O[k][h] is forced true when some a has ψ(a) = (h, k).
- The packing clause ¬O[k][h] ∨ ¬O[k][h'] ∨ ¬D[h' − h] for h ≠ h' uses D[d], which is forced true
  when d ∈ B' − B'.
- Spurious true values of O or D only add constraints. So every model satisfies (S1) for the actual
  points, and every solution extends to a model (take O and D exact).

**(E3) |B'| = 15 (exactly) is sound.**
- Some fibre has at least 15 points, by pigeonhole (195/13).
- A packing A_k + B' ⊆ H gives 15|B'| ≤ 225.
- So |B'| ≤ 15 in every solution, and (S0) demands 15.
- `--ocard` and `--cover` add further implied constraints: each fibre occupies exactly 15
  positions, and every h is covered in every fibre. They are unused in the reported runs.

**(E4) Large primes are explicit.** Σ_R's completion argument (pass 16 §4) does not carry over: a
partial packing need not extend to a tiling. All 44 primes are therefore variables.

## 5. Symmetry breaking (proof)

Aut(G) = ∏_p Aut(G_p). This holds because homomorphisms between groups of coprime order are trivial.
It acts on solutions by (ψ, B') ↦ (φ∘ψ, φ(B')).
- φ∘ψ is additive, and it is injective on [195] iff ψ is.
- H × {0} is the set of elements of order dividing 225, so it is characteristic and φ(B') ⊆ H × {0}.
- φ(0) = 0 ∈ φ(B').
- A bijective homomorphism maps a direct sum to a direct sum. It also maps periodic sets to periodic
  sets, so (S2) is preserved.

Hence ψ(2) may be taken to be an Aut(G)-orbit representative g2. ψ(3) may then be taken to be a
Stab(g2)-orbit representative, since Stab fixes ψ(2).

Both orbit computations factor over the Sylow components. `ncsat.py` enumerates Aut(G_p)
explicitly from generator images (at most 625 candidates per component) and takes the product.
Translating B' so that 0 ∈ B' does not interact with this: it changes B' only, and Aut(G) fixes 0.

| H | tasks |
|---|---|
| Z9 × Z25 (cyclic) | 9435 (this reproduces pass 17's count) |
| Z3² × Z25 | 3330 |
| Z9 × Z5² | 2040 |
| Z3² × Z5² | 720 |

This split was checked only weakly:
- The fixed-ψ(2) counts agree on three members of one Aut(G) orbit (n = 10).
- The cyclic task count equals pass 17's independent count.

An orbit-weighted full-count check, like pass 17's, has **not** been done.
