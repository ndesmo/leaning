# NOTES: AME(8,4), an absolutely maximally entangled state of 8 ququarts

Moonshot issue #196 (P19 in PROBLEMS.md). Slug `ame-8-4`.

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical: …],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

## Statement

Is there a pure state |ψ⟩ ∈ (ℂ⁴)^⊗8 whose reduced state on every 4 of the 8 parties is
maximally mixed (I/256)? Equivalently: a pure ((8,1,5))₄ quantum code; a perfect tensor with 8
legs of bond dimension 4; a 256×256 unitary that stays unitary under every balanced reshuffling.
The quantum Singleton bound is tight here, and the quantum weight enumerator is forced:
A₀ = 1, A₁ = … = A₄ = 0, A₅ = 840, A₆ = 4620, A₇ = 21000, A₈ = 39075.

## Significance

- **Why it matters:** the IQOQI Vienna open-problem list (Problem 35) names AME(8,4) with
  AME(7,6) as the smallest unresolved AME cases; AME(7,6) was settled in Aug 2026
  (arXiv:2608.01011), so AME(8,4) is now the smallest open case in the n ≤ 8 table. AME states
  are the perfect tensors behind holographic codes and quantum secret sharing.
- **Significant result:** existence or non-existence of AME(8,4) (the full answer); or a complete
  classification of a natural stabilizer class (GF(4)-linear graph states; GF(2)-additive
  "two-qubit" ququarts; ℤ₄ stabilizer states) with a checkable certificate, if not already done;
  or an LP/SDP non-existence proof for a structured class beyond what the literature has.
- **Stop when:** the stabilizer classes are settled (by us or found settled in the literature)
  and three passes in a row find no non-stabilizer route (structured ansatz, SDP/shadow
  refinement, algebraic reformulation) that survives a first test.

## Partial wins (from #196)

1. A complete, certified search showing that no stabilizer AME(8,4) exists (GF(4)-linear graph
   states, GF(2)-additive codes, ℤ₄), or finding one.
2. Non-existence of AME(8,4) states with given weight enumerators or structure, by shadow or
   quantum MacWilliams LP with rational dual certificates.
3. The full answer.

## Literature

(Pass 1 check below in the journal.)

## Exploration journal

### 2026-12-04 — Entry 1: first pass; literature, pair-refined shadow LP, SDP, numerics

**Literature and openness (subagent, quotes in its report; re-checked 2026-12-04).**
- Still open: arXiv:2608.01011 (Aug 2026) "The first remaining open case is the existence of an
  AME(8, 4) state"; review arXiv:2508.04777v2 question T1; Huber–Wyderka table
  (huberfe.github.io/ame, updated 17.11.2026) leaves (8,4) blank.
- **Partial win 1 is already known.** [paper: Ball–Moreno–Simoens, "Stabiliser codes over fields
  of even order", IEEE TIT 71 (2025) 3707, arXiv:2401.06618]: no [[7,1,4]]₄ and no [[8,0,5]]₄
  stabiliser code, for general additive codes (covers GF(4)-linear, GF(16)-Hermitian, and
  two-qubit-per-site F₂-additive codes); ℤ/4ℤ by a one-line remark (would give [[8,0,5]]₂). Also
  "no MDS Hermitian self-dual [8,4,5] over F16" (Grassl–Gulliver ISIT 2008, via arXiv:1609.04602).
  Caveat for later: Hostens–Dehaene–De Moor note ℤ₄ stabilizer states need not be graph states,
  so the ℤ₄ remark deserves a check if we ever rely on it.
- Minimal-support / index-1 OA route impossible: Bush bound (t = v = 4 ⇒ ≤ 5 factors)
  [standard]; any product basis support ≥ 277 by the Rao bound for weighted strength-4 designs
  [own argument, unreviewed; likely folklore].
- LP: the forced enumerator (1,0,0,0,0,840,4620,21000,39075) passes Rains' shadow
  (Huber–Eltschka–Siewert–Gühne arXiv:1708.06298; smallest S₀ = 3/128).
- **Crowding.** Gupta et al. arXiv:2612.03319 (2 Dec 2026, RL search, 68/70 reductions within
  stabilizer states) and an AI-generated Zenodo record (Yi Yu, 1 Dec 2026, rules out "dressed
  five-cycle symmetries"). Posted within the last 3 months ⇒ crowded by the `/prove` rule.
  Commented on #196; the `crowded` label does not exist and this explorer could not create it.

**Strategies.**
1. *Lateral (own, 16-qubit pair-refined shadow LP)* — `search/ame-8-4/pair_shadow_lp.py`. View the
   state as 16 qubits; enumerator by pair type (f, h) symmetrised over the hyperoctahedral group;
   Rains' generalized shadow for every qubit subset T, purity symmetry, AME zeros. **Feasible, and
   integer-feasible.** Dead end: the pairing adds no LP obstruction. Rerun: `python pair_shadow_lp.py`.
2. *Computational (own, GF(4)-linear graph-state search)* — `gf4_graph_search.py` (+ independent
   checker `check_gf4_graph.py`). Did not finish in 25 min (pruning too weak at depth); now
   redundant given Ball–Moreno–Simoens. Not to be resumed except as a sanity check.
3. *Radical (subagent, Munné–Nemec–Huber SDP, arXiv:2408.10323)* — `search/ame-8-4/sdp/ame_sdp.py`,
   log `sdp/results.txt`. Index the moment matrix by 16-qubit Paulis (the paper is qubit-only, but
   an AME(8,4) state is a 16-qubit state), symmetry group Sp(4,2)^8 ⋊ S₈, 95 blocks of size ≤ 9,
   97 free variables. Calibration: refutes ((7,1,4))₂ (as the paper's Obs. 24) and ((4,1,3))₂;
   feasible on existing codes and on AME(4..7,4). **AME(8,4): feasible (eps* 1.6e-10).** Clean
   negative for this level [numerical, one solver (Clarabel); SCS cross-check timed out].
   Rerun: `pip install --user cvxpy clarabel scs`, then `python ame_sdp.py ququart 8 5 full`
   (first n = 8 run builds blocks ≈ 8 min, cached in `blocks_ququart_8.pkl`, gitignored).
4. *Computational (Sonnet subagent, numerical multi-unitary search)* — `numerics/ame_opt.py`.
   L-BFGS on the 35-cut defect. Calibration failed at d = 4: 0/200 starts reach AME(5,4)
   (floor ≈ 1.2e-4, true local minima), 0/10 for AME(6,4); d = 3 works (AME(4,3) 100%, AME(6,3)
   40%). AME(8,4) barely run (CPU contended by strategy 2). **Uninformative**; the method is too
   weak at d = 4 as built.

**Imagined angles not taken** (from the imagining subagent): codeword-stabilized / union-
stabilizer ansatz (stabilizer group of order 4⁷ or 4⁶ with weights ≥ 5 plus a non-stabilizer core);
phase/hypergraph states with cubic f on 16 bits (every 4|4 reshape a complex Hadamard matrix);
tensor-network gluing of two AME(6,4) hexacode tensors with an optimised bond unitary; symmetry
ansätze (PSL(2,7), AGL(1,8) on legs) for numerics; leg-by-leg tower of pure [[6,2,3]]₄ codes;
Delsarte LP to raise the 277 support bound.

**Dead ends.** LP (ququart and pair-refined 16-qubit, even with integrality): feasible. SDP at
the Munné–Nemec–Huber level-3 index set: feasible. All stabilizer classes: settled by others.

**Next ideas, ranked.**
1. Strengthen the SDP: add the Schrijver complement matrix Γ̃c ⪰ 0 (their Prop. 18; same blocks),
   then a larger index set (⟨E_a⟩⟨E_b⟩E_c, triple orbitals) — the only route here that could give
   a full non-existence certificate.
2. Numerics with a working calibration first: reproduce AME(5,4)/AME(6,4)/AME(7,4) (basin hopping,
   symmetric ansatz, or the polar iteration of Rather et al. with damping) before spending on (8,4).
3. Union-stabilizer ansatz on top of the Ball–Moreno–Simoens classification code.

Yield: no

### 2026-12-04 — Entry 2: leg symmetry, SDP level 3 exhausted, polar-iteration numerics

Imagining subagent: ten new angles (listed under "Imagined angles not taken" below). Three
strategies were run in parallel.

1. *Lateral (new): permutation-twisted constraints / leg-symmetry no-go* —
   `search/ame-8-4/symmetry/` (`classify.py`, `calibrate.py`, `twisted_calib.py`, `results.txt`).
   - **Cut-trace lemma** [own argument, unreviewed; checked by hand this pass and numerically
     calibrated]: if ψ is AME(n,d), n even, gψ = ωψ with g = g_T ⊗ g_Tᶜ preserving an n/2-leg set
     T, then writing ψ = Σ M_ij|i⟩|j⟩ with M a scaled unitary, g_T M g_Tᶜᵀ = ωM, so
     tr(g_Tᶜᵏ) = ωᵏ·conj(tr g_Tᵏ) for all k. Unbalanced cuts give a spectral embedding.
   - **Pure leg permutations of AME(8,d), any d:** 13 of the 21 nontrivial cycle types are
     excluded (equal cycle counts across every invariant 4|4 cut, plus unbalanced cuts). Survivors:
     (8) ω=±1, (7,1) ω⁷=1, (6,2), (5,1³) ω⁵=1, (4,4), (3,3,1,1), (2⁴) ω=1. These are all cycle
     types of PSL(2,7) and AGL(1,8), so the symmetric ansätze stay open.
   - Any g acting nontrivially on ≤ 4 legs only is excluded (⟨g⟩ = tr g_S/4^{|S|}).
   - With local twists the lemma only gives |tr g_Tᵏ| = |tr g_Tᶜᵏ|; twists on fixed legs can
     kill the traces (AME(4,3) realises the purely-excluded type (2,1,1) with a twist). So
     **no twisted type is excluded**. Calibrated on AME(4,3), (4,4), (6,2), (6,3), (6,4): no
     contradiction; 3888/3888 twisted-identity checks on AME(4,3).
   - Verdict: elementary, likely folklore; not a standalone partial result. Overlaps the Zenodo
     record's "dressed five-cycle" exclusion (type (5,1³)), which this pass could not locate.
2. *Radical (SDP, new ingredients)* — `sdp/ame_sdp2.py`, `build_cache.py`, `probe_par.py`,
   `results2.txt`, `probe_*.txt`. Added the Schrijver complement matrix (paper Prop. 17/18, K=1:
   S̄ − Γ̃ ⪰ 0) and the marginal-projector equalities for every |S| ≥ n/2 (ρ_S² = ρ_S/d^{n−s}).
   Calibration: both stay feasible on every existing case; the marginal equalities raise the
   ((7,1,4))₂ margin 0.020 → 0.100 (SCS agrees), the complement raises its Lovász-mode margin
   2.25e-4 → 2.61e-4. **AME(8,4): feasible with both** (Clarabel eps* 1.3e-9, SCS −1.1e-9)
   [numerical, two solvers]. **Rigidity probe** (min/max of all 97 variables): not a point;
   median relative width 5.9%, only two non-forced orbit sums pinned (N(0,0,3,3,0,2) = 67200,
   N(0,0,0,0,0,8) = 20006400). Widths identical with or without the new families (they are
   inactive at AME(8,4)). AME(6,2) by contrast is pinned to integers. Adding the stabilizer
   sign condition N_m ≥ 0 stays feasible, every interval contains integers: the
   Ball–Moreno–Simoens exclusion is invisible at this level. **Clean negative: the
   orbit-symmetrised level-3 program is exhausted.**
   Rerun: `python build_cache.py ququart 8`; `python ame_sdp2.py eps ququart 8 5 full comp marg [SCS]`;
   `OPENBLAS_NUM_THREADS=1 python probe_par.py ququart 8 5 full comp marg workers=6`.
3. *Computational (Sonnet; new): damped polar iteration from bilayer seeds* — `bilayer/`
   (`polar.py`, `seeds.py`, `run84.py`, `hybrid.py`, independent `check_ame.py`).
   Calibration fails at d = 4 beyond n = 4: AME(4,4) 8–11/40, AME(4,2) correctly 0/10,
   AME(5,4) 0/40 (slow descent; polar+L-BFGS floor ≈ 1.3e-4 on 4 starts, the same floor as the
   L-BFGS of entry 1), AME(6,4) 0/20 with a common floor 0.056. Bilayer seeds (two 3-uniform
   8-qubit graph states, second layer permuted) score 0.106 vs ≈ 0.137 random: barely better,
   because qubit-picture uniformity does not give ququart marginals. No (8,4) iteration
   finished (35 SVDs of 256×256 per step; machine contended). **Uninformative.**

**Imagined angles not taken:** (2) done above; (3) linear binary support of dim ≥ 9 on 16 bits
with arbitrary phases — strictly generalises the stabilizer no-go; (5) warm start from the
nearest stabilizer state, optimise diagonal non-Clifford phases; (6) Molien-series equivariant
ansatz (PSL(2,7)/AΓL(1,8) on legs, local action via SL(2,3) or 2.A₅ 4-dim irreps) — now known
not excluded by the cycle-type lemma; (7) trace-polynomial / 3-copy positivity (tr ρ_S³ fixed);
(8) complexified variety + homotopy continuation on a small symmetric slice; (9) rigidity of the
28 forced ((6,16,3))₄ subcodes; (10) circuits of 2-unitary 16×16 gates with gauge freedom.
Side fact: a monomial (phase-permutation) AME(8,4) is impossible since its support 256 < 277
(depends on the unreviewed support bound).

**Dead ends.** Level-3 SDP with complement and projector constraints (exhausted, solutions far
from unique). Pure leg-permutation symmetry for the PSL(2,7)/AGL(1,8)-type groups (not excluded).
Generic polar/L-BFGS numerics at d = 4 (no working calibration at n ≥ 5).

**Next ideas, ranked.**
1. Angle 3: linear-support, arbitrary-phase classification (dim ≥ 9 binary codes of length 16
   with ququart dual distance ≥ 5), then phases by exact algebra — the cleanest publishable
   generalisation of the stabilizer no-go.
2. Angle 6 + the cycle-type lemma: equivariant subspaces for PSL(2,7) / AGL(1,8) with twists;
   numerics only where the subspace is small (≤ 30 dims), which may also fix calibration.
3. SDP level 4 (triple index ⟨E_a⟩⟨E_b⟩⟨E_c⟩) or a separate moment matrix on 5-site marginals —
   expensive; only if a cheaper reduction is found.
4. Numerics: Riemannian / Gauss–Newton on the unitarity residual; must find AME(6,4) first.

Yield: no

### 2026-12-04 — Entry 3: linear-support classes, mixed-Weyl stabilizers, real-state and derived-code LPs

The imagining subagent proposed ten new angles (listed below). Three strategies ran in parallel.

**Free result from the imagining step** [own argument, unreviewed]: the ℤ₄ caveat from entry 1 is
closed. For a ℤ₄ stabilizer state with group image M ⊂ (ℤ₄²)⁸, |M| = 2¹⁶, weight ≥ 5, put
M̄ = M mod 2 and N = {a mod 2 : 2a ∈ M}. Then 2M ≅ M̄, M̄ ⊆ N ⊆ M̄^⊥, and counting gives
N = M̄^⊥: a pure [[8,k,≥5]]₂ normalizer, impossible. The argument does not assume M is a free
ℤ₄-module, so the Hostens–Dehaene–De Moor caveat does not apply. This confirms the
Ball–Moreno–Simoens remark; it is not new.

1. *Retrospective (new): mixed-Weyl stabilizer states* — `search/ame-8-4/mixed/` (`check.py`,
   `exist.py`). The subagent checked the argument above step by step and extended it
   [own argument, unreviewed]. Take j legs with the ℤ₄ Weyl group and 8−j legs with the
   two-qubit group. The same halving gives N = M̄_Q^⊥ on the j ℤ₄ legs, so N is an additive
   GF(4) code of length j, |N| ≥ 2^j and distance ≥ 5.
   - The classical Singleton bound forces j ≥ 8.
   - j = 8 is a qubit AME(8,2), which does not exist.
   - With Ball–Moreno–Simoens for j = 0, **every leg-by-leg mixture of the two abelian index
     groups is excluded.**
   - Klappenecker–Rötteler (recalled from memory, not re-fetched) say an abelian index group is
     H×H, so for d = 4 these two are the only ones.
   - Sanity checks: `python check.py` tests the counting identities on 28 random Lagrangians and
     all pass. `python exist.py ZZ ZP PP ZZP` agrees with the argument at n = 2, 3. The all-ℤ₄
     AME(4,4) case was checked by hand.
   - **Not checked:** Ball–Zhang arXiv:2510.17231 (a mixed-system stabilizer formalism) may
     already cover this. Read it before any novelty claim.
   - Significance: low to moderate. It closes the stabilizer table, but nothing beyond it.
2. *Lateral (new; imagined angle 1): linear support with arbitrary amplitudes* —
   `search/ame-8-4/flat/` (README there). Let ψ = Σ_{x∈C} c_x|x⟩, with C ⊆ F₂¹⁶ linear of
   dimension k and every c_x ≠ 0. All of the following is [own argument, unreviewed].
   - ρ_A = I/256 forces π_A to be onto for every 4-set A, so dim C_A = k − 8. Equivalently,
     D = C^⊥ is an additive (8, 2^{16−k}, ≥5) code over F₂².
   - ρ_A splits into blocks c_{y+a+b}, with a ∈ C_A and b ∈ C_{A^c}, and each block must be a
     scaled unitary.
   - **k ≤ 8:** impossible. k = 8 is additive MDS (8,2⁸,5); MacWilliams gives A₆ < 0
     (`python lp_dual.py 8 5`).
   - **k = 9:** an exhaustive search for 8 lines in PG(6,2), no hyperplane containing 4,
     **finds 0 configurations** (`python configs.py 7 8 3`, about 1 s).
     - The independent cross-check `verify_k9.py` covered s = 1, 2, 3 (0 found); its s = 4 case
       did not finish.
     - Status: [numerical: one complete search, independent check partial].
     - Likely a corollary of the Blokhuis–Brouwer tables (best d for an additive (8,2⁷) code
       is 4?), which this pass could not access.
   - So **no AME(8,4) has F₂-linear (or affine) support of dimension ≤ 9, with any amplitudes.**
   - **k = 10:** (8,2⁶,5) codes exist; 8 invariant classes were found among the first 3000, not
     a full classification. Blocks are 4×4 unitaries, complex Hadamard when amplitudes are flat.
     Sparse L-BFGS on the 8 representatives stalls at a residual of about 2e-2. Calibration
     reaches about 1e-17 on AME(4,4) at k = 5 and AME(6,4) at k = 7, 8. Not a proof.
3. *Conventional (new ingredients; imagined angles 3, 4): real-state LP and derived-code LPs* —
   `search/ame-8-4/lp2/`.
   - Real ψ: the LP adds Y-parity and transpose-twisted positivity of ρ⊗ρ (per-qubit algebra
     span{I, F, K}), with 1287 variables at qubit level.
     - Validated against real instances: AME(4,4), 2-uniform 5-ququart, hexacode AME(6,4),
       AME(5,2), AME(6,2).
     - It refutes AME(4,2). **Real AME(8,4) is feasible** (HiGHS, cross-checked with Clarabel).
   - Derived codes: pure ((7,K,4))₄ for K = 1..4 and pure ((6,K,3))₄ for K ≤ 16 are implied by
     AME(8,4). All are LP-feasible. The LP reproduces the quantum Singleton bound exactly at the
     boundary.
   - Dead end: every two-copy positivity is now used. Further progress needs three copies (an SDP).
   - Rerun: `python real_lp.py 8 2`, `python check_feasible.py 8 2`, `python code_lp.py 7 2 4`.

**Imagined angles not taken:**
- (2) flat λ = 4 on a linear support of size 1024: this is the k = 10 case of strategy 2, and an
  exact pairing/SNF search is the next step;
- (6) cubic Boolean "multi-bent" phase states (Walsh/propagation criterion) restricted to a
  surviving leg symmetry;
- (7) port the AME(7,6) coupled binary–odd construction (arXiv:2608.01011) to two binary layers;
- (8) SDP with an explicit symmetry generator (SWAP Pauli expansion), involution type (2⁴);
- (9) compress the Reed–Solomon AME(8,16) by local rank-4 projectors (calibrate on AME(6,4) from
  RS[6,3,4]₁₆);
- (10) cyclic MPS with bond 16 (calibrate on AME(6,4)).

**Dead ends.** The real-state LP (Y-parity plus every two-copy positivity) is feasible. The
derived-code ((7,K,4))₄ and ((6,K,3))₄ LPs are feasible up to Singleton. Generic L-BFGS on k = 10
supports stalls at 2e-2, which is uninformative.

**Next ideas, ranked.**
1. k = 10 linear support exactly: classify the (8,2⁶,5) additive codes, then decide the 4×4
   block-unitary system, starting with flat amplitudes (complex Hadamard blocks, finite pairing
   choices). This is the natural next class beyond stabilizers.
2. Write up "no stabilizer AME(8,4) over any abelian nice error basis, leg by leg" after reading
   Ball–Zhang 2510.17231; then `/review`. Could become a small finding PR together with the k ≤ 9
   linear-support exclusion once `verify_k9.py` s = 4 finishes (or the Blokhuis–Brouwer table
   confirms it).
3. Angle 9 (RS compression) as the one numerics route with a different landscape.

Yield: yes (two new leads survived a first test: the mixed-Weyl exclusion and the linear-support k ≤ 9 exclusion)
