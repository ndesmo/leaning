# Problems: scouted candidates

Open problems this project could work on, found by `/scout`. Each candidate has a GitHub issue
labelled `problem`. **Approval is the `approved` label on that issue, and only the owner adds it.**
The author loop works only on approved issues, takes them by priority, and re-checks that a problem is
still open before starting it.

How this list was made:
- **Scouted 2026-11-25** by five agents covering:
  - recent arXiv papers;
  - Google DeepMind's `formal-conjectures` repository;
  - the `teorth/erdosproblems` mirror (Apache-2.0);
  - MathOverflow (through the official Stack Exchange API);
  - the Open Problem Garden;
  - the OEIS.
- **One site not used:** erdosproblems.com bars AI agents. One scout read its forum before that
  restriction was known, and nothing from those pages is used here.
- **"Open" means** that the searches recorded below, run on 2026-11-25, found no solution. It is not
  a guarantee.

Scores are 0–2:
- **Open:** strength of the evidence that the problem is still open.
- **Lean:** 2 if Mathlib can state the problem directly.
- **Tract.:** 2 if a concrete first target is likely to be finished.
- **Value:** how much the answer matters. Crowding and minor results lower it.

## Ranked shortlist

| Id | Problem | Area | Open | Lean | Tract. | Value | Status |
|---|---|---|---|---|---|---|---|
| P1 | Weakly consecutive sequences start or end with 1 | combinatorics | 2 | 2 | 2 | 1 | taken (#21) |
| P2 | 2-adic valuation of central coefficients of (1+x+…+x¹⁵)ⁿ (OEIS A402341) | number theory | 1 | 2 | 2 | 1 | taken (#22) |
| P3 | Minimum modulus for valid residue sets (Fonollosa) | additive combinatorics | 2 | 2 | 2 | 1 | taken (#23) |
| P4 | Periodicity of 3-sumfree sequences S₁,d−1,2d−1 | combinatorial number theory | 1 | 2 | 2 | 1 | taken (#24) |
| P5 | Order reciprocity of prime pairs, case (3,3) | number theory | 1 | 2 | 1 | 1 | candidate (#25) |
| P6 | Centered maximal function: Var(Mf) bound, small discrete cases | real analysis | 2 | 1 | 1 | 2 | candidate (#26) |
| P7 | Intersecting families of triangulations (Kalai), 10-gon | combinatorics | 1 | 1 | 1 | 2 | candidate (#27) |
| P8 | Catch-Up game draws for N ≡ 0, 3 mod 4 | combinatorial games | 2 | 1 | 1 | 1 | candidate (#28) |
| P9 | Max queens each attacking exactly 3 (OEIS A051756) | combinatorics | 1 | 1 | 1 | 1 | candidate (#29) |
| P10 | Helly numbers of composite grids | discrete geometry | 2 | 1 | 1 | 1 | candidate (#30) |
| P11 | Colouring ℤ⁺ with n colours, multiples distinct, n = 195 | combinatorics | 2 | 1 | 0 | 2 | parked 2026-11-29 (#31) |
| P12 | Erdős #677: equal lcms of disjoint intervals | number theory | 1 | 2 | 1 | 0 | candidate (#37), crowded |
| P13 | Erdős #287: gaps in Egyptian fractions of 1 | number theory | 1 | 2 | 1 | 0 | candidate (#38), crowded |
| P14 | WOWII graph conjectures 61, 133, 199 | graph theory | 1 | 2 | 1 | 0 | candidate (#39), crowded |
| P15 | Distinct Hamming distances in the cube: N(m) = parity bound? (prospect) | combinatorics / coding | 2 | 2 | 1 | 1 | taken (#170) |
| P16 | Odd covering problem (Erdős #7): certified lcm bound beyond 10⁴ (moonshot) | number theory | 2 | 2 | 2 | 2 | parked 2026-12-01 (#193) |
| P17 | Erdős–Szekeres ES(7) = 33 (Erdős #107, $500): certified classes (moonshot) | discrete geometry | 2 | 1 | 1 | 2 | candidate (#194) |
| P18 | Šoltés's problem: Wiener index stable under every vertex deletion (moonshot) | chemical graph theory | 2 | 2 | 2 | 1 | candidate (#195) |
| P19 | AME(8,4): absolutely maximally entangled state of 8 ququarts (moonshot) | quantum information | 2 | 1 | 1 | 2 | candidate (#196) |
| P20 | Football pool problem K₃(6,1) ∈ {71, 72, 73} (moonshot) | coding theory | 2 | 2 | 1 | 1 | parked 2026-12-04 (#197) |
| P21 | Busy Beaver BB(3,3): the 4 holdouts (moonshot) | theoretical computer science | 2 | 1 | 1 | 1 | candidate (#198), crowded |
| P22 | Minimum Kochen–Specker set in ℝ³: lower bound 25 (moonshot) | quantum foundations | 2 | 1 | 0 | 2 | candidate (#199) |
| P23 | Lebesgue's universal cover: certified lower bound beyond 0.8344 (moonshot) | convex geometry | 1 | 1 | 1 | 1 | candidate (#200) |

**Moonshot scout, 2026-11-29 (P16–P23).** These follow the moonshot rule in `VISION.md`
(principle 5): each has outside evidence of importance, partial wins with the record each would
beat, and a stated edge for certified search or Lean. Seven parallel scouts covered Ramsey and
graph theory, discrete geometry, additive and combinatorial number theory, extremal set theory and
coding theory, computational records, quantum information and mathematical physics, and
theoretical computer science with other sciences. Every record quoted below was read at its source
on 2026-11-29 unless marked "record not verified". Two catalogues were also searched by keyword
for solutions: the titles of the 761 preprints in the openai/math release repository (a large
September–October 2026 release claiming solutions of many famous problems), and the file tree of the
`formal-conjectures` repository. erdosproblems.com was not fetched; Erdős problem numbers and
prizes come from the `teorth/erdosproblems` mirror (Apache-2.0). The ranking puts the most
reachable partial win with a certificate first.

The leading candidates (P1–P4) are elementary, already well suited to Lean, and quiet: no citing
work or competing claims were found. Their limitation is modest value; a result would be a solid
contribution, not a headline. P6 and P7 matter more but are harder, and P7 has an active research
group.

## Candidates

### P1. Weakly consecutive sequences start or end with 1
- **Source:** Garrison, Seiler, Knowles, "Weakly Consecutive Sequences", arXiv:2401.09497 (17 Jan
  2024). https://arxiv.org/abs/2401.09497
- **Definition (verbatim, Def. 1.1):** "Let σ:[k]→[k] be a permutation … We say σ is weakly
  consecutive if, for all i,j∈[k] and integers m, if m∣σ(i) and m∣(i−j), then m∣σ(j)."
- **Statement (verbatim):** "Conjecture 5.2. Any WCS either begins or ends with the term 1 (in other
  words, σ(1)=1 or σ(k)=1). Surprisingly, we have not been able to prove this conjecture by working
  straight from the definition."
- **Open evidence:** Semantic Scholar lists no citing papers. An arXiv search for "weakly
  consecutive" returns only this paper, and a web search found nothing later (2026-11-25).
- **Known:** Conjecture 5.1 (generation from 4 seeds by 3 rules) was checked by computer up to
  k = 500. Conjecture 5.2 follows from 5.1.
- **First target:** prove 5.2 from the definition, starting from where multiples of the largest
  primes ≤ k can sit, and check it in Lean for small k by `decide`.
- **Risks:** a short arXiv-only paper, so the difficulty is unknown. It might follow quickly from a
  lemma in the paper.
- **Status:** taken (#21), slug `weakly-consecutive`. Openness re-checked 2026-11-25; notes in
  [notes/weakly-consecutive.md](notes/weakly-consecutive.md). Correction 2026-12-01 (#254): no
  longer open as far as we know; a Lean proof for every k was posted on GitHub on 2026-11-27
  (kolinhuang0427/open-math-results, unrefereed). See `LEDGER.md`.

### P2. 2-adic valuation of central coefficients (OEIS A402341)
- **Source:** https://oeis.org/A402341 (entry created 2026-11-17).
- **Statement (verbatim):** "Conjecture: for even n, the 2-adic valuation of a(n) equals
  A000120(15*n/2). Verified for n <= 1500." Here a(n) is the central coefficient of
  (1+x+…+x¹⁵)ⁿ.
- **Open evidence:** the entry has had no revision since creation, and a web search found no proof
  (2026-11-25). The scout re-checked it for even n ≤ 160.
- **Known:** the entry proves that a(n) is odd if and only if n = (16^k − 1)/15.
- **First target:** use 1+…+x¹⁵ = (1+x)(1+x²)(1+x⁴)(1+x⁸) and Kummer/Lucas-type carry arguments.
  Start with a lower bound, or one residue class of n.
- **Risks:** very new, so someone may prove it soon. It could fail beyond n = 1500.
- **Status:** taken (#22), slug `central-2adic`. Openness re-checked 2026-11-26; notes in
  [notes/central-2adic.md](notes/central-2adic.md).

### P3. Minimum modulus for valid residue sets (Fonollosa)
- **Source:** arXiv:2607.08366 (v2, 14 Jul 2026). The statement is already in Lean in
  `formal-conjectures`: `Arxiv/2607.08366/MinModulus.lean`.
- **Statement (verbatim):** "For every n ≥ 2 and every N < 2^n − 2^floor(log_2 n), no set of n
  residues is valid mod N;"
- **Open evidence:** tagged open in the repository, last touched 2026-10-29, with no PRs or issues.
  No later work was found (2026-11-25). (superseded 2026-11-27, see Status)
- **Known:** CP-SAT certifies it for n ≤ 7, and a search finds no counterexample for n ≤ 13. An
  exponential lower bound "appears to be open" (paper §8). (superseded 2026-11-27, see Status)
- **First target:** certify n = 8, every N < 248 (corrected 2026-11-27; the scout wrote 252), or prove
  any general lower bound.
- **Risks:** the author may extend the computations. n = 8 may be heavy for Lean's kernel.
- **Status:** taken (#23), slug `min-modulus`. Openness re-checked 2026-11-27; notes in
  [notes/min-modulus.md](notes/min-modulus.md). Crowded since the scout: a general bound
  N ≥ 2^{n−1} is claimed (Inal, OSF preprint, not accessed; reported with Lean proofs by third
  parties, not re-checked) and n ≤ 6 plus a slightly better bound were posted in
  Lean on 2026-11-27 (Sun16z/min-modulus-gap). For n = 8 the threshold is 248, not 252.

### P4. Periodicity of the 3-sumfree sequences S₁,d−1,2d−1
- **Source:** van Berkel, Bosma, "On t-sumfree sequences", arXiv:2609.16843 (v1 15 Sep 2026; Conjecture 4 is in v2, 11 Nov 2026).
- **Statement (verbatim):** "Conjecture 4. For every d≥3 the 3-sumfree sequence S_{1,d−1,2d−1} is
  ultimately periodic, and, with the exception of d=3 or d=5, the preperiod length is d+3 and the
  period length is d modulo 8d−1."
- **Open evidence:** Semantic Scholar lists no citations. Related 2025–26 papers treat other
  families (2026-11-25).
- **Known:** the authors say "our proof methods apply here and we are convinced the following result
  is correct, we have not written down a full proof". Theorem 19 proves a similar family by block
  induction.
- **First target:** write out the block-induction proof modelled on Theorem 19, after reading the
  residue pattern mod 8d−3 from data (the printed 8d−1 is not the modulus; see notes N3).
- **Status:** taken (#24), slug `sumfree-periodic`. Openness re-checked 2026-11-29; notes in
  [notes/sumfree-periodic.md](notes/sumfree-periodic.md). Conjecture 4 is in v2 (11 Nov 2026), not
  v1. As stated it fails numerically: for 6 ≤ d ≤ 400 the modulus is 8d − 3, not 8d − 1, and d = 4
  is also exceptional (likely a misprint); the target is the corrected statement.
- **Risks:** the authors may post the proof first. The result is modest.

### P5. Order reciprocity of prime pairs, case (3,3)
- **Source:** Costello, Korpal, arXiv:2608.03268 (4 Aug 2026); IACR ePrint 2025/150.
- **Statement (verbatim):** "(3) Are there any fixed values of (k,k′) with min(k,k′)>2 for which
  there are no pairs of primes with (k,k′)-order reciprocity?"
- **Open evidence:** no follow-up was found by web search (2026-11-25).
- **Known:** (2,2) is impossible. An exhaustive search covers primes up to the 200 millionth.
- **First target:** classify (3,3), where p ∣ Φ₃(q) and q ∣ Φ₃(p), with elementary mutual-divisibility
  arguments.
- **Risks:** the answer may simply be "pairs exist". Whether elementary methods work is untested.

### P6. Centered maximal function variation, small discrete cases
- **Source:** Hagelstein, Kosz, Stempak, arXiv:2407.06734 (v3).
- **Statement (verbatim):** "Conjecture Δ. Suppose f∈BV(ℝ). Then
  Var(Mf) ≤ Var(f) − ½||f(∞)|−|f(−∞)||." The weaker Var(Mf) ≤ Var(f) is also open.
- **Open evidence:** the only citing work, arXiv:2610.18544 (Oct 2026), gives partial results for
  characteristic functions. No full proof was found (2026-11-25).
- **Known:**
  - The conjecture holds for alternating piecewise-constant f.
  - The continuous and discrete versions are equivalent, and it reduces to nonnegative simple
    functions.
  - It holds with a constant C (Kurka), and with C = 1 for indicator functions.
- **First target:** the discrete version for 3-valued functions or small support. Run an exhaustive
  counterexample search, then try a proof for 3-step functions.
- **Risks:** long-standing, with active specialists. A general proof is unlikely.

### P7. Intersecting families of triangulations (Kalai), 10-gon
- **Source:** MathOverflow 114646 (Kalai). https://mathoverflow.net/q/114646
- **Statement (verbatim):** "Let 𝒯ₙ be the family of all triangulations on an n-gon … Let
  𝒮 ⊂ 𝒯ₙ be a subfamily of triangulations with the property that every two triangulations of 𝒮
  have a common diagonal. Problem: Show that |𝒮| ≤ |𝒯ₙ₋₁|."
- **Open evidence:** no accepted answer. Leader–Tan (arXiv 2610.39116, Oct 2026) prove only special
  cases.
- **Known:** proved for small polygons and checked by computer up to about 9 vertices
  (arXiv 1710.02518).
- **First target:** compute the largest intersecting family for the 10-gon (1430 triangulations,
  bound 429).
- **Risks:** clique-search certificates are hard to check. Leader and Tan are active right now.

### P8. Catch-Up game draws
- **Source:** `formal-conjectures`, `Paper/CatchUpConjecture.lean`.
- **Statement (verbatim):** "If T_N is even (equivalently N ≡ 0 (mod 4) or N ≡ 3 (mod 4)), then under
  optimal play the game Catch-Up({1, …, N}) ends in a draw."
- **Open evidence:** tagged open, with no PRs or issues. The literature has only computer checks for
  N ≤ 20.
- **First target:** settle N = 23, 24 by memoized search, and Lean-check the smallest new case.
- **Risks:** the state space grows like 2^N. The repo's `value` is noncomputable, so a computable
  mirror is needed.

### P9. Max queens each attacking exactly 3 (OEIS A051756)
- **Source:** https://oeis.org/A051756.
- **Statement (verbatim):** "Conjecture: a(n) = 2[(6n-2)/5] for n >= 2; verified up to n = 100."
  The upper bound is stated, without a linked proof.
- **Open evidence:** no proof found. The related exactly-one case was settled in arXiv 2608.27432
  (Aug 2026).
- **First target:** a periodic construction achieving the bound for all n, plus a written proof of
  the upper bound.
- **Risks:** the same group may do k = 3 next.

### P10. Helly numbers of composite grids
- **Source:** Dillon, arXiv:2411.10549 (Adv. Geom. 2025), Problem 1.
- **Statement (verbatim):** "Evaluate h((ℤ∖ℙ)²) and h(ℤ²∖ℙ²)."
- **Open evidence:** no citing work on these sets (2026-11-25).
- **Known:** h ≤ 18 for both.
- **First target:** a computer search for large empty convex polygons, which gives lower bounds with
  checkable certificates.
- **Risks:** a lower bound alone is minor.

### P11. Colouring ℤ⁺ so that a, 2a, …, na get distinct colours, n = 195
- **Source:** MathOverflow 26358; Caicedo–Chartier–Pach, EJC 28 (2021) P1.34.
- **Statement (verbatim title):** "Can we color Z^+ with n colors such that a, 2a, ..., na all have
  different colors for all a?"
- **Open evidence:** "the first open instance … is when n=195". Nothing newer was found.
- **First target:** a SAT search for a periodic, non-multiplicative colouring at n = 195.
- **Risks:** the search may be infeasible.

### P12–P14. Crowded candidates
Other people, including AI-assisted groups, are actively working on these. A further unreviewed
attempt would add little.
- **P12, Erdős #677** (statement from `formal-conjectures` 677.lean): the k = 3 case may already be
  covered by T. H. Chan, arXiv:2408.01306. Not yet checked.
- **P13, Erdős #287:** a public AI-generated Lean attempt exists.
- **P14, WOWII 61, 133, 199:** other groups are sweeping the WOWII conjectures.

### P16. Odd covering problem (Erdős #7): certified lcm bounds
- **Field:** number theory (covering systems). **Kind:** moonshot.
- **Statement:** is there a covering system of ℤ whose moduli are distinct, odd and greater than 1?
  Stated in Lean as `erdos_7` in Google DeepMind's `formal-conjectures`
  (`FormalConjectures/ErdosProblems/7.lean`, still `sorry`, checked 2026-11-29).
- **Evidence of importance:** an Erdős–Selfridge problem, Erdős problem #7 with a $25 prize (the
  `teorth/erdosproblems` mirror, Apache-2.0, `data/problems.yaml`: `prize: "$25"`, status
  "verifiable", checked 2026-11-29). There is a line of major partial results: Hough's solution of
  the minimum modulus problem, Hough–Nielsen, and Balister–Bollobás–Morris–Sahasrabudhe–Tiba (2022:
  no squarefree odd covering; the lcm is divisible by 9 or 15).
- **Records (checked 2026-11-29):**
  - Mian–Siddique, arXiv:2607.25628 (28 Jul 2026), titled "… Any Odd Covering of ℤ Has lcm
    Exceeding 10000". Abstract: "We present a Lean 4 formalization, checked end to end by the proof
    kernel, of the exclusion". https://arxiv.org/abs/2607.25628
  - Dai–Li–Li–Yi, arXiv:2611.15110 (11 Nov 2026): "We strengthen this necessary condition to
    divisibility by 45", and they prove that the minimum modulus of an odd distinct covering is at
    most 9. https://arxiv.org/abs/2611.15110
  - Larger uncertified searches may already go past 10⁴. Their bound was not found (record not
    verified); check this first.
- **Partial wins:**
  1. A kernel-checked bound lcm > 10⁵ (then 10⁶), beating the certified 10⁴.
  2. A Lean proof of the 45-divisibility condition, then using it to prune the search.
  3. The full problem: an odd covering (a finite, checkable object) or a proof that none exists.
- **Our edge:** every excluded lcm L is one finite certificate. The candidates (odd, abundant,
  45 ∣ L) are sparse, `formal-conjectures` already states the problem over Mathlib, and the 10⁴
  paper built its Lean bridge to accept SAT-style search output. Our exact-cover/SAT plus Lean
  pipeline fits.
- **Open-status evidence:** both 2026 papers state the problem is open, and `erdos_7` is still
  `sorry`. arXiv and web searches for "odd covering system" in 2026 found nothing later
  (2026-11-29).
- **First target:** reproduce the 10⁴ exclusion, then a certified exclusion of every odd abundant
  L ≤ 10⁵ with 45 ∣ L, with LRAT proofs for the hard L.
- **Risks:** two groups were active in Jul–Nov 2026. If uncertified searches already exceed 10⁵,
  the gain is certification only.
- **Status:** parked 2026-12-01 (#193), slug `odd-covering`. Finding PR #256. Openness re-checked 2026-11-30; notes in `notes/odd-covering.md`.

### P17. Erdős–Szekeres ES(7) = 33 (happy ending problem, Erdős #107)
- **Field:** discrete geometry. **Kind:** moonshot.
- **Statement:** every set of 33 points in the plane, no three collinear, contains 7 points in
  convex position. The general conjecture is ES(n) = 2ⁿ⁻² + 1, stated in Lean as `erdos_107` in
  `formal-conjectures` (`ErdosProblems/107.lean`, `sorry`, checked 2026-11-29).
- **Evidence of importance:** Erdős problem #107, `prize: "$500"` in the `teorth/erdosproblems`
  mirror (checked 2026-11-29), and one of the best-known problems in combinatorial geometry.
  Dumitru, arXiv:2512.24061 (30 Dec 2025): "The determination of ES(7) is the first open case of
  the planar Erdős--Szekeres problem". https://arxiv.org/abs/2512.24061
- **Records (checked 2026-11-29):**
  - ES(6) = 17 (Szekeres–Peters 2006; SAT re-verifications by Marić and by Scheucher).
  - For 33 points there is only Dumitru's preprint (v1): UNSAT certificates for some "anchored
    subfamilies", with heavy-tailed solver times. It does not say which subfamilies remain.
  - The related empty-hexagon number h(6) = 30 (Heule–Scheucher, arXiv:2403.00737, about 17,300
    CPU hours, DRAT proof) has a Lean-verified encoding (Subercaseaux et al., ITP 2024).
- **Partial wins:**
  1. Certified UNSAT (LRAT, with a Lean-checked encoding) for a named class of 33-point sets, such
     as a fixed hull size or convex-layer profile, beyond the classes Dumitru covered.
  2. A fully certified ES(6) = 17 with a Lean-checked encoding, if not already done (check).
  3. The full value ES(7) = 33.
- **Our edge:** a verified pipeline exists to adapt: orientation encodings, DRAT/LRAT, and the Lean
  check of the hexagon encoding. Each class is a separate, checkable certificate.
- **Open-status evidence:** searches for ES(7) SAT work in 2025–2026 found only Dumitru and an
  encoding paper (arXiv:2604.20120) that does not claim ES(7) (2026-11-29).
- **First target:** port the Lean-verified hexagon encoding to convex 7-gons, certify one
  structural class at 33 points, and measure how the cost scales.
- **Risks:** the full case is probably orders of magnitude beyond 17k CPU hours. The value comes
  from certified classes and the verified encoding.
- **Status:** candidate (#194).

### P18. Šoltés's problem: graphs whose Wiener index survives every vertex deletion
- **Field:** chemical graph theory (the Wiener index comes from chemistry). **Kind:** moonshot.
- **Statement (MathWorld, verbatim):** "The Šoltés problem asks for all connected graphs that keep
  the same Wiener index after deletion of any graph vertex", each deletion leaving a connected
  graph. C₁₁ is the only known example. https://mathworld.wolfram.com/SoltesProblem.html
- **Evidence of importance:** posed by Šoltés (1991), with a line of partial results (Knor,
  Majstorović, Škrekovski; Bok, Jedličková, Maxová; Dobrynin; Cambie). MathWorld: "The existence of
  another example remains open."
- **Records (checked 2026-11-29):**
  - Largest fraction of Šoltés vertices in a graph other than C₁₁: 4/5. Dobrynin, arXiv:2611.09416
    (6 Nov 2026), gives a 4-regular graph on 2400 vertices with 1920 Šoltés vertices, improving
    2/3. MathWorld states the same construction.
  - Searches (arXiv:2303.11996): among vertex-transitive graphs on fewer than 48 vertices, and
    cubic vertex-transitive graphs up to 1280 vertices, the only Šoltés graph is C₁₁. The same
    paper conjectures that every Šoltés graph is vertex-transitive.
- **Partial wins:**
  1. A graph with a Šoltés fraction above 4/5 (a finite, checkable construction).
  2. Extending the vertex-transitive search (Cayley graphs or circulants on 48 or more vertices),
     or a proof that no circulant other than C₁₁ works.
  3. The moonshot: a second Šoltés graph, or a proof that C₁₁ is the only one.
- **Our edge:** the checker (W(G − v) for every v) is a few lines and runs in Lean by `decide` for
  small graphs. Searches over circulants and Cayley graphs need modest compute, and "no circulant
  works" is a number-theoretic statement Mathlib can state.
- **Open-status evidence:** MathWorld (checked 2026-11-29) and the 2023–2026 arXiv papers; no
  second example found.
- **First target:** an exhaustive check of circulants C_n(S) up to n ≈ 200, plus structured
  product constructions aimed past 4/5.
- **Risks:** the answer may be "only C₁₁", which needs a real proof idea. A fraction improvement
  has modest value.
- **Status:** candidate (#195).

### P19. AME(8,4): an absolutely maximally entangled state of 8 ququarts
- **Field:** quantum information (quantum codes). **Kind:** moonshot.
- **Statement:** is there a pure state on (ℂ⁴)^⊗8 that is maximally mixed on every set of 4
  parties? Equivalently, a pure ((8,1,5))₄ quantum code.
- **Evidence of importance:** Problem 35 of the IQOQI Vienna Open Quantum Problems list
  (https://oqp.iqoqi.oeaw.ac.at/?p=536, checked 2026-11-29): "AME states of 8 ququarts and of 7
  quhex systems are among the smallest unresolved cases." The 2022 resolution of AME(4,6) drew wide
  attention.
- **Records (checked 2026-11-29):**
  - Shi–Zhang–Zhao–Li, arXiv:2608.01011 (2 Aug 2026): "an absolutely maximally entangled state of
    seven qudits exists if and only if the local dimension satisfies d≥3". This settles the 7-quhex
    case and leaves AME(8,4).
  - arXiv:2604.25790 says an AME state on (ℂ⁴)^⊗8 "has not been found yet".
  - The Huber–Wyderka AME table did not render; record not verified there.
- **Partial wins:**
  1. A complete, certified search showing that no stabilizer AME(8,4) exists (additive over GF(4),
     or over ℤ₄), or finding one.
  2. Non-existence of AME(8,4) states with given weight enumerators, by shadow or quantum
     MacWilliams LP with rational dual certificates.
  3. The full answer.
- **Our edge:** existence is exact linear algebra over a finite field. Non-existence by LP/SDP
  gives rational certificates Lean can check, as in the earlier AME(4,2) and AME(7,2) proofs.
- **Open-status evidence:** two 2026 preprints treat it as open; no construction or impossibility
  proof found in arXiv and web searches (2026-11-29).
- **First target:** check whether stabilizer AME(8,4) states are already classified (graph-state
  searches over GF(4)). If not, run that classification with certificates.
- **Risks:** an active 2026 area; the stabilizer case may already be settled in a paper not found.
- **Status:** candidate (#196).

### P20. The football pool problem K₃(6,1)
- **Field:** coding theory (covering codes). **Kind:** moonshot.
- **Statement:** K₃(n,1) is the least size of a ternary code of length n with covering radius 1:
  the fewest football-pool bets on n matches that guarantee one with at most one wrong result.
  Determine K₃(6,1).
- **Evidence of importance:** the football pool problem is a classical problem of covering-code
  theory (Taussky–Todd 1948; the Cohen–Honkala–Litsyn–Lobstein monograph), with a long history of
  bounds by integer programming and large computations.
- **Records (checked 2026-11-29):** Kéri's tables of bounds on K₃(n,R)
  (http://old.sztaki.hu/~keri/codes/3_tables.pdf, last updated 2011) give n = 6, R = 1 as 71–73.
  The key attributes the lower bound to Linderoth–Margot–Thain (2007) and the upper bound to
  Laarhoven–Aarts–van Lint–Wille (1989). Wikipedia's covering-code table agrees. No 2012–2026
  improvement found.
- **Partial wins:**
  1. K₃(6,1) ≥ 72 with a checkable proof (LRAT, or an exact ILP certificate).
  2. A 72-word code (checkable on sight).
  3. The exact value.
- **Our edge:** the space is small (3⁶ = 729 words), both directions are certifiable, and Lean 4
  certificate infrastructure for K_q(n,R) already exists (Florath, arXiv:2606.09600, June 2026,
  "not new record bounds"). The 2007 lower bound used high-throughput integer programming, so a
  SAT attack with symmetry breaking is a genuinely different method.
- **Open-status evidence:** Kéri's tables, Wikipedia, and searches for 2024–2026 papers on
  K₃(6,1) (2026-11-29). Gijswijt–Polak (arXiv:2504.01932) moved other entries but not this one.
- **First target:** reproduce 71 with a certificate, then attack 72 with SAT plus LRAT, using the
  known structural lemmas on how codewords distribute.
- **Risks:** the bound 71 needed large computation in 2007, and 72 may be much harder.
- **Status:** parked 2026-12-04 (#197), slug `football-pool`. Openness re-checked 2026-12-03; notes in
  `notes/football-pool.md`.

### P21. Busy Beaver BB(3,3): decide the remaining holdouts
- **Field:** theoretical computer science (computability). **Kind:** moonshot.
- **Statement:** determine BB(3,3), the longest running time of a halting 3-state, 3-symbol Turing
  machine started on a blank tape. This needs a proof, for every machine that does not halt, that
  it never halts.
- **Evidence of importance:** the Busy Beaver problem (Radó 1962). The bbchallenge collaboration's
  2024 determination of BB(5), with a Coq proof, was widely reported. BB(3,3) and BB(2,5) are the
  next named targets.
- **Records (https://wiki.bbchallenge.org/wiki/BB(3,3), checked 2026-11-29):** "The 3-state,
  3-symbol Busy Beaver problem, BB(3,3), is unsolved." The holdout lists were united at 4 machines
  on 29 Nov 2026: #829 (Bigfoot, a cryptid), #397 ("similar to Wily Coyote"), #153 (equivalent to
  #758, a potential cryptid) and #531 (equivalent to #532, Wily Coyote). BB(2,5) has 37 holdouts
  (wiki, 3 Nov 2026).
- **Partial wins:**
  1. A Lean (or Rocq) non-halting proof for #397 or #531, reducing BB(3,3) to its cryptids.
  2. Non-halting proofs for non-cryptid BB(2,5) holdouts.
  3. The full value. This needs Bigfoot, which encodes a Collatz-like question, and is probably
     out of reach.
- **Our edge:** each win is one short, independently checkable proof about one machine, and the
  community already accepts Lean proofs. Compute needs are small.
- **Open-status evidence:** the wiki pages above, edited 29 Nov 2026.
- **First target:** study #531 (Wily Coyote) and write a Lean proof that it never halts.
- **Risks:** very crowded and fast-moving; AI-assisted Lean proofs were accepted in Nov 2026.
  Check the wiki and the community chat for claims before starting. The remaining machines are
  left because they are hard.
- **Status:** candidate (#198).

### P22. Minimum Kochen–Specker set in dimension 3
- **Field:** quantum foundations (contextuality); a combinatorial SAT problem. **Kind:** moonshot.
- **Statement:** what is the least number of vectors in a Kochen–Specker set in ℝ³? Equivalently,
  the smallest orthogonality graph that is embeddable in ℝ³ and has no 010-colouring.
- **Evidence of importance:** a 30-year history of improving bounds: ≥ 18 (Arends et al. 2009),
  ≥ 22 (Uijlen–Westerbaan 2016), then ≥ 23 and ≥ 24 (Li–Bright–Ganesh, AAAI and IJCAI 2024;
  Kirchweger–Peitl–Szeider independently). The smallest known set has 31 vectors (Conway–Kochen).
- **Records (checked 2026-11-29):**
  - Li–Bright–Ganesh, arXiv:2306.13319 (v7, 9 Apr 2024): "Our method shows that a KS system in 3D
    must contain at least 24 vectors"; the order-23 certificate is 40.3 TiB.
    https://arxiv.org/abs/2306.13319
  - Upper bound 31 (Conway–Kochen): cited in these papers; record not verified at the primary
    source.
  - Related restricted result, arXiv:2604.19947 (Apr 2026): Schütte's 33-ray set is the smallest
    3D KS set containing the complete 25-ray SI-C set.
- **Partial wins:**
  1. A certified lower bound of 25.
  2. Restricted minima (KS sets containing a fixed small substructure), as in arXiv:2604.19947.
  3. A much smaller certificate for order 23 or 24 (a faster certified method).
- **Our edge:** SAT plus computer algebra with DRAT certificates, and embeddability checked by
  exact algebra.
- **Open-status evidence:** no bound of 25 or more found in arXiv and web searches for 2025–2026
  (2026-11-29).
- **First target:** a restricted-minimum result in the style of arXiv:2604.19947, as a stepping
  stone, and an estimate of the cost at order 24.
- **Risks:** going from 23 to 24 already took a 40 TiB certificate, so ≥ 25 may be beyond our
  compute. Two expert groups are active.
- **Status:** candidate (#199).

### P23. Lebesgue's universal covering problem: a certified lower bound
- **Field:** convex geometry. **Kind:** moonshot.
- **Statement:** find the least area of a convex set in the plane that contains a congruent copy
  of every set of diameter 1.
- **Evidence of importance:** posed by Lebesgue in 1914, a classical named problem with a century
  of improved bounds (Pál, Sprague, Hansen, Baez–Bagdasaryan–Gibbs, Brass–Sharifi).
- **Records (checked 2026-11-29):**
  - Lower bound: Mishra, arXiv:2608.30538 (v2, 1 Sep 2026, unrefereed): "We prove that every
    convex universal cover has area at least 0.8344", "improving on 0.832, published in 2005, and
    0.833, in a 2026 preprint". The computation is "recorded as a certificate of 486,799,600 nodes
    and checked by a verifier independent of the search." https://arxiv.org/abs/2608.30538
  - Upper bound: 0.8440935944 (Gibbs 2018); record not verified at the primary source.
- **Partial wins:**
  1. An independent, exact-arithmetic verification of the 0.8344 bound, ideally checked in Lean.
  2. A certified lower bound above 0.8344.
- **Our edge:** interval branch-and-bound produces exactly the kind of certificate we can check
  independently, and the reduction (to a family built from a disc, a triangle and a pentagon) is
  finite-dimensional.
- **Open-status evidence:** arXiv:2608.30538 states the problem is open; no later bound found
  (2026-11-29).
- **First target:** read the reduction in arXiv:2608.30538 and re-check its certificate with exact
  rational interval arithmetic.
- **Risks:** the record is unrefereed and moving fast. The gap to the upper bound is about 0.01 and
  needs new ideas, not only more nodes.
- **Status:** candidate (#200).

## Rejected
- **Solved:**
  - hypercontractivity on ℤₙ (arXiv:2605.30867);
  - 3-subsumfree Conjectures 5 and 6 (arXiv:2606.17447, 2609.16843);
  - OEIS A226898 (proved, Nov 2026);
  - MO 93656 (Chan–Kontorovich–Pak);
  - Norine's path version (2026 preprints).
- **Crowded or a resolution already claimed:**
  - Erdős #458, #307 and #850;
  - Erdős #686 and #506 (active resolution attempts);
  - Dean k = 5;
  - WOWII 72, 84, 96 and 372;
  - TxGraffiti 3;
  - the unfair 0-1 polynomial conjecture.
- **No tractable target:**
  - Euler's 8n+3 conjecture;
  - OEIS A061220;
  - Alzer–Berg Conjecture 23 (Lean fit 0);
  - MathOverflow 512119 (computation only).
- **Moonshot scout, 2026-11-29 (no issue):**
  - Hadwiger–Nelson: the openai/math preprint "The Euclidean plane is not five-colorable"
    (23 Sep 2026), with a Lean proof linked from `formal-conjectures` (`ErdosProblems/508.lean`,
    now stating 6 ≤ χ(ℝ²) ≤ 7), takes away the 6-chromatic moonshot; smaller 5-chromatic graphs
    would now be minor.
  - Mutually unbiased bases in dimension 6: openai/math preprint "The maximum number of mutually
    unbiased bases in dimension six" (24 Sep 2026).
  - Hadamard order 668: constructions announced (arXiv:2610.27175 reports all orders below 2000).
  - Erdős #1 (distinct subset sums): disproved in Lean (teorth mirror, 2026-09-03).
  - Borsuk's conjecture, smallest dimension: crowded (dimension 63 finite, 2026; a 9-dimensional
    continuous counterexample in openai/math).
  - Heilbronn n = 10, kissing numbers, Turán's (3,4) conjecture, union-closed sets, sunflowers,
    the Sidon constant, the minimum-overlap constant, the lonely runner conjecture (claims up to 17
    runners), Schur S(6) and weak Schur WS(5) lower bounds, A(17,4), EFX for 4 agents, 3×3
    matrix multiplication rank, SIC-POVMs, quantum code tables: crowded, with new records in
    Sep–Nov 2026.
  - Small Ramsey numbers R(3,10), R(4,6), R(5,5), R(3,3,3,3), Conway's 99-graph, the Moore graph
    of degree 57, Costas arrays of order 32, sorting-network size s(13), Golomb rulers: no partial
    win within this project's compute (records need very large searches).
  - Cap set in F₃⁷ (upper bound 288 rests on an unrefereed preprint), the Martin–Thatte agreement
    subtree conjecture (record not verified), minimal superpermutation a(6) (an unrefereed claim of
    872 to audit; kept as an option, not a moonshot).
