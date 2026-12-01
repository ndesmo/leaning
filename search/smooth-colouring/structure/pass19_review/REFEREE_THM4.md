# Referee report on `pass18_thm4/THEOREM4.md` (Theorem 4), pass 19

Referee: independent pass-19 subagent. I read only THEOREM4.md, the scripts and outputs in
`pass18_thm4/`, and the arXiv PDF of Coven–Meyerowitz (math/9802122, fetched fresh with curl,
read with `pdftotext -layout`). I did not read the author's journal or `pass17_review/`.

## Verdict

**I found no FATAL error.** Every step of E0–E7, Corollary L, Props G1 and G2, §5.0, and the cases
S_{B'} = {9,25}, {3,25}, {9,5}, {3,5} checks out line by line. The case split is exhaustive. The CM
hypotheses are met wherever CM is invoked. The quotes match the paper, apart from the symbols that
pdftotext drops, and those are correctly restored.

The remaining dependencies are:
- **(i) CM Theorem B2, used as a black box.** It is load-bearing in §§5.2 and 5.3. The author
  declares this.
- **(ii) CM Lemma 2.4 (Sands).** It is used only through Corollary L at N = 225, inside G2. I re-read
  CM's §3 proof of it (Lemma 3.1 ⇒ Lemma 3.2 ⇒ Lemma 2.4) and found it correct. That proof uses
  CM's own proof of Tijdeman's theorem (Lemma 3.1), which I also checked. So I consider gap (2)
  closed for Lemma 2.4, though not for B2.
- **(iii) G2 at Z225.** Its proof is correct given (ii). My independent SAT check of the Z225 statement
  **did not finish within the time budget** (see §3), so gap (1) remains open computationally.

The only concrete problems are wording and staleness issues (§2 below). The author's three declared
gaps are the only substantive ones. B2 is load-bearing in more places than the gap list makes
explicit, though; see finding W3.

## 1. Step-by-step check (no problems found unless listed in §2)

- **§1 definitions.**
  - The independence of "Φ_d | X" from the choice of χ and γ is correct.
  - "Periodic iff X + N/r = X for some prime r" is correct, because every nonzero subgroup of a
    cyclic group contains a subgroup of prime order.
- **E0.** Correct.
- **E1.** Correct: χ(N/r) = 1 iff d | N/r iff v_r(d) < v_r(N). The Z225 instances {9,45,225} and
  {25,75,225} are correct.
- **E1'.** Correct. Characters of H of order p·q^i have a first component of order exactly p, so
  they are trivial on ⟨g_p⟩. These are exactly the pulled-back ψ with k ≢ 0.
- **E2, E3, E4, E5.** Correct. E5 relies on cyclicity, which holds everywhere it is used: Z_N, L,
  and Z_p × Z_{q²}.
- **E6(a).** Correct.
  - [Q(ζ_{p²}) : Q(ζ_p)] = p.
  - The exponents (e − r)/p are distinct in [0, p).
  - A 0/1 polynomial of degree ≤ p−1 that vanishes at ζ_p is 0 or Φ_p.
- **E6(b).** Correct.
- **E7.** Correct, including the E1 instance: Φ_p and Φ_{pq} dividing X means X + q = X, where q has
  order p.
- **Corollary L.** Correct.
  - The lifted tiling is a genuine tiling of Z.
  - The minimal period n divides N, because the periods form the subgroup nZ ∋ N.
  - n > 1.
  - The prime r found by CM divides N, so the reduction mod r is valid.
  - CM's Lemma 2.4 proof (§3) uses only C = B ⊕ nZ with n = #A·#B. It does not use minimality.
    The 0 ∈ B needed in the 3.2(2) branch is available because B can be chosen to contain 0 ∈ C.
- **G1.** All four cases are correct.
  - The (p, q) and (q, p) roles are used consistently.
  - L ≅ Z_{q²} and L ≅ Z_{pq} have the right orders.
  - |A_x| = q and |A_x| = p follow from E2.
  - G1 is also brute-forced directly at Z75 and Z45. I read `small_groups.py`: the enumeration and
    the predicates are correct, and every size type with |C| ≤ |A| is covered.
- **G2.** Correct.
  - For r = p, L = pZ_N ≅ Z_{pq²} and |C_x| = q. For r = q, L ≅ Z_{p²q} and |C_x| = p.
  - An aperiodic A in Z_N is aperiodic in L.
  - The order-q subgroup of L is that of Z_N.
  - The instances of G1 it needs are exactly Z75 and Z45, and both are brute-forced.
  - It is a known fact that Z_{p²q²} is a good group (Sands), which is consistent.
- **§5.0.**
  - Lemma 2.1 is applicable: E0 gives the polynomial hypothesis, through the lift and the
    generator 1.
  - The conclusion "one 3-power and one 5-power in each S" is correct.
  - CM's S_A ranges over all prime powers, but Lemma 2.1(2) forces S_A ⊆ R, so the identification
    with S_X is valid. This is also visible in CM's proof: an extra prime power would make the
    product exceed n.
  - Theorem B2's hypotheses hold for both A and B': each is a finite set of nonnegative integers,
    #A = 15 has two prime factors, and each tiles Z.
- **§5.1.** Correct. Steps 1–2 are not needed; see W4.
- **§5.2.** Correct for both (p, q) = (3, 5) and (5, 3).
  - Step 1: E1 with r = q and then r = p, using (T2) for both B' and A_k.
  - Step 2: the "exhaustive" claim holds. The quotient is cyclic of order pq², so every nonzero
    period subgroup contains the order-p or the order-q subgroup.
  - Step 3: |B''| = 15 and π(B'') = B̄, so E4 applies with g = g_p. B'' is the same for every k.
  - Step 4: B̂'(χ) = p·Ê(χ') for χ of order q², then E6(a).
  - Step 5: G1 in Z_p × Z_{q²}, then E5, then the preimage of {0} × qZ_{q²} is P.
- **§5.3.**
  - (a) is correct. 225 ∈ Z(A_k) comes from (T2).
  - (b) steps 1–8 are correct.
    - The ρ-injectivity argument is right.
    - E is not a coset because q² ∉ S_{B'}, and Φ_{q²} | E ⟺ q² ∈ Z(B') by the p-to-1 count.
    - The final shapes are right. For p = 5, in (a, b) coordinates, A = (c, 0) + D_t with t_i a lift
      of σ_i, matching D_t = {(3i, 5j + t_i)}.
  - (c) is correct.
- **CM quotes.** Verified against the PDF: the definitions and period, Lemma 2.1, Theorem B2,
  Lemma 2.4, the "essentially Theorem 4 of [San]" sentence, and the first line of the §3 proof. All
  are verbatim modulo the symbols dropped by pdftotext. The restorations ⊕, ∈, Φ and Π are the only
  sensible readings in context.
  - Minor caveat: in Lemma 2.4, the distinction between "A ⊂ pZ" and "A ⊆ pZ" cannot be recovered
    from the text layer. It is immaterial.

## 2. Findings (all minor; none affects the theorem)

| # | location | claim | problem | severity | fix |
|---|---|---|---|---|---|
| W1 | §6.3 | "Z225 has about 50k times as many p-variables" than Z36 | Z36 has 36² = 1296 pair variables and Z225 has 225² = 50625, a ratio of about 39. "50k" is the absolute count, not the ratio. | wording | "about 50k p-variables, about 39× Z36" |
| W2 | §7 item 4 | rsat "about 1931/9435 tasks UNSAT at the last checkpoint" | This is stale. The pass-18 commit that added this file (a6d3a33) itself reports 6841/9435, and the later commit 16799e6 reports 7930/9435. It also sits beside "rsearch.rs 6831/6831 tasks" without explaining the different task counts. | wording / stale | Update the count, or say "see the latest checkpoint". Explain the 6831 vs 9435 task decompositions. |
| W3 | §8 items 1–3 and the §7 chain | gap list | Theorem B2 (T2) is load-bearing in every non-impossible case: §5.2 step 1 (pq² ∈ Z(B') and p²q ∈ Z(A_k)) and §5.3 (15 ∈ Z(B'), and 225 ∈ Z(A_k) used in (a) and (b)2). The gap list names B2, but §7's dependency chain does not list it as a link of Theorem 4. B2's proof needs CM Lemmas 2.3, 2.4 and 2.5, and Lemma 2.3 needs Tijdeman. Of these, I checked only Lemma 2.4 (and Lemmas 3.1/3.2). | fixable gap (documentation) | List "CM Theorem B2 (black box; uses CM Lemmas 2.3–2.5)" explicitly in §7 step 3. |
| W4 | §5.1 steps 1–2 | (T2) gives 225 ∈ Z(B'), hence 45, 75 ∉ Z(B') | These steps are correct but unused. The contradiction needs only S_A = {3,5} (Lemma 2.1), E1 and G2. | wording | Drop them, or mark them as remarks, so that §5.1 visibly does not depend on B2. |
| W5 | §8 item 1 | "[Lemma 2.4's proof] was not checked step by step" | This referee did check it (see the Verdict). It is a short argument: Lemma 3.2 says that if a1 − a2 is coprime to #B and b1 − b2 is coprime to #A, then (b1 − b2)a1 + (a1 − a2)b2 = (b1 − b2)a2 + (a1 − a2)b1 gives two representations in the dilated tiling (b1 − b2)A ⊕ (a1 − a2)B. That dilated tiling is valid by Lemma 3.1, CM's own proof of Tijdeman's theorem. | wording (gap can be downgraded) | Cite this review for Lemma 2.4. |

I found no wrong implication, no unmet CM hypothesis, no missing case, and no edge-case failure. In
particular, I checked:
- the translation normalizations 0 ∈ A ∩ C in Corollary L, G1 and G2;
- the zero element of Lemma 2.4 in the B-branch;
- periodicity inside subgroups L versus in Z_N, both for G2 step 4 and for "the order-q subgroup of L
  is that of Z_N";
- that the s, t dependence on k in O3 is allowed by the statement.

Not checked (out of scope): §0's derivation of the setting (Lemma A, the dilation by 13), the
consequence paragraph "under O2 or O3, ψ is a solution of Σ_R", which depends on SPEC §2, and §7's
other links.

## 3. Gap 1: independent check of "Z225 has no factorization A ⊕ C with |A| = |C| = 15 and both factors aperiodic"

This is exactly what Theorem 4 uses from G2, in §5.1 and §5.3(a).

Code: `pass19_review/z225/goodcheck.py` (encoder and solver), `selftest.py`, `ctl225.py`. It was
written from the definitions and does not reuse any pass-18 code.

**Encoding.**
- Indicator variables a_x and c_x.
- Exact cardinalities.
- *Packing:* (A−A) ∩ (C−C) = {0}, via difference flags.
- *Covering:* every z is a + c.
  - Packing, covering and |A||C| = N together are equivalent to A ⊕ C = Z_N.
- *Aperiodicity:* X + N/r ≠ X for each prime r | N.
- 0 ∈ A ∩ C, by translation.
- Every SAT model is decoded and re-verified by direct summation.

**Redundant "sig" constraints (sound, elementary, not using CM 2.4, B2 or Sands).**
- For each m ∈ {3, 9, 5, 25}, Φ_m divides A or C. This is E0: 1_A * 1_C = 1, then Fourier.
- Φ_p and Φ_{p²} cannot both divide X: then (x^{p²} − 1)/(x − 1) | X(x), so p² | |X| = 15.
- So {3, 9} and {5, 25} are each split between A and C. After swapping A ↔ C, Φ_3 | A. This leaves
  case s1 (Φ_3, Φ_5 | A and Φ_9, Φ_25 | C) and case s2 (Φ_3, Φ_25 | A and Φ_9, Φ_5 | C).
- "Φ_m | X" for a prime power m = p^k is encoded as "the residue counts mod m are constant on cosets
  of (m/p)Z_m". This is exact, by the same basis argument as E6(a).
- Optional "sym": partial lex-leader breaking of the unit-multiplication symmetry (A, C) ↦ (uA, uC).
  This symmetry preserves every constraint above.

**Self-tests (`python selftest.py`, output in `z225/selftest.out` (in `outputs.tar.gz`), about 12 s). All pass.**
- **Negative control: the checker reports a genuine violation.** Z72 is not a good group.
  - The known both-aperiodic pair A = {0,8,16,18,26,34}, C = {0,1,5,6,12,25,29,36,42,48,49,53} is
    accepted by `verify()`.
  - With A pinned, the solver finds a C, which is re-verified.
  - **From scratch**, `python goodcheck.py 72 6 12 plain` returns
    `SAT (196.2s): A=[0, 2, 10, 18, 56, 64] C=[0, 4, 19, 24, 25, 28, 31, 48, 52, 55, 61, 67]`, re-verified
    as a factorization with both factors aperiodic (`z225/ctl72_free.out` (in `outputs.tar.gz`)).
  - With `sym`, the same instance is SAT in 2.2 s.
- `verify()` rejects periodic pairs and non-factorizations.
- **The Φ_m encoding agrees with numerical evaluation** of Σ ζ_m^x on 500 (set, m) pairs, 72 of them
  positive, including random sets with prescribed residue structure.
- **Non-vacuity.**
  - Z36 in s1 and s2 is SAT once an aperiodicity requirement is dropped, and the models are checked
    factorizations.
  - Z225 in s1 with C's aperiodicity dropped is SAT in 1.4 s: A = [0..14], C = 15Z225
    (`z225/ctl225.out` (in `outputs.tar.gz`)).
- **Calibration (`z225/ctl36.out` (in `outputs.tar.gz`)).** Z36 with |A| = |C| = 6 and both factors aperiodic:
  - plain: UNSAT in 25.1 s;
  - s1: UNSAT in 0.4 s;
  - s2: UNSAT in 0.6 s.
  This agrees with the earlier Z36 enumerations. The s1/s2 constraints give about a 50× speed-up.

**Z225 result.** **NOT DECIDED within the budget. Gap 1 remains open computationally.** Four runs, each on one
core:

| run | result |
|---|---|
| `goodcheck.py 225 15 15 s1 cadical153` | timeout after 2401 s, no answer |
| `goodcheck.py 225 15 15 s2 cadical153` | timeout after 2401 s, no answer |
| `goodcheck.py 225 15 15 s1 cadical153 sym` | timeout after 1816 s, no answer |
| `goodcheck.py 225 15 15 s2 cadical153 sym` | timeout after 1816 s, no answer |

Outputs are in `z225/z225_*.out` (in `outputs.tar.gz`). No SAT model appeared, so there is no counterexample, but also
no proof. As the author predicted, this is a pigeonhole-like UNSAT instance that plain CDCL does not
close in about 40 minutes, even with the signature split and the unit-symmetry breaking.

Suggestions to close it:
- Cube-and-conquer. Split s1/s2 further by the residue-count vectors mod 9 and mod 25, which the
  sig constraints make few. Run many short jobs.
- Or a direct enumeration: list the 15-sets C ∋ 0 with Φ_9, Φ_25 | C (case s1) up to units, then
  solve the exact cover for A.

I would not run either on a busy machine without a longer budget.

## 4. Reproduction

From `search/smooth-colouring/structure/pass19_review/z225/` (partly packed in `search/smooth-colouring/structure/pass19_review/outputs.tar.gz`), with Python 3.12 and python-sat 1.9:
```
python selftest.py                                   # ~12 s, prints ALL SELF-TESTS PASSED
python goodcheck.py 72 6 12 plain                    # negative control, SAT ~200 s (exit 10)
python goodcheck.py 36 6 6 s1 ; python goodcheck.py 36 6 6 s2      # UNSAT < 1 s each
python goodcheck.py 225 15 15 s1 cadical153 [sym]    # Z225 case s1
python goodcheck.py 225 15 15 s2 cadical153 [sym]    # Z225 case s2
```
Exit code 0 means UNSAT (claim verified for that case), and 10 means a re-verified violation.
