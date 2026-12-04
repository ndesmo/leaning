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

### Entry 1 (2026-12-04): first pass; literature, pair-refined shadow LP, SDP, numerics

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
