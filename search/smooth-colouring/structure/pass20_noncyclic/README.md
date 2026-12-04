# pass20_noncyclic: the non-cyclic mixed m_π = 15 case reduces to (a), (b_1^3), (b_1^5)

Status: written 2026-11-28 by a pass-20 subagent. **Refereed in pass 21**
(`../pass21_review/REFEREE_NONCYCLIC.md`, no blocking findings); its FIX and MINOR items were
applied in pass 22. Read with `../pass18_noncyclic/SPEC.md`, `../pass19_noncyclic_B/README.md` and
`../../FINITE_LEVEL.md`.

**Summary.** Lemma P below is a short structural fact about any 15-element multiset in a group
of order 225. It does not use the tiling condition, a SAT run or the `zpat2` completeness query.
It replaces that query. Lemma P has three consequences:
- the pass-19 class lists are complete for all three non-cyclic H;
- the reduction lands on exactly the objects (a), (b_1^3) and (b_1^5) of FINITE_LEVEL.md §2.1;
- (b_1^3) and (b_1^5) are excluded by FINITE_LEVEL.md §3 [numerical]: its level-1 rows for p = 3
  and p = 5 (two program families each), or its top rows plus Theorem 1. §3 has no row for (a);
  (a) is excluded by Theorem 1 ((a) ⇒ (b_1^p), FINITE_LEVEL §2.2 step 4) or by CCP Thm 5.1.

**What is excluded.** If the arguments below are right, there is no periodic tiling at n = 195
with a period lattice Λ such that m_π(Λ) = 15 and the {3,5}-Sylow subgroup H of Z^44/Λ is
non-cyclic. H = H(Λ) depends on Λ: it is determined by Per(L) when m_π(Per(L)) = 15, but not in
general (if m_π(Per(L)) ∈ {1, 3, 5}, two lattices with m_π = 15 can have different Hall subgroups;
pattern in Z²: P = 3Z × Z, Λ1 = 9Z × Z gives Z9, Λ2 = 3Z × 3Z gives Z3²). The claim and the
argument are per Λ, splitting on H(Λ), so nothing depends on this. [Corrected pass 25,
`../pass24_review/REFEREE_BRIDGE.md` MINOR 4; the earlier sentence "H is well defined: two such
lattices inside Per(L) differ by an index coprime to 195" was false in general.]
The cyclic case H = Z9 × Z25 stays open here (see `../pass20_descent/README.md`).

This is **closed, conditional** on:
- the pass-13 setting (G = H × Z13 with B' ⊆ H × 0; SPEC §1). This includes the dilation step
  into H × 0 [own argument, refereed pass 22 (`../pass22_review/REFEREE_DILATION.md`); not
  Lean-checked]. It rests on dilation D for finite abelian groups (A ⊕ B = G and gcd(k, |B|) = 1
  imply A ⊕ kB = G), as cited in SPEC §1: argued in `../prime_B_reduction.md` §1, with secondary
  sources Zhou arXiv:2412.18132 Prop. 1 (attributing it to Sands 2000 Prop. 3) and Zhao–Yuan
  arXiv:2002.11872 Prop. 2.1. Horak–Kim Thm 8 is not the right form: it dilates the tile, not the
  translation set;
- the FINITE_LEVEL level-1 NONEs for (b_1^3) and (b_1^5) (or the top rows plus Theorem 1), and the
  exclusion of (a). FINITE_LEVEL's §2 Theorem 2 chain is not needed. Residual risk: FINITE_LEVEL §4
  has no unrestricted negative control at p = 5, and this matters directly for the (3, 25)
  branch.

Labels: [own argument, refereed pass 21; not Lean-checked] unless stated otherwise.

## 1. Setting and notation

- H = G_3 × G_5 with |G_3| = 9 and |G_5| = 25. H is one of Z3²×Z25, Z9×Z5², Z3²×Z5² (non-cyclic),
  or Z9×Z25 (cyclic).
- G = H × Z13, and ψ: Z^44 → G is a homomorphism.
- B' ⊆ H, |B'| = 15, and ψ([195]) ⊕ (B' × 0) = G (SPEC §1).
- A_k = {ψ_H(a) : ψ_13(a) = k} is the fibre over k ∈ Z13.
- Every character of H is λμ, with λ a character of G_3 and μ a character of G_5.

**Fibre form of the tiling** (this is pass-19 Lemma 2, stated without Fourier analysis).
Since B' × 0 lies in H × 0, the sums ψ(a) + (b, 0) keep their Z13 coordinate. So

ψ([195]) ⊕ (B' × 0) = G  ⇔  A_k ⊕ B' = H for every k ∈ Z13.

By Fourier analysis on H, A_k ⊕ B' = H ⇔ |A_k| = 15 and Â_k(χ)·B̂'(χ) = 0 for every nontrivial χ.
In particular **Â_k(χ) = 0 whenever B̂'(χ) ≠ 0.**

## 2. Lemma D (cyclic quotients) and Lemma P (every 15-multiset)

**Lemma D.** Let d = a·b with a ∈ {3, 9}, b ∈ {5, 25} and (a, b) ≠ (9, 25), so
d ∈ {15, 45, 75}. Write Z_d = Z_a × Z_b. Let c: Z_a × Z_b → Z_{≥0} with Σc = 15, and let ω, η be
primitive a-th and b-th roots of unity. If Σ c(x, y) ω^x η^y = 0, then either Σ c(x, y) ω^x = 0
or Σ c(x, y) η^y = 0.

*Proof.* Pick an inner factor of prime order and an outer factor:
- d = 15 or 75: inner Z3 (ω a cube root of 1), outer Z_b with b ∈ {5, 25};
- d = 45: inner Z5, outer Z9.

The roles are symmetric, so we write the proof for inner Z_p (p prime) and outer Z_{r^k}, with
θ a primitive r^k-th root of unity and {p, r} = {3, 5}.

1. For each outer index y, put D_y = Σ_x c(x, y) ω_p^x ∈ Z[ω_p]. The hypothesis says
   Σ_y D_y θ^y = 0.
2. [Q(ζ_{p r^k}) : Q(ω_p)] = φ(r^k). So the minimal polynomial of θ over Q(ω_p) is
   Φ_{r^k}(x) = Φ_r(x^{r^{k−1}}). It divides Σ_y D_y x^y, which has degree < r^k.
3. The multiples of Φ_r(x^{r^{k−1}}) of degree < r^k are Q(x)·Φ_r(x^{r^{k−1}}) with deg Q < r^{k−1}.
   Hence D_y depends only on the coset y + r^{k−1}Z.
4. The kernel of Z^p → Z[ω_p], v ↦ Σ v_x ω_p^x, is Z·(1, …, 1), since the only relation is
   1 + ω + … + ω^{p−1} = 0. So within one coset ρ, the columns c(·, y) differ by constant vectors.
5. Write c(·, y) = v_ρ + m_y·(1, …, 1), where m_y = min_x c(x, y) ≥ 0. Then v_ρ ≥ 0 depends only on
   the coset ρ of y, and |v_ρ| = Σ_x v_ρ(x) is 0 iff the columns in ρ are constant.
6. Each of the r^{k−1} cosets ρ has r elements. So the total is
   15 = Σ_ρ (r·|v_ρ| + p·Σ_{y∈ρ} m_y) = r·V + p·Mtot,
   with V = Σ_ρ |v_ρ| ≥ 0 and Mtot = Σ_y m_y ≥ 0.
7. If the inner sum is nonzero, then V ≥ 1. Indeed Σ_{x,y} c ω_p^x = Σ_ρ r·v_ρ(ω_p), which vanishes
   if every v_ρ = 0.
8. If the outer sum is nonzero, then Mtot ≥ 1. Here t_y = Σ_x c(x, y) = |v_ρ| + p·m_y. If every m_y
   were 0, t would be constant on the cosets ρ, and then Σ_y t_y θ^y = 0 by step 3, read backwards.
9. But r·V + p·Mtot = 15 with V, Mtot ≥ 1 has no solution, since {p, r} = {3, 5}:
   - 5V + 3M = 15 forces (V, M) ∈ {(3, 0), (0, 5)};
   - 3V + 5M = 15 forces (V, M) ∈ {(5, 0), (0, 3)}. ∎

Cross-reference [paper: Łaba–Londner, arXiv:2106.14044v3, Lemma 4.7(i), read via a fetch agent,
verbatim]: "Φ_N|A if and only if A is a linear combination of N-fibers in the p_j and p_k direction
with non-negative integer coefficients". The paper calls this "a simple version of the
de Bruijn-Rédei-Schoenberg theorem for cyclic groups ℤ_N, where N has at most two distinct prime
factors". Its hypotheses, quoted: "Let A∈ℳ(ℤN) for some N|M, M=p_i^{n_i}p_j^{n_j}p_k^{n_k} such that p_i∤N". ℳ(ℤN) denotes the multisets on ℤN, and an N-fiber in the p direction is, mod N, a coset of the order-p subgroup. For N ∈ {15, 45, 75}, take M = 7N. It gives Lemma D at once, since 3·#(3-fibres) + 5·#(5-fibres) = 15 forces one count to be
0. The elementary proof above does not depend on this citation. The bibliography entries [3] and
[29] that the lemma cites were not retrieved.

[numerical: CP-SAT, own encoding, `lemma_d.py` / `lemma_d2.py`]
- d = 15: INFEASIBLE by both programs.
- d = 45: INFEASIBLE by the reified `lemma_d.py` only. `lemma_d2.py` finished only d = 15 ("run
  stopped during a=9 b=5"). `lemma_d.log` was transcribed by hand from the run output.
- Control: with Σc = 8 = 3 + 5, every run is FEASIBLE.
- d = 75: no result in pass 20. The reified model was UNKNOWN after 600 s. The case-split linear
  models (`lemma_d2.py 3,25 60`) were stopped after about 25 min without finishing.

[numerical: two independent programs, `../pass21_lemmad75/README.md`, not reviewed] Pass 21
enumerated the full solution set {c ≥ 0 : Σc = 15, Φ_d | c} for d = 15, 45 and 75, by CP-SAT
(M1) and by a structure-based enumeration (M2). The lists agree byte for byte, and no solution is
nonvanishing at both the order-a and the order-b character. Controls with Σc = 8 and 30 give
counterexamples.
- The pass-21 referee also ran a separate 4-case CP-SAT model (translation-reduced; script not
  committed): INFEASIBLE at d = 15, 45 and 75, OPTIMAL for the Σc = 8 control.
- So d = 45 and d = 75 now each have more than one complete program run.

**Lemma P.** Let B be any multiset of 15 elements of H (H any of the four groups). Let λ be a
nontrivial character of G_3 and μ a nontrivial character of G_5, with B̂(λ) ≠ 0 and B̂(μ) ≠ 0.
Suppose (ord λ, ord μ) ≠ (9, 25). Then B̂(λμ) ≠ 0. Moreover:
- such λ always exist, because a 15-multiset on 9 points cannot be uniform (15/9 ∉ Z);
- such μ always exist, because 15/25 ∉ Z.

*Proof.* Push B forward along h ↦ (j_λ(h), j_μ(h)) ∈ Z_{ord λ} × Z_{ord μ}, where
λ(h) = ω^{j_λ(h)} and μ(h) = η^{j_μ(h)}. Then apply Lemma D. ∎

For non-cyclic H the exception (9, 25) cannot occur: the exponent of H is 75, 45 or 15. So **every
15-subset B' of a non-cyclic H** satisfies

W(B') := {nontrivial character classes where B̂' ≠ 0} ⊇ T(λ, μ) := {[λ], [μ], [λμ]}

for some λ, μ, with d := ord λ · ord μ ∈ {15, 45, 75}.

## 3. Consequences

### 3.1 Completeness of the pass-19 class lists

Every triple T(λ, μ) is realized, i.e. it is exactly W(B) for some 15-set B. Examples:
- ker λ × ker μ when both orders are prime;
- {0, 1, 2} × ker μ in Z9 × Z5²;
- ker λ × {0, …, 4} in Z3² × Z25.

The pass-19 class witnesses confirm this (`class_check.py`). By Lemma P, every W(B') contains a
triple, and distinct triples are incomparable. So the minimal non-vanishing patterns are exactly
the triples, and the maximal zero patterns are their complements.
- The three realizers also tile H, as pass-19's `--tilecut` completeness requires: ker λ × ker μ
  is a subgroup; {0,1,2} × ker μ has complement 3Z9 × (a transversal of ker μ); ker λ × {0..4}
  has complement (a transversal of ker λ) × 5Z25.
- §3.1 is not needed for the closure in §3.2, which does not use `zpat2` or the class lists.
The number of triples is (#3-classes) × (#5-classes). This uses the CRT fact of §3.2 step 1: each
pair ([λ], [μ]) determines a single class [λμ].
- Z3²×Z25: 4 × 2 = 8;
- Z9×Z5²: 2 × 6 = 12;
- Z3²×Z5²: 4 × 6 = 24.

[numerical: `class_check.py`, own code] The witness B of every class in
`../pass19_noncyclic_B/pat/*.json` (in `../pass19_noncyclic_B/outputs.tar.gz`) was recomputed exactly with `nc20.py`:
- its W(B) is exactly one triple;
- the orbit sizes sum to 8, 12 and 24. These sizes are read from the pass-19 JSON, not recomputed,
  so this part is not an independent check. By hand: GL2(F3) and GL2(F5) act transitively on the
  4 and 6 lines, and Z9 and Z25 each have one class per order. So the orbits are 4 + 4, 6 + 6 and
  24, matching the JSON.

So the pass-19 lists (2, 2 and 1 classes) are complete. The running `zpat2 --tilecut` queries
(PIDs 34216, 31284, 17420) are now redundant, and their answer is predicted to be INFEASIBLE. They
were not touched.

### 3.2 The reduction lands exactly on (a), (b_1^3) and (b_1^5)

Fix a solution (ψ, B') with H non-cyclic. Choose λ and μ as in Lemma P. Let
π: H → Q := Z_{dλ} × Z_{dμ}, h ↦ (j_λ, j_μ), with dλ = ord λ and dμ = ord μ. Then:

1. By §1, every A_k vanishes on [λ], [μ] and [λμ]. These classes are all the nontrivial characters
   of Q of orders (dλ, 1), (1, dμ) and (dλ, dμ). Two reasons:
   - (i) vanishing of the transform of an integer multiset is invariant under Gal(Q(ζ)/Q), so A_k
     vanishes on the whole Galois classes;
   - (ii) every character λ^s μ^t of Q with s ∈ U(dλ), t ∈ U(dμ) is σ_u(λμ), where u ≡ s (mod dλ)
     and u ≡ t (mod dμ) by CRT, since gcd(dλ, dμ) = 1. So the class [λμ] covers all characters of
     order type (dλ, dμ).
2. Let S_p = {0, 1, …, d_p/p − 1}, and B0 = S_3 × S_5 ⊆ Q. Its mask is a product of Φ_3 or 1 and
   Φ_5 or 1, so B̂0 vanishes at every character of Q in which some component has order strictly
   between 1 and d_p. That is every nontrivial class of Q outside T(λ, μ).
3. Since |π(A_k)|·|B0| = 15·d/15 = |Q|, we get π(A_k) ⊕ B0 = Q for every k. Hence
   (π × id)∘ψ([195]) ⊕ (B0 × 0) = Q × Z13.
   - The map (π × id)∘ψ is a homomorphism Z^44 → Q × Z13.
   - It is injective on T because the sums are distinct.
4. The cases:

| (dλ, dμ) | possible for H | reduced object |
|---|---|---|
| (3, 5) | all three | B0 = {0}: a bijection T → Z15 × Z13 ≅ Z195, i.e. **(a)** |
| (9, 5) | Z9×Z5² | B0 = {0,1,2} × 0. Each fibre F over Z5 × Z13 ≅ Z65 satisfies F ⊕ {0,1,2} = Z9, so Φ9 \| F, and with \|F\| = 3, F is a coset of 3Z9. This is **(b_1^3) in Z9 × Z65** |
| (3, 25) | Z3²×Z25 | B0 = 0 × {0..4}. Each fibre over Z3 × Z13 ≅ Z39 satisfies F ⊕ {0..4} = Z25, so F is a coset of 5Z25. This is **(b_1^5) in Z25 × Z39** |

Why the fibres are cosets: F ⊕ {0, …, p−1} = Z_{p²}, and Φ_p does not vanish at primitive p²-th
roots. So Φ_{p²}(x) = Φ_p(x^p) divides F(x). Then F = Q(x)Φ_p(x^p) with deg Q < p, and with 0/1
coefficients and |F| = p this leaves only Q = x^i.

These are exactly the objects defined in FINITE_LEVEL.md §2.1: the same group, the same fibre
condition and the same injectivity. FINITE_LEVEL §3 reports NONE for (b_1^3) and (b_1^5) by two
program families each. (a) is excluded through Theorem 1, (a) ⇒ (b_1^p), and independently by CCP
Thm 5.1. **No mismatch was found.** Two remarks:
- (b_1^p) is a lower-level row of §3, not one of the three top rows. But by Theorem 1 it is also
  implied by the top-row NONEs.
- Equivalently, the reduced factorization has |B0| = m ∈ {1, 3, 5} with m_π = m, which the
  FINITE_LEVEL claim excludes.

[numerical: `reduce20.py`, own code] Run on all pass-18 witnesses:

| witness | reduced object | checks |
|---|---|---|
| n = 105, Z3²×Z25 | (b_1^5) in Z25 × Z21 | fibres are cosets: True |
| n = 105, Z9×Z5² | (b_1^3) in Z9 × Z35 | fibres are cosets: True |
| n = 105, Z3²×Z5² | (a) | bijection: True |
| n = 105, cyclic Z9×Z25 | none: orders (9, 25), as predicted | — |
| n = 30 aperiodic witnesses (\|B'\| = 6 = 2·3, the same lemma with 2a + 3b = 6) | (a), (b_1^3) in Z9 × Z10, (b_1^2) in Z4 × Z15 | all checks True |
| `bad_w30.txt` (negative control) | — | rejected at step (0) |

Lemma P held for all 12 admissible pairs over the 7 witnesses. This evidence is thin: the
witnesses are all lifts or n = 30 analogues, each n = 105 witness has exactly one admissible pair,
and the lift_9_25 line is a pair (9, 25) that Lemma P does not claim.

**Relation to pass 13.** `../pass13_mixed.md` §3 "Consequence" says a reduction of the mixed case
must use the arithmetic of T, not just homomorphisms of G. The reduction (π × id)∘ψ above is a
homomorphism of G, but there is no contradiction. Pass 13's Prop. 2 and its 122 "none through G"
tilings at n = 30 all live in **cyclic** H (Z9×Z25, and Z4×Z9 ≅ Z36), where both Sylow subgroups
are non-elementary: the excluded pair (p², q²), the analogue of (9, 25). So pass 13's obstruction
is specific to that cyclic case.
- Supporting evidence [numerical: `../pass13_mixed/verify.py`, own code, an independent checker
  that enumerates all homomorphisms]: `../pass13_mixed/verify.out` shows that all 120 sampled
  tilings in the non-cyclic n = 30 groups Z2²×Z9 and Z4×Z3² have (b^3) or (b^2) through G, as
  Lemma P predicts for |B'| = 6.
- The Lemma P / reduction check was not run on those 120 tilings.

**Bug note.** The first run of `reduce20.py` failed the reduced-tiling check on 5 of 7 witnesses.
The cause was an integer-division bug in `nc20.char_exp`: it computed d//m, which is wrong when
d < m. It was fixed before the logged run, and `reduce20.log` is the fixed run. `lemma_d*.py` do not
use `char_exp`.

### 3.3 By-product for cyclic H = Z225 [own argument, refereed pass 21; not Lean-checked]

Lemma P applies to Z225 too. If π_3(B') is not equidistributed mod 3, take λ of order 3. If π_5(B')
is not equidistributed mod 5, take μ of order 5. Either way the same reduction gives (a), (b_1^3) or
(b_1^5). So in the cyclic case only B' with B̂' = 0 at all characters of order 3 and of order 5
remains (d = 225, no reduction). This was not compared in detail with Theorem 4's shapes
(pass 14) and is not used here.

## 4. Review of pass-19 Lemma 2 and the quotient lemma

- **Lemma 2.** It is correct, and §1 gives a shorter fibrewise proof. Its ψ̂(1, ξ) step (equal
  fibre sizes) is right. The "multiset tiling forces a set" remark is right: the convolution
  1_ψ * 1_{B'} = 1 bounds every multiplicity by 1.
- **The corollary** (maximal realizable patterns suffice). It is correct, because the condition
  on the fibres is monotone in Z(B'). Realizability over all 15-sets, without tilecut, is a
  superset, so it is also sound.
- **The quotient lemma.** It is correct as stated: B0 must vanish on every nontrivial Q-class
  outside W. Its "consequence" paragraph describes the targets loosely as "m_π ∈ {1, 3, 5}
  situations". §3.2 identifies them exactly as (a), (b_1^3) and (b_1^5), and also as FINITE_LEVEL
  claims with m_π = |B0|.
- pass-19's reduce.py K = ∩ ker over the class W coincides with ker(λμ) for the triple classes.
  (|K| = 15, 3, 5 and 15 in its table, matching d = 15, 75, 45 and 15.)
- **No errors found.**

## 5. What this rests on

1. The pass-13 setting: Lemma A, removal of the part of |B| coprime to 195, and the dilation step
   giving B' ⊆ H × 0 (SPEC §1). The dilation step is [own argument,
   refereed pass 22 (`../pass22_review/REFEREE_DILATION.md`); not Lean-checked] and cites dilation D
   as SPEC §1 does, not Horak–Kim.
2. Lemma D, Lemma P and §3.2: own arguments, refereed pass 21, not Lean-checked, each short.
   Lemma D also has the numerical checks of §2.
3. FINITE_LEVEL §3's level-1 NONEs for (b_1^3) and (b_1^5), or the top rows plus Theorem 1
   [numerical: two program families each]; and the exclusion of (a) by Theorem 1 or CCP Thm 5.1.
   FINITE_LEVEL's §2 Theorem 2 chain is not needed. There is no unrestricted p = 5 negative
   control (FINITE_LEVEL §4).

## Reproduction (from this directory; Python 3.12, ortools 9.15)

```
python reduce20.py ../pass18_noncyclic/wit/*.txt   > reduce20.log      # seconds
python class_check.py                              > class_check.log   # seconds
python lemma_d2.py                                 > lemma_d2_rerun.log  # case-split ILPs, 2 workers, slow
python lemma_d.py                                  > lemma_d_rerun.log   # reified version; d=75 UNKNOWN at 600 s
```

`../pass18_noncyclic/wit/` is packed in `../pass18_noncyclic/cited.tar.gz` (issue #180); unpack it first,
from the repository root: `tar xzf search/smooth-colouring/structure/pass18_noncyclic/cited.tar.gz`.

Do not overwrite `lemma_d.log` or `lemma_d2.log`. `lemma_d.log` is hand-transcribed throughout,
and the last two lines of `lemma_d2.log` (in parentheses) were added by hand. The complete d = 75
check is reproduced from `../pass21_lemmad75/`.

## Files

- `nc20.py`: self-contained characters, cyclotomic polynomials and the exact vanishing test.
- `reduce20.py`, `reduce20.log`: the Lemma P check and the reduction check on witnesses.
- `class_check.py`, `class_check.log`: the pass-19 classes compared with the predicted triples.
- `lemma_d.py`, `lemma_d.log`: the reified CP-SAT check of Lemma D. The log was written by hand
  from the run output, because the run was stopped during d = 75.
- `lemma_d2.py`, `lemma_d2.log`: the case-split CP-SAT check of Lemma D. Only d = 15 finished; the
  last two lines of the log, in parentheses, were written by hand.
