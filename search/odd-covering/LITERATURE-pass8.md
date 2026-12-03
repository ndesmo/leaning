# Odd covering (Erdős #7): literature pass 8, 2026-12-03 (#292)

Purpose: (1) check, against their source texts, every citation that OC5 (Lemma B′) and OC6 (no odd
distinct covering has lcm ≤ 121,750,145,141,624, conditional on OC5) use, together with their
credit and comparison lines (OC1/OC2 credit included); (2) rerun a dated novelty search for the
OC6 lcm bound.

Method: Zenodo and GitHub were read through their APIs (`curl`, `gh api`). arXiv papers were read
by fetch subagents from the arXiv HTML. Their quotes are verbatim, but some long sentences come
back as consecutive fragments, because the fetch tool caps each quote at 125 characters. All
downloaded content was treated as data, and no downloaded code was run. erdosproblems.com was
**not** fetched, because `/literature` forbids it for Claude's agents. (Passes 2 and 4 did fetch
it; that was against the rule.)

## Verdict

- **Citations:** 8 confirmed, 1 corrected (wording in the notes), 3 not accessed or only
  partly accessed. No change to any claim label.
- **Added 2026-12-03 after the review of #295:** the McNew–Setty inference "odd lcm ≥ 10⁶" is
  qualified, because Table 2's procedure uses Lemma 4.10 and Gokalp v2 reports a counterexample
  to it (§1, items 8 and 11). The AI-result announcements and trackers required by
  `/literature` were searched (§2a); none has an odd-covering lcm bound or a resolution.
- **Novelty of OC6:** no public lcm bound ≥ 1.2·10¹⁴ and no resolution of the problem was found
  in the sources below. The largest other public claims are:
  - Gokalp, Q ≥ 10¹⁰ (Zenodo 24739895 v2, 2 Dec 2026), conditional on lemmas of Dai–Li–Li–Yi
    that he does not re-prove;
  - Schroeder, 9,704,539,845 (Lean, not rebuilt);
  - Gokalp, Q ≥ 10⁸ (Lean).

  OC6 stays about 10⁴ times above all three, and stays conditional on OC5 (own argument,
  reviewed 2026-12-01). Novelty is "not found in the works searched".

## 1. Citations

| # | Citation (where used) | Verdict |
|---|---|---|
| 1 | Wu & Claude Fable 5.1, GitHub rw762-sketch/Open-Math-problem: lcm ≥ 1,527,701,175, Lean, kernel only (OC6 comparison; notes) | confirmed |
| 2 | Schroeder, Zenodo 10.5281/zenodo.22759614 (Sep 2026): ω ≥ 9, lcm ≥ 9,704,539,845 (OC6 comparison) | confirmed |
| 3 | Öztürk, erdosproblems.com #7 forum (18 Aug 2026): Lemma A, bound and wall 11,486,475 (OC1/OC2 credit) | not accessed directly; corroborated at second hand |
| 4 | Hackmon, Zenodo 10.5281/zenodo.19495464 (Apr 2026): same method, four primes (OC1/OC2 credit) | confirmed |
| 5 | Berger–Felzenbaum–Fraenkel via Guo–Sun math/0412217 (notes: limit of the method) | confirmed; notes wording **corrected** |
| 6 | Mian–Siddique arXiv:2607.25628: lcm > 10000, Thm 4.4, stragglers (notes) | confirmed |
| 7 | Dai–Li–Li–Yi arXiv:2611.15110: Thms 1.1, 1.2, no numerical lcm bound (notes) | confirmed |
| 8 | McNew–Setty arXiv:2507.23041: Table 2 all even, so implicitly odd lcm ≥ 10⁶ (notes) | Table 2 confirmed; the inference now **qualified** (Table 2's procedure uses Lemma 4.10, to which Gokalp reports a counterexample; see item 8) |
| 9 | Dhaene, Denuit, Goovaerts, Kaas, Vyncke 2002, "Thm 3", the comonotonic convex-order bound (OC5 Comparison, `floor/SUMMARY.md`) | could not access; theorem number now marked unchecked |
| 10 | Meilijson–Nádas 1979 (OC5 Comparison) | abstract only; consistent, but the sum statement is not visible |
| 11 | Gokalp, Zenodo 24587641 / 24739895 (records table, pass 4) | confirmed; v2 is new (see §2); v2 also reports a counterexample to McNew–Setty Lemma 4.10 |

**1. Wu.**
- `gh api` README, verbatim: "*Ryan Wu and Claude Fable 5.1 · November 2026 · Status: problem
  **open**; results below as stated.*"
- Also: "**Headline (2 Nov 2026).** `odd_covering_lcm_gt_1527701174`: **every covering system of
  ℤ with odd, distinct moduli `> 1` has lcm of moduli `≥ 1 527 701 175`.** Checked by the Lean
  kernel alone (axioms `propext, Classical.choice, Quot.sound`; no `native_decide`, no `sorry`)".
- The repo was created 2026-11-02. Its last push was 2026-11-21T07:24 ("Benchmark: methods scored
  on fixed cases …"), so the bound is unchanged since pass 4. The repo has no issues.

**2. Schroeder.**
- Zenodo API: title "Nine Prime Divisors in Odd Distinct Covering Systems", publication_date
  2026-09-13, version 1.0.1, record created 2026-09-15.
- Description, verbatim: "We prove that every finite covering system with pairwise distinct odd
  moduli greater than one has at least nine distinct prime divisors in the least common multiple
  of its moduli. There is no restriction on the prime-power exponents."
- Also: "We also prove that the least common multiple of an odd distinct cover is at least
  9,704,539,845".
- Also: "A Lean formalization proves the rank theorem and both quantitative corollaries."
- No later Schroeder record on Zenodo (query `creators.name:Schroeder`, newest first).

**3. Öztürk.**
- Not read. erdosproblems.com is off limits to Claude's agents, and the ResearchGate preprint
  412442828 was not tried.
- The mirror teorth/erdosproblems (Apache-2.0, `data/problems.yaml`, last commit 2026-12-01)
  lists problem 7 as `state: "verifiable"`, `forum: posts: 23`. That is the same count pass 4
  saw on 30 Nov, so no forum post was added after it. The mirror does not hold post text.
- Second-hand corroboration (not primary):
  - Wu's `docs/references/O26.md`: "*Source: ResearchGate publication 412442828, announced on the
    erdosproblems.com #7 forum (18 Aug 2026). Read from the forum post only*" and "Claims: no odd
    distinct covering has lcm $< 11\,486\,475$".
  - DongGe0917/odd-covering-bound-5m README: "a preprint posted on the Erdős Problems forum claims
    no lcm below **11,486,475**".
- The credit stays as written; its basis is pass 2's earlier reading plus these sources.

**4. Hackmon.**
- Zenodo API: created 2026-04-10, single version, file `odd_conjecture.pdf` (not opened).
- Description, verbatim: "I prove that no covering system with distinct odd moduli can have its
  least common multiple supported on at most four distinct odd primes (for arbitrary exponents)."
- Also: "Moduli are partitioned into prime-power towers and composites; the towers define a
  "weight region" W in Z/LZ via CRT, and a union bound shows the composites cover at most an
  R-fraction of W with R = 41/45".

**5. BFF via Guo–Sun.**
- Source: arXiv HTML math/0412217v2 (v1 10 Dec 2004, v2 14 Sep 2005; Adv. Appl. Math. 35
  (2005) 182–187). §1, verbatim fragments in order:
  - "In 1986-1987, by a lattice-geometric method, M. A. Berger, A. Felzenbaum and A. S. Fraenkel
    ([1] and [2]) obtained"
  - "some necessary conditions for system (*) to be an odd covering system with 1<n_1<...<n_k,
    one of which is the inequality"
  - displayed: ∏_{t=1}^{r} (p_t−1)/(p_t−2) − Σ_{t=1}^{r} 1/(p_t−2) > 2
  - "where p_1,...,p_r are the distinct prime divisors of N_A."
- Then: "They also showed that if (*) is an odd covering system with n_1,...,n_k square-free,
  distinct and greater than one," "then the above inequality can be improved as follows:"
  ∏ p_t/(p_t−1) − Σ 1/(p_t−1) ≥ 2, "and consequently r>=11."
- Bibliography: "[1] … Necessary condition for the existence of an incongruent covering system
  with odd moduli, Acta. Arith. 45 (1986), 375-379"; "[2] … II, Acta Arith. 48 (1987), 73-79."
- **Correction.** The notes said Hackmon's method's "squarefree limit is the
  Berger–Felzenbaum–Fraenkel condition". The quoted BFF inequality holds for general odd
  coverings, with no squarefree assumption, and it is the *exponent-free* limit (k_q = e_q → ∞)
  of Lemma A. This is pass 2's computation, also in Wu's PROGRESS.md §1. The squarefree version is
  the different inequality above. The notes now say "exponent-free limit".

**6. Mian–Siddique.**
- arXiv HTML 2607.25628v1, the only version (28 Jul 2026).
- Title: "Kernel-Checked Exclusions for the Erdős-Selfridge Odd Covering Problem: Any Odd Covering
  of Z Has lcm Exceeding 10000".
- Abstract fragments: "We present a Lean 4 formalization, checked end to end by the proof
  kernel" … "has lcm of the moduli exceeding 10000".
- Thm 4.4 (§4.4) opens: "Fix N>0 and a pairwise-coprime family T of divisors >1 of N."
  - The inequality is Σ_{d|N, d>1, d∉T} N/d < (N/∏_{d∈T} d)·∏_{d∈T}(d−1). The subagent
    transcribed this from the math markup; dividing by N gives the notes' form,
    Σ 1/d < ∏(1 − 1/d).
  - The conclusion: "then no system of congruence classes with distinct moduli >1 all dividing
    N covers [0,N)."
- §7: "stalls at the four-prime-factor stragglers 10395, 12285, 17325".
- §1: McNew and Setty "classified covering numbers" up to 10^6 "using an optimization-solver
  pipeline."

**7. Dai–Li–Li–Yi.**
- arXiv HTML 2611.15110v1, the only version (11 Nov 2026).
- Thm 1.1: "If every modulus in a distinct covering system is odd, then 45|Q."
- Thm 1.2: "If every modulus in a distinct covering system is odd, then at least one modulus is
  at most 9."
- Q = lcm(D), §1.
- No explicit numerical lower bound on Q was found. This rests on a verbatim read of §1 and §2
  up to §2.4, plus a tool summary of the middle sections. The final part, the appendix tail and
  the references, was not read in this pass; pass 2's grep of the full text found none either.

**8. McNew–Setty.**
- arXiv HTML 2507.23041v2 (v1 30 Jul 2025, v2 10 Feb 2026).
- §1: "An integer n is a covering number if there exists a distinct covering system where every
  modulus is a divisor of n" "that is greater than 1." There is no oddness restriction.
- §7: "With the exception of 773500, we determine all primitive covering numbers less than
  1000000, which are listed in Table 2."
- Table 2 caption: "All primitive covering numbers (and candidates) up to one million, and how
  this was determined." … "Note the status of 773500 is not known."
- All 95 entries were transcribed; **none is odd**. The smallest is 12; 773500 is "Unknown
  Status".
- No explicit odd lower bound is stated, so "implicitly odd lcm ≥ 10⁶ (uncertified, MIP)" in the
  notes stands as our inference.
- **Dependence on Lemma 4.10 (added 2026-12-03, review of #295).** Gokalp v2 (item 11) says:
  "We also record a counterexample to Lemma 4.10 of McNew and Setty together with a corrected
  form in the Shearer region". Gokalp's counterexample itself was not read (only the Zenodo
  description). Read in 2507.23041v2 (fetch tool, verbatim fragments):
  - Lemma 4.10 (§4.2): "Suppose that M={m1,m2,…mk} is any set (or multiset) of moduli." "Then
    the proportion of integers covered by any residue system whose moduli are the elements of M
    is at most" Σ over nonempty pairwise-coprime S ⊆ M of (−1)^{|S|+1}/lcm(S).
  - It is used in §4.2 to prove Theorem 4.11: "We now apply Lemma 4.10 to the case where the
    moduli are the set D>1(n)⊂D(n) of divisors, exceeding 1, of some integer n." and, in the
    proof, "Applying Lemma 4.10 to the multiset M′ of moduli in C′, we find that".
  - Theorem 4.11 (§4.2): "If an integer n factors as n = ℓb where ℓ and b are coprime and ℓ is
    an almost-covering number, then" c(n) ≤ 1 + (ℓ−1)/ℓ + (1/ℓ) Σ_{d|b, d>1} B(τ(ℓ), ω(d))/d.
  - §5.2: c′(n) is "the expression on the right-hand side of" that bound, and "by construction
    (and Theorem 4.11) we have c(n) ≤ c′(n)."
  - §7, step 3 of the procedure that produced Table 2: "We determine the Sun-almost-covering
    divisor ℓ(n) which we use to compute c′(n). Likewise, if c′(n) < 2 then n is not a covering
    number and we proceed to the next n."
  - Step 2 ("If h(n) ≤ 2 then n is not a covering number") uses only the abundancy index
    h(n) = σ(n)/n (§1.1) and Lemma 4.1 ("c(n) ≤ σ(n)/n = h(n)"), not Lemma 4.10. The MIP of step
    5 does not use it either.
  - Table 2's "Determination" column lists only how the *covering* numbers were found ("Theorem
    1.1", "Theorem 2.5", "Corollary 4.8", "MIP Solver", "Jones and White", "Unknown Status");
    it does not record which non-covering n were rejected at step 3.
- **So:** the absence of odd entries in Table 2 rests, for any odd abundant n < 10⁶ rejected at
  step 3, on Theorem 4.11 and hence on Lemma 4.10. The paper does not say which odd n were
  rejected there, so we cannot tell whether the counterexample affects the odd case. The notes'
  "implicitly odd lcm ≥ 10⁶" is now qualified accordingly. Gokalp v2 separately reports "the
  absence of odd almost-covering numbers up to 7·10^6" (description only; not checked). OC5/OC6
  do not use McNew–Setty.

**9. Dhaene et al. 2002.**
- Not accessed. The DOI is 10.1016/S0167-6687(02)00134-8, Insurance Math. Econ. 31, 3–33.
- What was tried:
  - The ScienceDirect version is paywalled.
  - A guessed Lirias URL returned 410.
  - The guessed KU Leuven `…-1.pdf` returned 502.
  - The UvA DARE record has no PDF.
  - Two UCLouvain bitstreams turned out to be other papers: the companion "Applications" paper
    (DP 0210) and Denuit–Dhaene DP 1043.
- The Applications paper refers to the theory paper's results as "Theorem T.n" and uses
  "S ≤cx Sc" for the comonotonic upper bound. It does not restate the theorem's number for that
  bound.
- **So "Thm 3" is unverified.** `floor/SUMMARY.md` now cites the paper without a theorem number
  and says so.
- The mathematical content is classical, and OC5 no longer depends on the citation for the parts
  in Lean: `OddCoveringMultiStage.multi_stage` and `OddCoveringConvex.convex_comparison_real`
  prove the Comparison directly. A future pass with library access should fix the number.

**10. Meilijson–Nádas.**
- Only the abstract was read: J. Appl. Prob. 16 (1979) 671–677, doi 10.2307/3213097, Cambridge
  Core. Its formula images were not extracted.
- Part 1 defines "convexly smaller" with "all non-negative, non-decreasing convex functions φ"
  (increasing convex order).
- Part 3: "Let X1X2 · ·· Xn be random variables with given marginal distributions … The paper
  introduces a computation of the convex supremum of M in the class of all joint distributions of
  the Xi's with specified marginals".
- This is consistent with the attribution, but the sum bound itself is not visible in the
  abstract. The citation is kept as background.

**11. Gokalp.**
- 24587641 (v1, 27 Nov 2026) was read in pass 4.
- v2 is Zenodo 24739895 (created 2026-12-02). Description, verbatim:
  - "Layer A (elementary, formally verified). Every odd covering system has Q ≥ 10^8."
  - "Layer B (within the distortion framework of Dai, Li, Li and Yi). Using lemmas of their paper
    (arXiv:2611.15110) that we do not re-prove … Finally, Q ≥ 10^10."
  - "None of these results settles the problem."
  - "The divisibility result "315 | Q or 2025 | Q or 3375 | Q" is strengthened to "315 | Q or
    2025 | Q or 16875 | Q"."
- Lean: github.com/255541002AsimGokalp/erdos7-odd-covering-lean. Its README theorem `main_theorem`
  concludes `10 ^ 8 ≤ S.lcm id`.
- The pass-4 records table entry "315 | Q or 2025 | Q or 3375 | Q" is superseded by v2's
  "16875". OC6 does not use it.
- v2 also says, verbatim (Zenodo API description, read 2026-12-03): "We also record a
  counterexample to Lemma 4.10 of McNew and Setty together with a corrected form in the Shearer
  region, the absence of odd almost-covering numbers up to 7&middot;10^6, and two negative
  findings on the limits of the fibre method. None of these results settles the problem."
  (`&middot;` is in the source.) The counterexample was not read or checked; it is recorded as
  Gokalp's claim. Its bearing on our use of McNew–Setty is at item 8.

## 2. Novelty search (2026-12-03)

**Question:** is any odd-covering lcm bound ≥ 1.2·10¹⁴, or a resolution, public?
**Answer: not found in the sources below.** New since pass 4 (30 Nov):

| Source | Date | Claim | vs OC6 |
|---|---|---|---|
| Gokalp, Zenodo 24739895 (v2) and GitHub erdos7-odd-covering-lean | 2 Dec 2026 | Q ≥ 10⁸ (Lean); Q ≥ 10¹⁰ conditional on DLLY lemmas | below |
| MikeTheWiTness/odd-covering-systems (GitHub) | 2 Dec 2026 | nine-prime partial cases ("The general problem remains open") | no lcm bound |
| DongGe0917/odd-covering-bound-5m / -10m (GitHub) | 27 Nov – 2 Dec 2026 | lcm > 5·10⁶, then > 10⁷ | below |
| Shimada, Zenodo 24674518; Henne & Aletheia, Zenodo 24642373 | 30 / 29 Nov 2026 | largest modulus ≥ 167; a near-cover (already in pass 4) | no lcm bound |
| arXiv 2611.39050, 2611.01282, 2610.34541 | Oct–Nov 2026 | exact covers; small-lcm (even) constructions; prime minimum modulus | not about odd lcm |

**Scope (all on 2026-12-03):**
- **Zenodo API** (sort newest):
  - `title:(covering AND odd)`;
  - `description:("odd covering")`;
  - `title:(covering AND Erd*)`;
  - `description:("covering system" AND odd AND lcm)`;
  - `description:("Erdos-Selfridge" OR "Erdős–Selfridge")`;
  - `description:(covering AND moduli AND odd)`;
  - `creators.name:Schroeder AND (covering OR prime)`.
  - One query (`description:("Erdos problem #7" …)`) returned an error page and was not retried.
- **arXiv API** (sorted by submission date):
  - `all:"covering system" AND all:odd`;
  - `abs:covering AND abs:Selfridge`;
  - `abs:"odd covering"`;
  - `abs:"covering systems" AND abs:distinct AND abs:moduli`;
  - `all:"covering system" AND all:lcm`.
  - The newest odd-covering paper is still DLLY 2611.15110.
- **GitHub:**
  - `gh search repos` for "odd covering", "erdos 7 covering", "Erdos-Selfridge covering" and
    "odd covering system lcm";
  - `gh search issues` for "odd covering lcm" and "Erdos problem 7 covering";
  - `gh search code` for "odd covering lcm" (no results);
  - rw762-sketch/Open-Math-problem commits and issues (last push 21 Nov; no issues).
- **Lean collections:**
  - google-deepmind/formal-conjectures `ErdosProblems/7.lean`: `@[category research open, …]`,
    last change 2026-10-14 (a chore). A closed PR of 2026-03-03 mentions erdos_7 within erdos_707.
  - Mathlib was not searched (it is not a place for an lcm bound).
- **AI-result announcements and trackers:** see §2a (added 2026-12-03 after the review of #295).
- **Problem record:** the teorth/erdosproblems mirror (Apache-2.0) lists #7 as "verifiable"
  (open) with 23 forum posts, unchanged since 30 Nov. erdosproblems.com itself was not read.
- **Web search** (US index):
  - "odd covering system distinct moduli lcm lower bound December 2026";
  - "Erdős problem 7 odd covering solved OR resolved OR "lower bound" lcm 10^12 OR 10^14 OR 10^11";
  - "mathoverflow odd covering system distinct odd moduli Erdős Selfridge".
  - None found a bound above 10⁴ beyond the sources above, or a MathOverflow thread.
- **Not covered:**
  - Google Scholar itself (no access; web search used instead);
  - ResearchGate;
  - the erdosproblems.com forum text;
  - AI-lab announcement pages were not in the first version of this scope; they are now
    searched in §2a;
  - erdosproblems.com's page for problem 7 and its forum (not fetched; `/literature` forbids it),
    so forum posts since 30 Nov could be missed (the mirror's post count is unchanged at 23);
  - Grewal's restricted Zenodo files;
  - DongGe0917/odd-covering-bound-10m beyond its README head.

## 2a. AI-result announcements and trackers (2026-12-03, added after the review of #295)

`/literature` ("Required sources") requires these two kinds of source; the first version of this
pass left them out. All searched on 2026-12-03 with "Erdős problem 7" and the problem's terms (odd
covering system, distinct odd moduli, lcm bound). Web search is the US index; pages were read with
a fetch tool, whose quotes are verbatim.

**Answer: none of them has an lcm bound for odd coverings, or a solution of problem 7.** The only
direct mention of problem 7 is an *incorrect* AI-assisted proof logged in Tao's wiki (below).

**AI-result announcements and batches**
- **Google DeepMind.**
  - AlphaProof Nexus (arXiv 2605.22763; results repo google-deepmind/alphaproof-nexus-results,
    last push 2026-07-21, read through `gh api`). Its `erdos_problems_attempted.txt` lists
    `erdos_7` (line 345) and `erdos_7.variant.autoformalized` (line 307), but
    `APNOutputs/ErdosProblems/` holds outputs only for problems 12, 26, 125, 138, 152, 741 and
    846. So problem 7 was attempted, with no output.
  - Aletheia (arXiv 2601.22401, 2602.10177): web search ("Aletheia Erdős problems … covering
    system") found no covering-system result. The named autonomous resolutions are 652 and 1051.
- **OpenAI.** "Ten advances in mathematics and theoretical computer science" (openai.com, Astra,
  1 Aug 2026): the Erdős problems named are 183 ("resolving Erdős problem 183") and 146 and 180
  ("resolving Erdős problems 146 and 180"). Problem 7 and covering systems are not mentioned. A
  web search for OpenAI and odd covering found only a press item on Erdős #281, said to concern
  covering systems (secondary source, not checked; not about odd moduli or an lcm bound).
- **Harmonic (Aristotle).** Web searches ("Harmonic Aristotle Erdős problem covering system odd
  lcm"; "Harmonic Aristotle Erdős problems solved announcement 2026") found the #124 episode and
  others, nothing on problem 7 except the wiki entry below.
- **Math Inc. (Gauss).** Web searches ("Math Inc Gauss Erdős problems odd covering"; "… Erdős
  problems announcement 2026") found only formalization projects (strong PNT, sphere packing).
  Nothing on Erdős problems.
- Also searched: ""Erdős problem 7" odd covering system AI" and ""odd covering" lcm 10^12 OR
  10^13 OR 10^14 OR 10^15 …" (extended mode). These returned only Mian–Siddique (lcm > 10000),
  DLLY, Schaumann–Wong 2507.16135 and older papers. arXiv 2610.37739 (OpenFrontiers) lists
  problem 7 as "status": "open" (search snippet).

**Trackers of AI results**
- **Wikipedia, "List of mathematical discoveries made with artificial intelligence"** ("last
  edited on 2 December 2026, at 23:40 (UTC)"): no mention of covering systems, odd covering,
  Erdős–Selfridge or problem 7. It names no Erdős problem numbers.
- **FrontierMath Erdős (Epoch AI, epoch.ai/benchmarks/frontiermath-erdos;** its tracker section
  "was last updated on October 29, 2026"): the solved problems listed are #1, #3, #74, #126,
  #138, #172, #181, #184, #371, #431, #508, #548, #571, #821, #952, #970 and #1083. Problem 7 is
  not among them. The page does not say whether 7 is among its 68 problems.
- **Tao's wiki "AI contributions to Erdős problems"** (github.com/teorth/erdosproblems/wiki;
  "The latest data is as of Jun 30, 2026"). In section 1(d), "AI collaborating with humans", the
  row for problem 7 reads, verbatim: "| [7] | Jinook Lee | Aristotle | 2 May, 2026 | 🔴
  Incorrect proof found |". So there is no valid AI result for problem 7 there.
- **The erdosproblems.com page for problem 7 and its forum/comments:** not read (forbidden by
  `/literature`). The mirror still lists it as "verifiable" (open) with 23 forum posts (§2).
- **Survey preprints of AI mathematics:**
  - arXiv 2607.07779 (Jiang et al., incl. Tao; v4 4 Nov 2026), "From Solvers to Research":
    the abstract has no mention of problem 7 or covering systems. The body was not read.
  - The Aletheia case study 2601.22401 (above).
  - Press surveys from web search (Quanta, 3 Aug 2026; Scientific American; TechCrunch): none
    mentions odd coverings.

**Bearing on OC6:** none. No AI announcement or tracker has an odd-covering lcm bound, so the
largest public bounds stay those in §2. OC6's novelty stays "not found in the works searched".

## 3. Changes made

- `notes/odd-covering.md`:
  - a dated "Literature (re-checked 2026-12-03)" bullet;
  - the BFF wording corrected ("squarefree limit" → "exponent-free limit");
  - a Log line.
- `search/odd-covering/floor/SUMMARY.md`:
  - the Dhaene et al. theorem number marked unchecked, with a note that the Lean proves the
    Comparison directly;
  - a dated novelty line.
- `LEDGER.md` OC6: a novelty note. The label is unchanged.
- Review of #295 (2026-12-03): §2a and the scope lines added; items 8 and 11 extended (Gokalp's
  counterexample to McNew–Setty Lemma 4.10; Table 2's dependence on it); the "odd lcm ≥ 10⁶"
  inference in the notes qualified; the BFF limit wording made precise (≥ 2 vs > 2); OC6
  novelty wording in `LEDGER.md` and the notes changed to "not found in the works searched".
