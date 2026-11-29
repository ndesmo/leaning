# NOTES: distinct Hamming distances in the cube

Moonshot issue #170 (prospector proposal, probe `prospects/2026-11-29-ndesmo-distinct-distance-cube.md`
on branch `prospect/ndesmo/2026-11-29`). Slug `distinct-distance-cube`.

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical: …],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

## Statement

For m ≥ 2, **N(m)** is the least n such that {0,1}^n contains m points whose C(m,2) pairwise
Hamming distances are all distinct. Equivalently (for m ≥ 3; for m = 2 add "nonzero"), the least total weight n = Σ c_S of nonnegative
integer weights c_S on the cuts S | S^c of [m] whose cut semimetric Σ c_S δ_S has C(m,2) distinct
values. A set is **perfect** if n = C(m,2) and its distances are exactly 1, …, C(m,2) (the condition on n
is needed: constant coordinates can be added to any set).

- **Trivial bound** [own argument, elementary]: N(m) ≥ C(m,2), since the distances are distinct values in {1..n}.
- **Parity bound L(m)** [own argument, unreviewed; elementary]: split the points by weight parity
  into classes of sizes a + b = m. Cross distances are odd, within-class distances even, so
  ab ≤ ⌈n/2⌉ and C(a,2) + C(b,2) ≤ ⌊n/2⌋. L(m) is the least n ≥ C(m,2) for which some a + b = m
  satisfies both. L = 1, 3, 6, 11, 15, 22, 29, 36, 47 for m = 2..10.
- **Golomb bound** [own argument, elementary]: N(m) ≤ G(m) (thermometer codes of an optimal Golomb ruler).
- **Perfect sets need m = k² or k² + 2** [own argument, unreviewed]: n = C(m,2) forces
  ab = ⌈n/2⌉ with a + b = m, i.e. (a − b)² = m (n even) or m − 2 (n odd).

**[conjecture]** N(m) = L(m) for all m ≥ 2.

## Literature

- **[BBR25]** N. Brukhim, A. Bruner, O. E. Raz, "A note on the distinct distances problem over
  finite fields", arXiv:2510.10869 (v1, 13 Oct 2025). Read: abstract and HTML v1 (by a fetch
  subagent; quotes are WebFetch transcriptions, not checked against the PDF). They call
  R ⊆ F_q^n *rainbow* "if all (|R| choose 2) Hamming distances spanned by pairs of points from R
  are distinct". Theorem 5: "There exists a rainbow set R⊂𝔽2n with |R|≥(1/√2 − ϵ)√n", via
  Erdős–Turán Sidon sets and thermometer codes, i.e. N(m) ≲ 2m². No exact values, no parity
  bound, no open question on the constant; no citing papers (Semantic Scholar, 2026-11-29).
- Search scope (2026-11-29, pass 1): OEIS for 1,3,6,11,15,22(,29) and 0,1,3,6,11,15,22 (no match
  beyond unrelated A075346, A059753, which diverges at term 7); web searches on rainbow sets in
  F_2^n, distinct distances in the hypercube / Hamming / ℓ1 / taxicab, graceful embeddings of K_m,
  Deza–Laurent minimum h-size (snippets only), distinct difference configurations in the Lee
  metric, ℓ1-embeddable metrics with distinct distances. Not checked: Deza–Laurent book body,
  Google Scholar, zbMATH/MathSciNet, Gallian's graceful survey.
- Verdict: the object is known (BBR25); exact values, the parity bound, perfect sets and the
  constant 1/2 were not found in the works searched.

## Exploration journal

### 2026-11-29: pass 1 (claim, literature, four strategies)

Literature first (prospect proposal): see above. Not solved; proceed.

Imagination subagent: ten angles (kept in this entry, below). Quick insights it reported:
I1 perfect m ∈ {k², k²+2} (above); I2 the m = 6 perfect set is a Sidon set in F_2^4 with cut
weights 8, 4, 2, 1; I3 no perfect m = 9 set with ≤ 5 distinct cuts; I4 no congruence obstruction
beyond parity is expected (from memory of Deza–Laurent, unverified); I5 naive LP counting bounds
are below C(m,2); I6 the Singer cycle metric is a half-integral cut combination of weight
C(m,2) + 1/2.

Strategies run:

- **A. Conventional + computational: structured CP-SAT** (`search/distinct-distance-cube/exact/`).
  Built the forced parity split into the model (for n = 29, 30 at m = 8 only (3,5) fits, with the
  15 cross distances exactly the odd numbers; m = 9, n = 36 forces (6,3) and the antipodal pair
  0, 1^36 in the 6-class; m = 10, n = 47 forces (4,6)), plus weight ordering and a complement
  normalisation. Then CP-SAT finds sets in seconds:
  m = 8, n = 29 (0.3 s); m = 8, n = 30; m = 9, n = 36 **perfect** (5.6 s); m = 10, n = 47 (130 s).
  The restrictions only narrow the search; every set found stands on its own.
  Reproduce: `cd search/distinct-distance-cube/exact; python model.py 8 29 1500 7` (also `8 30`,
  `9 36`), `python model10.py 10 47 900 20`; check with `python check.py found_9_36.txt`.
- **B. Lateral: Sidon sets mod an even modulus** (`singer/`, argument `singer/ARGUMENT.txt`).
  The cycle C_M (M even) embeds isometrically in Q_{M/2}; a Sidon set mod M has distinct circular
  distances. So N(m) ≤ M/2 for any m-element Sidon set mod an even M. Bose 1942 (q odd prime
  power, M = q² − 1) gives N(q) ≤ (q² − 1)/2 = C(q,2) + (q − 1)/2, and with prime gaps
  (Baker–Harman–Pintz) **N(m) = m²/2 + O(m^1.525)**, so N(m) = (1/2 + o(1)) m² (sub-target (c)).
  Equivalently rainbow sets of size (√2 − o(1))√n exist in F_2^n, matching the counting bound and
  improving BBR25's 1/√2 constant by a factor 2. [own argument, unreviewed]; certificates for
  Bose q = 3..49, Ruzsa p = 5..31 checked. The method never reaches C(m,2) (it needs
  n ≥ C(m,2) + 1). Both ingredients are classical, so this may be folklore; no wider search yet.
  Seeded CP-SAT from these sets towards L(m) failed in 150 s on a loaded machine (untested, not
  refuted).
- **C. Radical: k-cut / weighted-Sidon ansatz for perfect sets** (`design/`). A perfect set with
  k distinct cuts is m points of F_2^k containing 0 and 1^k with positive weights summing to n
  whose weighted distances are 1..n; the points must be Sidon in F_2^k. Exhaustive results:
  m = 9: none with k ≤ 6; with k = 7, 24 labelled solutions (12 distance matrices) with weights
  (16,8,5,3,2,1,1), (15,8,5,4,2,1,1), (15,8,6,3,2,1,1). m = 6: complete enumeration, 51 perfect
  sets up to symmetry, using 4–6 cuts. "XOR-perfect" family (weights 2^i, n = 2^k − 1) exists only
  for m ∈ {2, 3, 6}: Ramanujan–Nagell leaves m = 91, excluded by the Bruck–Ryser–Chowla-type
  condition for a (4096, 91, 2) difference set [own argument, unreviewed]. m = 11 (n = 55): the
  k = 7 search (14 950 weight vectors, ~36 min on 20 cores) did not finish.
  Reproduce: `cd search/distinct-distance-cube/design; python par.py 9 7 20`; `python enum_m6.py m6_all.json`.

**Verification.**
- `search/distinct-distance-cube/audit.py` (written from the definition, no shared code) checks
  all 115 certificate sets: `python search/distinct-distance-cube/audit.py` → `ALL OK 115 sets`.
- **Lean:** `halfline_lt/Proofs/DistinctDistanceCube.lean` checks by `decide` the certificates for
  (m, n) = (6, 15), (7, 22), (8, 29), (9, 36), (10, 47), and that the m = 9 set is perfect
  (`check.ps1`: CLEAN, 6 theorems, standard axioms only, 21 s); imported in `Proofs.lean`, `lake build` succeeds.

**Results of the pass.**
- N(m) ≤ L(m) for m = 6..10 [Lean: certificates]; with the parity bound
  [own argument, unreviewed, elementary], **N(m) = L(m) for 2 ≤ m ≤ 10**:
  N = 1, 3, 6, 11, 15, 22, 29, 36, 47 (m = 2..10). For m ≤ 5 the upper bounds are Golomb rulers.
  N(8) = 29 < G(8) = 34, N(9) = 36 < 44, N(10) = 47 < 55.
- **A perfect set exists for m = 9** (sub-target (a)) [Lean].
- **N(m) = (1/2 + o(1)) m²** (sub-target (c)) [own argument, unreviewed].
- The conjecture N = L survives to m = 10. Perfect sets so far: m = 2, 3, 4, 6, 9.

Imagined angles not taken (for later passes): Singer rounding with extra non-arc cuts towards
L(m) + O(1); annealing on collision profiles; second obstruction from hypermetric / cut-cone
inequalities (LP over a fixed distance pattern); APN-graph Sidon sets with mixed weights; twisted
products of perfect sets; ℓ1 in Z^d relaxations; tree metrics (expected dead: trees stuck near m²).

Dead ends: XOR-perfect sets (powers-of-two weights) stop at m = 6 (above). Plain CP-SAT without
the parity structure stalls already at m = 8.

Next ideas, ranked:
1. m = 11 perfect (n = 55): structured CP-SAT of strategy A (split forced: (a − b)² = 9, so
   {7, 4}) and the k = 7, 8 cut search with near-Fibonacci weights, as a long run with checkpoints.
2. Perfect sets for infinitely many m (sub-target (b)): look for a pattern in the 12 m = 9
   matrices and the 51 m = 6 sets (near-Fibonacci weights, few cuts).
3. A general construction with N(m) ≤ C(m,2) + O(m) or L(m) + O(1): Bose gives + (m − 1)/2 for
   odd prime powers m; try local repair of Bose sets with a few extra cuts.
4. m = 11..13 at n = L(m) by strategy A, to push the N = L evidence.

Yield: yes

### 2026-11-29: pass 2 (PR #185 fixes; perfect 11-set; planar search; tori)

Start of pass: PR #185 had a merge conflict (`Proofs.lean` imports) and one reviewer blocker
(the "perfect" definition lacked n = C(m,2)); both fixed, plus the minor findings, and two
committed `.log` files replaced by `singer/cpsat_runs_summary.txt`.

Imagination subagent: ten angles. Checked insights: (Q1) cube sets are ℓ1 sets in Z^d (one
thermometer chain per coordinate); 26 of the 51 perfect 6-sets are planar, perfect 9-sets have
d = 4, 5. (Q2) moment identity for perfect sets: Σ_S c_S |S|(m − |S|) = n(n + 1)/2. (Q3) the
Delsarte LP is vacuous here (Σ_j K_k(j) = C(n+1, k+1) or 0) — dead end, do not retry. (Q4) the
antipodal interval-matching filter is weak (17% pass at m = 9). (Q5) Singer difference sets in
2·C_v give exact even-distance covers.

Strategies run:

- **S2. Lateral: metric relaxation + cut-cone LP duality** (`obstruction/`), aimed at a second
  obstruction for perfect m = 11. Observation [own argument, unreviewed]: Σ c_S ≥ max d, and if
  n = d(x, y) every weighted cut separates x, y, so the h-size is then fixed and the question is
  membership in the cone of the 2^(m−2) x|y-separating cuts. CP-SAT on distance variables
  (parity classes, triangle, perimeter, antipodal) then LP/ILP: m = 9: 48 of 174 samples
  realisable; **m = 11: 4 of 29 realisable — four perfect 11-sets**. No LP/ILP gap seen (56/56).
  m = 12, 13, 16 at L(m): 0 realisable samples (the metric sampler is too weak there; not
  evidence). Verdict: the obstruction route is dead at m = 11; the method is a construction tool.
- **S1. Radical representation: exhaustive ℓ1 lattice search** (`lattice/ddc.rs`, Rust, with a
  Windows power-throttling opt-out). Completeness cross-checked: m = 6, d = 2 gives exactly the
  26 planar classes of the independent pass-1 enumeration; prunes on/off give identical counts.
  **m = 11, d = 2: all 27 boxes exhausted, no perfect set.** m = 9, d = 2: exactly one solution
  under the symmetry breaking (box 10×26). m = 9, d = 3: 43/108 boxes done, 1961 solutions.
  [numerical: exhaustive search, unreviewed]. m = 11, d = 3 not started.
- **S3. Radical construction: Lee tori / products** (`torus/`). Cycles alone: least cost
  3, 6, 11, 16, 24, 31, 40 for m = 3..9 (excess over L grows to 4) — dead for O(1) excess.
  Cycle plus one or two cut coordinates reaches L(m) for m = 5..8 and 10 (Z_92 × {0,1} at
  n = 47); exhaustively none for m = 9 in Z_70 × {0,1}. Deleting coordinates from Bose sets never
  works (q = 7, 9, 11). Singer stretch-and-repair: q = 5 hits L, q = 7 gets 31 vs 29. Annealing
  left 1–4 collisions at m = 9, 11..13. No general C(m,2) + O(m) construction.

**Verification.** All four 11-sets pass `audit.py` (now 145 sets, ALL OK) and a separate inline
check from the definition; set 1 is `m11n55` in `Proofs/DistinctDistanceCube.lean`
(`good_m11n55`, `perfect_m11n55`; `check.ps1`: CLEAN, 8 theorems, standard axioms, 28 s).
`torus/check_certs.py certs.txt` → ALL OK.

**Results.** **N(11) = 55** [Lean + trivial bound], so N = L holds for m ≤ 11 and perfect sets
exist for m = 2, 3, 4, 6, 9, 11 (sub-target (a) extended). No perfect 11-set is planar
[numerical, unreviewed].

Environment note: windowless child processes on this machine get throttled by Windows EcoQoS to
~1–2% CPU after a few seconds; `ddc.rs` opts out via `SetProcessInformation`. Pass-1 "loaded
machine" timeouts were probably this. Worth a systemic fix in the job launcher.

Imagined angles not taken: moment identities as CP-SAT constraints and an arithmetic filter for
m = 16, 18; Schrijver/Lasserre SDP (low prior after Q3); ℓ∞ algebraic planar families
(Costas/Welch); q-ary analogue N_q(m); top-down peeling.

Dead ends: Delsarte LP (vacuous, Q3); obstruction for perfect m = 11 (it exists); pure cycles for
L(m) + O(1); coordinate deletion from Bose sets; simulated annealing (weaker than exhaustive).

Next ideas, ranked:
1. Perfect m = 16 (n = 120) and m = 18 (n = 153): S2's pipeline but with CP-SAT directly on the
   2^(m−2) separating cut weights (column generation), plus the moment identity, instead of
   random metrics then LP.
2. m = 12, 13 at n = L(m) = 68, 79 by the same, to push N = L.
3. Structure of the four perfect 11-sets (cuts used, ℓ1 dimension, weights) for a pattern towards
   infinitely many perfect m; S3's Z_{2c} × {0,1}^k with k ≤ 3 for m = 11, 12.
4. m = 11, d = 3 exhaustive (resumable, long).

Yield: yes

## Review

### Review (2026-11-29): /review of `search/distinct-distance-cube/FINDINGS.md` (pass 1)

Two fresh reviewers (mathematics; claims and Lean), then one re-review of the changed sections.
No blocking finding. Every step of Claims 1–4 was re-derived; the certificates were re-decoded and
re-checked; Bose's set was rebuilt for q = 3..37.
Fixed (all wording or labels): "Bose–Chowla" → Bose 1942 with its exact statement; evidence labels
added on Claim 2 (Lean only for m = 6..10; lower bound own argument; L values numerical), the
Golomb lengths (OEIS A003022), the m = 2..5 rulers, the L(m) values and the BBR25 quote (HTML
transcription); certificate-to-file mapping made explicit; `audit.py` now runs from any directory
and "115 sets" is limited to the files it lists; "standard" on C_M ⊂ Q_{M/2} replaced by "well
known, proved here"; prime number theorem noted as enough for the o(1) statement; Open now lists
the incomplete novelty search and the error term. Lean: `perfect_m9n36` strengthened to "length 36
and every value 1..36 occurs" (was length only; re-checked CLEAN) and its docstring matched;
Claim 3 labelled "[Lean + one-line counting step]". Rebutted: none.
