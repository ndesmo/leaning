# NOTES: the football pool problem K₃(6,1)

Moonshot issue #197 (P20 in PROBLEMS.md). Slug `football-pool`.

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical: …],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

## Statement

K₃(n,1) is the least size of a code C ⊆ {0,1,2}ⁿ with covering radius 1: every word is within
Hamming distance 1 of a codeword. Determine K₃(6,1). Known: 71 ≤ K₃(6,1) ≤ 73. A radius-1 ball has
13 words and there are 729 words, so the sphere bound is 57; a 72-word code has total excess
13·72 − 729 = 207.

**Why it matters:** K₃(6,1) is the smallest open entry of the ternary radius-1 covering table
(Kéri's tables; the Cohen–Honkala–Litsyn–Lobstein monograph). The gap 71–73 has stood since 2007,
and the 2007 lower bound is a grid computation its authors say is "not a 'proof' in the
mathematical sense". A certified answer would settle a 1948 problem at its first open length.

**Significant result:** K₃(6,1) ≥ 72 with an independently checkable certificate, or a 72-word
code. Reproducing 71 with a checkable certificate is a partial win (it would make the 2007 bound a
proof). Bounds below 71 by any method, and more small cases, do not count.

**Stop when:** three passes in a row find no lower-bound route that beats 65 at a cost far below
Linderoth–Margot–Thain's (10²–10³ CPU-years for 72), and the prescribed-automorphism search for a
72-code has been run to optimality on all subgroups of order ≤ 12 without success.

## Partial wins (from #197)

1. K₃(6,1) ≥ 72 with a checkable proof (LRAT, or an exact ILP certificate).
2. A 72-word code (checkable on sight).
3. The exact value.

## Literature (checked 2026-12-03; quotes from a fetch subagent)

- [paper: Linderoth–Margot–Thain, INFORMS J. Comput. 21(3) (2009) 445–457, abstract] "we are
  able to improve the lower bound on the size of the optimal code from 65 to 71". Read in full in
  the 2007 technical report (jlinderoth.github.io/papers/Linderoth-Margot-Thain-07-TR-2.pdf):
  - Method: the Östergård–Blass covering systems on the 3- and 9-part splits of W(6,3) by one or
    two coordinates (11y₀ + y₁ + y₂ ≥ 243; 9y₀₀ + (four rook neighbours) ≥ 81), then one
    729-variable IP per feasible y-sequence, with y₁₁, y₁₂, y₂₁, y₂₂ aggregated.
  - Key lemma (computer-proved, IP with eᵀx ≤ 72): "any covering code of W(6,3) contains at least
    22 words that begin with 0" (p = 18..21 infeasible; p = 21 cost 5.6 CPU-years). By symmetry
    every slice {x_i = a} of a code of size ≤ 72 has ≥ 22 words.
  - Table 2: ruling out M = 71 needs 24,023 sequences, 264 aggregated IPs. Over 140 CPU-years were
    used for M = 69, 70. The companion TR-1 ("Tera-Gridiron") says they were "roughly 50% through"
    the computation for ≥ 72 in 2007; no completion was published.
  - LP relaxation 56.08; isomorphism pruning alone reaches 61; they think 73 likely optimal.
- [preprint: Gijswijt–Polak, arXiv:2504.01932 v2, Table 7] SDP bound at (3,6,1) is 60.8568.
- [preprint: Florath, arXiv:2606.09600] Lean certificates; at (3,6,1) only K₃(6,1) ≤ 73.
- [paper: Östergård–Weakley, Beiträge Alg. Geom. 43 (2002)] 17 inequivalent optimal (5,27) codes;
  (Kolev) each has a coordinate splitting it into three (4,9) Hamming codes.
- Not read: Östergård–Wassermann JCTA 99 (2002) (≥ 65); Margot et al. 2003 (≥ 67); Kéri–Östergård
  2007; Marenco–Rey, "An initial polyhedral study of the football pool problem", Discrete Optim.
  60 (2026) 100946 (paywalled; should be read for valid inequalities).
- Openness: no improvement found 2012–2026 (web, arXiv, GitHub); Kéri's tables (updated 2011)
  still list ≥ 71. Not crowded: the only hit since 2026-09-01 is our own issue.

## Exploration journal

### 2026-12-03: pass 1, entry 1 (claim, literature, three strategies)

**Imagined angles** (subagent, ten). Taken: prescribed automorphism groups + hole landscape
(computational), two-coordinate tetracode rigidity (lateral), automated discharging / local LP
(radical). Not taken, for later passes:
- rainbow-domination reformulation (K₃(6,1) = γ(H(5,3) □ K₃)); likely the one-coordinate split
  in other words;
- Terwilliger-algebra SDP for covering: dead before starting, Gijswijt–Polak already give 60.86;
- the a_i = 18 sub-case by SAT/LRAT (now subsumed by LMT's ≥ 22 lemma: see next ideas);
- coset / matrix-method codes C = L + T (likely covered by Östergård's matrix method);
- structure of many inequivalent 73-codes (slice profiles, near-redundant words, repair ILPs);
- polynomial / GF(3) rank bounds (expected weak).

**1. Computational: 72-code search** (`search/football-pool/upper/`, Sonnet subagent).
- SA finds a 73-code in seconds (`code73.txt`, checked by the standalone `verify.py`).
- Prescribed automorphisms: 185 groups (one cyclic group per sampled conjugacy class of order
  ≤ 12, plus 5 abelian two-generator groups), orbit CP-SAT at 15 s each. Best G-invariant code
  77; 16 groups solved to optimality, all > 72. Most groups of order 2–6 timed out with bounds
  57–60, so they are **not** excluded [numerical, uncertified].
- Hole landscape: 60 SA restarts at 72 words: the minimum is 2 uncovered words (54 of 60
  restarts), never 1; LNS (keep 58, re-solve 14) also stalls at 2. `best72_2holes.txt` is a
  72-set with 2 holes [numerical].

**2. Lateral: two-coordinate (3×3 rook grid) split** (`search/football-pool/twocoord/`).
Dead. u₄(m) = max(0, 81 − 9m) exactly (tetracode is perfect), so block constraints add nothing;
every aggregate model on the grid has an explicit witness at M = 60 (`verify_ceiling.py`,
`kvec60.txt`), so none can prove more than 60. The nonlinearity is all in the 5-dimensional
slices, i.e. the existing one-coordinate method. Lemmas 1–4 in `ARGUMENT.md` [own argument,
unreviewed]. Note: the imagining subagent's claim that a_i = 18 forces a (5,18,3) code is wrong
for M = 72 (it needs only ball overlap ≤ 9).

**3. Radical: excess counting as a local-configuration LP** (`search/football-pool/local/`).
Dead. Delsarte + radius-1 local types stays at 57 (a fractional perfect code satisfies all of
it); subcube aggregation ILPs reach 59 at n = 6 and 25 at n = 5 (true 27), because they count
neighbouring codewords without placing them on the uncovered words.

**Dead ends** (do not repeat without a new ingredient):
- relaxations without positions (Delsarte, local-type LPs, aggregated block-size ILPs, SDP):
  all ≤ 61; the gap 61 → 71 is positional.
- two-coordinate grid models: capped at 60 by an explicit witness.

**Next ideas, ranked:**
1. **Test whether modern SAT beats 2007 IP on LMT's slice lemma.** Encode "covering code with
   ≤ 72 words and exactly p words beginning with 0" for p = 18 (their cheapest case) in CNF with
   symmetry breaking (fix the 0-slice up to the stabiliser; Kolev/Östergård–Weakley structure) and
   run CaDiCaL with LRAT. If p = 18..21 fall in hours, the whole LMT route may be in reach with a
   certificate; if not, record the scaling. New ingredient: CDCL + LRAT instead of IP.
2. **Finish the prescribed-group search** as feasibility (SAT: G-invariant, size ≤ 72) rather than
   optimisation, for every class of order 2–6, to optimality.
3. **Rigidity of the 2-hole 72-sets.** Classify the SA 2-hole sets up to equivalence: distance
   between the holes, slice profiles, local structure. A uniform pattern suggests a lemma ("every
   72-set misses ≥ 2 words") or where a 72-code would have to differ.
4. Read Marenco–Rey 2026 for facet inequalities; try them as cuts in the per-sequence IPs.
5. A positional local model (types of (internal code, uncovered set) on k-subcubes with overlap
   consistency) — the only local variant not yet killed; expected to need large type spaces.

Yield: no
