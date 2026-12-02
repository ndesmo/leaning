# Odd covering (Erdős #7): literature pass 2, 2026-11-30

Purpose: decide whether our unreviewed claim "no odd distinct covering has lcm ≤ 11,486,474, via the Lemma A product measure" (lp/SUMMARY.md) is new, and record what is known.
All downloaded content was treated as data. Quotes are verbatim from the source text (HTML converted to text; the maths markup is flattened, so subscripts and superscripts appear inline).

## Verdict

**Not new, neither the bound nor the method.**

- The exact number has already been posted publicly. Öztürk (erdosproblems.com #7 forum, 18 Aug 2026; ResearchGate preprint 412442828) claims "No covering system with distinct odd moduli > 1 has lcm below 11,486,475". The method is "two volume bounds on the CRT product grid formed by the survivors of the prime-power classes". He names 11,486,475 = 3³·5²·7·11·13·17 as the wall. That is our Lemma A idea, our bound and our wall.
- The method has been published at least twice before, and once formalised in Lean:
  - Hackmon (Zenodo, 10 Apr 2026) uses a "weight function method": "Moduli are partitioned into prime-power towers and composites", "the towers define a 'weight region' W in Z/LZ via CRT", followed by a union bound.
  - Wu & Claude Fable 5.1 (GitHub rw762-sketch/Open-Math-problem, Nov 2026) call it the "tower certificate". It is the CRT product of the survivor sets mod p^e plus a union bound, kernel-checked in Lean. Their README says every first-order method (tower; sieve plus McNew–Setty inclusion–exclusion; BBMST as written) "stops at 11 486 475".
  - The exponent-free limit of Lemma A is exactly the Berger–Felzenbaum–Fraenkel (1986–87) condition ∏(p−1)/(p−2) − Σ1/(p−2) > 2 (quoted via Guo–Sun below). Our check: in Lemma A with k_q = e_q → ∞, T_q → 1 + 1/(q−2) and F_q → 1/(q−2), so V → ∏(q−1)/(q−2) − 1 − Σ1/(q−2).
- The state of the art is far above 1.1·10⁷:
  - Wu: lcm ≥ 1,527,701,175. Lean, kernel only, no native_decide according to the README. The repo's CI was green on 2026-11-21. We have not rebuilt it.
  - Schroeder (Zenodo, Sep 2026) claims ω(lcm) ≥ 9 and lcm ≥ 9,704,539,845 with a Lean package. This is unchecked, by Wu and by us.
- What we might still be able to claim:
  - an independent re-derivation;
  - our tree-splitting measure, if it is *pointwise* sharper than Wu's uniform-on-survivors T(L). Wu's T(L) alone first fails at 6,891,885, while ours first fails at 11,486,475, so ours is stronger than his tower certificate alone. It only matches Öztürk's claimed wall and Wu's combined first-order wall.
  - Lemma P and the DLLY-style distortion certificates in fiber/ and distortion/ were not checked against Wu's "distorted tower" and Schroeder in this pass. **Check those against Wu's Hybrid/ before any claim.**

## 1. McNew & Setty, arXiv:2507.23041 (v1 30 Jul 2025, v2 10 Feb 2026), "On the densities of covering numbers and abundant numbers"

- Definition (abstract): covering numbers are "integers n for which there exists a distinct covering system where every modulus divides n". There is **no oddness restriction**: moduli are distinct and greater than 1, of any parity.
- Main results:
  - Thm 2.1: "The set 𝒞 of covering numbers has a natural density, and 0.103230<d⁡(𝒞)<0.103398."
  - Thm 2.2: abundant-number density bounds.
  - Thm 2.3: an upper bound on the count of primitive covering numbers.
- Section 7, classification: "In this way we are able to identify all of the primitive covering numbers less than n=773500=22×53×7×13×17, the smallest number for which our MIP solver has not (yet) been able to give an answer. With the exception of 773500, we determine all primitive covering numbers less than 1000000, which are listed in Table 2." Note that 773500 = 2²·5³·7·13·17, which is even.
- Section 7 pipeline: steps (1)–(5), with step (2) "If h⁡(n)≤2 then n is not a covering number" and step (5) "we construct an integer (binary) program of boolean variables with constraints that are satisfiable if and only if n is a covering number. We then ask the [14] MIP solver". The solver is Gurobi (App. B). **The pipeline does not skip odd n.**
- Section 1.2 on odd numbers:
  - Conj. 1.2 (Erdős–Selfridge): "There are no odd covering numbers."
  - "While the conjecture remains open, recent advancements [18, 2] show that any odd covering number would necessarily be divisible by 9 or 15, and furthermore that there are no odd squarefree covering numbers." Here [18] is Hough–Nielsen 2019 and [2] is BBMST 2022.
- Section 5: "integers n coprime to 6, which we know cannot be covering numbers after the work of Hough and Nielsen [18]".
- Table 2 caption: "All primitive covering numbers (and candidates) up to one million, and how this was determined. … Note the status of 773500 is not known." I parsed every n in Table 2, and **every entry is even**.
- What this gives us: the paper states no odd bound explicitly. Implicitly, its complete classification below 10⁶ (exception 773500 is even) contains no odd primitive covering number. So it implies, uncertified (MIP), that **no odd covering number is < 10⁶**, i.e. odd lcm ≥ 10⁶. Its inequality (10) via c′(n) is, according to Wu's README, "numerically, a stronger necessary condition than the tower certificate on odd numbers: evaluated on odd non-deficient numbers it first fails at 11486475 … so it would informally give lcm > 11486474, but no odd bound is stated there". Wu adds that Lemma 4.10 behind it has "no written proof" (PROGRESS.md §3b).

## 2. Mian & Siddique, arXiv:2607.25628 (v1 28 Jul 2026, the only version)

- Title: "Kernel-Checked Exclusions for the Erdős-Selfridge Odd Covering Problem: Any Odd Covering of ℤ Has lcm Exceeding 10000".
- Abstract: "The mathematical content is known -- the density argument is folklore, and far larger uncertified classifications of covering numbers exist -- so the contribution is epistemic rather than mathematical".
- §1: "McNew and Setty [8] classified covering numbers — the N for which some covering system uses distinct moduli >1 dividing N — up to 10⁶, using an optimization-solver pipeline." Also: "McNew–Setty's solver-based classification reaches covering numbers up to 10⁶, far beyond our range."
- §2.2: their capacity certificates "dispose of all 23 odd abundant N<10⁴ but … not of the first three unexcluded odd abundant numbers (10395, 12285, 17325)".
- §7 Limitations: "extending the certified bound past 10⁴ by this route requires a sharper certificate (natural candidates: charging prime-power towers rather than one prime per coprime slot, or a formalized LP/SAT consumption path …)".
- What this gives us: there is no product measure. The paper *proposes* prime-power towers as the next step. That idea was carried out by Wu, Öztürk and us.

## 3. Dai–Li–Li–Yi, arXiv:2611.15110 (v1 11 Nov 2026), "On the moduli of distinct covering systems"

- Abstract: "Balister, Bollobás, Morris, Sahasrabudhe, and Tiba proved that the least common multiple of the moduli in any distinct covering system with odd moduli is divisible by 9 or 15. We strengthen this necessary condition to divisibility by 45 and prove that the minimum modulus of an odd distinct covering system is at most 9."
- Thm 1.1: "If every modulus in a distinct covering system is odd, then 45|Q." Q is defined as "Q=lcm⁡(𝒟)".
- Thm 1.2: "If every modulus in a distinct covering system is odd, then at least one modulus is at most 9."
- §1: "Theorem 1.1 immediately yields an alternative proof of their theorem since 9|Q." The theorem referred to is BBMST's result that there is no odd squarefree covering. This means **v₃(Q) ≥ 2, so Q is not squarefree**.
- §4: "Suppose for contradiction that 9∤Q. Then v3​(Q)=1." … "Thus 9|Q."
- Thm 1.3: m < 14000 in general, and m ≤ 7 for squarefree moduli.
- What this gives us: there is **no numerical lcm lower bound** in this paper (grep for "lcm" and powers of 10 found none). It is the distortion method plus "independent random exponents". Both of the statements we were asked to check, "some modulus ≤ 9" and "45 | Q", are confirmed.

## 4. Other sources

- **BBMST, arXiv:1811.03547**, "On the Erdős Covering Problem: the density of the uncovered set":
  - Thm 1.4: "Let 𝒜 … with distinct moduli that covers the integers, and let Q=lcm⁡(D) … Then either 2∣Q, or 9∣Q, or 15∣Q." They add: "we are unable to prove that a single d∈D has 15∣d in this last case."
  - Also: "our method does not seem to be strong enough to resolve the Erdős–Selfridge problem".
- **BBMST, arXiv:1901.11465**, "The Erdős-Selfridge problem with square-free moduli". Abstract: "if in addition one assumes the moduli are square-free, then there must be an even modulus."
- **Hough–Nielsen, arXiv:1703.02133**. Thm 1: "Every distinct covering system of congruences has a modulus divisible by either 2 or 3." The paper also says: "Empirically, the barrier to ruling out an odd covering using the current method is that the optimal application in the initial stage can only accommodate a few primes". It gives no lcm bound.
- **Guo–Sun, arXiv:math/0412217** (Adv. Appl. Math. 2005).
  - Abstract: "…with n_1,...,n_k all square-free, then the least common multiple of n_1,...,n_k has at least 22 prime divisors."
  - §1 quotes BFF for general odd moduli: "Berger, Felzenbaum and Fraenkel ([1] and [2]) obtained some necessary conditions … one of which is the inequality ∏t=1rpt−1pt−2−∑t=1r1pt−2>2, where p1,…,pr are the distinct prime divisors of NA." That is, ∏(p−1)/(p−2) − Σ1/(p−2) > 2.
  - The squarefree version: ∏p/(p−1) − Σ1/(p−1) ≥ 2, giving r ≥ 11. Simpson–Zeilberger (1991) get 18 primes.
  - Guo–Sun's proof is itself a CRT product of uniform measures on avoided residue sets R_t plus a union bound (§2: "Define X={x∈[0,N−1]:the remainder of x mod pt lies in Rt …}. Then |X|=∏|Rt| by the Chinese Remainder Theorem"). This is the squarefree ancestor of Lemma A.
  - Our computation (not from a source): BFF alone forces ω(Q) ≥ 5 and rad(Q) ≥ 15015 = 3·5·7·11·13, so Q ≥ 45045 with 9 | Q.
- **Hackmon, Zenodo DOI 10.5281/zenodo.19495464** (10 Apr 2026, not peer-reviewed), "On Odd Covering Systems with Few Prime Factors":
  - "I prove that no covering system with distinct odd moduli can have its least common multiple supported" "on at most four distinct odd primes (for arbitrary exponents)."
  - "Moduli are partitioned into prime-power towers and composites", "the towers define a "weight region" W in Z/LZ via CRT," "a union bound shows the composites cover at most an R-fraction of W" "with R = 41/45 < 1 for the worst-case prime set {3,5,7,11}."
  - **This is the same product-measure and union-bound method as Lemma A, per prime support.**
- **Öztürk**, erdosproblems.com/forum/thread/7 (comment of 18 Aug 2026), preprint ResearchGate 412442828. I did not read the preprint itself.
  - "two volume bounds on the CRT product grid formed by the survivors of the prime-power classes — all checkable in exact rational arithmetic with no search. Main outcomes:(1) No covering system with distinct odd moduli > 1 has lcm below 11,486,475 (extending an earlier search-based 2*10^6 computation, now search-free).(2) … u(3^a 5^b 7^c) >= 1 for all exponents"
  - "the first uncertified one is 11,486,475 = 3^3·5^2·7·11·13·17".
  - The author also created OEIS A399152 (20 Aug 2026). It gives the minimum number of uncovered residues mod 2n+1 and does not mention an lcm bound.
- **Wu & Claude Fable 5.1, github.com/rw762-sketch/Open-Math-problem** (created 2 Nov 2026, last push 21 Nov 2026, CI "Lean proofs" success). README:
  - "**every covering system of ℤ with odd, distinct moduli `> 1` has lcm of moduli `≥ 1 527 701 175`.** Checked by the Lean kernel alone (axioms `propext, Classical.choice, Quot.sound`; no `native_decide`, no `sorry`)".
  - "Tower certificate. If ∑_{d∣L, ω(d)≥2} ∏_{p∣L} min(p^{e_p−v_p(d)}, u_p)/u_p < 1, no covering system with distinct moduli > 1 has lcm L", with u_p = p^{e_p} − (1+…+p^{e_p−1}). Its first failure is 6891885.
  - `odd_covering_lcm_gt_6891884_kernel` (tower only) and `five_primes_of_odd_covering`.
  - "First-order sieve bounds … stop at `11486475 = 3³·5²·7·11·13·17`. The distorted tower certificate gets past that wall".
  - PROGRESS.md §1: "the classical BFF condition … is the exponent‑free limit of the tower certificate".
  - §3 credits Hackmon: "The method should be credited as independently found there first."
- **Schroeder, Zenodo DOI 10.5281/zenodo.22759614** (13 Sep 2026, v1.0.1, 15 Sep), "Nine Prime Divisors in Odd Distinct Covering Systems". It claims ω(lcm) ≥ 9 and lcm ≥ 9,704,539,845, with a Lean package. I read the landing page only.
  - The forum post (15 Sep 2026) also claims "noncoverage whenever ω(m_i)≤3 for every modulus".
  - Wu's summary: "by excluding the squarefree rank-9 case with a product-measure union bound, N ≥ 9 704 539 845". Not independently checked.
- **Rafik, Zenodo 18360978** (24 Jan 2026). Theorem 5: "If a distinct covering system with all moduli odd exists, then its overall modulus L satisfies L ≥ 945." This is folklore.
- **Cummings–Filaseta–Trifonov, arXiv:2211.08548**: squarefree minimum modulus ≤ 118 by distortion. No lcm bound.
- **Harrington–Sun–Wong, arXiv:2104.00602**, and **arXiv:2507.16135**: variants where one odd modulus may repeat. No lcm bound for the distinct case.
- **Not consulted:** Krukenberg's 1971 thesis, which is unpublished; secondary sources cite only minimum-modulus results and Krukenberg's lemmas. Nielsen 2009 and Owens 2014 are constructions with large minimum modulus, not odd ones.
- **No source proves anything stronger than 45 | Q structurally.** DLLY gives v₃(Q) ≥ 2 and 5 | Q.

## 5. Status as of late 2026

The problem is still **open**:
- erdosproblems.com/7 (fetched 2026-11-30, "last edited 22 January 2026") lists no solution, has "Proof claims (0)" and says "The ability to post new comments has been suspended."
- DLLY (Nov 2026) and all 2026 preprints call the problem open.
- Failed or unaccepted 2026 "proofs":
  - The forum attempt by "jinooklee" (May 2026). Its axiom was shown false ("sieveProd, as defined, has to be at least 1").
  - The Archivara/Aristotle "candidate solution" (Jan 2026), which has axioms and unresolved gaps.
- Schroeder's rank-9 claim is unreviewed. Schroeder himself writes: "The unrestricted conjecture remains open."

## Search scope (2026-11-30)

- **Fetched directly:**
  - arXiv abstracts, HTML and full text for 2507.23041v2, 2607.25628v1, 2611.15110v1, 1811.03547 and 1901.11465 (ar5iv), 1703.02133, math/0412217, 2104.00602, 2507.16135, 2607.19029;
  - Zenodo 18360978 (PDF read), 19495464, 22759614 (landing pages);
  - erdosproblems.com/7 and /forum/thread/7;
  - OEIS A399152;
  - the rw762-sketch/Open-Math-problem repo (README, docs/PROGRESS.md, docs/references/H26, S26, O26) through the GitHub API.
- **Web searches:**
  - "odd covering system distinct moduli lower bound least common multiple 2026"
  - "Erdős Selfridge odd covering problem arXiv 2026 preprint"
  - "Krukenberg thesis 1971 covering sets odd moduli lcm prime factors necessary condition"
  - "\"odd covering\" \"lcm\" lower bound covering numbers computation 10^7 OR 10^8 distinct odd moduli"
  - "Guo Sun On odd covering systems with distinct moduli arXiv"
  - "Cummings Filaseta Trifonov 2025 … 118"
  - "Berger Felzenbaum Fraenkel necessary condition odd incongruent covering …"
  - "odd covering problem Erdős #7 covering numbers odd abundant exclusion computational search lcm"
  - "Öztürk Closed-form nonexistence certificates for odd covering systems"
  - "\"odd covering\" 11486475"
- **Not read:** Öztürk's preprint (ResearchGate), Schroeder's PDF and Lean package, Hackmon's PDF, the BFF originals (Acta Arith. 45, 48), Simpson–Zeilberger, and the Krukenberg thesis.
