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

### 2026-12-03: pass 2, entry 2 (hole-transfer slices, anatomy of near-misses)

**Imagined angles** (subagent, ten). Taken: (1) three linked slices with an order-3 "hole transfer"
symmetry, with (8) lifting the optimal (5,27) codes; (4) the geometry of the 2-hole 72-sets, widened
into an anatomy of the near-optimal landscape. Planned but not run: (2) SAT with DRAT/LRAT proofs via
PySAT's CaDiCaL 1.9.5 on LMT's slice lemma at p = 18. The subagent launch was refused by the session's
permission classifier, so ranked idea 1 of pass 1 is still untested. Not taken, for later passes:
(3) unions of cosets of 2-dimensional ternary codes (81-coset quotients, exact in seconds; expected a
clean small negative); (5) Wang–Landau / population-annealing estimate of the number of 0-hole 72-sets;
(6) exact-IP (VIPR) certificates for LMT's per-sequence IPs, after timing one with a modern solver;
(7) unions of cosets of a 1-dimensional code (60 s check: best 78, unresolved); (9) mixed binary–ternary
projection (expected far below 71); (10) port the Kamps–van Lint proof of K₃(5,1) = 27 (expected to hit
the positional wall of FP2).

**1. Lateral: three linked 5-dimensional slices** (`search/football-pool/slices/`). C = ∪ₐ {a}×Aₐ
covers iff each slice's internal holes are codewords of the other two slices.
- Slices of good codes are not near-optimal 5-dimensional codes: in 73-codes a slice has 22–41
  internal holes and needs 11–15 extra words to cover F₃⁵ alone. Each codeword of a (5,27) code has
  7–8 private words, so "optimal (5,27) code minus deletions" never removed a word (3024 random
  isometry triples, all 81) [numerical]. Dead.
- Symmetric codes A_a = σᵃA₀ with σ³ = 1: the 9 classes T0–T5, P0–P2 (complete list). T0, T1 are
  infeasible below 81 because σu ∈ B(u) [own argument, unreviewed]. Best: class P0 (coordinate 3-cycle,
  no shifts), 3 holes in slice 0 at |A₀| = 24 (9 in the code), a 75-code at |A₀| = 25 (checked by two
  checkers). CP-SAT at |A₀| = 24 was UNKNOWN for every class in 240 s: nothing excluded.

**2. Retrospective/radical: anatomy of the near-optimal landscape** (`search/football-pool/anatomy/`).
All [numerical, uncertified]: SA samples, classes by an invariant (inequivalence is rigorous, equality
is assumed).
- 2-hole 72-sets (197 analysed): the holes are at distance **1 or 5, never 2, 3, 4, 6**; 8 classes,
  hole distance constant per class. Distance-1 sets are a 73-code minus a word; distance-5 sets are a
  different near-miss that needs two more words.
- 73-codes: 370 found, **14 classes**, every class seen ≥ 4 times (Chao1 14: the SA-reachable
  population looks saturated). Slice profiles 22–27; multiplicities ≤ 4; excess 220.
- **Every codeword of every 73-code found has ≥ 2 private words** (minimum exactly 2 in all 14
  classes); deleting one word and moving one other anywhere (exhaustive) leaves ≥ 2 holes. A
  dedicated anchored SA looking for a codeword with ≤ 1 private word (163 restarts) never got below 2.
- Reformulation (trivial but useful): K₃(6,1) ≤ 72 iff some 73-code has a codeword with no private
  word; a 1-hole 72-set exists iff some 73-code has a codeword with ≤ 1 private word.

**3. Computational: SAT + proofs on LMT's slice lemma.** Not run (launch refused, see above).

**Dead ends** (add to pass 1's):
- lifting optimal (5,27) codes slice by slice: their private sets (7–8 per word) are too large.
- order-3 slice symmetry with heuristics: best 75; only P0 comes close.

**What this pass says.** The near-optimal landscape SA can reach is small and rigid, and nothing in it
is closer than 2 holes. That is evidence for K₃(6,1) = 73, so the effort should go to the lower bound.
It also gives a sharper target: classify 73-codes, or prove every 72-set leaves ≥ 2 holes.

**Next ideas, ranked:**
1. **SAT + proof on the slice lemma** (pass 1 idea 1, still untested): CaDiCaL inside PySAT
   (`cadical195`), proof output on Windows, p = 18 at M = 72; calibrate on K₃(5,1) = 27 first.
2. **"≥ 2 holes" as the target lemma.** Encode "72 words, ≤ 1 uncovered word" (equivalently a 73-code
   with a codeword with ≤ 1 private word) for SAT/IP; it is a stronger, cleaner statement than ≥ 72 and
   would explain the landscape. Try it with LMT's slice profile as extra structure.
3. **Explain the distance-5 near-misses:** take the 2 classes, compute their automorphism groups
   (build nauty, or a hand-written canonical form), and use the group as a prescribed symmetry for an
   exact search at 72.
4. P0 slice symmetry as a seed: one slice free of the symmetry, or a symmetric core plus extras, with
   CP-SAT given SA hints; slice-wise LNS on 73-codes (fix two slices, re-solve the third one word smaller).
5. Imagined angle 3 (2-dim coset quotients): cheap clean negative.

Yield: yes (new lead: the hole-distance dichotomy {1, 5} and the "≥ 2 private words" rigidity of the
73-codes, which survived a dedicated search for a counterexample)

### 2026-12-03: pass 3, entry 3 (hole-rooted SAT, n = 5 calibration, Fourier divisibility)

**Imagined angles** (subagent, ten). Taken: (1) hole-rooted SAT with DRAT proofs, (4)+(9) the
anatomy rerun at n = 5 as a calibration, (5)+(6) Fourier divisibility and the signed-code lattice
relaxation. Not taken, for later passes:
- (2) cutting-planes proof logging (RoundingSat/Exact with VeriPB) where CDCL stalls on counting;
- (3) rooted cube-and-conquer: some codeword has ≥ 8 private words by averaging (at M ≤ 72), root
  it at 0, enumerate its distance-≤2 neighbourhood up to the stabiliser (order 46,080), LRAT
  per cube; certificate needs no lex-leader justification;
- (7) mod-p Chvátal–Gomory cuts (now expected useless, see 3 below);
- (8) unsat cores as human lemmas; (10) Golay-coset origin of the distance-5 near-misses.

**1. Computational: hole-rooted SAT** (`search/football-pool/holesat/`, Sonnet). Encoding
"uncovered set is exactly H", canonical hole placement only, seqcounter/totalizer/cardnetwork.
DRAT pipeline works (drat-trim built in WSL; n = 3, 4 UNSAT proofs checked). Everything that
matters timed out: n = 5 M = 26 (known UNSAT) in 600 s for CaDiCaL and CP-SAT; every n = 6
M = 72 hole instance (d = 1..6, one hole) in 900 s; even n = 6 M = 76, 80 at d = 1. CP-SAT finds
the (5,27) code in 2 s where CaDiCaL fails in 10 min. Verdict: plain CDCL (and plain CP-SAT) on
the 729-variable formulation is hopeless; a certificate needs real structure (slice lemma,
rooting, cubes). Nothing certified beyond toy cases.

**2. Lateral: the anatomy at n = 4, 5** (`search/football-pool/anatomy5/`).
- Exact canonical form, validated by rebuilding the 17 (5,27) classes with the right |Aut| list.
- **SA misses 2 of the 17 classes** (|Aut| 2592 and 72, the most triply covered) while Chao1 says
  saturated. So pass 2's "14 classes of 73-codes, saturated" is downgraded to **"at least 14
  classes among SA-reachable codes"**, and the "every 73-code codeword has ≥ 2 private words"
  evidence covers SA-reachable classes only. SA is biased against concentrated-overlap codes,
  which is exactly where a redundant codeword would live.
- Min private count in optimal codes: 9 (n = 4), 7 (n = 5); min holes of (K−1)-sets equals it, and
  at n = 4, 5 all min-hole sets are "code minus a word". The n = 6 distance-5 near-miss mechanism
  has no n = 5 analogue. n = 5 predicts little for n = 6.

**3. Radical: Fourier divisibility** (`search/football-pool/fourier/`).
- Z^729/B·Z^729 ≅ (Z/2)^204 ⊕ (Z/4)^160 ⊕ (Z/5)^76 ⊕ (Z/7)^60 ⊕ Z/13 [own argument, unreviewed;
  numerically checked]. The lattice conditions mean exactly "each hyperplane holds an integer
  number of codewords" = the signed-code relaxation Bx ≥ 1, x ∈ Z^729.
- Best proven: 59 (two-coordinate projections; M = 57 fails by 12/9, M = 58 by Parseval mod 9).
  Signed optimum = K₃(n,1) for n ≤ 4 (it proves K₃(3,1) = 5 by a mod-4 slice congruence), unknown
  for n = 5 ([23, 27]) and n = 6 ([59, 73]). No parity explanation of the hole distances.
- Dead: divisibility is not where real codes fail; non-negativity is.

**Dead ends** (add to passes 1–2): plain CDCL / CP-SAT on the full 729-variable instance, with or
without rooted holes; mod-p / lattice congruences on projections (cap 59); SA class counts as
evidence of completeness.

**Next ideas, ranked:**
1. **Rooted cube-and-conquer (angle 3)** with the LMT slice lemma: calibrate at n = 5, M = 26 first
   (must finish with LRAT in minutes, else park the SAT route). This is the only certificate route
   left with a plausible cost story.
2. **Signed relaxation at n = 5.** If its value is 27 (exact, by a structured solver), the signed
   relaxation is a genuine new positional bound to try at n = 6, where only [59, 73] is known.
3. Structure-driven generator for 73-codes (slice profiles, LMT-style) to find classes SA misses,
   and check their private counts (a codeword with 0 private words is a 72-code).
4. Cutting-planes proof logging (angle 2) on the n = 5 calibration.

Yield: no

### 2026-12-04: pass 4, entry 4 (modern MIP on LMT's slice lemma, orbital shrinking)

**Imagined angles** (subagent, ten). Taken: (1) time a modern MIP solver on LMT's slice lemma, with a
side test of the lemma by SA (7); (3) orbital-shrinking integer relaxations. Not taken, for later passes:
- (2) PB solving with VeriPB proof logging and dominance-certified symmetry breaking (RoundingSat/Exact);
- (4) unions of 8 cosets of a [6,2] code (81-element quotient set covers; expected clean negative);
- (5) an overlap-biased sampler (parallel tempering) calibrated on the 2 missed n = 5 classes;
- (6) automorphism groups of the distance-5 near-misses as prescribed symmetry; Golay-coset origin;
- (8) Wang–Landau density of states at h holes (evidence only);
- (9) Dantzig–Wolfe over pairs of slices (one-slice DW = Östergård–Blass, dead);
- (10) rainbow domination with private-neighbour LP (expected 57).

**1. Computational/retrospective: modern MIP** (`search/football-pool/mip/`, Sonnet). HiGHS 1.16.1,
default settings, 22 threads, shared CPU. Model: covering, Σx ≤ M, slice (0,0) minimal among the 3n
slices (WLOG by symmetry). [numerical, uncertified]
- n = 5, Σx ≤ 26 with the slice constraints: **Infeasible in 701 s** (23.7k nodes): the first of our
  solvers to settle K₃(5,1) ≥ 27 (CDCL, CP-SAT failed at 600 s). Without slice constraints, the plain
  optimisation had dual bound 24.05 at 1475 s.
- n = 6, p = 18 (LMT's cheapest case): no answer in 1800 s (6.7k nodes). No speedup factor measurable.
- SA with slice 0 fixed at p = 18..22 reached only 11–17 holes, far above the unconstrained 2: the
  annealer was too weak, so the side test says nothing about LMT's lemma.
- Verdict: no evidence that an off-the-shelf MIP makes LMT's route a weeks-scale computation; and no
  exact certificate path (no exact SCIP/VIPR installed; pyscipopt 6.3.0 is, untried).

**2. Radical: orbital shrinking** (`search/football-pool/orbital/`). Orbit IPs Σ c(O,O') z_{O'} ≥ |O|.
Dead: at n = 6 the best solved bound is **59** (2-, 3-dim coordinate translation quotients, S₆ gives 58,
joint linking of all 20 three-coordinate quotients 59). Facts learned [own argument, unreviewed]: the
symmetric LP equals the full LP for every G; for coordinate translation subgroups the orbit IP *is* the
Östergård–Blass covering system; bounds are monotone decreasing in G. Only orbits of size 3 (coordinate
lines) beat positionless models at n = 5 (≥ 26, CP-SAT only), and at n = 6 that 243-variable IP is
unresolved; as a forget-one-coordinate relaxation it is expected far below 71.

**Dead ends** (add to passes 1–3): orbit-sum relaxations for any group (≤ 59 where solvable, equal to
Östergård–Blass for coordinate translations); off-the-shelf HiGHS on LMT's p = 18 case (no answer in 30 min).

**What this pass says.** The cheap positional relaxations are now all exhausted: every bound we can
compute without fixing positions in 5-dimensional slices stays ≤ 61, and the positional route (LMT)
does not get cheap by swapping in a 2026 solver as a black box. The only certified-route idea left with a
cost story is structure plus proof logging (PB + VeriPB, or tailored branching with isomorphism pruning).

**Next ideas, ranked:**
1. VeriPB route (angle 2): calibrate K₃(5,1) ≥ 27 with RoundingSat/Exact + slice constraints, with
   proof logging; HiGHS needed 701 s, so a PB solver must do it in comparable time to be worth n = 6.
2. Exact SCIP (or pyscipopt with orbital fixing / orbitopes) on n = 5 M = 26, then n = 6 p = 18 with
   LMT's aggregation, a longer run outliving the pass with checkpoints.
3. Angle 6 (prescribed symmetry from the distance-5 near-misses) — the last cheap upper-bound idea.
4. Angle 4 (8 cosets of a [6,2] code): cheap clean negative.

Yield: no

### 2026-12-04: stocktake (parked, boredom)

**Learned in four passes.** Upper side: SA, prescribed groups, slice symmetry and LNS reach 73 easily
and never a 72-code; the SA-reachable near-optimal landscape is rigid (≥ 2 holes at 72 words, hole
distances only 1 or 5), but SA misses concentrated-overlap classes (shown at n = 5), so this is weak
evidence. Lower side: every relaxation that does not fix positions in the 5-dimensional slices caps at
≤ 61 (Delsarte/local LPs, grid models, signed/lattice relaxation 59, orbital shrinking 59); plain CDCL
and CP-SAT cannot even redo n = 5; HiGHS with slice constraints redoes n = 5 in 12 min but does not
finish LMT's cheapest n = 6 case in 30 min.

**What remains.** A checkable ≥ 71/72 needs LMT's positional route with proof logging: PB solving with
VeriPB (dominance-certified symmetry breaking) or exact SCIP/VIPR with orbital fixing, calibrated on
K₃(5,1) = 27 first. On the upper side, the distance-5 near-miss automorphism groups as prescribed
symmetry, and an overlap-biased sampler. Ranked list: entry 4.
