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
- **Parity bound L(m)** [Lean: `DistinctDistanceParity.L_le_of_distinct`, `Proofs/DistinctDistanceParity.lean`; elementary]: split the points by weight parity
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
  subagent; quotes are WebFetch transcriptions; checked against the PDF on 2026-11-29, see
  "Citation check" below). They call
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

### Citation check (2026-11-29, #207)

The PDFs were fetched, then their text was extracted locally (pypdf). Math glyphs (brackets,
minus signs, sub- and superscripts) are partly lost in extraction. Inside the quotes, `[...]`
marks a glyph restored by hand.

- **[BBR25]** arXiv:2510.10869v1 (only version; abs page: submitted 13 Oct 2025),
  https://arxiv.org/pdf/2510.10869. Checked against the PDF this time, not the HTML.
  - Definition (Sec. 1): "a set R ⊆ F_q^n is called rainbow if all (|R| choose 2) Hamming
    distances spanned by pairs of points from R are distinct. For a set S ⊂ F_q^n, let ρ(S)
    denote the size |R| of its largest rainbow subset R ⊂ S."
  - Theorem 5 (Sec. 1, proved in Sec. 4.2): "Let ϵ > 0 and integer n > n_0(ϵ). There exists a
    rainbow set R ⊂ F_2^n with |R| ≥ (1/√2 − ϵ)√n."
  - Proof (Sec. 4.2): Theorem 10 is attributed to "Erdős and Turán (1941)": "Let ϵ > 0 and integer
    n > n_0(ϵ). Then, there exists B ⊆ {1, ..., n} of size at least (1/√2 − ϵ)√n elements such
    that all of their pairwise sums are distinct." Then "Let x_i ∈ F_2^n be the vector with prefix
    of i ones followed by n − i consecutive zeros", "d_H(x_i, x_j) = |w(x_i) − w(x_j)| = |i − j|",
    "R := {x_i | i ∈ B}".
  - Other rainbow statements: Theorem 4 (an explicit set with many distances but ρ(A) = 2) and
    Theorem 6: "Let 0 ≤ α ≤ 1 and let S ⊆ F_2^n such that |S| ≥ α2^n. Then ρ(S) = Ω(α^{1/2}n^{1/2})."
    There is no upper bound on rainbow sets and no open question about the constant. Cycles, modular
    Sidon sets (Singer, Bose, Ruzsa) and parity are not mentioned.
  - **Verdict: matches** the notes' description. One precision: the 1/√2 comes from the Sidon
    set they quote, not from the method. Their thermometer construction used with a Sidon set of
    size (1 − o(1))√n in [n] (Singer's sets, which are standard) would give (1 − o(1))√n, that
    is N(m) ≤ (1 + o(1))m² [own argument, unreviewed; Singer's theorem, standard]. Since a Sidon set
    in [n] has at most √n + O(n^{1/4}) elements (Erdős–Turán), √n is the ceiling of their method. So our √2 improves BBR25's stated constant by a factor of 2. It
    improves on their method by a factor of √2.
- **Bose 1942.** The original was not accessed. Secondary source: K. O'Bryant, "A complete
  annotated bibliography of work related to Sidon sequences", Electron. J. Combin. DS11
  (2004), arXiv:math/0407117v1, https://arxiv.org/pdf/math/0407117. Annotated entry [6]
  (bibliography): "[6] R. C. Bose, An affine analogue of Singer's theorem, J. Indian Math. Soc.
  (N.S.) 6 (1942), 1–15. MR 4,33c. Using finite affine geometry, Bose demonstrates that for p a
  prime power, C_2(2, p^2 − 1) ≥ p. […] His argument, in algebraic form, is as follows. Let
  θ ∈ F_{p^2} be a primitive element. For each a ∈ Z, there is a unique m_a, n_a ∈ F_p such that
  θ^a = m_a θ + n_a. The set {a ∈ [0, p^2 − 1) : m_a = 1} witnesses C_2(2, p^2 − 1) ≥ p."
  Here (Def. 2) "C_h(g, n) is the largest cardinality of a B*_h[g] (mod n) sequence", and
  B*_2[2] (mod n) means that the coefficients of (Σ_{a∈A} z^a)^2 mod z^n − 1 (ordered pairs)
  are at most 2, that is, sums a + b distinct mod n up to order. Sec. 3.3 gives the same set as Bose_2(q, θ, 1) =
  {a : θ^a − θ ∈ F_q}, "a B_h (mod q^h − 1) set".
  - **Verdict: matches, with one gap closed here.** m_a = 1 is the same as θ^a − θ ∈ F_q. The
    cited statement gives *sum*-Sidon mod n = q² − 1. For even n this is weaker than what step 3
    asserts (ordered differences a − a′ distinct): sum-Sidon allows a pair with a − a′ ≡ n/2,
    since then 2a ≡ 2a′ and a − a′ ≡ a′ − a. (Found by /review, 2026-11-29.) For Bose sets with
    q odd no such pair exists: θ^{n/2} = −1, so a − a′ ≡ n/2 gives θ + s = −(θ + t) with
    s, t ∈ F_q, i.e. 2θ ∈ F_q, impossible since θ ∉ F_q and the characteristic is odd. Away from
    n/2, sum-Sidon and difference-Sidon agree (a + b ≡ c + d iff a − c ≡ d − b). So step 3 holds
    as stated [own argument, unreviewed, for the n/2 case]. Label for the cited part: [standard: Bose 1942, as stated in O'Bryant DS11 entry [6] and Sec. 3.3; original not seen]
    (same label in FINDINGS step 3). The certificates q = 3..49 check Hamming distances directly
    and are unaffected.
- **Baker–Harman–Pintz 2001.** R. C. Baker, G. Harman, J. Pintz, "The difference between
  consecutive primes, II", Proc. London Math. Soc. (3) 83 (2001) 532–562. Read from a copy hosted
  by a third party, https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf (the publisher
  page returned 403). Sec. 1, p. 532: "Theorem 1. For all x > x_0, the interval [x − x^{0.525}, x]
  contains prime numbers. With enough effort, the value of x_0 could be determined effectively."
  - **Verdict: matches.** Take x = m + 2m^{0.525} (> x_0 for m large). For large m,
    x ≤ 3m, so x^{0.525} ≤ (3m)^{0.525} < 1.8·m^{0.525} < 2m^{0.525}, hence x − x^{0.525} ≥ m.
    So there is a prime in [m, m + 2m^{0.525}], and the least prime q ≥ m satisfies
    q ≤ m + O(m^{0.525}). (An earlier draft of this line took x = 2m, which only gives q ≤ 2m;
    corrected after /review.) This is the use in Step 4 (FINDINGS item 4). Label:
    [paper: BHP01, Thm 1; read from a third-party copy].
- **Wider novelty search (2026-11-29, #207).**
  - Searched: OEIS for 1,3,6,11,15,22,29,36,47; for 1,3,6,11,15,22,29,36,47,55; and for
    3,6,11,15,22,29,36. All three: "Sorry, but the terms do not match anything in the table."
  - Searched: Semantic Scholar citations of arXiv:2510.10869: 0 citations listed on 2026-11-29
    (could also be an indexing lag).
  - Searched, by web search: "binary vectors all pairwise Hamming distances distinct minimum
    length"; and "rainbow set" OR "distinct Hamming distances" hypercube Sidon set binary code
    pairwise distances all distinct.
  - Found: only BBR25 is on point. The near misses are about other problems: the distinct-vectors
    / column-deletion problem, 3-distance binary codes (arXiv 2611.09675), Sidon sets in F_2^t
    (a + b + c + d ≠ 0, a different notion), packing colourings of hypercubes, and Euclidean
    distinct distances. BBR25's Hamming-distance references (Yazici arXiv:1910.05557; Xu–Ge,
    SIAM J. Discrete Math. 34 (2020)) are about how many distances occur, not about all distances
    being distinct. They were not opened.
  - Not checked: Google Scholar "cited by", zbMATH/MathSciNet, the Deza–Laurent book body, and
    older coding-theory work on codes with distinct distances.
  - **Verdict:** none of (i) N(m) ~ m²/2, or rainbow sets of size (√2 − o(1))√n; (ii) the parity
    bound; (iii) exact values of N(m); (iv) perfect sets was found in the sources above. Novelty is "not found in"
    those sources only. The labels stay as they are. The asymptotic is a short combination of
    standard facts, so it may be folklore.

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
  improving BBR25's stated 1/√2 constant by a factor 2 (by √2 over their thermometer method
  with the best Sidon sets in [n]; see "Citation check"). [own argument, unreviewed]; certificates for
  Bose q = 3..49, Ruzsa p = 5..31 checked. The method never reaches C(m,2) (it needs
  n ≥ C(m,2) + 1). Both ingredients are classical, so this may be folklore; no wider search yet (later done:
  see "Citation check", #207).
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
  [Lean: `L_le_of_distinct`, added 2026-11-29], **N(m) = L(m) for 2 ≤ m ≤ 10**:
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

### Review (2026-11-29): citation check for #207

Two fresh reviewers saw the diff, the cited statements and the arguments, not the derivation.
- FIX (both): "sums distinct mod n is the same as differences distinct mod n" is false for even
  n (the pair at difference n/2). Fixed: the cited statement is now given as sum-Sidon, and the
  n/2 case for Bose sets with q odd is closed by a one-line argument (2θ ∈ F_q), labelled
  [own argument, unreviewed], in the notes, FINDINGS step 3 and ARGUMENT step 3.
- FIX (both): Baker–Harman–Pintz with x = 2m only gives q ≤ 2m. Fixed: x = m + 2m^0.525.
- BLOCKER (one): Bose labelled [paper] although the original was not seen. Fixed: one label
  everywhere, [standard: Bose 1942, as stated in O'Bryant DS11 …; original not seen].
- FIX: stale "not checked against the PDF" / "no wider search" in FINDINGS and ARGUMENT. Fixed.
- NIT: comparative claim about BBR's method unlabelled. Fixed (label, and Erdős–Turán ceiling).
- NIT: BHP labelled [standard]. Fixed: [paper: BHP01, Thm 1; read from a third-party copy].
- NIT: novelty verdict dropped perfect sets; Semantic Scholar wording. Fixed.
- NIT: the pass-1 journal line "no wider search yet" is dated; a pointer was added.

### PR #210, reviewer-loop on 5dc0366 (answered 2026-11-30)

1. No README in `search/distinct-distance-cube/`: **fixed**, README added (what each file computes,
   rerun commands; results point to FINDINGS). `audit.py` (ALL OK 115 sets) and `singer/verify.py`
   on `certs_algebraic.txt` (ALL OK) rerun.
2. `singer/cyc.py` docstring said "Bose-Chowla": **fixed**, now "Bose (1942)".
3. Ruzsa remark had the same sum- vs difference-Sidon question: **fixed**, ARGUMENT step 3 now
   notes the cited form is sum-Sidon and closes the M/2 case (x_i − x_j ≡ 0 mod p forces i = j),
   [own argument, unreviewed]; certificates for p = 5..31 check the sets directly.

## Log

- 2026-11-29: parity bound N(m) ≥ L(m) for all m formalized (issue #208): `L_le_of_distinct` in
  `halfline_lt/Proofs/DistinctDistanceParity.lean`, with `L` defined as the least n satisfying
  `ParityOK m n`; audit CLEAN, standard axioms only. The L(m) values themselves stay [numerical].
