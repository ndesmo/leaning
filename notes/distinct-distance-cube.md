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
- **Parity bound L(m)** [own argument, reviewed 2026-11-29; elementary]: split the points by weight parity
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
  [own argument, reviewed 2026-11-29, elementary], **N(m) = L(m) for 2 ≤ m ≤ 10**:
  N = 1, 3, 6, 11, 15, 22, 29, 36, 47 (m = 2..10). For m ≤ 5 the upper bounds are Golomb rulers.
  N(8) = 29 < G(8) = 34, N(9) = 36 < 44, N(10) = 47 < 55.
- **A perfect set exists for m = 9** (sub-target (a)) [Lean].
- **N(m) = (1/2 + o(1)) m²** (sub-target (c)) [own argument, reviewed 2026-11-29].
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

### Review (2026-11-29): /review of DD1 (lower bound) and DD3 (issue #206)

Scope: the parity bound N(m) ≥ L(m) with the L values (DD1; FINDINGS Claim 1) and
N(m) = m²/2 + O(m^1.525) (DD3; `singer/ARGUMENT.txt`, FINDINGS Claim 4), as they stand on PR #210.
Two fresh reviewers (mathematics; claims and labels) saw only a packet with the statements, the
arguments and the cited statements; the Ruzsa statement in it was marked unverified (written from
memory). Both re-derived every step and recomputed L(m) for m = 2..10 (witnesses (a, b) = (1,1),
(1,2), (1,3), (2,3), (2,4), (2,5), (3,5), (3,6), (4,6)). No blocker for DD1 or DD3. Findings:

1. *Distinct points (DD1)* [found by the earlier attempt]: the parity count needs the points
   distinct, so that every distance lies in {1..n}. **Fixed**: FINDINGS Claim 1 now says that for
   m ≥ 3 distinct distances force this, and for m = 2 the definition does.
2. *Sum- vs difference-Sidon (DD3 Step 3; both reviewers)*: the cited Bose form is B*_2[2] (at most
   2 ordered representations of each sum), which allows a + a ≡ b + b with a ≠ b; "sums distinct
   up to order" hides that exception. The reduction to difference-Sidon was asserted ("away from
   M/2 the two notions agree") but not proved. **Fixed**: the one-line reduction is added to
   `ARGUMENT.txt` after Step 2 ("Sum form"): if a − b ≡ c − d, a ≠ b, (a,b) ≠ (c,d), then
   a + d ≡ b + c, and at most 2 representations forces a = d, b = c, i.e. a − b = M/2.
   The same reduction covers the Ruzsa remark.
3. *Bose's M/2 step (DD3)*: it uses θ^{(q²−1)/2} = −1 (θ primitive, q odd), and "impossible" uses
   that 2 is invertible in odd characteristic and θ ∉ F_q. **Accepted, recorded here**: these are
   the implicit facts; the passage itself is being revised by PR #210 and is not edited here.
4. *"has q elements" (DD3 Step 3)*: the quote gives only ≥ q. **Recorded here**: exactly q, since
   for each s ∈ F_q, θ + s ≠ 0 and θ^i = θ + s has a unique solution i ∈ [0, q² − 1); in any
   case Step 2 needs only ≥ q (delete points). Passage left to PR #210.
5. *Step 4, m = 2 and the BHP range (DD3)*: the least prime ≥ 2 is 2, where M = 3 is odd; and
   x = m + 2m^0.525 needs x − x^0.525 ≥ m and x > x_0. **Rebutted as non-blocking**: FINDINGS
   Claim 4 already says m ≥ 3; (m + 2m^0.525)^0.525 = (1 + o(1)) m^0.525 < 2m^0.525 for large m;
   finitely many m go into the O-constant. The `ARGUMENT.txt` Step 4 lines are in PR #210's
   revision and are not edited here.
6. *"excess over C(m,2) is only (m−1)/2"*: an upper bound, not a value. **Fixed** in
   `ARGUMENT.txt`: "N(m) − C(m,2) is at most (m−1)/2".
7. *Ruzsa remark N(p−1) ≤ C(p,2) unlabelled*: it rests on a Ruzsa statement not quoted from a
   source. **Not a DD3 dependency** (Step 4 uses only Bose with prime q); the general remark is
   supported only by the certificates p = 5..31 [numerical]. The line sits inside PR #210's
   revision; a label "[conditional on an unquoted Ruzsa statement; certificates p = 5..31]" is
   left for that PR or a follow-up.
8. *arXiv:2510.10869 not named; search scope not shown*: **Rebutted**: a packet artefact. In the
   repo, FINDINGS names it as Brukhim–Bruner–Raz and the scope of the #207 search is in these notes.

Labels: DD1 (lower bound) and DD3 → [own argument, reviewed 2026-11-29] in LEDGER.md, these notes
(Statement, Results of the pass), FINDINGS Claims 1, 2, 4 and `ARGUMENT.txt`. Not changed: the
pass-1 journal entry (historical) and the inner "[own argument, unreviewed]" tags on the Bose and
Ruzsa M/2 steps, which sit in passages PR #210 is revising; this review covers them (findings 2, 3),
so they can become "reviewed 2026-11-29" when that PR lands.

9. Rainbow restatement used an unstated padding step and did not say where the counting bound comes from (both reviewers; fix wording). Fixed in ARGUMENT.txt: padding with zero coordinates, inversion to sqrt(2n) - O(n^0.2625), and C(m,2) <= n for the upper bound. Other unlabelled lines the claims reviewer flagged (Ruzsa source, the p = 5..31 certificates, "Step 1 is standard") sit inside PR #210's passages; they are left to it or a follow-up.

## Log

- 2026-11-29: /review of DD1 (lower bound) and DD3 (#206); no blocker; findings 1, 2, 6 fixed,
  3, 4 recorded, 5, 8 rebutted, 7 deferred to PR #210; DD1 and DD3 labelled reviewed 2026-11-29.
