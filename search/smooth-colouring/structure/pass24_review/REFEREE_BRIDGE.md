# Referee report: the bridge BR in `MIXED_15.md` §3.1 (Part C, H cyclic)

Referee: independent subagent, pass 24, 2026-11-29. Scope: `../../MIXED_15.md` (read in full;
§1, §2 step table, §3.0, §3.1, §7), the exact statement and proof of Theorem D and L0–L2 in
`../pass20_descent/README.md` §2–3, Lemma A in `../pass2.md` §2 and its pass-22 check
(`../pass22_review/REFEREE_DILATION.md` §2 step 0), the case statement in
`../pass20_noncyclic/README.md` §1. Steps already refereed (Lemma A, D, S, LD, LP, R, T, TD, PJ, Q;
passes 6, 12, 19, 21, 22) were not re-refereed; only their exact statements were used.

## Verdict

**BR is correct. No BLOCKER, no FIX.** Four MINOR items (wording/presentation; one of them is a
false side remark in `pass20_noncyclic/README.md` that the m_π = 15 chain does not use).
Label after this report: [own argument, refereed pass 24; not Lean-checked].

## 1. What BR claims, stated precisely

Given a period lattice Λ with m_π(Λ) = 15 and H(Λ) cyclic. Step A gives a surjective homomorphism
ψ = k0φ: Z^44 → G := G0_π (G0 = Z^44/Λ), injective on T, with ψ(T) ⊕ B = G, |G| = 2925,
|B| = 15. BR: Theorem D applies to the tiling L' = ψ^{-1}(B) with period lattice Λ' = ker ψ, and
Z^44/Λ' ≅ G is cyclic iff H(Λ) is. Hence (J_α) for some α ≤ (2,2,1) with α_13 = 1.

## 2. Line-by-line check

**(a) L' is a periodic tiling with lattice ker ψ, and Z^44/ker ψ ≅ G.**
- T ⊕ L' = Z^44: for z ∈ Z^44 there is exactly one pair (a, b) ∈ ψ(T) × B with ψ(z) = a + b;
  ψ injective on T gives exactly one t ∈ T with ψ(t) = a, and then z − t ∈ ψ^{-1}(b) ⊆ L'.
  Uniqueness: z = t + l = t' + l' with l, l' ∈ L' gives ψ(t) + ψ(l) = ψ(t') + ψ(l'), so
  ψ(t) = ψ(t') by uniqueness in ψ(T) ⊕ B, so t = t'. Correct.
- L' + ker ψ = L' (trivial), and [Z^44 : ker ψ] = |ψ(Z^44)| = |G| = 2925 because ψ is onto
  (φ is onto and k0·G0 = G0_π, since k0 ≡ 1 mod exp G0_π and ≡ 0 mod exp G0_π'). Correct.
- The factorisation of Z^44/ker ψ induced by (T, L') is, under the isomorphism ψ̄, exactly
  ψ(T) ⊕ ψ(L') = ψ(T) ⊕ B (ψ(ψ^{-1}(B)) = B since ψ is onto). So "ψ" of Theorem D can be taken
  to be the given ψ. Correct.
- §3.0 asserts this ("The new factorisation is the tiling L' …") without the verification above
  (MINOR 1).

**(b) "cyclic iff H is"; what H is.** H = H(Λ) is the Hall {3,5}-subgroup of G0 = Z^44/Λ
(§1, line 20). |G0| = 195·m with m_π = 15 gives |G0_3| = 9, |G0_5| = 25, |G0_13| = 13, so
G = G0_π = H × G0_13 with G0_13 ≅ Z13. A finite abelian group is cyclic iff each Sylow subgroup
is, so G is cyclic iff G0_3 ≅ Z9 and G0_5 ≅ Z25, i.e. iff H ≅ Z9 × Z25. Correct. The π′-part
G0_π' is killed by k0 and does not enter G, so it is irrelevant to Part C (and to Part N, which also
starts from step A's G). Correct.

**(c) Hypotheses of Theorem D for (L', ker ψ).** Theorem D (pass20_descent §3, line 151): "Let G be
cyclic with |G| = 195m, and let ψ(T) ⊕ B = G be a periodic tiling at n = 195, with G = Z^44/Λ.
Assume (H)." Here:
- G = Z^44/ker ψ cyclic of order 2925 — yes (b);
- periodic tiling at n = 195 with this quotient — yes (a);
- m := |G|/195 = 15 (the reduced m, not the original m of Λ, which may contain any π′-factor);
  only 3 and 5 divide it, so the first alternative of (H) holds. For Cor 6.2 inside the proof:
  M = 3²·5²·13, and 13 divides |A| = 195 but not |B| = 15. Yes.
- The statement remark (line 160) "The statement is for the given Λ" — Theorem D is not restricted
  to Λ = Per(L); it may be applied to the period lattice ker ψ of L'. So BR is a **verbatim
  application** of Theorem D; the sentence in BR "Theorem D's proof uses only that …" is true
  (I re-read the proof: T1/T2 use only A ⊕ B = Z_M with |A| = 195; L1, L2 and Lemma D use only that
  ψ is a homomorphism injective on T) but not needed (MINOR 2).

**(d) Conclusion.** Theorem D gives (J_α) with α_p ≤ v_p(2925) = (2, 2, 1) and α_p = 1 for p ∤ 15,
so α ∈ {1,2} × {1,2} × {1}: exactly the four members listed in §3.1. Exhaustive. Correct.

**(e) Is the case split of MIXED_15 exhaustive?** Every finite abelian G0 of order 195·m with
m_π = 15 is G0_3 × G0_5 × G0_13 × G0_π' with |G0_3| = 9, |G0_5| = 25, |G0_13| = 13 and G0_π'
arbitrary. H = G0_3 × G0_5 has four isomorphism types:

| H | G = G0_π | handled by |
|---|---|---|
| Z9 × Z25 | Z2925 (cyclic) | Part C, via BR + Theorem D (any G0_π', e.g. G0 ≅ Z2925 × Z2²) |
| Z3² × Z25 | non-cyclic | Part N, (ord λ, ord μ) ∈ {(3,5), (3,25)} |
| Z9 × Z5² | non-cyclic | Part N, (ord λ, ord μ) ∈ {(3,5), (9,5)} |
| Z3² × Z5² | non-cyclic | Part N, (3,5) only |

The split is made per Λ, on H(Λ), and both parts work on step A's G only, so G0_π' never matters.
The coverage gap named in the pass-23 journal (H cyclic, G0_π' non-cyclic) is closed by BR. No case
is missing. (The m_π-values 39, 65, 195, … and 45, 75, 225, … are outside the claim and §7 says so.)

**(f) Overclaims.** None in BR. §1 line 37 "Every step is argued for an arbitrary period lattice Λ"
is accurate for Part C only because of BR (Theorem D's own m_π = 15 consequence in pass20_descent
is stated for Λ = Per(L), line 161–162; MINOR 3). The side remark "H is well defined" in
`pass20_noncyclic/README.md` line 19 is false in general but unused (MINOR 4).

## 3. Numerical check on small analogues

Script `bridge_check.py` (this folder) [numerical: single implementation, own code]. Analogue:
T = T_n, π = primes dividing n, G0 = G_π × G_π' with G_π cyclic and G_π' **non-cyclic**, so G0 is
not cyclic and Theorem D as literally stated does not apply to G0. For random homomorphisms
ψ0: Z^k → G0 that are **onto** G0 and injective on T it (1) decides by exact cover on G0 whether
ψ0(T) tiles G0 and takes the complement B0 found; (2) applies step A (k0 by CRT, ψ = k0ψ0) and
checks ψ onto G_π, injective on T, B = B0 ∩ G_π of size m_π and ψ(T) ⊕ B = G_π; (3) on the reduced
cyclic tiling reads α_p from (T1) (the unique level with Φ_{p^α} | A), checks it is unique, that
(J_α) holds (vanishing at every mixed order ∏_{p∈P} p^{α_p}), α_p ≤ v_p(|G_π|), and α_p = 1 for
p ∤ m_π (the analogue of α_13 = 1). Zero tests are numeric (|Â| < 1e-7; sums of ≤ 6 roots of
unity).

| run | G0 | factorisations of G0 found | step A ok | (J_α) ok | α seen |
|---|---|---|---|---|---|
| `bridge_check.py 6 200 1 12 5,5` | Z12 × Z5² (H = Z4 cyclic, m_π = 2, "13" ↔ 3) | 200 | 200/200 | 200/200 | (1,1): 184, (2,1): 16 |

Output in `bridge_n6.out`. A first version without the "onto G0" filter reported 16 cases where
k0ψ0 was not onto G_π; those ψ0 were not onto G0, so G0 was not Z^k/ker ψ0 — a test artefact, not
a counterexample, and it shows why surjectivity of φ (step A) matters for "Z^44/ker ψ ≅ G". A
second run on Z36 × Z5² (both primes of π dividing m_π) was too slow in Python within the budget
(exact cover on 900 elements) and was stopped without output, so it tested nothing; an n = 30
analogue (Z180 × Z7², 8820 elements) was not attempted for the same reason. Limits: n = 6 has |A| = 6 with two primes, so T2 there follows from CM directly and
the test exercises step A + the bridge + the descent bookkeeping, not LL Cor 6.2. Nothing here
touches T_195.

## 4. Findings

1. **MINOR (§3.0, lines 92–93: verify that L' is a tiling).** The sentence "The new factorisation
   is the tiling L' = ψ^{-1}(B) with period lattice ker ψ of index 2925" is asserted without
   argument, and BR depends on it. Fix: add "(T ⊕ L' = Z^44: ψ(z) = ψ(t) + b uniquely, and ψ is
   injective on T; ker ψ has index |G| = 2925 because ψ is onto; ψ(L') = B.)"
2. **MINOR (§3.1 BR wording).** "Theorem D's proof uses only that …" invites the reader to re-check
   the proof; in fact Theorem D's *statement* applies verbatim to (L', ker ψ): its G is
   Z^44/ker ψ ≅ G, cyclic, and its m is the reduced m = 15, not the m of Λ. Also "Z^44/Λ (whose
   π′-part may be non-cyclic, e.g. Z2925 × Z2²)" names the whole group as its π′-part. Fix: say
   "(e.g. Z^44/Λ ≅ Z2925 × Z2², whose π′-part Z2² is non-cyclic)" and "Theorem D applies verbatim to
   L' and its period lattice ker ψ (its statement is for any period lattice, pass20_descent line
   160); its m is |G|/195 = 15."
3. **MINOR (`pass20_descent/README.md` lines 160–162, not BR).** "The m_π = 15 consequence below is
   stated for Λ = Per(L)" is now narrower than what MIXED_15 uses (any Λ, through BR). Not wrong.
   Fix (optional): add "for an arbitrary period lattice with H cyclic, apply Theorem D to
   ψ^{-1}(B) as in MIXED_15 §3.1 (BR)".
4. **MINOR (`pass20_noncyclic/README.md` line 19, not BR; false but unused).** "H is well defined:
   two such lattices inside Per(L) differ by an index coprime to 195." This holds when
   m_π(Per(L)) = 15, but not in general: if m_π(Per(L)) ∈ {1, 3, 5}, two lattices Λ1, Λ2 ⊆ Per(L)
   with m_π = 15 can differ by an index divisible by 3 or 5, and their Hall subgroups can differ
   (pattern: in Z² with P = 3Z × Z, Λ1 = 9Z × Z gives Z9, Λ2 = 3Z × 3Z gives Z3²). Nothing depends on
   it, because Part N and MIXED_15 argue per Λ and split on H(Λ). Fix: "H = H(Λ) depends on Λ; it is
   determined by Per(L) when m_π(Per(L)) = 15. The claim is per Λ, so this does not matter."

Remaining gap (not BR's): Part C still needs the second program rsat to finish (§4 completion
criterion); BR changes nothing there.

## Responses (pass 24, same subagent, after the report was written)

| item | response | where |
|---|---|---|
| 1 MINOR | Applied: one-sentence verification added after "The new factorisation …". | `MIXED_15.md` §3.0 |
| 2 MINOR | Applied: BR now says Theorem D applies verbatim, with the reduced m = 15; the example is reworded. | `MIXED_15.md` §3.1 |
| 3 MINOR | Not applied (outside this brief's edit list; wording only). Left for the parent. | — |
| 4 MINOR | Not applied (outside this brief's edit list; the remark is unused). Left for the parent. | — |
| label | BR row and §3.1 relabelled "[own argument, refereed pass 24 (structure/pass24_review/REFEREE_BRIDGE.md); not Lean-checked]"; §0 status, §1 Part C label and §7 residual-risk line updated to match. | `MIXED_15.md` header (lines 6–7), §1 Part C label (line 33), table row BR (line 73), §3.1 (line 102), §7 residual risks (line 267) |

### Stale statuses fixed (mechanical, separate from the referee judgement)

Facts used: rsearch: cyclic m_π = 15 Σ_R NONE, 6831/6831 tasks. rsat (second program): 9417
checkpoint files at the time of editing, every one UNSAT, run 5 still going — it confirms, it does
not "close". jdfs (pass22_jdfs): all four α (3,2,1), (2,3,1), (2,1,2), (1,2,2) finished at n = 195,
every task UNSAT [numerical: one program, validated, unreviewed]. Edits (status text only; no mathematical content changed):

| file | where | change |
|---|---|---|
| `../pass20_descent/README.md` | Summary line 17 | "once rsat finishes UNSAT, cyclic m_π = 15 is closed" → reduces to Σ_R; Σ_R NONE by `rsearch.rs` (6831/6831); rsat is the second program, still running, confirms rather than closes |
| `../pass20_descent/README.md` | §4, old lines 217–219 | rsat 9264/9435 (run 4) → rsearch NONE 6831/6831; rsat 9417/9435 all UNSAT, run 5 running, not complete, confirms not closes; pointer to MIXED_15 |
| `../pass20_descent/README.md` | §6, old line 259 | "Conditional closure. Once rsat finishes UNSAT …" → "Closure route", Σ_R NONE by rsearch, rsat would make it two programs; pointer to BR for arbitrary Λ |
| `../pass17_R_sat/README.md` | lines 7–9 | PARTIAL → "PARTIAL, still running", 9417/9435 all UNSAT, run 5; the n = 195 section is the pass-17 snapshot; second program confirming rsearch, not closing |
| `../pass18_thm4/THEOREM4.md` | line 3 | status: refereed pass 19 (REFEREE_THM4, no fatal error), W1–W5 applied pass 20, not used by MIXED_15; original line kept |
| `../pass18_thm4/THEOREM4.md` | §7 item 1 (old 492) | "reviewed in earlier passes" → Lemma A refereed passes 6, 12, 19, 22; dilation first refereed pass 22 |
| `../pass18_thm4/THEOREM4.md` | §7 item 2 (old 497) | (b_1^p) NONEs "[numerical: single implementation]" → two independent program families since pass 5 (FINITE_LEVEL §3) |
| `../pass18_noncyclic/SPEC.md` | line 3 | "Not reviewed" → §1 refereed pass 22 (REFEREE_DILATION, Correct), read by pass-21 referee; rest not reviewed. (The journal says only "SPEC.md:3"; this is the SPEC whose §1 was refereed. `../pass16_R/SPEC.md` line 3 also says "Not reviewed" and was left alone.) |
| `../../MIXED_15.md` | §7 item 2 | jdfs "unfinished" → finished at n = 195, every task UNSAT [numerical: one program, validated, unreviewed] |

Not changed: MIXED_15's own rsat counts (9295/9435 in the header, §1, §2 ΣR-2, §4) and the §6 audit
snapshot are dated pass-23 snapshots; `audit_mixed15.py` re-run in pass 24 gives NO FAILURES,
C1 PENDING.

## Responses to items 3 and 4 (pass 25, parent)

| item | response | where |
|---|---|---|
| 3 MINOR | Applied. After "The m_π = 15 consequence below is stated for Λ = Per(L) …" a sentence now says that for an arbitrary period lattice with H(Λ) cyclic (Z^44/Λ itself need not be cyclic) Theorem D is applied to the reduced tiling ψ^{-1}(B) with period lattice ker ψ and m = \|G\|/195, i.e. the bridge BR of MIXED_15 §3.1, with this report as its referee. | `../pass20_descent/README.md`, Theorem D statement remark (old lines 163–165) |
| 4 MINOR | Applied, with the referee's wording. "H is well defined: two such lattices inside Per(L) differ by an index coprime to 195" is replaced by: H = H(Λ) depends on Λ; it is determined by Per(L) when m_π(Per(L)) = 15 but not in general (P = 3Z × Z: Λ1 = 9Z × Z gives Z9, Λ2 = 3Z × 3Z gives Z3²); the claim and the argument are per Λ, so nothing depends on it. The old sentence is quoted there as corrected. | `../pass20_noncyclic/README.md` §"What is excluded" (old line 19) |

Related status fixes in the same pass (mechanical): `../pass16_R/SPEC.md` line 3 ("Not reviewed")
was stale, since SPEC §§1–4 and rsearch's faithfulness to Σ_R were read by the pass-17 adversarial
review (`../pass17_review/REVIEW.md`, finding 6 and verdict); its status line now says so and that
Σ_R is NONE by two programs. `../pass17_R_sat/README.md` status is now COMPLETE (9435/9435 UNSAT),
and the rsat status lines of `../pass20_descent/README.md` (Summary, §4, §6, Next steps) are
updated to "complete". The pass-24 table above refers to `../pass18_noncyclic/SPEC.md`; the
`../pass16_R/SPEC.md` line 3 it left alone is the one fixed now.
