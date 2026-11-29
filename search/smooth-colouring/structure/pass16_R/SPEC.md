# Pass 16: the finite system for the residual case R (cyclic H) at n = 195

Status: written 2026-11-28 by a pass-16 subagent. Everything is [own argument, unreviewed] unless
labelled otherwise. [Status updated pass 25: SPEC §§1–4 (Σ_R covers Theorem 4 outcomes 2 and 3) and
the faithfulness of `rsearch.rs` to Σ_R were read by the pass-17 adversarial review
(`../pass17_review/REVIEW.md`, findings 6 and verdict; no blocking error); the definition of Σ_R
(the C_s / D_t translates of §1) is what `../pass20_descent/` §4 identifies with (J_{2,2,1}),
refereed pass 21. Not /review-ed, not Lean-checked. Σ_R is NONE at n = 195 by two programs:
`rsearch.rs` here (6831/6831 tasks) and `../pass17_R_sat/rsat.py` (9435/9435 tasks, complete pass
25) [numerical: two independent programs, unreviewed].] Notation as in `../pass13_mixed.md` and
`../pass14_struct/NOTE.md`.

## 1. Setting (what an R-tiling is)

By Lemma A (`../pass2.md` §2) and the dilation step of pass 13, a periodic tiling with m_π = 15 is
- a finite abelian group G = H × Z13 with |G| = 2925, H = G_3 × G_5, |G_3| = 9, |G_5| = 25;
- a homomorphism ψ: Z^44 → G, injective on T = T_195 (exponent vectors of 1..195);
- a set B' ⊆ H × {0}, |B'| = 15, with ψ(T) ⊕ B' = G.

Put T_k = {a ∈ T : ψ_13(a) = k} and A_k = ψ_H(T_k) ⊆ H. Because B' ⊆ H × {0}, the coset H × {k} is
tiled by A_k + B', so A_k ⊕ B' = H and |A_k| = 15 for every k ∈ Z13.

**Cyclic case:** G_3 = Z9, G_5 = Z25, so H = Z9 × Z25 canonically (Sylow parts), G = Z9 × Z25 × Z13.

**Case R** (Theorem 4(iii) of NOTE.md): B' is aperiodic, S_{B'} = {3, 5}, and every fibre A_k is a
translate of one of
- C_s = {(3i + s_j, 5j) : i ∈ Z3, j ∈ Z5}, s ∈ Z9^5 (only s mod 3 matters),
- D_t = {(3i, 5j + t_i) : i ∈ Z3, j ∈ Z5}, t ∈ Z25^3 (only t mod 5 matters).

Which shapes occur is governed by Φ_45 and Φ_75 (Φ_45 ∤ B' ⇒ only C; Φ_75 ∤ B' ⇒ only D). P-cosets
(P = 3Z9 × 5Z25) are exactly the sets that are both a C- and a D-translate, so outcome (ii) of
Theorem 4 (all fibres P-cosets) is the sub-case "all fibres P" of the same shape condition.

## 2. The finite system Σ_R (what the search decides)

Unknowns: ψ(l) ∈ G = Z9 × Z25 × Z13 for each prime l ≤ 195 (44 values; ψ(1) = 0, extended additively).

- (R1) ψ is injective on {1..195}.
- (R2) for every k ∈ Z13, A_k = {(ψ_3(a), ψ_5(a)) : ψ_13(a) = k} is a translate of some C_s or of
  some D_t.

**No condition on B' is needed in Σ_R.** That is the main simplification. The grid
Q = {0,1,2} × {0,..,4} is a common complement of every C_s and every D_t (§3), so any solution of
Σ_R is a tiling ψ(T) ⊕ (Q × {0}) = G with |B| = 15. Q itself is in case R: it is aperiodic,
S_Q = {3, 5}, and both Φ_45 and Φ_75 divide Q. So the conditions "S_{B'} = {3,5}", "Φ_45 ∤ B'" and
"B' aperiodic" are not lost information. They only select which sub-family of shapes a given B'
allows, and Σ_R takes the union over all of them. A NONE for Σ_R is therefore a NONE for each
sub-case: pure C (Φ_45 ∤ B'), pure D (Φ_75 ∤ B'), the doubly case (both shapes), and outcome (ii).

Σ_R is finite. It has 2925^44 candidate assignments. The 19 primes l > 97 enter T only as
themselves, so they are eliminated exactly (§4). The search runs over the 25 primes ≤ 97.

Search form (R2'), equivalent under (R1) by counting. A point set X ⊆ H is C-consistent if all
Z25-coordinates of X are congruent mod 5, and points of X with equal Z25-coordinate have Z9-coordinates
congruent mod 3. D-consistent is the same with 3 and 5 exchanged. (R1)+(R2) ⇔ (R1) + "every fibre is
C- or D-consistent".

*Proof.* (⇒) is immediate from the definitions. (⇐): a C-consistent set of distinct points lies in
≤ 5 rows (Z25-coordinate in c + 5Z25), each holding ≤ 3 points (one coset of 3Z9), so it has
≤ 15 points. Likewise for D. There are 13 fibres and 195 = 13·15 points, so each fibre has exactly 15
points. Hence a C-consistent fibre has 5 full rows, each a full 3Z9-coset, and that is (0, c) + C_s. ∎

## 3. Soundness: every R-tiling gives a solution of Σ_R, and conversely

**(R-tiling ⇒ Σ_R).** Take ψ from §1. (R1) is part of Lemma A. (R2) is the defining property of
case R. The identification H = Z9 × Z25 is canonical, and C_s, D_t are defined from the canonical
subgroups 3Z9 and 5Z25, so no choice of coordinates is involved. No other property of B' is used.
The same holds for outcome (ii). So **every periodic tiling with m_π = 15 and cyclic H that falls
under Theorem 4 (ii) or (iii) gives a solution of Σ_R.** This step is only as good as Theorem 4
itself, which is [own argument, unreviewed], uses CM B1/B2 [cited, read] and uses Sands for Z225 and
Z75 [cited, secondary sources only].

**(Σ_R ⇒ tiling, so FOUND would be meaningful).** The claim is C_s + Q = H and D_t + Q = H.
- C_s + Q = ∪_j (s_j + 3Z9 + {0,1,2}) × (5j + {0..4}) = ∪_j Z9 × (5j + {0..4}) = H.
- D_t + Q = ∪_i (3i + {0,1,2}) × (t_i + 5Z25 + {0..4}) = ∪_i (3i + {0,1,2}) × Z25 = H.

Both have 15·15 = 225 sums, so both are direct. Translates are immediate. Hence a solution of Σ_R is
ψ(T) ⊕ (Q × {0}) = G, and therefore a 195-colouring by Lemma A (3) ⇒ colouring. (This is the same
mechanism as Prop 2 of pass 13.) `check_r.py` verifies the tiling and the colouring explicitly for
every witness.

## 4. Exact eliminations used by the search

- **Large primes** (l > 97, 19 of them). They occur in T only as a = l. Every C- (D-)consistent
  partial fibre extends to a full C- (D-) shape: a row whose residue is fixed has free slots, and
  empty rows and empty fibres are unconstrained. There are 13·15 = 195 slots and
  195 − #placed = 19 large primes, so a completion exists as soon as every placed point is
  consistent. The search stops at the last prime ≤ 97. `--alllarge` makes the large primes
  explicit, and that mode is used for the counting controls.
- **Symmetry.** Aut(G) = U(9) × U(25) × U(13) acts coordinatewise. A unit u of Z9 maps 3i + s_j to
  3(ui) + u s_j, with ui running over Z3. A unit w of Z25 maps the row index 5j to 5(wj), which
  permutes the rows. So Aut(G) maps C-shapes to C-shapes, D-shapes to D-shapes and fibres to
  fibres, and Σ_R is Aut(G)-invariant. Hence ψ(2) may be taken to be an orbit representative
  (gcd in each coordinate), as in c22.rs. A `--nosym` run is a control for this step.

## 5. What a NONE means

NONE for Σ_R at n = 195, together with Theorem 4 (i) ⇒ closed cases, would give: **no periodic tiling
with m_π = 15 and cyclic H = Z9 × Z25 exists.** Its status would be [own argument, unreviewed]
(Theorem 4 plus this reduction) combined with [numerical: single program] (rsearch.rs). It says
nothing about non-cyclic H (Z3² × Z25, Z9 × Z5², Z3² × Z5²), other mixed m_π, or non-periodic
tilings.

The same Σ_R with (p, q, r) = (2, 3, 5) is the n = 30 analogue on H = Z4 × Z9, which is used for
controls.
