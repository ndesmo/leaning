# NOTES: the odd covering problem (Erdős #7)

Moonshot issue #193 (P16 in PROBLEMS.md). Slug `odd-covering`.

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical: …],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

## Statement

Is there a covering system of ℤ, i.e. finitely many classes a_i mod d_i whose union is ℤ, with
the d_i distinct, odd and > 1? Write Q for the lcm of the moduli. A covering with lcm Q is a
covering of ℤ/Q by distinct divisors > 1 of Q, so "no covering of ℤ/L" for L excludes every
covering whose lcm divides L. A necessary condition is Σ_{d|L, d>1} 1/d ≥ 1, i.e. σ(L) ≥ 2L.

## Literature (checked 2026-11-30)

- **Literature (re-checked 2026-12-03, #292; quotes, verdicts and scope in
  `search/odd-covering/LITERATURE-pass8.md`):**
  - Citations behind OC5/OC6 and their credit and comparison lines: Wu (lcm ≥ 1,527,701,175,
    Lean, 2 Nov 2026), Schroeder (ω ≥ 9 and lcm ≥ 9,704,539,845, published 13 Sep 2026),
    Hackmon (four primes, Apr 2026), Mian–Siddique (lcm > 10000, Thm 4.4, the stragglers 10395,
    12285, 17325), Dai–Li–Li–Yi (Thms 1.1, 1.2), McNew–Setty (Table 2: all 95 entries even; see
    the Lemma 4.10 caveat below) and
    the Berger–Felzenbaum–Fraenkel inequality in Guo–Sun §1 are **confirmed** against their texts.
  - **Corrected:** the BFF inequality is the *exponent-free* limit of Lemma A (all exponents → ∞),
    up to the strictness of the inequality: the limit gives ≥ 2, while BFF as quoted is strict
    (> 2). Guo–Sun quote it for odd coverings with no squarefree assumption. The bullet below said
    "squarefree limit".
  - **Not accessed:** Öztürk's forum post and preprint (erdosproblems.com disallows Claude's
    agents; ResearchGate not tried). The 11,486,475 claim is corroborated only at second hand
    (Wu's `docs/references/O26.md`, Gokalp's Zenodo 24587641 v1 abstract). The text of Dhaene et
    al. 2002 (paywalled; no open copy found), so the "Thm 3" in `floor/SUMMARY.md` is now marked
    unchecked. The Lean `multi_stage`/`convex_comparison_real` no longer need it. Meilijson–Nádas
    1979: abstract only.
  - **Novelty of OC6:** an lcm bound ≥ 1.2·10¹⁴, or a resolution, was not found in the works
    searched (`search/odd-covering/LITERATURE-pass8.md`), 2026-12-03: arXiv, Zenodo, GitHub repos
    and issues, formal-conjectures, the teorth/erdosproblems mirror, web search, and the
    AI-result announcements and trackers (DeepMind, OpenAI, Harmonic, Math Inc.; Wikipedia's AI
    list, FrontierMath Erdős, Tao's AI-contributions wiki, which logs only an "Incorrect proof
    found" for #7; survey preprints). erdosproblems.com itself was not read. New
    since pass 4: Gokalp v2 (Zenodo 24739895, 2 Dec 2026) claims Q ≥ 10⁸ in Lean and Q ≥ 10¹⁰
    conditional on unre-proved DLLY lemmas. Both are below OC6's 1.2·10¹⁴.

- **Update, pass 2 (full quotes in `search/odd-covering/LITERATURE-pass2.md`):**
  - Lemma A and its wall at 11,486,475 are already public: Öztürk, erdosproblems.com #7 forum,
    18 Aug 2026.
  - The method is also in Hackmon, Zenodo 10.5281/zenodo.19495464 (Apr 2026). Its exponent-free
    limit (all exponents → ∞) recovers the Berger–Felzenbaum–Fraenkel necessary condition for odd
    coverings, ∏(p−1)/(p−2) − Σ1/(p−2) > 2, up to the strictness of the inequality: the limit
    gives ≥ 2, while BFF as quoted is strict (> 2). BFF assumes no squarefreeness (quoted in
    Guo–Sun, math/0412217, §1; corrected 2026-12-03, it said "squarefree limit"; strictness noted
    in the review of #295).
  - **Claimed record:** Wu & Claude Fable 5.1, GitHub rw762-sketch/Open-Math-problem (Nov 2026),
    lcm ≥ 1,527,701,175, Lean, kernel only, via a "distorted tower". Not rebuilt by us.
  - Schroeder, Zenodo 10.5281/zenodo.22759614 (Sep 2026), claims lcm ≥ 9,704,539,845 and
    ω ≥ 9. Unchecked.
  - McNew–Setty, Table 2: every primitive covering number < 10⁶ is even, which implicitly
    gives odd lcm ≥ 10⁶ (uncertified), per McNew–Setty Table 2, whose derivation uses Lemma 4.10
    (§7 step 3 rejects n when c′(n) < 2, and c(n) ≤ c′(n) is Thm 4.11, proved from Lemma 4.10).
    Gokalp 2026 (Zenodo 24739895 v2) reports a counterexample to Lemma 4.10; the paper does not
    say which odd n were rejected at that step, so whether the odd case is affected is unknown
    (qualified 2026-12-03; quotes in `LITERATURE-pass8.md` §1 item 8). Not used by OC5/OC6.
  - The problem is still open.

- [preprint: Mian–Siddique, arXiv:2607.25628, abstract and §1] Lean 4 kernel-checked: "any
  covering of ℤ by finitely many congruence classes with distinct odd moduli > 1 has lcm of the
  moduli exceeding 10000". Their "capacity certificates" are Thm 4.4: for a pairwise-coprime
  family T of divisors > 1 of N, Σ_{d∉T} 1/d < ∏_{d∈T}(1 − 1/d) excludes N. §7: "stalls at the
  four-prime-factor stragglers 10395, 12285, 17325". (Quotes by a fetch subagent.)
- [preprint: Dai–Li–Li–Yi, arXiv:2611.15110, Thm 1.1] odd ⇒ 45 | Q; Thm 1.2: some modulus ≤ 9.
  No numerical lcm bound in the parts read verbatim (§1–§2.2, appendix).
- Mian–Siddique §1 cites McNew–Setty, arXiv:2507.23041, as classifying covering numbers up to
  10⁶ with a solver pipeline. Read in pass 2 (Table 2 cited in the pass-2 update above).
- Openness: web search 2026-11-30 ("odd covering system distinct moduli … 2026") found nothing
  beyond the two preprints above.

## Review

### Review of PR #295 (reviewer-loop, 2026-12-03)

1. **BLOCKER, pass 8 scope omitted required sources** (AI-result announcements; trackers of AI
   results). **Fixed.** Searched on 2026-12-03 and recorded in `LITERATURE-pass8.md` §2a, with
   both kinds added to the Scope. Searched: DeepMind (AlphaProof Nexus results repo, which lists
   `erdos_7` as attempted with no output; Aletheia), OpenAI (Astra "Ten advances": Erdős 146, 180
   and 183 only), Harmonic, Math Inc., Wikipedia's AI-discoveries list, FrontierMath Erdős, Tao's
   AI-contributions wiki (problem 7: "Incorrect proof found", Aristotle, 2 May 2026) and survey
   preprints. None has an odd-covering lcm bound or a solution, so novelty is unchanged. The OC6
   novelty wording (here and in `LEDGER.md`) is now "not found in the works searched
   (`search/odd-covering/LITERATURE-pass8.md`), 2026-12-03".
2. **FIX, Gokalp v2's counterexample to McNew–Setty Lemma 4.10.** **Fixed.** Gokalp's sentence
   is quoted in pass 8 items 8 and 11. McNew–Setty §7 step 3 rejects n with c′(n) < 2, and
   c(n) ≤ c′(n) is Theorem 4.11, proved from Lemma 4.10, so Table 2's classification depends on
   the lemma. The "implicitly odd lcm ≥ 10⁶" bullet is qualified accordingly. OC5/OC6 do not use
   it.
3. **MINOR, strictness in the BFF limit.** **Fixed.** Both bullets now say the exponent-free limit
   of Lemma A recovers BFF up to the strictness of the inequality (the limit gives ≥ 2; BFF as
   quoted is > 2).

No claim label changed.

## Exploration journal

### 2026-11-30: pass 1 (claim, literature, three strategies)

**Imagined angles** (subagent; the ones not taken are listed below). Taken:

1. **Fiber / coprime-split capacity (conventional + computational).** Split L = A·N with gcd = 1.
   Classes with modulus dividing A leave ≥ u(A) points of ℤ/A, those dividing N leave ≥ u(N),
   and the product of the two uncovered sets must be covered by mixed classes. Lemma P
   (`search/odd-covering/fiber/ARGUMENT.md`) [own argument, unreviewed] is applied recursively.
   - It excludes all 210 abundant odd L ≤ 10⁵ and all odd L ≤ 10⁶ except 675675 = 3³·5²·7·11·13
     [numerical: certificate checked by an independent script].
   - 32 survivors ≤ 10⁷ (not checked), all with 45 | L, which agrees with DLLY.
2. **LP dual measures → product measure (lateral: LP duality).** The LP for L = 945 is already
   infeasible after fixing a₃ = 0 (value 0.862). Generalising the optimal dual measure gives
   **Lemma A** (`search/odd-covering/lp/SUMMARY.md`, full proof there) [own argument, unreviewed;
   checked by hand by the explorer on 2026-11-30, and by brute force on six L]. Lemma A builds a
   measure on each ℤ/q^e that zeroes the chosen classes of q, …, q^k and splits uniformly
   otherwise, then takes the CRT product. The criterion is V = ∏T_q − 1 − ΣF_q < 1.
   - **OC2: no odd distinct covering has lcm ≤ 11,486,474** [numerical: certificate checked by an
     independent script, conditional on Lemma A]. The verifier was rerun by the explorer: 23,758
     L, 0 missing, 0 failures, max V = 720707/737280.
   - First failure: 11,486,475 = 3³·5²·7·11·13·17 (V = 1.035). 33 failures ≤ 10⁸.
   - This is 1100× Mian–Siddique's certified 10⁴, and the per-L certificate is a few integers.
     Lemma A is stronger than their Thm 4.4 (it handles prime powers adaptively).
3. **Distortion method as rational certificates (radical).** This reimplements DLLY §2
   (`search/odd-covering/distortion/`) with an independent exact verifier.
   - Reproduces DLLY's 5 | Q certificate (finite part agrees to 8 digits).
   - New: odd ⇒ 7 | Q or 3³·5²·11·13 | Q. The four families are each excluded with a verified
     bound < 1, using four adaptations [own argument, unreviewed].
   - "7 ∤ Q" alone fails (≈ 1.28): the p = 5 stage costs 0.25–0.31.

**Imagined angles not taken:**
- LRAT-to-Lean SAT pipeline with affine symmetry breaking.
- Simulated annealing for near-covers at huge L, to see what a counterexample would look like.
- A counting lemma: at least p − 1 classes have a modulus divisible by p (verify the statement).
- A Fourier obstruction at the top prime power.
- The F_q[t] analogue.
- The multiplicity-2 relaxation.

**Dead ends:**
- The plain LP is useless by symmetry: with nothing fixed, the uniform measure gives 1.03 for 945.
- Lemma A cannot settle the problem: T_3 → 2 and ∏(q−1)/(q−2) diverges.
- Lemma P with exact small u values does not kill 675675.

**Next ideas, ranked:**
1. Read McNew–Setty (arXiv:2507.23041) and search for "product measure" lcm bounds, to settle
   novelty. Then `/review` Lemma A and open a finding PR (OC1 + OC2). The Lean plan: one theorem
   (Lemma A on ZMod L) plus a decidable per-L check. The hard part is a proved enumeration of
   abundant odd L, which might instead be done by a structured argument: V < 1 holds for all L
   with few prime factors.
2. Combine Lemma A with the distortion conditions (7 | Q, 45 | Q) and a non-product joint
   measure on the 3^a·5^b block to push past 1.15·10⁷. Also try LP branching on the 33
   survivors ≤ 10⁸.
3. Strengthen OC4 to 7 | Q via DLLY's §3 joint comparison, or an LP-optimised starting measure
   on the 3- and 5-coordinates.

Yield: yes

### 2026-11-30: pass 2 (novelty, review, block independence, adaptive measure)

**Strategies:**

1. **Literature (retrospective).** *Lemma A is not new, and the record has moved far past us*
   (see Literature, update). OC2 (lcm > 11,486,474) is an independent re-derivation of Öztürk's
   bound, not a finding, so no finding PR for it.
2. **Adversarial review of Lemma A (conventional).** No error found. The reviewer's fresh brute
   force is `search/odd-covering/review/bf.py`. Lemma A holds, and the 11,486,474 certificate
   reverifies (sha256 matches).
3. **Block independence + measure-valued Lemma P (lateral: probability).** This is
   `search/odd-covering/block/`.
   - Lemma PM: μ(U_{A⊔N}) ≥ ν_Aν_N − G_A(ν_A)G_N(ν_N), with caps min(t, m(d)), applied along a
     binary split tree [own argument, unreviewed].
   - Result: no odd covering with lcm ≤ 34,459,424 [numerical: certificate checked by an
     independent script, conditional on PM]. First survivor: 3⁴·5²·7·11·13·17.
   - Survivors: 4 ≤ 10⁸, 65 ≤ 10⁹.
   - Below the claimed record (1.5·10⁹), so not a finding. The flat block-independence lemma alone
     is weak (10 of 33).
4. **Fiberwise adaptive measure (radical).** This is `search/odd-covering/adaptive/`.
   - It is DLLY distortion in another shape: a per-level cap tree instead of a single threshold.
   - It certifies 11,486,475 (V = 0.56) and all 33 Lemma-A failures ≤ 10⁸ (≤ 0.66; no
     independent verifier yet).
   - V_adapt > 1 by L ≈ 10¹⁵–10²⁸, so it has no asymptotic gain.

**Imagined angles not taken** (pass-2 list):
- optimal joint block profiles for 3³·5² by a game LP;
- Sherali–Adams level 2 with affine symmetry;
- a divisor-closed antichain of certificates, which would compress the Lean enumeration;
- near-cover anatomy by annealing at 675675;
- Fourier balancing |f̂(ξ)| ≤ δ;
- a Shearer local lemma on the prime-support graph.

**Dead ends:**
- Finite lcm bounds by first-order measures. The record (1.5·10⁹ in Lean, 9.7·10⁹ claimed) is
  2–3 orders above what our methods reach this pass, and every method here hits V > 1 by
  10¹⁵–10²⁸.
- The flat block lemma: its independence gain is about s_1·s_2 but is eaten by the cross terms.

**Next ideas, ranked:**
1. **Re-aim the partial wins.** Records to beat: lcm 1.53·10⁹ (Lean), and 9.7·10⁹ / ω ≥ 9
   (Schroeder, unchecked). Check Schroeder's claim independently: a refutation or confirmation
   of a published Lean claim is itself useful.
2. Combine PM with the hybrid DLLY+tree stage measure (PM's caps on top of adaptive leaves).
   Sweep the 65 survivors ≤ 10⁹ and then push to 10¹⁰ with an independent verifier. Only worth it
   if it plausibly passes 9.7·10⁹.
3. Structural rather than finite: a new divisibility condition beyond 45 | Q (e.g. 7 | Q or
   27 | Q) using the hybrid stage measure. `distortion/` already has 7 | Q or 3³5²11·13 | Q.
4. If neither moves within a pass, park: the bound race is crowded and moving fast.

Yield: no


### 2026-11-30: pass 3 (ω bound, exact core for 7 | Q, minimum modulus ≤ 7)

**Imagined angles** (subagent, ten; three taken). Taken:

1. **ω bound via distortion with arbitrary exponents (lateral, new).** `search/odd-covering/omega/`.
   Restrict the DLLY distortion certificate to a finite prime support S with all exponents free.
   - **Every odd distinct covering has ω(Q) ≥ 7**, and ω(Q) = 7 forces supp(Q) = {3,…,19}; ω = 8
     forces supp ⊇ {3..19} or two exceptional sets [numerical: certificate checked by an
     independent script; rests on a finite-support remark and a dominance lemma, both
     own argument, unreviewed]. Exact bounds: B({3..17}) ≈ 0.8947, B({3..17,23}) ≈ 0.9639.
     Both checkers rerun by the explorer: all VERIFIED.
   - Beats BFF / Wu's ω ≥ 5; below Schroeder's claimed ω ≥ 9 (unchecked).
   - **Obstruction: {3..19} sits at 1.0026**, robust to δ up to 1−1/p, Lemma 2.4 pure-power
     removal and all 720 orders. Only 0.26% over 1.
2. **Reversed order + exact 3·5 core, aimed at 7 | Q (radical, new).** `search/odd-covering/core/`.
   Negative. Reversed order costs ~log P (unbounded). Exact core first gives ≥ 1.17 in the 7 ∤ Q
   family (current 1.276): the core is already near-optimal; the bottleneck is the p ≥ 11 stages
   (F ≈ 0.435 even with 3, 5 uniform). Closed form for the core game [own argument, unreviewed].
3. **Minimum modulus ≤ 7 (conventional, new).** `search/odd-covering/minmod/`. Negative. With
   DLLY's scalar method, H7 (no modulus 3, 5, 7) gives ≈ 1.14; H5 1.26; H3 1.40 [float]. The
   modulus-9 class alone costs ≈ 0.118. No source found that states least modulus ≤ 7.

**Imagined angles not taken:**
- second-moment (pairwise) staging at p = 5 for 7 | Q;
- 27 | Q / 25 | Q by enumerating 3-adic configurations with per-pattern LP first-stage measures;
- averaging over 3- and 5-adic fibres to get a low-multiplicity covering by moduli coprime to 30;
- F₂[t] analogue with Alon–Füredi / Jamison bounds;
- rank-of-moduli via cluster-expansion / partial-resampling LLL ("some modulus has ω(d) ≥ 4");
- column generation for non-product optimal measures (675675; 3⁴·5²·7·11·13 fibre);
- record sweep pruned by 45 | Q and OC4, with PM on adaptive leaves.

**Dead ends:**
- Reversed stage order (cost grows like log P).
- Exact 3·5 core as the lever for 7 | Q: it gains ≤ 0.1, the gap is ≥ 0.17.
- Scalar distortion for least modulus ≤ 7: 1.14, and DLLY's own q = 11 case has 0.6% slack.

**Next ideas, ranked:**
1. **Break {3..19} (1.0026 → < 1) to get ω ≥ 8.** Only 0.26% to find. Levers: a joint
   (non-product) initial measure on the 3- and 5-coordinates (column generation, angle above);
   DLLY §3 joint comparison on fibres with α < δ; second-moment at p = 5. Then the k = 8 frontier
   (two exceptional sets) and k = 9.
2. **Check Schroeder's ω ≥ 9 claim** (Zenodo 10.5281/zenodo.22759614). If it fails or is not
   rigorous, ω ≥ 7 (or 8) is the best checked bound and becomes a finding PR after `/review` of
   A3/A4, with a Lean target: the exact rationals are small enough for `norm_num`/`decide`.
3. DLLY §3 joint comparison for both the H7 minimum-modulus case (1.14) and 7 ∤ Q (1.276).

Yield: yes

### 2026-11-30: pass 4 (density-dependent distortion; literature pass 4)

Recorded retrospectively at the start of pass 5: the pass-4 session ended before writing its
journal entry. Its files were left uncommitted and are committed with this entry. Which angles
the pass-4 imagine step proposed is not known.

1. **Literature pass 4 (retrospective).** `search/odd-covering/LITERATURE-pass4.md`.
   - **ω(Q) ≥ 7 and ≥ 8 are not new.** Schroeder (Zenodo, Sep 2026) claims ω ≥ 7, 8 and 9 with Lean.
     The ω ≥ 9 top-level Lean statement is faithful and has no sorry, axiom or native_decide in a
     source scan. It has not been rebuilt by us or by anyone we found. Rating: probably correct,
     unverified by us.
   - New source: Gokalp (Zenodo 24587641, 27 Nov 2026) proves "315 | Q or 2025 | Q or 3375 | Q".
     It is computer-assisted and conditional on DLLY lemmas. It also lists the 11 possible Q < 10⁸.
   - Shimada (Zenodo, 30 Nov 2026): the largest modulus is ≥ 167.
   - **27 | Q, 25 | Q or 7 | Q, each on its own, would be new.** These are now the live partial
     wins, together with the lcm records in the table there.
2. **Density-dependent distortion (lateral).** `search/odd-covering/omega/DENSITY.md`.
   - For a fixed fibre cap, the DLLY hinge is pointwise optimal, so no multi-threshold stage map
     helps [own argument, unreviewed].
   - DLLY Lemma 3.2 (small-fibre multiplier κ(a) passed to the next stage) collapses, on a finite
     support, to a DP over x = τ(R_<p) [own argument, unreviewed].
   - U({3..19}) = 0.998418661… < 1 (plain: 1.0026) [numerical: exact rationals, two programs
     sharing no code]. Conditionally, this gives ω ≥ 8. **Superseded by Schroeder**, but the DP is
     a reusable tool: it is a strict improvement over the scalar method.
   - The exceptional 8-sets still fail: 1.0124 and 1.0047.
3. **DLLY-Table-2-shaped δ families (computational).** `distortion/pass4_make.py`, `pass4_tab.py`.
   Generators only; no result was recorded.

**Dead ends:** multi-threshold or concave stage maps under a fixed cap (pointwise optimality).

**Next ideas, ranked:**
1. Aim the density DP (and a joint 3·5 or 3·7 start) at **7 ∤ Q** (scalar 1.276, core ≥ 1.17),
   27 ∤ Q, or 25 ∤ Q.
2. Lean-check the {3..19} DP rationals as a warm-up for a formal pipeline.

Yield: yes

### 2026-11-30: pass 5 (aimed at "27 | Q or 25 | Q"; three negatives)

**Target.** The family F1 = {v3(Q) ≤ 2, v5(Q) ≤ 1, 7 allowed}. Excluding it, together with the
pass-1 exclusion (7∤Q ∧ v3 ≤ 2), gives "27 | Q or 25 | Q". This is new: Gokalp's
315 | Q ∨ 2025 | Q ∨ 3375 | Q does not imply it. With Schroeder's ω ≥ 9 it would give
Q ≥ 9P ≈ 2.9·10¹⁰.

**Strategies:**

1. **Scalar distortion with caps (conventional/computational).** `search/odd-covering/caps/`.
   - F1 verified bound 1.4215: NOT excluded.
   - Lemma C1, the optimal ℤ/9 start under v3 ≤ 2 [own argument, unreviewed], brings it to 1.391.
   - F2 (v3 ≤ 2) is 1.72; F3 (v5 ≤ 1) is 1.87.
   - Cost: stage 5 is 0.198, stage 7 is 0.246; all p ≤ 50 together ≈ 0.99.
   - Allowing 7 costs about 0.49 relative to the 7∤Q family (0.936).
2. **Exact joint core on ℤ/9 × ℤ/5 × ℤ/7 (radical; revisits the pass-3 core with v3 and v5
   capped and 7 absorbed).** `search/odd-covering/joint/`.
   - One adversary configuration (241/315 cells covered) forces ≥ 1.204 for the best μ [float LP
     lower bound]. The method's gain over scalar is at most about 0.22.
   - The p ≥ 11 tail alone costs 0.50, even with a free core.
3. **Phase-free Fourier / Delsarte / moment LP (radical, from coding theory).**
   `search/odd-covering/fourier/`. Dead.
   - A fixed test function reduces to Σ1/d (convexity + translation averaging).
   - The moment LP excludes only B₁ ≲ 1.04 (first failure 1575), with exact two-point witnesses
     at every degree.
   - It cannot see the per-prime residue tree, so it can give no divisibility results.

**Imagined angles not taken** (pass-5 list):
- read Gokalp's extra lemmas for the (7∤Q ∧ 25∤Q) case;
- orbit-split certificates over 3-adic configurations (Schroeder's 28 rooted-tree orbits);
- anneal real adversaries to find which DLLY inequality loses most (true sums ≈ 0.15 vs bound 0.68);
- Shearer/lopsided LLL on the moduli graph;
- Sherali–Adams level 2 on the ℤ/315 core.

**Dead ends:**
- "27 | Q or 25 | Q" by any first-order stage method. The p = 7 and p ≥ 11 stages already exceed
  the budget once 7 is allowed.
- Phase-free bounds of any degree.

**Stocktake, and why this is near parking.**
- Everything finite we reach is known: Lemma A = Öztürk; ω ≥ 7, 8 = Schroeder.
- The records are 1–3 orders past our methods.
- Every structural target with 7 allowed sits ≥ 0.2–0.4 above 1 under all the stage measures tried.
- What remains needs a genuinely stronger comparison than DLLY Thm 2.6: one that keeps the
  correlation of overlaps across primes (the tail-convexity loss in `joint/`), or the slack
  measured by angle "anneal real adversaries".

**Next ideas, ranked:**
1. Anneal real adversaries on 9·5·7·11·13 to locate the lost slack (true sum ≈ 0.15 vs 0.68).
2. Read Gokalp's method for any lemma beyond DLLY §2.
3. Otherwise park and take the next moonshot.

Yield: no

### 2026-12-01: pass 6 (profile floor sweep: lcm ≥ 1.2·10¹⁴ conditional on Lemma B′ (own argument); F1 ⇒ ω ≥ 31; slack ledger)

**Imagined angles** (subagent, ten). Its key observation: Schroeder's 9,704,539,845 is exactly
3·(3·5·…·29), i.e. ω ≥ 9 times 9 | Q, and fixed L with small exponents is where our fixed-L
measures are strong. Taken: 1 (floor sweep), 2 (F1 on finite support), 3 (slack ledger).

1. **Profile floor sweep (computational, new).** `search/odd-covering/floor/`.
   - **Lemma B′** is the tree/cond form of `adaptive/` Lemma B without DLLY-δ stages. The measure
     zeroes c_{p,l} children per residue-tree node, so every class mod p^l has mass ≤ M_p(l). The
     bound is V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+, via the comonotone (increasing) convex-order
     bound.
   - **Profile reduction:** V is monotone in each M_q, and M_q decreases in q. So it suffices to
     certify each exponent profile on the slot primes 3, 5, 7, … with N_e ≤ X and σ(N_e) ≥ 2N_e.
   - **Result: no odd distinct covering has lcm ≤ 121,750,145,141,624.** That is 27,887 profiles,
     with max V = 66019241791/66284064000 ≈ 0.996. [numerical: certificate checked by an
     independent script, conditional on Lemma B′ and the profile reduction.]
   - B′ and the reduction are an own argument; [own argument, unreviewed]: one adversarial subagent
     check gave PASS with three presentation gaps, now fixed; the full `/review` has not run (reviewed later the same day by two independent reviewers, see pass 7 below). The reviewer's exact falsification tests, in `review6/`, found 0
     violations, and V ≥ 1 on every genuine even covering.
   - Uses neither DLLY 45 | Q nor Schroeder ω ≥ 9. It would beat Wu's 1.53·10⁹ (Lean) and
     Schroeder's claimed 9.7·10⁹ by about 10⁴. A web search on 2026-12-01 found no larger bound.
   - First failure: 3⁵·5³·7³·11²·13·17·19·23, V ≈ 1.0043. The optimiser is only coordinate
     descent.
2. **F1 on finite prime supports (conventional, new).** `search/odd-covering/f1support/`.
   - **R6: odd ⇒ 27 | Q or 25 | Q or ω(Q) ≥ 31** [numerical: exact certificates, independent
     checker; conditional on DLLY Lemma 3.2 / Thm 2.6 and on own unreviewed A3-DP and A4-DP. A4-DP
     is load-bearing and only float-tested].
   - K = 31 sits at 1.0043. This does *not* give "27 | Q or 25 | Q" even with ω ≥ 9: a finite
     support only raises ω.
3. **Slack ledger on annealed real near-covers (lateral, new).** `search/odd-covering/ledger/`.
   - The DLLY Thm 2.6 nesting step at the 3-coordinate is 62–69% of the bound-vs-truth gap on the
     best covers of 45045 and 675675.
   - But it is not loose: a legal nested configuration attains 92% of the bound. A sharper
     inequality must use that the classes cover.
   - The fibre lemma at core {3} recovers about 58% of the possible gain on fixed L. Extrapolated,
     it gives 7∤Q ≈ 1.11 and F1 ≈ 1.31: neither excluded.

**Imagined angles not taken:**
- logic-based Benders / CP-SAT with LRAT on fixed L;
- a joint two-stage adversary over stages 11 and 13;
- the F₂[t] analogue as a diagnostic;
- the Shearer bound inside distorted fibres;
- a top-prime multiplicity cut;
- an orbit split with finite support;
- exact max-coverage as ground truth (partly done: SA optima).

**Dead ends:**
- Sharpening DLLY's chain of inequalities in isolation (the nesting step is nearly attained).
- A core {3, 5} fibre lemma for families (the multiplicity blows up the tail).

**Next ideas, ranked:**
1. **Finish the floor finding.** Get the full `/review` and a Lean plan: one theorem (Lemma B′ on
   ZMod L) plus per-profile `norm_num` checks. The proved enumeration of profiles is the hard
   part.
2. Push the floor with a better optimiser for the caps (the first failure is at 1.0043). Add
   DLLY-δ stages to B′ once their weighted comparison is re-proved.
3. Bring the 7∤Q family down with a fibre-lemma LP at the 3-coordinate combined with the density
   DP (about 1.0–1.1 estimated).

Yield: yes

### 2026-12-01: pass 7 (review of Lemma B′; finite supports; optimiser limit)

**Housekeeping.** Addressed the reviewer-loop findings on PR #256 (conditional labels, credit for
OC1/OC2 to Öztürk 2026 and Hackmon 2026, `mkdir bulk`, stale McNew–Setty bullet).

**Imagined angles** (subagent, ten; ranked): (1) global cap optimisation; (2) fractional,
randomised caps; (3) stage order permuted by slot; (4) a hybrid stage with cond for pure classes
and caps for mixed ones; (5) cond on a whole 3^a·5^b block; (6) B′ with unbounded exponents on a
finite support; (7) literature filters (Schroeder ω ≥ 9, DLLY 45 | Q) on the profile sweep;
(8) exact LP worst case on a small core, comonotone bound only on the tail; (9) exhaustive
falsification of B′ on small L; (10) a death-point diagnostic for B′. Taken: 1+3, 6, and a full
review (with 9 folded in).

1. **Two-reviewer `/review` of Lemma B′ and the profile reduction (retrospective, new).** Two
   fresh subagents saw only `floor/SUMMARY.md` and the code. Reviewer B rebuilt the proof from
   the statement before reading it. **Both: PASS with gaps, only MINOR findings**, all fixed in
   `floor/SUMMARY.md`. 0 violations of covered ≤ V on ~150 + many hill-climbed schemes over 20+
   odd L ≤ 4725 (equality is attained, so the bound is sharp). Reviewer B re-ran `check.py` on
   the floor certificate: OK, hashes match. OC5 is now [own argument, reviewed 2026-12-01], and
   OC6 (lcm ≥ 1.2·10¹⁴) is conditional only on a reviewed argument. Not Lean.
2. **Better cap optimisers (computational).** `caps2/`. Annealing with restarts, near-exhaustive
   search over the caps of 5 and 7, and permuted stage orders on all 33 failures up to 10¹⁵:
   **0 of 33 clear**; 31 equal coordinate descent to 6 decimals, 2 improve by ≤ 0.003 under
   order 5, 3, 7, … (still > 1). Dead end: the floor at 1.2·10¹⁴ is a limit of B′ itself.
   Permuted orders look sound [own argument, unreviewed], but `check.py` handles only
   increasing order.
3. **B′ on finite supports with unbounded exponents (radical, new).** `support/`. Exact rational
   V_∞ (closed-form tails). [numerical: checked by an independent script; conditional on B′ and
   an unreviewed domination step]:
   - ω(Q) ≥ 7 (0.915); {3..19} fails at 1.028. A dead end as a general ω bound (Schroeder
     claims 9), but it is now free of DLLY.
   - **27 ∤ Q ⇒ ω ≥ 12** (0.975) and **25 ∤ Q ⇒ ω ≥ 11** (0.961): new conditional structure from
     B′ alone.
   - F1 ⇒ ω ≥ 27 (0.994): weaker than R6's 31, but needs only B′.

**Dead ends:** better optimisers for B′ caps (the bound, not the search, is the limit); B′ for a
general ω ≥ 8 (1.028 at {3..19}, robust to restarts and orders).

**Imagined angles not taken:** 2 (fractional caps: a convex relaxation, but integer caps are
already locally optimal), 4 (hybrid cond/cap stage), 5 (cond on a 3^a·5^b block), 7 (literature
filters, labelled conditional: with Schroeder's ω ≥ 9 the first failure moves to 1.37·10¹⁴ at
V = 1.0005), 8 (exact LP on the core), 10 (death point).

**Next ideas, ranked:**
1. **Sharpen B′ itself.** Angles 5 and 8: replace the comonotone bound on the 3^a·5^b core by
   an exact block measure or LP worst case. The 33 failures sit at 1.0005–1.036, so even a 4%
   gain would push the floor towards 10¹⁵ and beyond, and might give ω ≥ 8 on supports.
2. Review the support/domination step (step 3 of `support/SUMMARY.md`), then run a literature
   check on "27 ∤ Q ⇒ ω ≥ 12"; if new, it is a second finding.
3. Lean plan for B′ on `ZMod L` (the finishing unit after #256 merges).

Yield: yes

### 2026-12-01: stocktake (parked; tools/boredom.py reports BORED at 3.15 after 7 passes)

**Learned.**
- Product and adaptive measures exclude small lcm. Lemma A, rederived here and already known
  (Öztürk; Hackmon), walls at 1.15·10⁷.
- **Lemma B′**, the tree/cond adaptive measure with the comonotone bound, was reviewed by two
  independent reviewers [own argument, reviewed 2026-12-01; not Lean]. Conditionally on B′ it
  gives [numerical: certificate checked by an independent script] **lcm > 121,750,145,141,624**
  (≈ 1.2·10¹⁴) with no literature inputs. That is about 10⁴
  beyond the records (Wu, Lean, 1.53·10⁹; Schroeder, claimed, 9.7·10⁹). It is PR #256.
- B′ on finite supports gives conditional structure (27 ∤ Q ⇒ ω ≥ 12) but no general ω ≥ 8.
- B′'s floor is a limit of the bound, not of the optimiser.

**What remains.**
- Merge #256 (conditionally on B′, [numerical: certificate checked by an independent script] lcm > 121,750,145,141,624), then its finishing units: citations, Lean for B′ on `ZMod L`, and a page.
- Sharpen B′ on the 3^a·5^b core (exact block measure or LP); the failures are within 0.05–4%.
- Review the support domination step.
- "27 | Q or 25 | Q" is still open.

**Log.**
- 2026-12-02 (formalizer, #264): the one-step comparison of Lemma B′ (conditional on the prefix, stop-loss `f(z) = (z − c)_+`, the only `f` the conclusion uses) is [Lean] as `OddCoveringComparison.one_step` in `halfline_lt/Proofs/OddCoveringComparison.lean`, proved directly without the convex-order theorem. The multi-stage induction, the measure, the stage bound, the conclusion and the profile reduction are not Lean yet (progress note in that file).
- 2026-12-02 (formalizer, #264): the multi-stage **Comparison** of Lemma B′ for stop-loss `f`, `E(N − c)_+ ≤ E(r·D − c)_+` with at most `r` classes per modulus (`m = 1` included), any prefix measure given by stage kernels whose conditional class masses are `≤ M_q(level)`, `M_q` nonincreasing and `D = ∏(1 + T_q)` with independent `T_q`, is [Lean] as `OddCoveringMultiStage.multi_stage` in `halfline_lt/Proofs/OddCoveringMultiStage.lean` (induction on the last stage via `one_step`). Left: the convex-`f` corollary, the measure, the stage bound, the conclusion and the profile reduction.
- 2026-12-02 (formalizer, #264): the arithmetic half of the profile reduction is [Lean] in `halfline_lt/Proofs/OddCoveringProfile.lean`: for odd primes q_0 < … < q_{k−1}, `oddPrime_le` (q_i ≥ p_i, the i-th odd prime), `profileN_le` (N_e ≤ Q), `sigma_ratio_le` (σ(Q)·N_e ≤ σ(N_e)·Q) and `profile_reduction` (Q ≤ X and σ(Q) ≥ 2Q ⇒ N_e ≤ X and σ(N_e) ≥ 2N_e). The monotonicity half (V(Q) ≤ V_formal(e)) needs V and waits for the Conclusion.
- 2026-12-02 (formalizer, #264): the tree **Measure** and the **Stage bound** of Lemma B′ at one prime, conditional on the prefix, are [Lean] in `halfline_lt/Proofs/OddCoveringStage.lean`: with x_p mod p^e written by its base-p digits and caps c_{p,l} ≤ p − 1, the stage measure is a probability (`sum_meas_tree`), every class mod p^l has mass ≤ M_p(l) = ∏_{i≤l} 1/(p − c_{p,i}) (`class_mass_le`), and if each node zeroes c_{p,l} children, active ones first, P(x_p in an active level-l class) ≤ M_p(l)·(N_l − c_{p,l})_+ (`stage_bound`). Left: the cond first stage, the expectation over the prefix and the Conclusion (CRT and digit expansion on ℤ/L), the convex-`f` corollary, and the monotonicity half of the profile reduction.
- 2026-12-02 (formalizer, #264): the **cond** first stage of Lemma B′ is [Lean] in `halfline_lt/Proofs/OddCoveringCond.lean`: with w = Σ_{l=1}^{e} p^{−l} (`wcond_lt_half`: w < 1/2 for p ≥ 3), the uniform measure on the complement of one pure class per level in P ⊆ [1, e] is a probability (`condK_sum`), gives the pure classes mass 0 (`condK_pure`), and gives every class mod p^l, l ≤ e, mass ≤ min(1, p^{−l}/(1 − w)) (`cond_mass_le`).
- 2026-12-02 (formalizer, #264): **Comparison** of Lemma B′ for every convex nondecreasing `f` is [Lean] in `halfline_lt/Proofs/OddCoveringConvex.lean`: `convex_comparison_real` (f : ℝ → ℝ convex and nondecreasing on [0, ∞)) and `convex_comparison` (f : ℕ → ℝ with nondecreasing increments) give E f(N) ≤ E f(r·D), r ∈ ℕ, in the model of `multi_stage`, when each stage kernel sums to 1 and M_q(0) = 1 (the constant term f(0) needs both expectations to be of probability laws). Proof: f agrees on [0, |I|] with f(0) + Σ_{c<K} w_c (z − c)_+, w_c ≥ 0, which is ≤ f on ℕ; apply `multi_stage` to each stop-loss term. Left: the Stage bound's expectation over the prefix, Conclusion, and the monotonicity half of the profile reduction.
- 2026-12-02 (formalizer, #264): the monotonicity steps of the profile reduction are [Lean] in `halfline_lt/Proofs/OddCoveringMonotone.lean`: if the survival vectors satisfy M ≤ M′ componentwise (both nonincreasing, vanishing above e_q), then E(r·D − c)_+ (`rhs_mono_M`, r ≥ 0, by summation by parts) and V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+ (`Vsum_mono`) do not decrease; the tree bound M_p(l) = ∏_{i≤l} 1/(p − c_{p,i}) with fixed caps c_{p,i} < p (`Mval_anti`) and the cond bound min(1, p^{−l}/(1 − w_p)) for p ≥ 3 (`condM_anti`) do not increase in p. Left: the expectation over the prefix, the Conclusion, and the assembly V(Q) ≤ V_formal(e).
- 2026-12-02 (formalizer, #264): the **Conclusion** of Lemma B′ over the stages is [Lean] in `halfline_lt/Proofs/OddCoveringConclusion.lean`, in the abstract stage model of `multi_stage`: given probability stage kernels, classes with distinct level vectors (distinct moduli), each with a top stage (its largest prime) and level ≥ 1 there, the class-mass hypothesis below the top stage, and the Stage bound conditional on the prefix (P(x_p in an active class of level l) ≤ M_p(l)·(N_l − c_{p,l})_+), `conclusion` gives P(covered) ≤ V = Σ_p Σ_l M_p(l)·E(D_{<p} − c_{p,l})_+ (expectation of the stage bound over the prefix, then `multi_stage` with r = 1), and `no_covering` gives V < 1 ⇒ some point is uncovered. Left: the instantiation on ℤ/L (CRT, digit expansion, tree/cond kernels with the active-first zeroing, deriving the two hypotheses from `class_mass_le`/`cond_mass_le` and `stage_bound`), and the assembly V(Q) ≤ V_formal(e).
- 2026-12-02 (formalizer, #264): the Conclusion is instantiated with the **tree** measure at every prime in `halfline_lt/Proofs/OddCoveringTree.lean`, on the digit model: stage k is x mod q_k^{e_k} as its base-q_k digits, a class with modulus ∏ q_k^{v_k} is the set of digit vectors whose first v_k digits at each stage are its residue's, and each node of depth l−1 at stage k zeroes c_{q_k,l} < q_k children, active ones first (`exists_zeroed`). The class masses come from `class_mass_le` (`mass_cls`), the conditional stage bound from `stage_bound` (`level_bound`), M is truncated above e_k, and `tree_no_covering` gives: distinct moduli and V < 1 ⇒ some digit vector is in no class. Left: the cond first stage in place of the tree at the first prime, the CRT link from digit vectors to ℤ, and the assembly V(Q) ≤ V_formal(e).
- 2026-12-03 (formalizer, #264): the **cond** first stage is [Lean] in the digit-model instantiation, in `halfline_lt/Proofs/OddCoveringCondStage.lean`: a base-q digit vector of length n has value `digitVal` < q^n, a bijection onto [0, q^n) (`digitEquiv`), and lies in the digit class mod q^l iff its value is ≡ the residue's value mod q^l (`mem_digitCls_iff`). Stage 0 uses the cond measure on the complement of the pure classes (the family's classes of top stage 0, one per level by distinct moduli), M_0(l) = min(1, q^{−l}/(1 − w)) truncated above e_0, tree stages after it: `cond_no_covering` (w < 1, q_0 > 0, any caps c_0 ≥ 0) and `cond_no_covering_three` (q_0 ≥ 3) give V < 1 ⇒ an uncovered digit vector, and with caps 1 at stage 0 its term of V is 0 (`cond_slot_zero`, the checker's "cond slot contributes 0"). Left: the CRT link from digit vectors to ℤ, and the assembly V(Q) ≤ V_formal(e).
- 2026-12-03 (formalizer, #264): the **link to ℤ** is [Lean] in `halfline_lt/Proofs/OddCoveringInt.lean`: for distinct primes q_0, …, q_{n−1} and L = ∏ q_k^{e_k}, a class r mod d with 1 < d | L becomes the digit-model class with levels ν_{q_k}(d), top stage the last k with q_k | d, and residue digits the base-q_k digits of r mod q_k^{e_k} (distinct moduli give distinct level vectors since d | L); by CRT an uncovered digit tuple gives an integer x ≡ its values mod each q_k^{e_k}, which lies in no class (`int_of_digits`). So V < 1 ⇒ no covering of ℤ by classes with distinct moduli 1 < d | L, with the tree measure at every prime (`tree_int_no_covering`) or the cond measure at the first prime, q_0 ≥ 3 (`cond_int_no_covering`). Left: the assembly V(Q) ≤ V_formal(e) with the profile reduction.
- 2026-12-03 (author, #292): citations behind OC5/OC6 checked against their sources and a dated novelty search run (`search/odd-covering/LITERATURE-pass8.md`). Confirmed: Wu, Schroeder, Hackmon, Mian–Siddique, Dai–Li–Li–Yi, McNew–Setty, BFF via Guo–Sun. Corrected: BFF is the exponent-free (not squarefree) limit of Lemma A. Not accessed: Öztürk (secondary sources only), Dhaene et al. 2002 text (its theorem number in `floor/SUMMARY.md` marked unchecked). Novelty: no public lcm bound ≥ 1.2·10¹⁴ found. Labels unchanged.
- 2026-12-03 (author, #295): answered review of #295. AI-result announcements and trackers searched (`search/odd-covering/LITERATURE-pass8.md` §2a): nothing changes OC6's novelty. Gokalp v2's counterexample to McNew–Setty Lemma 4.10 recorded; the McNew–Setty "odd lcm ≥ 10⁶" inference qualified. BFF limit wording made precise (≥ 2 vs > 2). OC6 novelty reworded to "not found in the works searched". Labels unchanged.
- 2026-12-03 (formalizer, #264): the **assembly** of the profile reduction is [Lean] in `halfline_lt/Proofs/OddCoveringAssembly.lean`: the tree and cond survival vectors are valid and decrease in the prime (`Mtr_anti`, `condMtr_anti`, `Mtr_le`, `condMtr_le`), so for odd primes q_0 < … < q_{n−1} (hence q_i ≥ p_i) V(Q) ≤ V_formal(e) with the slot primes p_i (`tree_V_le`, `cond_V_le`); with the link to ℤ, V_formal(e) < 1 ⇒ no covering of ℤ by classes with distinct moduli 1 < d | Q = ∏ q_i^{e_i} (`tree_profile_no_covering`, `cond_profile_no_covering`). This is OC5 as stated. Left for #264: the density step (a covering by distinct moduli 1 < d | Q forces σ(Q) ≥ 2Q), which with `OddCoveringProfile.profile_reduction` restricts the certificates to abundant profiles with N_e ≤ X.
- 2026-12-03 (formalizer, #264): answered review of PR #298: OC6's label now names both of its conditions, OC5 and the (standard, not Lean) density step σ(Q) ≥ 2Q, in `LEDGER.md`, `search/odd-covering/README.md` and `floor/SUMMARY.md`.
- 2026-12-03 (formalizer, #264): the **density step** is [Lean] in `halfline_lt/Proofs/OddCoveringDensity.lean`: a finite family of classes with distinct moduli 1 < d | Q covering ℤ forces σ(Q) ≥ 2Q (`covering_sigma`, by counting 0, …, Q − 1: Q ≤ Σ Q/d ≤ σ(Q) − Q), and for odd primes q_0 < … < q_{k−1} with Q = ∏ q_i^{e_i} ≤ X it forces N_e ≤ X and σ(N_e) ≥ 2N_e (`covering_profile`). OC6 is now conditional on Lean results, the per-profile certificates and the elementary step of reading off the profile of an odd lcm (its prime factors in increasing order; not yet Lean). Left for #264: reading off the profile of an arbitrary odd lcm, and the final OC6 statement from the certificates.
- 2026-12-03 (formalizer, #264): the **final implication** is [Lean] in `halfline_lt/Proofs/OddCoveringFloor.lean`: an odd Q is ∏ q_i^{e_i} with its prime factors q_0 < … < q_{n−1} in increasing order (`odd_profile`), and if every profile e (all e_i ≥ 1, as `check.py` enumerates them) with N_e ≤ X and σ(N_e) ≥ 2N_e passes a check (tree V_formal(e) < 1, or cond at the first slot; `Certified`), then no finite family of classes with distinct odd moduli > 1 and lcm ≤ X covers ℤ (`no_odd_covering`). This completes #264: OC6 is now conditional only on the per-profile certificates [numerical: checked by an independent script]; the certificates in Lean are #293.
- 2026-12-03 (formalizer, #293): a computable V over ℚ (`OddCoveringCerts.VsumQ`, the law of D as a list as in `check.py`) is [Lean]-proved equal to the real V (`Vsum_eq_VsumQ`), and a profile with caps below its slot primes and computable V < 1 is `Certified` (`certified_cond`, `certified_tree`). The worst floor certificate, (5,4,2,2,1,1,1,1) with V = 66019241791/66284064000, is checked by kernel `decide` in about 14 s (`certified_worst`; standard axioms only). Next: merge equal values of D, monotonicity of V in the profile (6,524 maximal certificates suffice), and a proved enumeration. Labels: OC6 unchanged except that this one certificate is [Lean].
- 2026-12-03 (formalizer, #293): merging equal values of D is [Lean]: `OddCoveringCerts.distMQ` merges the pairs with equal values after each step and keeps every sum Σ p·g(v) (`wsum_distMQ`), so its V equals the computable V (`VsumMQ_eq`); certificates are now checked on the merged V. For the worst certificate the list shrinks from 4,320 pairs to 92. Labels unchanged. Next: monotonicity of V in the profile, then the proved enumeration.
- 2026-12-03 (formalizer, #293): **domination** is [Lean] in `halfline_lt/Proofs/OddCoveringDominate.lean`: if every abundant profile e′ (all e′_i ≥ 1) with N_{e′} ≤ X is dominated by a certified profile e (at least as many slots, e′_i ≤ e_i), then no odd distinct covering has lcm ≤ X (`no_odd_covering_dom`). The proof follows `floor/SUMMARY.md` gap 2: the moduli divide Q′ = Q·(fresh larger odd primes) with raised exponents (`freshP_facts`), and Q′'s primes are increasing, so Lemma B′ applies to Q′; no monotonicity of V in the profile is needed. Labels: OC6 unchanged. Next: the proved enumeration (every abundant profile with N_e ≤ X dominated by a listed certificate), then the 6,524 maximal certificates in generated files.
- 2026-12-03 (formalizer, #293): the **profile enumeration** is [Lean] in `halfline_lt/Proofs/OddCoveringEnum.lean`. Raising e′_0 (the exponent of 3) as far as N ≤ X allows keeps a profile abundant (σ(3^c·N) ≥ 3^c·σ(N), `mul_sigma_le`) and dominates it, so only the profiles with 3N > X matter; they are fixed by their tail on 5, 7, …, 37 (6,555 tails, `tails`, complete by `mem_tails`), and the abundant ones, `enumAb X`, are 6,524, exactly the maximal entries of `certs_all_floor.json.xz` (both checked in Python; a kernel evaluation of the count was killed in CI, so the certificate files must evaluate `enumAb` in parts). `no_odd_covering_enum`: for X < 2^47, if every profile of `enumAb X` is certified, no odd distinct covering has lcm ≤ X. Labels: OC6 still conditional on the certificates (1 of 6,524 in Lean). Next: the 6,524 certificates in generated files.
- 2026-12-03 (formalizer, #293): a **fast certificate check over ℕ** is [Lean] in `halfline_lt/Proofs/OddCoveringCertsNat.lean`: writing each survival value as A/B with natural A, B (tree: A_t = ∏_{t≤i<e}(p − c_i); cond: B = p^e − Σ_{1≤l≤e} p^{e−l}, A_t = min(B, p^{e−t})), the law of D has natural weights over ∏ B, and V < 1 becomes one inequality of natural numbers (`VsumMQ_eq_N`, `certified_treeN`, `certified_condN`); with a sorted merge of equal values it takes about 0.2 s per certificate in the kernel instead of 2–15 s. `enumAb` is split by the first tail exponent b (`mem_enumAb_split`), and the parts b = 5, …, 19 and the empty tail, 1,395 of the 6,524 listed profiles, are certified in generated files `halfline_lt/Proofs/OddCoveringCerts/` (`search/odd-covering/floor/lean_certs.py`). Labels: OC6 still conditional on the certificates (1,395 of 6,524 in Lean). Next: the parts b = 1, …, 4, split by the second tail exponent, then the assembly.
- 2026-12-04 (formalizer, #293): **OC6 is [Lean]**: `OddCoveringOC6.no_odd_distinct_covering`, no odd distinct covering has lcm ≤ 121,750,145,141,624, with no hypotheses. The last 5,129 listed certificates (first tail exponent b = 1, …, 4) are checked in `halfline_lt/Proofs/OddCoveringCerts/R0.lean` … `R14.lean`, split by tail prefix so that each kernel evaluation stays at most 450 profiles (`OddCoveringPre.enumAbPre`, `mem_enumAbPre_split`, `certs_pre`), and assembled with the earlier 1,395 in `OddCoveringCerts/All.lean` (`OddCoveringCertsAll.certs_all`), all generated by `floor/lean_certs.py rest`.
