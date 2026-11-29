# Referee report: pass20_noncyclic/README.md (non-cyclic m_π = 15)

Referee: independent adversarial referee subagent, pass 21, 2026-11-29. I did not read the journal
(notes/smooth-colouring.md). I read the README, its five scripts and four logs, FINITE_LEVEL.md,
pass18_noncyclic/SPEC.md, pass19_noncyclic_B/README.md, pass13_mixed.md (and its verify.out), and
the relevant parts of pass2.md.

**Verdict: no blocking findings.** Lemma D, Lemma P and the projection step in §3.2 are correct
as far as I can check, with all hypotheses met. The reduced objects are exactly FINITE_LEVEL's (a),
(b_1^3) in Z9×Z65 and (b_1^5) in Z25×Z39. The logs reproduce. I also gave Lemma D at d = 75 an
independent numerical check, which came back INFEASIBLE. "Closed, conditional" is a fair label
once the FIX items are applied. The conditions are the pass-13/SPEC §1 setting, which includes
the dilation step, and FINITE_LEVEL's level-1 NONEs plus the exclusion of (a).

## Findings

### 1. FIX: Lemma D numerics. d = 75 is checkable cheaply, and d = 45 has only one program
*Location:* §2, the "[numerical: CP-SAT …]" block, and lemma_d2.log.

*Problem.*
- The README says d = 15 and d = 45 are INFEASIBLE "by lemma_d.py / lemma_d2.py". But lemma_d2.log
  shows that lemma_d2 finished only d = 15 ("run stopped during a=9 b=5"). So d = 45 rests on the
  reified lemma_d.py alone, and lemma_d.log was written by hand.
- d = 75 is said to have no numerical confirmation. lemma_d2 is slow because it uses 32 redundant
  cases with 2 workers each. Translation invariance reduces the problem to 4 cases:
  - translating c by (u, v) ∈ Z_a × Z_b multiplies all three sums by roots of unity, so it
    preserves every condition;
  - so the inner witness pair can be taken as (0, a/3) and the outer pair as (0, b/5), with two
    signs each.

*My check* (my own script, written to /tmp and not committed; it uses only nc20.phi_poly, which I
verified against sympy for d ∈ {3, 5, 9, 15, 25, 45, 75, 225}):
- **Model.** Variables c(x, y) ≥ 0 on Z_a × Z_b, with Σc = s.
- **Vanishing.** The 40 (resp. 24, 8) coefficients of Σ c z^{CRT(x,y)} mod Φ_d are 0.
- **Inner non-vanishing.** s3·(r_0 − r_{a/3}) ≥ 1, where r is the push-forward to Z_a.
- **Outer non-vanishing.** s5·(t_0 − t_{b/5}) ≥ 1, where t is the push-forward to Z_b.
- **Solver.** CP-SAT 9.15 with 16 workers.

| d | s = 15 (4 sign cases) | s = 8 control |
|---|---|---|
| 15 | INFEASIBLE ×4 (< 0.1 s) | OPTIMAL ×4 |
| 45 | INFEASIBLE ×4 (0.1 s each) | OPTIMAL ×4 |
| 75 | INFEASIBLE ×4 (0.5, 0.8, 4.5, 33 s) | OPTIMAL ×4 |

*Fix.*
- Add this 4-case model (or an equivalent), log it, and relabel d = 75 as [numerical: CP-SAT, one
  encoding].
- State that d = 45 has one complete program run, plus this one if adopted.
- Mark lemma_d.log as hand-transcribed.

### 2. FIX: §3.2 step 1 needs two one-line justifications
*Location:* §3.2 step 1: "These classes are all the nontrivial characters of Q of orders
(dλ, 1), (1, dμ) and (dλ, dμ)."

*Problem.* The statement is true, but the README does not say why.
- (i) Vanishing of an integer multiset's transform is invariant under Gal(Q(ζ)/Q). So A_k
  vanishing at λ, μ and λμ implies vanishing at their whole Galois classes.
- (ii) Every character λ^s μ^t of Q with s ∈ U(dλ) and t ∈ U(dμ) is σ_u(λμ) for the u ≡ s
  (mod dλ), u ≡ t (mod dμ) given by CRT, since gcd(dλ, dμ) = 1. Without (ii), "class [λμ]" would
  not cover all characters of order type (dλ, dμ).

*Fix.* Add (i) and (ii). The same CRT fact underlies "#triples = #3-classes × #5-classes" in
§3.1.

### 3. FIX: reconcile with pass13_mixed.md §3/§4, and cite its data as corroboration
*Location:* §3.2 and §4. Pass 13 is not mentioned there.

*Problem.* pass13_mixed.md §3 "Consequence" says: "If a reduction of the mixed case exists, it
must use the arithmetic of T …, not just homomorphisms of G". Pass 20's reduction (π × id)∘ψ is
exactly a homomorphism of G. A reader will see a contradiction.

It is only an apparent one:
- Prop. 2 and the 122 "none through G" tilings at n = 30 all live in **cyclic** H (Z9×Z25 and
  Z4×Z9 ≅ Z36). That is exactly the excluded pair (p², q²), the analogue of (9, 25).
- pass13_mixed/verify.out confirms the prediction for the non-cyclic n = 30 groups. All 120 sampled
  tilings in Z2²×Z9 and Z4×Z3² have (b^3) or (b^2) through G, as Lemma P predicts for |B'| = 6. This
  comes from an independent checker that enumerates all homomorphisms.

*Fix.*
- Add a paragraph saying that pass 13's obstruction is specific to cyclic H with both Sylow
  subgroups non-elementary.
- Record verify.out as supporting evidence.
- Qualify pass 13's "Consequence" sentence in its own file.
- Optionally run the Lemma P / reduction check on those 120 JSON tilings. This is a far stronger
  control than the 7 witnesses in reduce20.log.

### 4. MINOR: the dependency on FINITE_LEVEL is stated loosely
*Location:* Summary bullet 3, the conditions list, and §5 item 3.

*Problem.*
- "FINITE_LEVEL.md §3 reports NONE for each of those objects": §3 has no row for (a). (a) is
  excluded by Theorem 1 (§2.2 step 4) or by CCP Thm 5.1. §3.2 says this correctly, but the summary
  does not.
- The closure does not need FINITE_LEVEL's §2 Theorem 2 chain at all. The reduced objects *are*
  (b_1^3) and (b_1^5) instances. So the closure needs only:
  - the §3 level-1 rows for p = 3 and p = 5 (two families each), or the top rows plus Theorem 1;
  - and, for (a), Theorem 1 or CCP.
- FINITE_LEVEL §4 also notes there is no unrestricted negative control at p = 5. This now matters
  directly for the (3, 25) branch.

*Fix.*
- Reword the summary bullet.
- State the minimal dependency.
- Mention the p = 5 control gap as a residual risk.

### 5. MINOR: §3.1 completeness argument has small gaps in wording and code
*Location:* §3.1 and class_check.py.

*Problem.*
- (i) Pass-19 completeness is relative to `--tilecut`, which requires a partner that tiles H. The
  three realizer examples do tile H, but the README does not say so:
  - ker λ × ker μ is a subgroup;
  - {0,1,2} × ker μ has complement 3Z9 × (a transversal of ker μ);
  - ker λ × {0..4} has complement (a transversal of ker λ) × 5Z25.
- (ii) class_check.py recomputes W(B), but reads the orbit sizes from the pass-19 JSON. It does not
  recompute them, so "orbit sizes sum to 8, 12 and 24" is not an independent check.
- I verified the numbers by hand. GL2(F3) and GL2(F5) act transitively on the 4 and 6 lines, and Z9
  and Z25 each have one class per order. The orbits are therefore 4 + 4, 6 + 6 and 24, matching the
  JSON.

*Fix.* Add (i) and the hand orbit count, or recompute the orbits in code. In any case, §3.1 is not
needed for §3.2's closure. Say this explicitly, so a reader does not think the closure depends on
zpat2.

### 6. MINOR: the numerical evidence for Lemma P is thin, and the label should say so
*Location:* §3.2, the reduce20 table: "In every case Lemma P held for every admissible pair."

*Problem.*
- The n = 105 witnesses are all lifts. Each has exactly one admissible pair.
- Over all 7 witnesses, 12 pairs are tested.
- The lift_9_25 line is reported, but Lemma P does not claim the pair (9, 25).

This is not an error, since Lemma P is proved. But the sentence reads as broader evidence than it
is.

*Fix.* Say "12 admissible pairs over 7 witnesses, all lifts or n = 30 analogues", or add the
pass-13 tilings from finding 3.

### 7. MINOR: the reproduction section clobbers hand-annotated logs
*Location:* the Reproduction section.

*Problem.* `python lemma_d2.py > lemma_d2.log` overwrites a log whose last two lines were added by
hand. lemma_d.py has no logged command at all.

*Fix.* Write the logs to separate files, or mark which lines are hand-written.

### 8. MINOR: state the exact theorem and the inherited conditions
*Location:* the Summary, "the non-cyclic m_π = 15 case is closed".

*Problem.*
- **What is excluded.** The statement should say exactly what it rules out. That is: there is no
  periodic tiling with a period lattice Λ such that m_π(Λ) = 15 and the {3,5}-Sylow subgroup of
  Z^44/Λ is non-cyclic.
  - H is well defined: two such lattices inside Per(L) differ by an index coprime to 195.
  - The cyclic case Z9 × Z25 stays open.
- **Dilation step.** Its justification is not precise. SPEC §1 cites it as "finite form of
  Horak–Kim with the roles of the two factors swapped". Horak–Kim Thm 8, as quoted in pass2.md,
  dilates the tile V = T, not the translation set. What is needed is the finite-abelian-group
  dilation theorem (Tijdeman, extended by Sands; see Szabó–Sands): A ⊕ B = G and gcd(k, |B|) = 1
  imply A ⊕ kB = G.
- **Review status.** The step is listed as unreviewed in README §5, and that is correct. It is the
  one inherited step that the pass-19 FINITE_LEVEL review did not cover. Lemma A was covered;
  dilation of B into H × 0 was not.

*Fix.*
- Add the precise statement.
- Cite the correct form of the dilation theorem.
- Keep "conditional on the unreviewed dilation step" in the headline label.

## What I checked

1. **Lemma D proof, line by line, for all three d.** I found no gap.
   - The choice of a prime-order inner factor: Z3 for d = 15 and 75, Z5 for d = 45.
   - Step 2: the degree [Q(ζ_{p r^k}) : Q(ω_p)] = φ(r^k), so Φ_{r^k} is the minimal polynomial over
     Q(ω_p).
   - Step 3: the coset structure from Q(x)Φ_r(x^{r^{k−1}}).
   - Step 4: the kernel Z·1 of Z^p → Z[ω_p].
   - Steps 5–6: non-negativity of v_ρ and m_y, and the count 15 = rV + pM.
   - Steps 7–8: both implications. The outer sum vanishes when t is constant on the cosets of
     r^{k−1}Z.
   - Step 9: both linear Diophantine equations.
   - **d = 75 has a valid proof** (p = 3, r = 5, k = 2), and now an independent numerical check
     (finding 1).
2. **Lemma P**:
   - the push-forward identity B̂(λ^i μ^j) = Σ c(x, y) ω^{ix} η^{jy};
   - the existence of λ and μ (15/9 and 15/25 are not integers);
   - the exponents 75, 45 and 15 of the non-cyclic H, so (9, 25) cannot occur;
   - the four abelian groups of order 225 are all covered.
3. **§1 fibre form**:
   - B' ⊆ H × 0 gives A_k ⊕ B' = H for every k;
   - the multiset-to-set step;
   - Â_k = 0 wherever B̂' ≠ 0.
4. **§3.2 projection**:
   - π is surjective;
   - B̂0 = Φ-mask products vanish exactly on the classes of Q with an intermediate-order component;
   - the size count gives π(A_k) ⊕ B0 = Q;
   - injectivity on T;
   - (π × id)∘ψ is a surjective homomorphism;
   - the fibre-coset argument for Z_{p²};
   - the identifications Z5×Z13 ≅ Z65 and Z3×Z13 ≅ Z39;
   - a match with the FINITE_LEVEL §2.1 definition of (b_1^p) (group, full-coset fibres,
     injectivity) and of (a);
   - the alternative route via m_π(Λ) = |B0| ∈ {1, 3, 5}: ker((π × id)∘ψ) is a period lattice of
     index 195·|B0|, and the excluded set is divisor-closed.
5. **"Maximal zero pattern" and the decoupling lemma**:
   - §3.2 does not use them;
   - the §4 statements about pass-19 Lemma 2, the corollary (monotonicity in Z(B')) and the quotient
     lemma are correct;
   - realizers of the triples tile H.
6. **The counts of triples** (8, 12, 24), the class counts (|X| = 14, 20, 34), and the orbit
   decomposition.
7. **The §3.3 cyclic by-product statement.** It is correct as stated: only B̂' = 0 at orders 3 and 5
   remains.
8. **Code.**
   - nc20.char_exp is now exact: (w·d)//m is an integer whenever ord(w) | d.
   - mixed_exp combines exponents correctly.
   - reduce20 checks the original tiling, Lemma P, the reduced tiling and the fibre condition from
     the definitions.
   - The `trip` predicate in class_check matches the claim.
   - The lemma_d/lemma_d2 encodings are correct, and the translation reduction in lemma_d2 is valid.
9. **Re-ran** `reduce20.py ../pass18_noncyclic/wit/*.txt` and `class_check.py`. Both outputs are
   byte-identical to the committed logs. I did not re-run lemma_d*.py (it is slow). I replaced it
   with the 4-case model of finding 1.
10. **Cross-checked against pass13_mixed/verify.out**: consistent (finding 3).

## Responses to referees (pass 22)

1. FIX (Lemma D numerics): fixed in §2. d = 45 now stated as one complete pass-20 run (lemma_d.py only; lemma_d2 finished only d = 15); lemma_d.log marked hand-transcribed; the pass21_lemmad75 two-program complete enumeration (d = 15, 45, 75, with controls) is cited as [numerical: two independent programs, not reviewed]; the referee's 4-case CP-SAT run is recorded as uncommitted. Not done: committing and logging the referee's own 4-case model, since the script was not committed and pass21_lemmad75 already gives a complete check at all three d by two programs.
2. FIX (§3.2 step 1 Galois/CRT): fixed; (i) Galois invariance and (ii) the CRT σ_u argument added to step 1, and §3.1's triple count now points to it.
3. FIX (pass 13): partly fixed. A "Relation to pass 13" paragraph after the reduce20 table explains that pass 13's obstruction is specific to cyclic H with both Sylow subgroups non-elementary, and records pass13_mixed/verify.out (120 non-cyclic n = 30 tilings with (b^3) or (b^2) through G) as supporting evidence. Not done: qualifying the "Consequence" sentence in pass13_mixed.md itself (outside the files this pass may edit), and the optional Lemma P run on the 120 tilings.
4. MINOR (FINITE_LEVEL dependency): fixed in the Summary and §5 item 3: level-1 rows for p = 3, 5 (or top rows plus Theorem 1), (a) by Theorem 1 or CCP Thm 5.1, §2 Theorem 2 chain not needed, p = 5 control gap stated as residual risk.
5. MINOR (§3.1 gaps): fixed in §3.1: realizers tile H (complements given), orbit sizes marked as read from the pass-19 JSON with the hand orbit count added, and §3.1 stated as not needed for §3.2.
6. MINOR (Lemma P evidence): fixed; now "12 admissible pairs over 7 witnesses", thin, lifts or n = 30 analogues, and lift_9_25 is a pair Lemma P does not claim.
7. MINOR (reproduction clobbers logs): fixed; reproduction writes to *_rerun.log, says not to overwrite lemma_d.log / lemma_d2.log, and marks the hand-written lines; Files entry for lemma_d2.log updated.
8. MINOR (exact theorem, dilation): fixed in the Summary: exact statement (no periodic tiling with a period lattice Λ with m_π(Λ) = 15 and non-cyclic {3,5}-Sylow; H well defined; cyclic case open), dilation step cited as Tijdeman/Sands (Szabó–Sands) instead of Horak–Kim, and kept as an unreviewed condition in the headline and in §5 item 1. Not done: the same citation fix in pass18_noncyclic/SPEC.md §1 (outside the files this pass may edit).
- Labels: "[own argument, unreviewed]" changed to "[own argument, refereed pass 21; not Lean-checked]" throughout.
