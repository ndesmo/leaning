# NOTES: distinct Hamming distances in the cube

Moonshot issue #170 (prospector proposal, probe `prospects/2026-11-29-ndesmo-distinct-distance-cube.md`
on branch `prospect/ndesmo/2026-11-29`). Slug `distinct-distance-cube`.

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical: …],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

## Statement

For m ≥ 2, **N(m)** is the least n such that {0,1}^n contains m distinct points whose C(m,2) pairwise
Hamming distances are all distinct. Equivalently (for m ≥ 3; for m = 2 add "nonzero"), the least total weight n = Σ c_S of nonnegative
integer weights c_S on the cuts S | S^c of [m] whose cut semimetric Σ c_S δ_S has C(m,2) distinct
values. A set is **perfect** if n = C(m,2) and its distances are exactly 1, …, C(m,2) (the condition on n
is needed: constant coordinates can be added to any set).

- **Trivial bound** [own argument, elementary]: N(m) ≥ C(m,2), since the distances are distinct values in {1..n}.
- **Parity bound L(m)** [Lean: `DistinctDistanceParity.L_le_of_distinct`, `Proofs/DistinctDistanceParity.lean`; reviewed 2026-11-29; elementary]: split the points by weight parity
  into classes of sizes a + b = m. Cross distances are odd, within-class distances even, so
  ab ≤ ⌈n/2⌉ and C(a,2) + C(b,2) ≤ ⌊n/2⌋. L(m) is the least n ≥ C(m,2) for which some a + b = m
  satisfies both. L = 1, 3, 6, 11, 15, 22, 29, 36, 47 for m = 2..10 [Lean: `L_values`];
  L(11) = 55 [own argument, elementary; not in Lean].
- **Golomb bound** [own argument, elementary]: N(m) ≤ G(m) (thermometer codes of an optimal Golomb ruler).
- **Perfect sets need m = k² or k² + 2** [own argument, unreviewed]: n = C(m,2) forces
  ab = ⌈n/2⌉ with a + b = m, i.e. (a − b)² = m (n even) or m − 2 (n odd).

**[conjecture]** N(m) = L(m) for all m ≥ 2.

### Significance (2026-11-30, #239)

**Why it matters:** to people working on distinct-distance and Golomb-ruler problems, and on
rainbow sets in F_2^n (BBR25, who give a lower bound on the largest rainbow set and pose no open
question about its constant). We found no one outside this project asking for N(m) in the works
searched (Literature); the question is the prospector's. The leading asymptotics N(m) ~ m²/2 are
known (DD3, [own argument, reviewed 2026-11-29]), so an answer would add exact values: the size of
the largest rainbow set in F_2^n for every n. It would also show whether parity is the only
obstruction in the cube, unlike on the line, where perfect Golomb rulers stop at m = 4 [standard:
no perfect Golomb ruler has more than 4 marks; see e.g. G. S. Bloom, S. W. Golomb, "Applications of
numbered undirected graphs", Proc. IEEE 65 (1977) 562-570; not re-read for this note].

**Significant result:** a proof of N(m) = L(m) for all m, or an m with N(m) > L(m) together with
the second obstruction that explains it; or a construction of perfect sets for infinitely many m
(DD4). Another exact value N(m) found by search, or one more perfect set (by the necessary
condition above, [own argument, unreviewed], the next candidates are m = 16 and 18), is a special case. It is worth a unit only
as a test of a conjectured general construction or obstruction.

**Stop when:** the conjecture or DD4 is settled; or two consecutive units on the general question
(an attack, or an explorer pass) end without a new idea beyond searching one more m. Then park the
problem with the best next idea recorded on #170, and do not open more single-m searches.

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
    n/2, sum-Sidon implies difference-Sidon: if a − b ≡ c − d with a ≠ b and (a,b) ≠ (c,d), then
    a + d ≡ b + c, and at most 2 ordered representations forces a = d, b = c, i.e. a − b ≡ n/2
    (`singer/ARGUMENT.txt`, "Sum form"). So step 3 holds as stated [own argument, reviewed
    2026-11-29]. Label for the cited part: [standard: Bose 1942, as stated in O'Bryant DS11 entry [6] and Sec. 3.3; original not seen]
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

### Novelty re-check before the page (2026-11-30, #209)

- arXiv:2510.10869 abs page: only v1 listed ("Submitted Monday, 13 October 2025").
- OEIS for 1,3,6,11,15,22,29,36,47: "Sorry, but the terms do not match anything in the table."
- Web search "binary vectors pairwise Hamming distances all distinct "rainbow" OR "distinct
  distances" hypercube minimum dimension": near misses only (distinct-vectors / column selection
  arXiv:1512.01150, prescribed-distance families arXiv:1812.05989, Gutin–Jones arXiv:1202.6260,
  average distance arXiv:2610.40486). Verdict: different problems.
- Web search "\"rainbow set\" Hamming distances F_2^n Sidon 2026": only BBR25 on point; the other hits
  are Sidon sets in F_2^n (a different notion) and rainbow subdivisions in graphs.
- Not checked this round: the sources listed as not checked above (Google Scholar, zbMATH/MathSciNet,
  Deza–Laurent body, older coding theory, Yazici, Xu–Ge, Bose's original).
- **Verdict:** nothing new; the page's Novelty line is "not found in the works searched".

### Novelty re-check for m = 11 (2026-11-30, #235)

- OEIS for 1,3,6,11,15,22,29,36,47,55: "Sorry, but the terms do not match anything in the table."
- Web search "11 binary vectors pairwise Hamming distances exactly 1 to 55 "distinct" perfect set
  hypercube": near misses only (prescribed-distance families arXiv:1812.05989, Gutin–Jones
  arXiv:1202.6260, average distance arXiv:2610.40486, packing colourings arXiv:2312.14576), all
  already judged different problems above.
- Not checked this round: the sources listed as not checked above.
- **Verdict:** nothing new; a perfect 11-set was not found in the works searched.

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
- N(m) ≤ 1, 3, 6, 11, 15, 22, 29, 36, 47 for m = 2..10 [Lean: certificates; m ≤ 5 from Golomb
  rulers]; with the parity bound [Lean: `L_le_of_distinct`, values `L_values`; reviewed 2026-11-29],
  **N(m) = L(m) for 2 ≤ m ≤ 10** [both bounds Lean; combined on paper, the two Lean halves use
  different encodings]: N = 1, 3, 6, 11, 15, 22, 29, 36, 47 (m = 2..10).
  N(8) = 29 < G(8) = 34, N(9) = 36 < 44, N(10) = 47 < 55.
- **A perfect set exists for m = 9** (sub-target (a)) [Lean].
- **N(m) = (1/2 + o(1)) m²** (sub-target (c)) [own argument, reviewed 2026-11-29].
- The conjecture N = L survives to m = 10. Perfect sets so far: m = 2, 3, 4, 6, 9 (later extended to
  m = 11 and N = L to m ≤ 11: entry 2, 2026-11-30).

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

### 2026-11-30: entry 2, a perfect 11-point set (N(11) = 55), brought to main (#235)

**Statement.** The 11 points of {0,1}^55 below (coordinates 1..55 left to right; bit i − 1 of the
Lean bitmask is coordinate i) have pairwise Hamming distances exactly 1, 2, …, 55, each once.
So a perfect set exists for m = 11, and **N(11) = 55 = L(11)**.

```
0000000000000000000000000000000000000000000000000000000
1111111111111111111111111111111111111111111111111111111
0000011001111110000000000000000000000000000000111110010
1001000001111111111111111111111111111111111111111111111
1000111111111111111111111111111111000000000000100000000
1000111111111111111111111111111111110000000000100000000
1000000001111111111111111111111111111111111110111111100
1100100001111111111111111111111111111111111111000000000
0001000001111111111111111111111111111111111111111111111
1110000000000000000000000000000000000000000000000000000
1111111110000000000000000000000000000000000000000000000
```

Weights 0, 55, 14, 48, 32, 34, 44, 40, 47, 3, 9: seven even and four odd, the split (7, 4), which
the parity count forces at n = 55 up to order ((a − b)² = 9; the only splits with ab ≤ 28 and
C(a,2) + C(b,2) ≤ 27 are (7, 4) and (4, 7)).

**Certificate.** `m11n55` in `halfline_lt/Proofs/DistinctDistanceCube.lean` (the bitmasks
0, 36028797018963967, 11188630324280928, 36028797018963465, 70385924046833, 70437463654385,
8972014882651649, 70368744177171, 36028797018963464, 7, 511, length 55). Lean names:
- `good_m11n55 : Good 11 55 m11n55` (11 points of length 55, the 55 distances pairwise distinct
  and in 1..55), by `decide` [Lean];
- `perfect_m11n55 : (dists m11n55).length = 55 ∧ ∀ k ∈ List.range' 1 55, k ∈ dists m11n55`,
  by `decide` [Lean].
Independently, `search/distinct-distance-cube/audit.py` (written from the definition) checks all
four 11-sets of `search/distinct-distance-cube/obstruction/found_perfect_11_55_seed3.txt`
(set 1 is `m11n55`): `python search/distinct-distance-cube/audit.py` → `ALL OK 119 sets`; a
separate inline Python check on 2026-11-30 confirmed that the decoded `m11n55` equals set 1 of
that file and that its sorted distances are 1..55.

**Provenance.** Found by Claude in the explorer's pass 2 on #170 (2026-11-29; commit 906c1feb on
`explore/distinct-distance-cube`, journal entry "pass 2" in that branch's copy of these notes and
`obstruction/RESULTS.txt` there). Strategy S2 ("metric relaxation + cut-cone LP duality") aimed at
an obstruction to perfect 11-sets and found sets instead: CP-SAT samples a distance map on 11
points with the forced parity split (7, 4), all values distinct in 1..55, triangle and perimeter
inequalities, an antipodal pair at distance 55 with d(0, z) + d(1, z) = 55; an LP (HiGHS), then
an ILP (scipy `milp`), then decides whether the map is a nonnegative integer combination of the
2^9 cuts separating the antipodal pair. 4 of 29 samples were realisable, giving four perfect
11-sets (`python sample_lp.py 11 30 3` in `obstruction/` on that branch; the search code is not
on main, only the certificate file). The search narrows where to look and proves nothing; the set
stands on the Lean check. PR #185 merged before that commit, so this entry brings the result to
main.

**What it implies.**
- N(11) ≤ 55 [Lean: `good_m11n55`] and N(11) ≥ C(11,2) = 55 (55 distinct values in 1..n)
  [own argument, elementary, reviewed 2026-11-30; not in Lean], so N(11) = 55. `L_values` covers only m = 2..10; that
  L(11) = 55 follows from the definition (55 = C(11,2), and the split (7, 4) satisfies
  28 ≤ 28 and 6 + 21 ≤ 27) [own argument, elementary, reviewed 2026-11-30; also computed, Python, 2026-11-30]. Hence
  **N(m) = L(m) for 2 ≤ m ≤ 11** (DD1), N = 1, 3, 6, 11, 15, 22, 29, 36, 47, 55. The m = 11 case
  combines a Lean upper bound with a paper lower bound.
- Perfect sets are known for m = 2, 3, 4, 6, 9, 11 (DD2) [Lean: `perfect_m9n36`,
  `perfect_m11n55`; m = 2, 3, 4, 6 by the certificates plus counting]. These are exactly the
  m ≤ 11 allowed by the k² / k² + 2 condition (m = 2, 3, 4, 6, 9, 11) [own argument, unreviewed],
  so the first m whose perfect set is open is 16 (n = 120), then 18 (n = 153).
- The conjecture N = L now survives to m = 11 (where L(11) = C(11,2), so it asked for a perfect
  set). Open: N(m) = L(m) for m ≥ 12 (L(12) = 68, L(13) = 79), and perfect sets for
  infinitely many m (DD4).

Novelty: the re-check for this entry is under Literature, "Novelty re-check for m = 11".

Yield: yes

### Attack on DD4 (2026-12-02, #170)

Target: DD4, either perfect sets for infinitely many m or a second obstruction beyond parity.
Code and outputs: `search/distinct-distance-cube/dd4/` (README there). Notation: N = C(m,2),
P ⊂ {0,1}^N a perfect m-set, E, O its even- and odd-weight classes, |E| = a ≥ b = |O|,
P̂(T) = Σ_{p∈P} (−1)^{p·T} for T ⊆ [N], K_t the binary Krawtchouk polynomial of length N.

**1. The Delsarte inequalities, their mod-8 / mod-4 congruences and the fractional parity-split
two-class system give no obstruction beyond parity for m = k², k² + 2** [own argument, unreviewed;
the 0/1 two-class system only numerical, m = 6, 9, 11, 16, 18]. Other constraints on the distance
counts (finer splits, e.g. by cut membership, with integrality; integer representability of S_t
beyond mod 8) were not tested.
- *Closed form* [own argument, unreviewed]: S_t := Σ_{|T|=t} P̂(T)² = Σ_{p,q∈P} K_t(d(p,q))
  (MacWilliams; sum over ordered pairs, diagonal included). For a perfect set the right side is
  fixed, and Σ_{k=0}^N K_t(k) = C(N+1, t+1) for t even, 0 for t odd (sum the generating function
  Σ_t K_t(k) y^t = (1 − y)^k (1 + y)^{N−k} over k). Hence S_0 = m² and, for 1 ≤ t ≤ N,
  **S_t = (m − 2) C(N,t) + 2 C(N+1, t+1) [t even]**. [numerical: the sum identity checked exactly
  for N < 60 and for N = C(m,2), m ∈ {6, 9, 11, 16, 18, 25, 27}; `uniform.py`, `delsarte.py`
  (outputs `delsarte_out.txt` for 9, 11, 16, 18 and `delsarte_out_extra.txt` for 6, 25, 27).]
  This is our own derivation; it is a short consequence of the Krawtchouk generating function and
  is likely known, but no literature search was made for it.
- *Consequences* [own argument, unreviewed]: (i) S_t ≥ 0 for every t and every m, so all
  Delsarte inequalities hold; (ii) the single term t = N is S_N = P̂([N])² = (a − b)², and the
  formula gives m (N even) or m − 2 (N odd): this is exactly the known condition m ∈ {k², k² + 2}
  (the parity condition is the t = N case of this family); (iii) P̂(T) ≡ m (mod 2), so
  S_t ≡ C(N,t) (mod 8) for m odd and S_t ≡ 0 (mod 4) for m even. For m ∈ {k², k² + 2} these
  congruences hold for every t [own argument, unreviewed; numerical: `delsarte.py` part 1, exact,
  m = 6, 9, 11, 16, 18, 25, 27]. Lemma: if 4 | N and s is odd then C(N, s) = (N/s) C(N−1, s−1)
  ≡ 0 (mod 4). For m = k² odd (m ≡ 1 mod 8, 4 | N): S_t − C(N,t) ≡ −2 C(N,t) + 2 C(N+1,t+1)[t even]
  (mod 8); for t odd this needs C(N,t) ≡ 0 (mod 4), for t even it needs
  C(N+1,t+1) − C(N,t) = C(N,t+1) ≡ 0 (mod 4); both are the lemma (s = t, resp. s = t + 1)
  [also checked numerically for every t, k = 3, 5, 7, 9]. For m = k² + 2 odd (m ≡ 3 mod 8, so
  (m − 3) C(N,t) ≡ 0), only t even matters and C(N+1, t+1) ≡ 0 (mod 4) is the lemma with N + 1
  (4 | N + 1) in place of N. For m even the same works mod 2, with the lemma "2 | N, s odd ⇒
  2 | C(N, s)": for m = k² even (N even, m − 2 ≡ 2 mod 4) the step needs C(N,t) + C(N+1,t+1)[t even]
  even; for t odd this is C(N,t), for t even it is ≡ C(N,t+1) (mod 2), both even by the lemma
  (s = t, resp. s = t + 1); for m = k² + 2 even, N + 1 is even and the lemma applies with N + 1.
- *Two classes* [own argument, unreviewed]: for each t the matrix
  [[S_EE(t), S_EO(t)], [S_EO(t), S_OO(t)]], S_XY(t) = Σ_{|T|=t} X̂(T) Ŷ(T), is positive
  semidefinite. Cross distances are exactly the odd k ≤ N, so S_EO(t) = Σ_{k odd} K_t(k) is
  fixed, S_EE + S_OO = S_t − 2 S_EO is fixed, and only S_EE(t) = a C(N,t) + 2 Σ_{d∈D_E} K_t(d)
  depends on the unknown set D_E of even distances inside E (|D_E| = C(a,2)). PSD is then an
  interval condition on S_EE(t), linear in x_d = [d ∈ D_E].
  - **The fractional system is feasible for every m = k², k² + 2 (k ≥ 2)** [own argument,
    unreviewed; symbolic endpoint check `uniform_proof.py` → ALL OK; exact rational check of every t
    for k ≤ 14, `uniform.py`]. Witness: the uniform point x_d = λ := C(a,2)/⌊N/2⌋ for every even
    d; the even distances not in D_E are those inside O, so they carry μ := C(b,2)/⌊N/2⌋ = 1 − λ.
    Proof sketch (the cases below are exactly those `uniform_proof.py` checks). Normalise
    s_XY = S_XY(t)/C(N,t) and put α = (N+1)/(t+1)·[t even], β = (N+1)/(N+1−t)·[N − t even] (the
    normalised |Σ_{0≤k≤N} K_t(k)| and |Σ_{0≤k≤N} (−1)^k K_t(k)|). Then the normalised sum of K_t(d)
    over even 2 ≤ d ≤ N is (α + β)/2 − 1 =: y/2, so s_EE = a + λy, s_OO = b + μy and
    s_EO² = (α − β)²/4. PSD ⇔ s_EE ≥ 0, s_OO ≥ 0 and Φ := s_EE s_OO − s_EO² ≥ 0.
    - m = k² (N = 2ab is even; a = k(k+1)/2, b = k(k−1)/2).
      (a) t odd: N − t is odd too, so α = β = 0, y = −2, s_EO = 0, and PSD ⇔ a ≥ 2λ and b ≥ 2μ
      (script: "k^2: a − 2 lam", "k^2: b − 2 mu").
      (b) t even, 2 ≤ t ≤ N − 2: 1/α + 1/β = (N+2)/(N+1) gives αβ = (N+1)(y+2)/(N+2), so
      s_EO² = (y+2)²/4 − (N+1)(y+2)/(N+2) and Φ = N/2 + 1 − (y+2)/(N+2) + (m−2)y/2 − (m−1)y²/(2N),
      concave in y (the identity with the determinant was checked with sympy; it is not in the
      script). y is symmetric under t ↔ N − t, largest at t = 2, Y = (N+1)/3 + (N+1)/(N−1) − 2, and
      smallest at t = N/2, 2N/(N+2) > 0. The script checks Y ≥ 0, Φ(0) > 0 and Φ(Y) > 0; the
      interval [0, Y] contains the range of y, so Φ > 0 on it. Since y > 0 here, s_EE, s_OO > 0.
      (c) t = 0, N: y = N and Φ(N) = 0 (rank one; checked with sympy, not in the script).
    - m = k² + 2 (N is odd; a = (m+k)/2, b = (m−k)/2, ab = (N+1)/2). Exactly one of t, N − t is
      even, so exactly one of α, β is nonzero; it is w = (N+1)/(j+1) with j ∈ {t, N − t} the even
      one. Reparametrise by y = w − 2: then s_EO² = (y+2)²/4 and Φ2 = (a + λy)(b + μy) − (y+2)²/4.
      For 1 ≤ t ≤ N − 1, j runs over the even numbers in [2, N − 1], so
      y ∈ [y_lo, y_hi] = [(N+1)/N − 2, (N+1)/3 − 2]. The script checks that the y² coefficient of Φ2
      is negative (concave) and Φ2(y_lo), Φ2(y_hi) > 0. Diagonal: y > −2 and λ, μ ≥ 0, so
      s_EE > a − 2λ > 0 and s_OO > b − 2μ > 0 (script: "k^2+2: a − 2 lam", "k^2+2: b − 2 mu").
      t = 0, N: j = 0, y = N − 1, Φ2(N − 1) = 0 (script; rank one).
    Each positivity check is a rational function of k whose numerator and denominator, written in
    j = k − 2, have single-signed coefficients, so it holds for every real k ≥ 2.
  - The 0/1 system (a genuine candidate D_E) is feasible for m = 6, 9, 11, 16, 18 [numerical:
    HiGHS MILP in `delsarte.py`, each solution re-checked in exact integer arithmetic over all t;
    `delsarte_out.txt` (9, 11, 16, 18), `delsarte_out_extra.txt` (6)]. For m = 25, 27 only the LP
    was run (`delsarte_out_extra.txt`: feasible); that "feasible" is floating point, with the
    interval ends widened slightly on the safe side (integer square root ± 1, then 1e-9), so it is
    not an exact certificate (the exact statement for all k is the symbolic proof
    above). For the 79 known perfect sets (m = 6, 9, 11) the true D_E satisfies all
    constraints (`check_actual.py`, 0 violations; a test of the code, not of the theory).
- **Verdict:** the Delsarte inequalities, their mod-8 / mod-4 congruences and the fractional
  parity-split two-class system give no second obstruction for m = k², k² + 2 [own argument,
  unreviewed]; the 0/1 two-class system gives none for m = 6, 9, 11, 16, 18 [numerical]. Other
  count-based constraints (finer splits with integrality, integer representability of the S_t
  beyond mod 8) are untested. Beyond these, the natural next candidates for a second obstruction
  are the cut / ℓ1 structure (hypermetric inequalities on the actual distance matrix) and
  constraints on triples (three-point SDP, Schrijver-type).

**2. The nested lift k² → k² + 2 is impossible** [own argument, elementary, unreviewed]. Let Q be
perfect with m + 2 points, N′ = C(m+2, 2), and u, ū its pair at distance N′ (antipodal, since it
uses every coordinate). If the other m points had pairwise distances exactly 1..C(m,2) = N, then
the 2m distances from u, ū to them would be exactly N + 1, …, N′ − 1; but d(u,z) + d(ū,z) = N′ for
each z, so N + 1 ≤ N′ − N − 1, i.e. N′ ≥ 2N + 2, which fails for m ≥ 5. So no perfect (k² + 2)-set
contains a perfect k²-set (k ≥ 3) on the points off its diametral pair; in the known 11-sets the
36 distances among those 9 points are spread over 1..54 (`structure_out.txt`).

**3. Structure of the known sets: ℓ1 dimension** [numerical: `chains.py`, `chains_out.txt`]. A
perfect set lies in (Z^r, ℓ1) with total coordinate range N iff its cuts (normalised by the
diametral pair) split into r chains; the least r is the width of the cut poset. m = 6: r = 2 (26 of
51 sets), 3 (24), 4 (1). m = 9 (the 24 seven-cut sets): 4 (10), 5 (14). m = 11 (4 sets): 5, 5, 6, 7.
The weights of the seven-cut 9-sets (16, 8, 5, 3, 2, 1, 1 and two variants) and the many weight-1
cuts of the 11-sets (12–17 cuts) show no common pattern that would lift k → k + 1.

**4. Test of a conjectured family: perfect ℓ1-rulers in the plane.** [conjecture, tested only at
m = 9, 11]: for every m ∈ {k², k² + 2} there are m points in a box [0, X] × [0, Y] ⊂ Z², X + Y = N,
with ℓ1 distances exactly 1..N (by thermometer coding, a perfect set in {0,1}^N). This is the
two-dimensional analogue of a perfect Golomb ruler (dimension 1, which stops at m = 4).
- m = 6: many (26 of the 51 sets have width 2; `planar.py 6 2` finds one for every 2 ≤ X ≤ 7).
- **m = 9: a planar perfect set exists** [numerical: CP-SAT, log `planar_m9_r2.txt`; checked by
  `verify_bits.py` on `planar_m9_bits.txt` → perfect]: box (10, 26),
  points (0,0), (10,26), (4,0), (10,0), (0,14), (8,15), (3,26), (8,26), (10,25). It has 8 distinct
  cuts, so it is not one of the 24 seven-cut 9-sets in the repo (a new perfect 9-set for the repo;
  m = 9 was never enumerated beyond 7 cuts). Eight of its nine points lie on the boundary of the box.
  Provenance of the log: the exact command line is not recorded. The run was meant to be
  `planar.py 9 2 60 16` (60 s CP-SAT `max_time_in_seconds` per box, 16 workers; the time printed
  is the solver's `WallTime()` for that box), but nine of the logged UNKNOWN boxes report 61–120 s,
  above that limit, while the m = 11 runs stay within 1 s of theirs. We cannot tell from the log
  whether the limit was overrun (for example by oversubscribed threads, the m = 11 runs being
  concurrent) or a different limit was used. The run was not stopped at the first success: the log
  continues past the box (10, 26) and ends at (15, 21), before X = 16, 17, 18, so it was stopped
  by hand there. None of this affects the set, which stands on `verify_bits.py`.
- m = 11: **undecided** [numerical: CP-SAT, `planar.py 11 2 150 4` in four chunks of X,
  `planar_m11_r2_{1,8,15,22}.txt`]: boxes X = 1, 2, 3 (X ≤ Y) are infeasible (no planar perfect
  11-set with min(X, Y) ≤ 3); every box 4 ≤ X ≤ 27 timed out (150 s, 4 workers, UNKNOWN). With the
  ansatz "at most 2 of the 9 middle points off the box boundary" (`planar.py 11 2 60 4 lo hi 2`,
  `planar_m11_r2_bd2_*.txt`): X = 1, 3, 4 infeasible, the rest UNKNOWN at 60 s. A second planar
  9-set with a single interior point exists (`planar.py 9 2 30 4 10 10 1`: (0,0), (10,26), (0,1),
  (2,0), (7,0), (2,11), (10,12), (0,26), (6,26); not saved as a certificate).
- Status of the conjecture: survives m = 6, 9; m = 11 open. If planar sets exist for m = 11 and 16,
  their boundary structure (8 of 9 points on the box boundary at m = 9) is the place to look for a
  parametrised family; if they stop, a dimension-2 analogue of the Golomb-ruler argument would be a
  first "structural" obstruction (for a restricted class).

**Remaining gap (DD4, unchanged in substance).** No construction for infinitely many m and no
obstruction beyond parity. Precisely: (a) obstruction side: an argument that uses the ℓ1 (cut)
structure or triples, or a count-based constraint not yet tested (part 1 shows that the
Delsarte inequalities, their mod-8 / mod-4 congruences and the fractional parity-split system are
always consistent for m = k², k² + 2, and the 0/1 parity-split system for m = 6, 9, 11, 16, 18); (b) construction side: a
family with a free parameter; the planar family (part 4) is the best candidate found and needs
either an m = 11 or m = 16 planar example with visible structure, or a proof that planar perfect
sets stop (as Golomb rulers do in dimension 1).

**Approaches that failed** (with reason): Delsarte LP, one class and two classes (one class
and fractional two-class feasible for every admissible m, 0/1 two-class for m = 6, 9, 11, 16, 18, part 1); mod-8 / mod-4 congruences of the MacWilliams sums (automatic,
part 1); nested lift k² → k² + 2 with a diametral pair (impossible for m ≥ 5, part 2); pattern in
the cut weights of the known sets (none found, part 3).

Yield: partial. Obtained here (own derivations; no literature search was made, and the closed
form is likely a known consequence of the Krawtchouk generating function): the closed form of the
MacWilliams sums and a proof [own argument, unreviewed] that the Delsarte inequalities, their
mod-8 / mod-4 congruences and the fractional two-class system never obstruct beyond parity for
m = k², k² + 2 (the 0/1 two-class system only checked for m = 6, 9, 11, 16, 18 [numerical]); the
nested-lift impossibility; a perfect 9-set in (Z², ℓ1) that is new for the repo (8 cuts). No construction for infinitely many m and no new
obstruction. For the Stop rule in Significance: the unit was on the general question, and its new
ideas are a negative result about a whole class of obstructions and a candidate family; whether that
counts as "a new idea beyond searching one more m" is for the reviewer to judge.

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
   the implicit facts. The step is now labelled reviewed 2026-11-29 (ARGUMENT Step 3, FINDINGS
   step 3, notes "Citation check").
4. *"has q elements" (DD3 Step 3)*: the quote gives only ≥ q. **Recorded here**: exactly q, since
   for each s ∈ F_q, θ + s ≠ 0 and θ^i = θ + s has a unique solution i ∈ [0, q² − 1); in any
   case Step 2 needs only ≥ q (delete points).
5. *Step 4, m = 2 and the BHP range (DD3)*: the least prime ≥ 2 is 2, where M = 3 is odd; and
   x = m + 2m^0.525 needs x − x^0.525 ≥ m and x > x_0. **Rebutted as non-blocking**: FINDINGS
   Claim 4 already says m ≥ 3; (m + 2m^0.525)^0.525 = (1 + o(1)) m^0.525 < 2m^0.525 for large m;
   finitely many m go into the O-constant.
6. *"excess over C(m,2) is only (m−1)/2"*: an upper bound, not a value. **Fixed** in
   `ARGUMENT.txt`: "N(m) − C(m,2) is at most (m−1)/2".
7. *Ruzsa remark N(p−1) ≤ C(p,2) unlabelled*: it rests on a Ruzsa statement not quoted from a
   source. **Not a DD3 dependency** (Step 4 uses only Bose with prime q); the general remark is
   supported only by the certificates p = 5..31 [numerical]. **Fixed** (after PR #210 landed):
   `ARGUMENT.txt` now labels the remark "[conditional on an unquoted Ruzsa statement; numerical
   for p = 5..31, certs_algebraic.txt]" and says Step 4 does not use it.
8. *arXiv:2510.10869 not named; search scope not shown*: **Rebutted**: a packet artefact. In the
   repo, FINDINGS names it as Brukhim–Bruner–Raz and the scope of the #207 search is in these notes.
9. *Rainbow restatement (both reviewers)*: it used an unstated padding step and did not say where
   the counting bound comes from. **Fixed** in `ARGUMENT.txt`: padding with zero coordinates, the
   inversion to √(2n) − O(n^0.2625), and C(m,2) ≤ n for the upper bound. "Step 1 is standard"
   (C_{2k} an isometric subgraph of Q_k) is a standard fact proved in full in Step 1.

Labels: DD1 (lower bound) and DD3 → [own argument, reviewed 2026-11-29] in LEDGER.md, these notes
(Statement, Results of the pass), FINDINGS Claims 1, 2, 4 and `ARGUMENT.txt`. Not changed: the
pass-1 journal entry (historical). The Bose and Ruzsa M/2 steps (findings 2, 3) are labelled
reviewed 2026-11-29 too.

### PR #224, reviewer-loop on d97acc5 (answered 2026-11-30)

1. Ruzsa remark unlabelled under a "reviewed" header (BLOCKER): **fixed**, labelled
   [conditional on an unquoted Ruzsa statement; numerical for p = 5..31] and marked as unused by Step 4.
2. Inner "unreviewed" tags on the Bose and Ruzsa M/2 steps after #210 landed: **fixed**, relabelled
   reviewed 2026-11-29 (ARGUMENT, FINDINGS, notes); stale "left to PR #210" wording removed.
3. Notes "sum-Sidon and difference-Sidon agree": **fixed**, the reduction is restated with a
   pointer to ARGUMENT "Sum form".
4. Finding 9 out of the list: **fixed**, moved into the numbered list and wrapped.
5. "m points": **fixed**, "m distinct points" in the definitions (notes, FINDINGS).

### Page review 2026-11-30 (#209)

/review of `docs/distinct-distance-cube/index.html`: two fresh subagents (mathematics; claims,
labels and Lean statements) saw only the page, the Literature section and the two Lean files.
Both confirmed the L values, splits, certificates, bit strings, quotations and Theorem 3 steps.

1. (Math) Theorem 3 remark "above L(m) in general" shown only when L(m) = C(m,2): **fixed**,
   now "cannot reach L(m) when L(m) = C(m,2) (for example m = 2, 3, 4, 6, 9)".
2. (Claims) Header and Provenance say the page was reviewed before a record existed: **fixed**,
   this entry is the record; the sentence is true once it lands with the page.
3. (Claims) "Perfect sets" open item: known list and k² / k² + 2 step unlabelled: **fixed**, Lean
   label (certificates plus counting, `perfect_m9n36`) and "Own argument unreviewed" added.
4. (Claims) "Preprint" label not in the legend: **fixed**, now "Paper [BBR25, Theorem 5] (arXiv preprint)".
5. (Claims) Gallian's graceful survey missing from "Not checked": **fixed**, added.
6. (Claims) Novelty dated only 30 November: **fixed**, "29–30 November 2026".
7. (Claims) Split (3, 6) attributed to Theorem 1's statement: **fixed**, "as the counting in
   Theorem 1, Step 2 forces".
8. (Claims) Provenance of the m = 6, 7 sets unstated: **fixed**, Step 4 names the exact
   cut-model CP-SAT search (`nmin.py`).

All wording; no mathematics or claim strengthened, so no re-review was needed. 8 fixed, 0 rebutted.

Late reports from two earlier reviewers (an interrupted first run of the same review): every
point they raised is either one of the 8 findings above or fixed here:
- Meta description stated N(m) = L(m) and the O(m^1.525) bound without qualifiers: fixed ("combined
  on paper"; "by our own argument (not in Lean)").
- "(√2 − o(1))√n" for the largest rainbow set reads as a one-sided bound in the wrong direction (Step 5
  gives √(2n) + 1/2 + o(1) above): fixed to (√2 + o(1))√n (Theorem 3 statement and Novelty).
- Implied constants come from BHP's uncomputed x₀ and the page did not say so: fixed (error-term item
  under "What remains open").
- Site index linked only DistinctDistanceParity.lean: fixed (added a link to DistinctDistanceCube.lean).

### Review of the m = 11 additions (2026-11-30, #235)

/review of what commit 2de169e9 changed (page, site index, `good_m11n55`, `perfect_m11n55`): two
fresh subagents (mathematics; claims, labels and Lean statements) saw only the page, the Literature
section and the two Lean files. Both independently recomputed the certificate (bitmasks < 2^55,
distances exactly 1..55, weights 0, 55, 14, 48, 32, 34, 44, 40, 47, 3, 9, bit strings on the page
match the Lean bitmasks and set 1 of the certificate file; the other three sets are also perfect),
confirmed that the two Lean statements say what the page claims, that N(11) ≥ C(11,2) is valid
(distinct distances in 1..n) and that L(11) = 55 follows from `ParityOK` (which contains
C(m,2) ≤ n); L(12) = 68, L(13) = 79, L(16) = 120, L(18) = 153 recomputed. Nothing blocking.

1. (Both) Step 4 of Theorem 2 called (7, 4) "the only" split the counting allows at n = 55, but
   (4, 7) passes too: **fixed**, "up to order (the counting conditions are symmetric in a and b),
   it is the only split". The same "forced" wording for m = 9 (Steps 3, 5, and the table's (3, 6)
   for a 6-even/3-odd set) predates this commit and is read the same way, as an unordered split;
   left as is (out of scope).
2. (Both) Theorem 1's table stopped at m = 10 while the page claims N = L for m ≤ 11: **fixed**,
   m = 11 column added (C = 55, L = 55, split (4, 7)) marked as not in `L_values`, own argument,
   pointing to Theorem 2, Step 1.
3. (Math) "L(12) = 68 and L(13) = 79" under What remains open had no label: **fixed**, labelled
   Numerical, exact, from the definition of L, not in Lean (recomputed again 2026-11-30).
4. (Claims) Meta description read as if the Lean-checked set alone gave N(11) = 55 = L(11):
   **fixed**, now "gives N(11) ≤ 55; with the trivial bound N(11) ≥ C(11,2) = 55 (on paper),
   N(11) = 55 = L(11)".

All wording; no theorem statement or proof step changed, so no Lean re-check or re-review. 4 fixed,
0 rebutted. The m = 11 additions are marked reviewed 2026-11-30 (page header, Theorem 2 labels,
Provenance; notes entry 2; FINDINGS; LEDGER DD1).

### PR #245, reviewer-loop on 88b2728 (answered 2026-11-30)

1. "Nobody outside this project has asked for N(m)" overclaimed novelty: **fixed**, now "We found
   no one outside this project asking for N(m) in the works searched (Literature)", and BBR25
   "pose no open question about its constant". Same in the body of #170.
2. "The asymptotics are already settled (DD3)" stronger than the evidence: **fixed**, now "The
   leading asymptotics N(m) ~ m²/2 are known (DD3, [own argument, reviewed 2026-11-29])".
3. Perfect Golomb rulers stopping at m = 4 had no label: **fixed**, labelled [standard] with a
   reference (Bloom–Golomb 1977), marked as not re-read here.
4. Candidates m = 16, 18 lean on an unreviewed condition: **fixed**, "[own argument, unreviewed]"
   repeated there.

### PR #273, reviewer-loop on 9cb8a0c (answered 2026-12-02)

1. BLOCKER, "distance counts give no second obstruction" overclaimed (the 0/1 system and other
   count-based constraints were not covered for all k): **fixed**. The part 1 heading (now
   labelled), the Verdict, the Remaining gap, "Approaches that failed", Yield, this Log, the LEDGER
   DD4 row and the "Don't repeat" entry now say: the Delsarte inequalities, their mod-8 / mod-4
   congruences and the fractional parity-split system give no second obstruction for
   m = k², k² + 2 [own argument, unreviewed]; the 0/1 system only for m = 6, 9, 11, 16, 18
   [numerical]; finer splits with integrality and integer representability of S_t are untested.
2. BLOCKER, "New: the closed form" without a search: **fixed**. "New" dropped; the closed form is
   called our own derivation, likely a known consequence of the Krawtchouk generating function, no
   search made; the 9-set is "new for the repo".
3. FIX, general-k proof sketch incomplete: **fixed**. The sketch now spells out, matching
   `uniform_proof.py`: N even and t odd (α = β = 0, y = −2, PSD ⇔ a ≥ 2λ, b ≥ 2μ); the diagonal
   conditions s_EE, s_OO ≥ 0; the N-odd reparametrisation (y = w − 2, w the one nonzero of α, β);
   and the interval actually checked for m = k² ([0, Y], which contains the true range
   [2N/(N+2), Y]). Two steps not in the script (the determinant identity for N even and Φ(N) = 0)
   were checked with sympy and are marked so.
4. FIX, Kummer sketch missed m = k² odd, t even: **fixed**. The step now states the lemma
   (4 | N, s odd ⇒ 4 | C(N, s)) and applies it with s = t (t odd) and s = t + 1 (t even, via
   C(N+1, t+1) − C(N, t) = C(N, t+1)); the m = k² + 2 case is written out the same way. Checked
   numerically for every t, k = 3, 5, 7, 9.
5. MINOR, `planar_m9_r2.txt` times exceed the stated 60 s limit: **fixed** (provenance stated
   honestly). The limit is CP-SAT's per-box `max_time_in_seconds` and the printed time is the
   solver's wall time; nine boxes report 61–120 s and the exact command line is not recorded, so
   the notes now say so, drop the command from the label, and correct "stopped after the first
   success" (the log runs on to (15, 21)).
6. MINOR, m = 6, 25, 27 cited but not in `delsarte_out.txt`: **fixed**. `python delsarte.py 6 25 27`
   re-run, output saved as `dd4/delsarte_out_extra.txt` (part 1 OK for all three; LP feasible for
   all three; MILP feasible for m = 6 with exact re-check True) and listed in the dd4 README; the
   notes and README say the LP-only "feasible" for 25, 27 is floating point with slightly widened
   bounds, not exact.

### PR #273, reviewer-loop on 720f018 (answered 2026-12-02)

1. BLOCKER, PR title still unscoped: **fixed** (PR retitled to name the Delsarte, congruence and
   parity-split constraints and m = k², k² + 2).
2. MINOR, Kummer sketch terse for m even: **fixed**. The m even case is written out with the mod-2
   lemma (2 | N, s odd ⇒ 2 | C(N, s)), as for the odd cases.
3. MINOR, "m ≤ 18": **fixed**. LEDGER and notes now list m = 6, 9, 11, 16, 18 explicitly.

## Log

- 2026-11-29: /review of DD1 (lower bound) and DD3 (#206); no blocker; findings 1, 2, 6 fixed,
  3, 4 recorded, 5, 8 rebutted, 7 deferred to PR #210; DD1 and DD3 labelled reviewed 2026-11-29.
- 2026-11-29: parity bound N(m) ≥ L(m) for all m formalized (issue #208): `L_le_of_distinct` in
  `halfline_lt/Proofs/DistinctDistanceParity.lean`, with `L` defined as the least n satisfying
  `ParityOK m n`; audit CLEAN, standard axioms only.
- 2026-11-30: answered reviewer-loop on PR #224 (5 findings fixed; labels updated after #210 landed).
- 2026-11-30: the values L = 1, 3, 6, 11, 15, 22, 29, 36, 47 (m = 2..10) proved in Lean
  (`L_values`, kernel `decide`), answering the reviewer-loop on PR #219.
- 2026-11-30: Golomb-ruler certificates for m = 2..5 (n = 1, 3, 6, 11) added to
  `DistinctDistanceCube.lean` (`good_m2n1` … `good_m5n11`, `decide`), answering the reviewer-loop
  on PR #219 (e80b37e). Both halves of DD1 are now in Lean for every m = 2..10; they use different
  encodings (`List Bool` certificates, `Fin m → Fin n → Bool` for the bound), and the equality
  N(m) = L(m) is assembled on paper from them.
- 2026-11-30: proof page `docs/distinct-distance-cube/index.html` (#209) reviewed by /review;
  12 findings, all wording, all fixed (Review, "Page review 2026-11-30").
- 2026-11-30: the perfect 11-point set of the explorer's pass 2 (commit 906c1feb) brought to main
  (#235): `m11n55`, `good_m11n55`, `perfect_m11n55` in `DistinctDistanceCube.lean`; N(11) = 55, so
  N = L for m ≤ 11 and perfect sets for m = 2, 3, 4, 6, 9, 11 (entry 2); LEDGER DD1, DD2, DD4 and
  the page updated; novelty re-checked.
- 2026-11-30: the m = 11 additions (#235) reviewed by /review; 4 findings, all wording, 4 fixed,
  0 rebutted (Review, "Review of the m = 11 additions"); m = 11 marked reviewed on the page.
- 2026-11-30: significance fields written (#239, part of #165): Statement, "Significance", and the
  body of #170.
- 2026-11-30: answered reviewer-loop on PR #245 (4 findings, all wording, all fixed).
- 2026-11-30: correction #236: the page's m = 9 split (Theorem 1 table, Theorem 2 Steps 3 and 5)
  and the notes' m = 11 split now say "up to order" (at n = 36, ab = 18 forces {3, 6}; at n = 55,
  ab = 28 forces {4, 7}). Wording only; no claim changed.
- 2026-12-02: attack on DD4 (#170; journal "Attack on DD4"): the MacWilliams sums of a perfect
  set in closed form; Delsarte, congruence and fractional two-class (parity-split) conditions
  hold for every m = k², k² + 2, so no second obstruction from these (0/1 two-class system checked
  for m = 6, 9, 11, 16, 18 only); nested lift k² → k² + 2
  impossible for m ≥ 5; a perfect 9-set in (Z², ℓ1) found; planar m = 11 undecided (min side ≤ 3 excluded, rest timed out). LEDGER DD4 row and
  "Approaches that failed" updated. All new claims [own argument, unreviewed] or [numerical].
- 2026-12-02: answered reviewer-loop on PR #273 (6 findings, all fixed; Review, "PR #273"): the
  "no second obstruction" claim scoped to the Delsarte, congruence and fractional parity-split
  conditions (0/1 system numerical, m = 6, 9, 11, 16, 18); "New" dropped from the closed form;
  general-k and Kummer sketches completed; planar m = 9 log provenance stated; `delsarte.py 6 25 27`
  output saved. No label strengthened.
- 2026-12-02: answered reviewer-loop on PR #273 (720f018, 3 findings, all fixed): title scoped,
  m even congruence step written out, "m ≤ 18" replaced by the explicit list. No label changed.
