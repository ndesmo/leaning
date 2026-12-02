# Odd covering (Erdős #7): literature pass 4, 2026-11-30

Purpose: (1) read Schroeder's "Nine Prime Divisors" deposit (paper, code, Lean) and judge the
ω(Q) ≥ 9 claim; (2) look for anything not yet in `notes/odd-covering.md` or
`LITERATURE-pass2.md`; (3) decide whether our ω(Q) ≥ 7, a possible ω ≥ 8, and 27 | Q / 25 | Q /
7 | Q would be new.

Downloads are in `search/odd-covering/lit4/` (git-ignored). All downloaded material was treated as
data and **no downloaded code was run**. The Lean package was only unpacked (`tar -xJf`) and
grepped. Quotes are verbatim from `pdftotext` output or Zenodo metadata. Ligatures and maths
symbols are flattened in the PDF text, so "(N ) 9" in the PDF means ω(N) ≥ 9.

## Verdict

1. **Our ω(Q) ≥ 7 is not new, and ω ≥ 8 would not be new either.**
   - Schroeder published unrestricted ω ≥ 7 on 1 Sep 2026, ω ≥ 8 on 6 Sep and ω ≥ 9 on 13 Sep.
     All three are on Zenodo with Lean formalisations.
   - Miwa (Zenodo, 5 Sep 2026) independently claims ω ≥ 7, as a "theorem candidate" with no
     Lean.
   - Gurwell (Zenodo, 29 Aug 2026) claims ω ≥ 6.
   - The idea "restrict a distortion / product-measure certificate to a finite prime support with
     free exponents ⇒ ω bound" is exactly Schroeder's method, and Hackmon's for ω ≥ 5.
   - Our {3..19} obstruction at 1.0026 has a published analogue. Schroeder's rank-8 paper proves a
     "scalar-method ceiling" of ≥ 1001/1000 on the first eight odd primes for his scalar
     architecture. His rank-9 paper beats it with joint 3/5 geometry on 135 cells, which is the
     same lever as our "next idea 1".
2. **Schroeder's ω ≥ 9:**
   - **Verdict: claimed formally verified; the statement is faithful; we found no gap on a partial
     read; not independently rebuilt.** Details in §1.
   - We rate it *probably correct but unverified by us*. It is a 500 MB Lean development of
     24,942 files, which we did not build; by project policy, heavy Lean builds do not run
     locally.
   - The squarefree rank-9 step and its exact rational were rechecked here. Lemma 4.1, the convex
     comparison, was checked and is a correct statement.
   - No refutation or erratum exists anywhere we looked. Wu's repo marks it "unchecked".
3. **Divisibility:**
   - Nobody states 27 | Q, 25 | Q or 7 | Q unconditionally.
   - Gokalp (Zenodo, 27 Nov 2026, not in our notes) proves, *within the DLLY framework and with
     directed-rounding computer arithmetic*, "315 | Q or 2025 | Q or 3375 | Q". Equivalently,
     none of (7∤Q ∧ 25∤Q), (7∤Q ∧ 27∤Q) or (7∤Q ∧ 81∤Q ∧ 125∤Q) can hold.
   - **27 | Q, 25 | Q or 7 | Q alone would be new**, as far as this search reaches.
   - Combined with Schroeder's ω ≥ 9 (rad Q ≥ P := 3·5·…·29), 27 | Q would give
     Q ≥ 9P = 29,113,619,535. 25 | Q, together with 9 | Q, would give Q ≥ 15P = 48,522,699,225.
4. **Records as of 2026-11-30:**

   | Quantity | Best claim | Source | Status |
   |---|---|---|---|
   | ω(Q) | ≥ 9 | Schroeder, Zenodo 10.5281/zenodo.22759614 | Lean; not independently rebuilt |
   | lcm | ≥ 9,704,539,845 = 3P | same, Cor. 1.3 | Lean |
   | lcm, kernel-only, independently CI-built | ≥ 1,527,701,175 | Wu, GitHub rw762-sketch/Open-Math-problem | Lean CI green 21 Nov |
   | divisibility | 45 \| Q | DLLY arXiv:2611.15110 Thm 1.1 | paper |
   | divisibility | 315 \| Q or 2025 \| Q or 3375 \| Q | Gokalp, Zenodo 24587641 Thm 4 | computer-assisted, conditional on DLLY lemmas |
   | Q < 10⁸ | Q is one of 11 listed values, all divisible by 315 | Gokalp Thm 3 | exact computation |
   | least modulus | ≤ 9 | DLLY Thm 1.2 | paper |
   | largest modulus | ≥ 167 | Shimada, Zenodo 24674518 (30 Nov 2026) | CP-SAT, rigorous rounding |
   | ω of each modulus | some modulus has ω(m) ≥ 4 | Schroeder, Zenodo 22760638 | Lean (per author) |
   | squarefree at small primes | not all moduli are squarefree at the primes ≤ 19 | Grewal, Zenodo 23296957 (arXiv submitted 11 Oct) | files restricted |
   | p² \| some modulus | a modulus divisible by 9 or by 125 | Grewal, Zenodo 24461413 (description only) | files restricted |

   The 1,527,701,175 lcm bound in Wu's repo has not been extended. The last commit is
   2026-11-21. That commit adds a prose ω ≥ 6 proof and a DLLY benchmark, and does not change
   the lcm bound.

## 1. Schroeder, "Nine Prime Divisors in Odd Distinct Covering Systems"

Zenodo record 22759614. v1.0.1, 15 Sep 2026; the manuscript is dated 13 Sep 2026. Files:
`nine_prime_support_zenodo_v1.0.1.pdf` (30 pp.) and `nine-prime-support-1.0.1.zip` (13.6 MB).
The zip contains the paper source, Python/C++ checkers, a 28,001-inequality certificate and
`lean_proof.tar.xz`.

**Claims (verbatim):**
- Thm 1.1: "Every finite odd distinct covering system with moduli greater than one satisfies
  ω(N) ≥ 9."
- Cor 1.3: "The least common multiple of every such covering system satisfies N ≥ 9,704,539,845."
- Abstract: "every finite distinct odd family with moduli greater than one supported on at most
  eight primes leaves natural density at least 1/1,002,375 uncovered."
- "The exponents and the residues are unrestricted. There is no square-free, minimality,
  disjointness, or complete-divisor-list hypothesis."
- §1: "The author's preceding papers establish the unrestricted bounds seven and eight [16, 17]."
  - [16]: Seven Prime Divisors, doi 10.5281/zenodo.22739035.
  - [17]: Eight Prime Divisors, doi 10.5281/zenodo.22747841.

**Method (paper §§2–10):**
1. *Prime replacement*, Lemma 2.1, citing Simpson–Zeilberger Thm 1 and Cor 1. This reduces rank
   ≤ 8 to support P = {3,…,23}. We checked the proof: digit-preserving injection of
   ℤ/p^A into ℤ/q^A for p ≤ q; preimages of depth-e cylinders are empty or depth-e cylinders.
   Correct.
2. *Countable completion*, Lemma 2.2. This adds a class for every p^e and for
   15, 21, 35, 45, 63, 75, 105, 165, nested-disjoint and covering a superset. The hypothesis is
   Σ_{d∈D, d|m, d<m} 1/d < 1. We rechecked table (2.3): 8/15, 10/21, 12/35, 32/45, 40/63,
   16/25, 86/105, 38/55. Correct. The proof's key step ("If an m-class meets a d-class with
   d | m, it is contained in that smaller class. Moving it therefore loses no covered point.")
   is sound.
3. *Capped conditional kernels* (Lemma 3.1) and *first-hit accounting* (Lemma 3.2), on
   X = ∏ ℤ_p with prime order 3, 5, 7, …, 23 and caps (C_7,…,C_23) = (3/2, 5/3, 3/2, 2, 9/5, 11/5).
4. *Convex comparison*. Lemma 4.1, quoted verbatim:
   "Let f be increasing and convex, let b, w1, …, wn ≥ 0, and let events E1, …, En satisfy
   P(Ei) ≤ πi, where 1 ≥ π1 ≥ ⋯ ≥ πn ≥ 0. For U uniformly distributed on [0, 1],
   E f(b + Σ wi 1_{Ei}) ≤ E f(b + Σ wi 1_{U≤πi})."
   **Checked, correct.** Let d_i be the increment of f when w_i is added after w_1..w_{i−1}. By
   convexity, the increment from any sub-prefix base is ≤ d_i. So E f ≤ f(b) + Σ π_i d_i, which
   equals the right side because the events {U ≤ π_i} are nested. This is the comonotone
   extremal principle.
5. *Anchor geometry*. The 3- and 5-coordinates are retained jointly on 135 = 27·5 cells, with
   "two continuous budgets", a "charged fibre enlargement" at 7 (Lemma 6.1) and "one prescribed
   projection" of the 165-class at 11 (Prop 7.1).
6. *Exact geometric tails* (Lemmas 8.1–8.2) and *vertex interpolation* (Lemma 9.1). These reduce
   to Prop 10.1, which is the only computational step: "28,001 distinct recorded inequalities.
   The minimum integer surplus is exactly four" in units of 1/135000. Final live mass
   ≥ 1/33750 > 0.

**Squarefree rank-9 step (Cor 1.3), rechecked exactly here:**
- The rank-9 squarefree case is closed by deleting one residue per prime and taking the uniform
  product. The union bound over supports with |S| ≥ 2 gives
  ∏(1 + 1/(p−1)) − 1 − Σ 1/(p−1) = 295112669/340623360 ≈ 0.86639 < 1 over the first nine odd
  primes. Our Fraction computation reproduces this exactly.
- The monotonicity "q_i ≥ p_i" is valid, since the expression increases in each x_i = 1/(q_i−1).
- Not squarefree ⇒ N ≥ 3·rad(N) ≥ 3P. This also follows from DLLY's 9 | Q.

**Lean package:**
- `lean_proof.tar.xz` unpacks to `lean/formal/`, pinned to Lean `v4.32.0-rc1` and mathlib
  `360da6fa…`. It holds 24,942 `.lean` files, of which 24,630 are generated case files under
  `experiments/kernel_geometry/` (483 MB).
- Public endpoint (`Rank9/RankNine.lean`), verbatim:
  ```
  theorem nine_prime_support_of_integer_cover
      {L : ℕ} (residue : Fin L → ℤ) (modulus : Fin L → ℕ)
      (hc : ∀ z : ℤ, ∃ k, z ≡ residue k [ZMOD (modulus k : ℤ)])
      (hn : ∀ k, 1 < modulus k) (ho : ∀ k, Odd (modulus k))
      (hd : Function.Injective modulus) :
      9 ≤ (Finset.univ.lcm modulus).primeFactors.card
  ```
  `Rank9/Corollaries.lean` has the same hypotheses with conclusion
  `9704539845 ≤ Finset.univ.lcm modulus`.
- **The statement is faithful.** It uses only Mathlib notions: Int.ModEq, Odd, injectivity,
  Finset.lcm, primeFactors.card. There is no extra hypothesis, and it is proved from
  `eight_prime_obstruction` with no assumption argument.
- `EightPrimeObstruction` (ArithmeticBridge.lean:54) is "∀ height, ∀ finite family of depth-injective
  nontrivial cylinders over the first 8 odd primes, ¬ Covers". This is the right finite
  statement.
- Our source scan of all 24,942 files found:
  - **zero** `sorry`/`admit`;
  - **zero** `native_decide`/`ofReduceBool`;
  - **no** `axiom` declarations;
  - no `debug.skipKernelTC`, no `implemented_by`/`extern`, no notation or elab overrides. The only
    two `macro`s are tactic abbreviations in `Erdos7/RunDominance.lean`.
- `AuditRank9.lean` collects axioms of every project theorem and fails on anything outside
  {propext, Classical.choice, Quot.sound}. `PROOF_ACCEPTANCE.json` records
  `"mathematical_formalization_complete": true, "accepted_full_replay_modules": 24633`.
- The formal route reuses the vendored, proved rank-8 development (`Erdos7/`) for supports
  smaller than 8. This is stated openly.

**Caveats and possible gaps (none fatal as far as we can see):**
- *Not rebuilt by us or, as far as we found, by anyone else.* Wu's `docs/references/S26.md`:
  "Status of our check: **unchecked** (Lean package not rebuilt here)." Full verification takes
  "hours".
- *Non-standard build.* `lakefile.toml` declares only the libraries `Rank9` and `Erdos7`, yet
  `RankNine.lean` imports `CaseCandidates.*` from `experiments/kernel_geometry/`. Those modules are
  compiled by the author's scheduler `scripts/build_generated.py`. So a plain `lake build` is not
  the reproduction path, and an independent rebuilder must either trust the author's
  `scripts/verify.py` orchestration or replicate it. Its kernel replay uses Lean's own replay; we
  did not run it.
- The toolchain is a release candidate (`v4.32.0-rc1`). This is a minor point.
- The finite case split (which vertices and screens) is "proposed by Python", but the paper and
  the architecture document state that Lean proves the coverage and equalities. We did not audit
  `CaseAssembly.lean`'s exhaustiveness proof. The weakest point of any such package is whether
  the generated case list provably exhausts the parameter domain. The architecture document says
  this is proved in Lean (`CaseAssembly.obstruction_of_vertex_cases`), and the top-level theorem
  has no hypothesis that could hide it.
- *No float arithmetic in the proof*, per the paper: "Floating-point numbers are used only to
  display elapsed time."
- *No squarefree assumption*, and exponents are unrestricted. The paper relies on no unproved
  external enumeration; the Lean proof is closed.
- Not peer-reviewed, and self-published on Zenodo. The forum post is by the same author.

**Assessment:** the top-level formal statement is correct, the source has no escape hatches, and
the two lemmas we checked by hand are correct. **It is rigorous if the package builds as stated.**
Treat it as "claimed Lean-verified; not independently rebuilt". If certainty matters, the
remaining check is a CI build of the package; per project policy that is not run on the laptop.

## 2. Schroeder's other papers (new to our notes)

- **Zenodo 22739035**, "Seven Prime Divisors in Odd Distinct Covering Systems" (1 Sep 2026,
  rev. 14 Sep). Thm 1.1: "Let C be a finite distinct covering system with odd moduli n > 1 …
  Then ω(N) ≥ 7." From the abstract: "The proof passes to a residual product of prime trees on
  which all prime-power classes are absent, then charges every remaining cylinder at the last
  digit that it fixes. A normalized fibre distortion and a reverse causal comparison … reduce the
  estimate to five exact rational charges. Their sum is 0.914634… < 1".
- **Zenodo 22747841**, "Eight Prime Divisors …" (6 Sep 2026). "A certificate of 54 rational
  inequalities and six affine identities yields 124847/125000 < 1". It also states: "We also
  prove a method-specific ceiling: on the first eight odd reference primes, the exact scalar
  value is at least 1001/1000 for every admissible real threshold vector and block order, and
  adding admissible blocks cannot restore a value below one."
- **Zenodo 22760638**, "Noncoverage for Distinct Odd Moduli with at Most Three Prime Divisors"
  (9 Sep, rev. 15 Sep). Quoted from the forum post: "proves noncoverage whenever ω(m_i) ≤ 3 for
  every modulus … every hypothetical odd distinct covering must contain a modulus with at least
  four distinct prime divisors." Not downloaded.
- Website michaelschroeder.ai, read via fetch: no odd-covering paper is dated after 15 Sep 2026,
  "No ten-prime result is claimed", and no errata. The rank-9 paper §10 shows its own method
  falls short at rank ten: "cap retuning alone cannot complete this extension".

## 3. Other new items (Zenodo search, 2026-11-30)

- **Gokalp, Zenodo 24587641** (27 Nov 2026), "Odd covering systems: a lower bound for the lcm,
  new divisibility constraints, and a correction to a lemma of McNew and Setty". From the
  abstract: "(i) Q ≥ 11,486,475 … (ii) if Q < 10^8 then Q is one of 11 explicit integers, all
  divisible by 315; (iii) within the distortion framework of Dai, Li, Li and Yi and with
  rigorous computer arithmetic, 315 | Q or 2025 | Q or 3375 | Q; (iv) Lemma 4.10 of McNew and
  Setty is false as stated".
  - Thm 4: "none of the following holds: (a) 7 ∤ Q and 25 ∤ Q; (b) 7 ∤ Q and 27 ∤ Q;
    (c) 7 ∤ Q, 81 ∤ Q and 125 ∤ Q."
  - Totals: (a) 0.9088, (b) 0.8979, (c) 0.9892.
  - "The remaining case, 7 ∤ Q with 675 | Q and (81 | Q or 125 | Q), is not closed by this
    template: in float arithmetic the cell v3(Q) ≥ 3, v5(Q) ≥ 3 gives 1.041, the cell
    v3(Q) ≥ 4, v5(Q) ≥ 2 gives 1.067, and the unbounded case gives 1.185."
  - Status (§8): "Theorem 4 … relies on Theorem 2.6, Lemmas 2.1, 2.8, 2.10 and 2.12, and
    Corollary 2.13 of that paper, which we did not re-prove." He also uses "two facts beyond the
    literal statements of [3]".
  - The Q list in Thm 3 is: 11486475, 34459425, 38513475, 43648605, 46621575, 57432375,
    64189125, 70945875, 77702625, 80405325, 89864775. Every one has ω ≤ 8, so all are
    superseded by Schroeder's ω ≥ 9.
  - Relevance to us: our pass-3 "7 ∤ Q family 1.276" is the same direction; Gokalp's DLLY
    template gets 7 | Q except in the 675-cells.
- **Miwa, Zenodo 22316092** (v2, 5 Sep 2026): "Claim (theorem candidate). … Then ω(N) ≥ 7. No
  bound is imposed on N, and no bound is imposed on any prime-power exponent." Its certificate
  works over "28 rooted-tree orbits of the 3-adic profile modulo 27", with global maximum
  200282/200475 < 1. "has not received specialist external review and has not been formally
  verified."
- **Gurwell, Zenodo 22151726** (29 Aug 2026): "L must contain at least six distinct prime
  divisors". It uses a 3-adic fibre decomposition and a clique-Shearer certificate; "exact upper
  bound of 233/484".
- **Shimada, Zenodo 24674518** (v2, 30 Nov 2026): "any distinct covering system with all odd
  moduli, if one exists, has a modulus at least 167." It uses CP-SAT with rigorous rounding and
  "shows that the method stops at 165". Code: github.com/tatudrag0n/odd-covering-153.
- **Grewal, Zenodo 23296957** (v3, 11 Oct 2026, "as submitted to arXiv"): "a finite collection
  of arithmetic progressions with distinct odd moduli, none of which is divisible by p² for any
  prime p ≤ 19, does not cover the integers." Grewal, Zenodo 24461413 (v2, 23 Nov 2026), code
  record whose description names "a modulus divisible by 9 or by 125". The files are restricted,
  so we have not seen the exact statement. Our arXiv API query ("covering system" AND odd, newest
  first) did not list the Grewal paper.
- **Henne & Aletheia, Zenodo 24642373** (29 Nov 2026): a near-covering at N = 9,704,539,845 that
  leaves 532,316,279 residues (5.485%) uncovered. Computation only.
- **Toker, Zenodo 23927150** (3 Nov 2026): a memorandum on "CRT Coverage Maximality" through
  rank 7. It uses "recent rank-eight and rank-nine density thresholds". No new record.
- **Esposito, Zenodo 18440762 etc.** (Jan 2026): claims "unconditional nonexistence". These are
  in the same series as the failed Jan 2026 claims and were not read.
- **erdosproblems.com/7** (curl, 2026-11-30): "Comments (23)", "Proof claims (0)", "This page was
  last edited 22 January 2026." The newest forum comment is Schroeder's, 15 Sep 2026; nothing
  after it.
- **arXiv:** the newest odd-covering paper is still DLLY 2611.15110 (11 Nov 2026).
- **Wu's GitHub:** last push 2026-11-21. Commits after the pass-2 notes: "Independence gain for the
  first three primes: prose proof that no odd covering has lcm 3^a 5^b 7^c 11^d 13^f
  (omega >= 6)" and "Benchmark: methods scored on fixed cases (reproduces Dai-Li-Li-Yi totals;
  open case about 2.07)". The lcm bound is unchanged.

## 4. Consequences for our pass-3 work

- ω ≥ 7, and the ω = 7 support restriction, are subsumed by Schroeder ω ≥ 8 (Lean, 6 Sep) and
  ω ≥ 9 (Lean, 13 Sep). Miwa also has ω ≥ 7. **Do not open a finding PR for ω ≥ 7 or ω ≥ 8.**
  At most, our certificate is an independent, much smaller re-derivation of rank 7.
- The "finite-support distortion ⇒ ω bound" idea is published: by Schroeder (rank-8 "scalar
  architecture" and its 1001/1000 ceiling, which matches our {3..19} obstruction), Miwa, Gurwell
  and Hackmon.
- Still open as far as we found:
  - **27 | Q, 25 | Q, 7 | Q (unconditional)**;
  - closing Gokalp's residual cells (7 ∤ Q, 675 | Q, 81 | Q or 125 | Q);
  - ω ≥ 10;
  - least modulus ≤ 7;
  - an lcm bound above 3P.
  27 | Q would give lcm ≥ 9P ≈ 2.91·10¹⁰ on top of Schroeder.

## Search scope (2026-11-30)

- **Fetched and read:**
  - Zenodo 22759614: API metadata, PDF (full text extracted; §§1–4, 10, 11 and the references
    read closely), the zip, and the Lean archive (statement, audit and architecture files,
    grep scan).
  - Zenodo 22739035 and 22747841: metadata, PDFs, theorem statements.
  - Zenodo metadata for 24587641 (and its PDF, read), 22316092, 22151726, 24674518, 23296957,
    24461413, 24642373 and 23927150.
  - erdosproblems.com/7 and /forum/thread/7, via curl; WebFetch was refused with a 403.
  - michaelschroeder.ai, via fetch.
  - The GitHub API for rw762-sketch/Open-Math-problem (commits and docs/references/S26.md).
- **Searches:**
  - Zenodo API: `title:(covering AND odd)`, `title:(covering AND Erd*)`,
    `creators.name:Schroeder AND title:covering`, `description:("odd covering")`,
    `creators.name:Grewal`;
  - arXiv API: `all:"covering system" AND all:odd`, sorted by date;
  - WebSearch: Grewal "divisible by 9 or by 125"; Schroeder prime divisors refutation/ten.
- **Not read:**
  - Schroeder 22760638 (ω(m) ≤ 3);
  - Miwa's and Gurwell's PDFs;
  - Grewal's papers (restricted);
  - Shimada's PDF;
  - Öztürk's ResearchGate preprint.
- **Not done:** building any Lean package.
