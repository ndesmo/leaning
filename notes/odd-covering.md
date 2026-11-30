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

- [preprint: Mian–Siddique, arXiv:2607.25628, abstract and §1] Lean 4 kernel-checked: "any
  covering of ℤ by finitely many congruence classes with distinct odd moduli > 1 has lcm of the
  moduli exceeding 10000". Their "capacity certificates" are Thm 4.4: for a pairwise-coprime
  family T of divisors > 1 of N, Σ_{d∉T} 1/d < ∏_{d∈T}(1 − 1/d) excludes N. §7: "stalls at the
  four-prime-factor stragglers 10395, 12285, 17325". (Quotes by a fetch subagent.)
- [preprint: Dai–Li–Li–Yi, arXiv:2611.15110, Thm 1.1] odd ⇒ 45 | Q; Thm 1.2: some modulus ≤ 9.
  No numerical lcm bound in the parts read verbatim (§1–§2.2, appendix).
- Mian–Siddique §1 cites McNew–Setty, arXiv:2507.23041, as classifying covering numbers up to
  10⁶ with a solver pipeline. **Not yet read.** If it lists covering numbers ≤ 10⁶, it implies an
  uncertified odd lcm bound > 10⁶. Read it before claiming novelty for anything ≤ 10⁶.
- Openness: web search 2026-11-30 ("odd covering system distinct moduli … 2026") found nothing
  beyond the two preprints above.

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
