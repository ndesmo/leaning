# Referee report: pass20_descent/README.md (Theorem D, (J_{2,2,1}) = Σ_R)

Referee: independent adversarial referee, pass 21 (2026-11-29). The author's journal was not read.

**Verdict: no blocking findings.** Theorem D, L0–L2, Lemma D and the identification (J_{2,2,1}) = Σ_R
all check out. The Łaba–Londner statements are quoted correctly and their hypotheses are met in both
alternatives of (H). There are some fixes, mainly one ambiguous overclaim about m_π = 195, an
incomplete dependency list for the m_π = 15 closure, and one mislabelled "non-cyclic" witness.

## Findings

1. **FIX — Summary, bullet "The same holds for m_π = 195 itself".**
   - Problem: this sits under "once rsat finishes UNSAT, cyclic m_π = 15 is closed". So it reads as
     if cyclic m_π = 195 is also closed once rsat finishes. That is false. For m_π = 195, Theorem D
     (second alternative) only gives *some* (J_α) with α ≤ (2,2,2). The mixed members (2,1,2),
     (1,2,2) and (2,2,2) are not decided by anything (§6 "Next steps" item 2 says so). Only the
     *descent* holds for m_π = 195, not the closure.
   - Fix: reword to "Theorem D (the descent, not the closure) also applies to m_π = 195, by LL-odd
     Thm 1.2. It lands in (J_α), α ≤ (2,2,2), and the mixed members (2,1,2), (1,2,2), (2,2,2) are
     open."

2. **FIX — §4 bullet "It uses only LL-FMP Cor 6.2 plus L0–L2", and §6 "Conditional closure".**
   - Problem: the dependency list is incomplete. Closing cyclic m_π = 15 also needs the members
     (1,1,1), (2,1,1) and (1,2,1) of the family to be excluded. These are (a), (b_1^3) and (b_1^5)
     by "Pure (J) = (b)". So the closure also rests on:
     - the FINITE_LEVEL §3 searches (numerical, with symmetry breaking), either directly at level 1
       or via the top runs plus Theorem 1 monotonicity (composite_B.md);
     - the "Pure (J) = (b)" argument;
     - qcomp.py and rsat (which is still running);
     - LL-FMP Thm 1.1 bullet 2 (T1, i.e. CM).
     It is still true that Theorem 4 and Sands are not used.
   - Fix: list these dependencies, or say "uses LL-FMP Cor 6.2, L0–L2, the level-1 (b) NONEs of
     FINITE_LEVEL §3, qcomp.py and the rsat UNSAT".

3. **FIX — §5 and Summary, "all seven non-cyclic witnesses".**
   - Problem: `nc_descent.out` lists `lift_9_25.txt` with G = [9, 25, 7]. That group is Z9 × Z25 × Z7
     ≅ Z1575, which is **cyclic**. So only six of the seven tested witnesses are non-cyclic.
   - Fix: say "six non-cyclic witnesses plus one cyclic one (lift_9_25)", or drop it from the
     non-cyclic count. This weakens the (already labelled) numerical support for GT2 slightly.

4. **MINOR — Theorem D, converse "(J_α) gives a periodic tiling with m = ∏ p^{α_p−1}".**
   - Problem: (J_α) does not require ψ to be surjective. If ψ(Z^44) = ⟨A⟩ is a proper subgroup H of
     Z_{M_α}, this is not a tiling of Z^44/Λ with that m. Restricting B^♭ to H still gives a periodic
     tiling, but with m equal to |H|/195, a proper divisor. This can happen: B̂^♭ vanishes on
     H^⊥ \ {1} iff the order-p characters there have 1 ∈ L_p, i.e. α_p ≥ 2.
   - Fix: say "a periodic tiling with m dividing ∏ p^{α_p−1}". This is harmless for exclusion
     purposes.

5. **MINOR — Theorem D, the hypothesis "G cyclic" and the choice of Λ.**
   - Problem: m and cyclicity depend on Λ ⊆ Per(L). Z^44/Per(L) is cyclic iff some Λ gives cyclic
     G, since every quotient by a sublattice surjects onto Z^44/Per(L). (H) is easiest with
     Λ = Per(L). The statement is correct as "for the given Λ", but the m_π = 15 consequence is
     cleaner if stated for Λ = Per(L), in line with the FINITE_LEVEL §2 quantifier remark.
   - Fix: add one sentence.

6. **MINOR — Theorem D, second alternative (the induction).**
   - Problem: it is correct. I checked it against the LL-FMP Cor 6.2 proof as fetched: induct on
     M = 195²·m'; strip p | m', which is coprime to |A| = 195; Tijdeman gives Ã(X) = A(X^p) ⊕ B;
     apply Thm 6.1 with hypothesis (ii) from the induction hypothesis (T2 for *both* tiles, which
     LL-odd supplies at the base); then T2 for A follows from Ã, because S_A has no power of p and
     Φ_s(X) | A(X^p) ⇔ Φ_s | A for p ∤ s. The base case LL-odd Thm 1.2 needs |A| = |B| = 195, which
     holds at M = 195².
   - Note: LL-odd itself remarks (Intro, after Cor 1.3) that for |A| ≠ p_i p_j p_k, T2 follows from
     LL-FMP Cor 6.2. The induction needs the prime-stripping step to be valid when v_p(M) ≥ 2. Your
     induction on M (not on K) handles that.
   - Fix (optional): write the induction on M explicitly, with P(M) = "T2 for both tiles in every
     tiling of Z_M with |A| = 195", instead of "exactly as in the proof of Cor 6.2".

7. **MINOR — §4, rsat progress figure.**
   - Problem: README says 7334/7813 tasks of run 3. When I looked, run 3 was at 7409/7813, and there
     were 9034/9435 checkpoint files, all UNSAT. The figure is just stale.
   - Fix: timestamp the figure, and state the completion criterion: 9435/9435 checkpoints, all
     UNSAT.

8. **MINOR — §1, citation details.**
   - Problem: the arXiv listing of 2106.14044 has no journal reference. The "Invent. Math. 2023"
     attribution is (as far as I know) correct, but it was not verified from the source read. The
     abstract says "all integer tilings of period M = (p_i p_j p_k)²". The |A| = |B| restriction is
     in Thm 1.2 only, and your quote of Thm 1.2 matches the HTML verbatim.
   - Fix: none needed beyond noting where the journal reference came from.

## What I checked

- **LL quotes, against arXiv HTML.**
  - LL-FMP (2106.14042v3) Thm 1.1 (T1/T2 and the three CM bullets): matches.
  - Thm 6.1: hypotheses (i) A ⊂ p_i Z_M and (ii) T2 for both tiles in all tilings of Z_{M/p_i} with
    |A'| = |A| and |B'| = |B|/p_i. Matches.
  - Cor 6.2: statement matches. The proof is induction, with Tijdeman dilation Ã(X) = A(X^{p_K})
    for p_K ∤ |A|, then Thm 6.1, then "T2 for A involves only Φ_s with gcd(s, p_K) = 1".
  - LL-odd (2106.14044v3) Thm 1.2: verbatim match, including |A| = |B| = p_i p_j p_k and distinct
    odd primes.
- **Hypotheses.**
  - Cor 6.2 needs at most two primes dividing both |A| = 195 and |B| = m. That is exactly "at most
    two of 3, 5, 13 divide m"; primes outside π divide only |B|.
  - The second alternative of (H) meets LL-odd at M = 195², then the induction (finding 6).
  - Cyclic G: T2 is Aut-invariant, so the identification G ≅ Z_M is harmless.
  - The missing cases are exactly "3·5·13 | m, with some exponent ≥ 2", which §6 lists as not
    covered. No other gap.
- **L0, Lemma D, L1, L2.**
  - I re-derived each.
  - (T1) at |A| = 195 forces S_A to hold exactly one power of each of 3, 5, 13 and nothing else,
    since Φ_{p^j}(1) = p.
  - The B^♭ factor computation (l = j zero, l < j nonzero, l > j gives p) is correct.
  - Galois conjugacy gives Φ_s.
  - B^♭ + K_p = B^♭ when n_p ∈ L_p, and π(B^♭) is the standard complement of Z_{M/p}.
  - S_{A'} and the α_p are preserved.
  - Descent terminates at M_α with α_p ≤ v_p(|G|), and α_p = 1 if p ∤ m.
- **(J_α) properties.**
  - Monotonicity via x ↦ px: OK.
  - Pure (J) ⇔ (b_i^p): Φ_{p^{i+1}} | A_k means multiplicity is constant on cosets of p^i Z, so with
    |A_k| = p each fibre is one coset. OK.
  - The excluded list maps to (b_4^3), (b_3^5) and (b_1^13). OK.
- **(J_{2,2,1}) ⇔ Σ_R, both directions.**
  - The Fourier separation over Z13 gives |A_k| = 15 and Φ_9, Φ_25, Φ_225 | A_k, i.e. A_k ⊕ Q = H
    (Q = B^♭), with multisets forced to be sets by L0.
  - qcomp's exact cover enumerates each complement X of Q exactly once. **Re-ran qcomp.py: "1575 /
    1575 / equal: True" (0.4 s).**
  - Conversely, Σ_R's (R1)+(R2) gives fibres that are C/D translates, hence complements of Q, hence
    (J). Injectivity is automatic in the (J) direction.
- **rsat.py encoding, read in full.**
  - One-hot coordinates; ψ(1) = 0; additivity via the smallest prime factor.
  - Injectivity via E_c indicators and ¬E0 ∨ ¬E1 ∨ ¬E2. This is sound: E_c is forced true on
    equality.
  - Residue indicators. (R2') C-type: one residue mod q per fibre (Rc), and one residue mod p per
    row y (Sc[y]). D-type is symmetric.
  - (R1)+(R2') ⇔ (R1)+(R2) by the counting argument (≤ 15 per fibre, 195 points): checked.
  - Large-prime elimination: primes with 2l > 195 occur only as themselves, and a/l is never a large
    prime. Completion into free slots preserves injectivity.
  - Symmetry: Aut(Z9 × Z25 × Z13) = U(9) × U(25) × U(13) preserves C/D shapes and fibres. Tasks are
    (Aut-orbit rep of ψ(2), Stab(g2)-orbit rep of ψ(3)), which covers every orbit. Learned clauses
    across assumption-only tasks are sound.
  - No restriction beyond (J_{2,2,1}) is imposed in the default n = 195 mode, which has no
    --onlyC/--onlyD/--need/--card.
- **nc_descent.out**: read. This led to finding 3. I did not re-run it and did not audit the GT2
  code.
- **Not done**: I did not read LL-odd beyond Thm 1.2 and the intro remark, did not verify the
  Invent. Math. reference, and did not re-run rsat or audit summarize.py.

## Responses to referees (pass 22)

1. FIX (m_π = 195 bullet): fixed. Summary now says Theorem D gives the descent, not the closure, for m_π = 195, landing in (J_α) with α ≤ (2,2,2), and that (2,1,2), (1,2,2), (2,2,2) are open.
2. FIX (dependency list): fixed in §4 (new bullet list: LL-FMP Cor 6.2, Thm 1.1 bullet 2 (T1), L0–L2; FINITE_LEVEL §3 level-1 rows or top rows plus Theorem 1 for (1,1,1), (2,1,1), (1,2,1) via "Pure (J) = (b)"; qcomp.py; rsat), in §6 "Conditional closure" and in the Summary.
3. FIX (lift_9_25 is cyclic): fixed in Summary, §5 and §6 "Conjectured": seven witnesses, six non-cyclic plus the cyclic lift_9_25 (G ≅ Z1575).
4. MINOR (converse m): fixed in Theorem D: "m dividing ∏ p^{α_p−1}", with the non-surjective ψ case stated.
5. MINOR (choice of Λ): fixed; one paragraph after Theorem D states the result is for the given Λ, that Z^44/Per(L) is cyclic iff some Λ gives cyclic G, and that the m_π = 15 consequence is for Λ = Per(L) (also in §6).
6. MINOR (induction): fixed; Theorem D proof now writes the induction on M with P(M), base LL-odd Thm 1.2, step via Tijdeman dilation + LL-FMP Thm 6.1.
7. MINOR (rsat figure): fixed in §4: timestamped 2026-11-29 02:50, 9264/9435 checkpoints in pass17_R_sat/out/n195_R/, all UNSAT; completion criterion 9435/9435 all UNSAT.
8. MINOR (Invent. Math. reference): fixed in §1: notes that the arXiv listing has no journal reference and the journal attribution was not checked against a source.
- Labels: all "[own argument, unreviewed]" and the §6 "Proved" heading changed to "[own argument, refereed pass 21; not Lean-checked]"; "provably fails" changed to "fails".
