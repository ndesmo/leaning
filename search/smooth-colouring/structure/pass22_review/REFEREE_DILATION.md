# Referee report: the pass-13 dilation step ("G = H × Z13 with B' ⊆ H × 0")

Referee: independent subagent, pass 22, 2026-11-29. Read-only except this folder.
Scope: SPEC §1 of `../pass18_noncyclic/SPEC.md`, as used in `../pass20_noncyclic/README.md`
(§1, §5 item 1), traced back to `../pass13_mixed.md` (header), `../composite_B.md` §3 step 3 and §5,
`../prime_B_reduction.md` §1 (D) and §5, and `../pass2.md` §2 (Lemma A). The earlier comment in
`../pass21_review/REFEREE_NONCYCLIC.md` (lines 156–168) was read after my own check.

## 1. The claim, stated precisely

**Claim (pass-13 setting).** Let T = T_195 ⊂ Z^44. Suppose L is a periodic tiling T ⊕ L = Z^44 with a
period lattice Λ (L + Λ = L, finite index), and m := [Z^44 : Λ]/195 has π-part m_π = 15
(π = {3, 5, 13}). Then there are
- a finite abelian group G of order 2925 = 3²·5²·13, written G = H × Z13 with H = G_3 × G_5,
  |G_3| = 9, |G_5| = 25 (H is the Hall {3,5}-subgroup of the π-part of Z^44/Λ);
- a homomorphism ψ: Z^44 → G, injective on T;
- a set B' ⊆ H × {0} with |B'| = 15 and 0 ∈ B',

such that ψ(T) ⊕ B' = G. Equivalently (fibre form, pass20 §1): A_k ⊕ B' = H for each k ∈ Z13,
where A_k = {ψ_H(a) : ψ_13(a) = k}, |A_k| = 15.

Downstream (pass20) uses exactly: G = H × Z13, ψ a homomorphism injective on T, B' ⊆ H, |B'| = 15,
ψ(T) ⊕ (B' × 0) = G. The non-cyclic/cyclic split is a property of H, which is determined by Λ.

## 2. The argument, reconstructed and checked line by line

The step is argued in three places that say the same thing: `composite_B.md` §5 ("dilating by
t = ∏_{q∈π∖Q} q (coprime to m_π) puts B' inside H"), `pass13_mixed.md` line 4–6 ("dilation by
t = 13 (coprime to 15)"), and SPEC §1 ("multiplying B by k ≡ 0 (mod 13), k ≡ 1 (mod 225)").
The template is `composite_B.md` §3 steps 1–4 and `prime_B_reduction.md` 2a–2b.

**Step 0 (Lemma A, pass2 §2).** G0 = Z^44/Λ, φ the quotient map: φ(T) ⊕ φ(L) = G0, φ injective on
T, |G0| = 195m. Choose k0 ≡ 1 mod exp(G0_π), k0 ≡ 0 mod exp(G0_π') (CRT). Then gcd(k0, 195) = 1
(exp(G0_π) is divisible by 3, 5 and 13, since 195 | |G0_π|), k0·G0 = G0_π. Horak–Kim Thm 8
(dilate the finite tile V = T by a, gcd(a, |V|) = 1; quoted verbatim in pass2 §1) gives
k0T ⊕ L = Z^44, hence k0φ(T) ⊕ φ(L) = G0. Put ψ := k0φ and G := G0_π. Restricting to a coset
G + g and translating gives ψ(T) ⊕ B = G with |B| = |G|/195 = m_π.
- Checked: correct. Horak–Kim is cited in the right direction here (it dilates T, |T| = 195).
  Alternatively the finite D below with the roles A = φ(T), gcd(k0, 195) = 1 gives the same.
- |G| = 195·15 = 2925 = 3²·5²·13, so G = G_3 × G_5 × G_13 (internal Sylow decomposition) with
  |G_3| = 9, |G_5| = 25, G_13 ≅ Z13. Correct.

**Step 1 (dilation of B).** Take t = 13 (pass 13) or t = k with k ≡ 0 (mod 13), k ≡ 1 (mod 225)
(SPEC). In both cases gcd(t, |B|) = gcd(t, 15) = 1. By D (finite abelian, dilate the factor whose
size is coprime to t): ψ(T) ⊕ tB = G and |tB| = 15.
- **Hypothesis of D met:** |B| = 15 is coprime to 13, and k ≡ 1 mod 225 is coprime to 15. Yes.
  This is exactly why the step needs 13 ∤ m_π; it would fail for m_π ∈ {39, 65, 195, …}, which are
  not claimed.
- **Which factor is dilated:** B (size 15), not ψ(T) (size 195; 13 | 195, so dilating ψ(T) by 13
  would not be allowed). The notes say "roles swapped" and dilate B. Correct.
- **Conclusion "B' ⊆ H × 0":** multiplication by 13 is zero on G_13 and an automorphism of H; so
  13B = {(13 h, 0)} ⊆ H × {0}. With k: kB = {(h, 0) : (h, c) ∈ B} = π_H(B) × {0} exactly (k acts as
  1 on H and 0 on G_13). Either way tB lies **literally** in H × {0}, the internal Sylow factor. It
  is not "a coset" and not "up to automorphism". The only identification is G_13 ≅ Z13, which is
  irrelevant. D also gives |tB| = 15, so π_H is injective on B: B has 15 distinct H-projections.
- Translating by −β0 (β0 ∈ tB ⊆ H × 0) keeps B' ⊆ H × 0 and gives 0 ∈ B'. Correct.

**Step 2 (what is preserved).**
- ψ and A = ψ(T) are untouched by step 1, so injectivity of ψ on T, its homomorphism property,
  G, H and the Z13-fibres of A are all unchanged. Nothing else needs to be preserved.
- The tiling of Z^44 changes (L' = ψ^{-1}(B') ≠ L in general), and so does its period lattice
  (ker ψ). That is harmless: the setting is only used as a necessary condition (a (*) with
  m_π = 15 ⇒ an object of this shape ⇒ contradiction). No downstream step uses L or Λ again.
- Non-cyclicity of H is a property of G, fixed before step 1.

**Step 3 (fibre form).** Since B' ⊆ H × 0, a + b' keeps the Z13-coordinate of a, so the tiling is
equivalent to A_k ⊕ B' = H for every k. Correct (`prime_B_reduction.md` 2b, pass20 §1).

**The theorem D itself.** `prime_B_reduction.md` §1 gives a self-contained proof for an arbitrary
finite abelian group (Frobenius in Z[G]: for a prime q ∤ |B|, A(x)B(x^q) ≡ |B|^{q−1}G(x) mod q;
nonnegative coefficients ≢ 0 mod q summing to |G| are all 1; iterate over prime factors of t).
I checked each line. It is correct and does not use cyclicity, so **the non-cyclic case is
covered**. The direction "coprime to |B| ⇒ A ⊕ tB = G" is the standard "coprime to |A| ⇒
tA ⊕ B = G" with the factors renamed; in a finite group the two factors are symmetric.

## 3. Literature statements checked (via a web-fetch agent, verbatim)

- Coven–Meyerowitz, arXiv math/9802122v1 (HTML), Lemma 2.2: "Suppose that A is finite, 0 ∈ A ∩ C,
  and A ⊕ C = ℤ. If r and #A are relatively prime, then rA ⊕ C = ℤ." Cited there to [Tij,
  Theorem 1] = Tijdeman, *Decomposition of the integers as a direct sum of two subsets*, LMS LN 215
  (1995). **This is Z only**, so it is a secondary statement of Tijdeman and does not cover
  non-cyclic G by itself.
- W. Zhou, arXiv:2412.18132v5 (HTML), Prop. 1: "Let G be an additive finite Abelian group, and
  (A,B) a tiling pair in G. If q ∈ ℕ is co-prime to |A|, then (qA,B) is still a tiling pair in G."
  Attribution, verbatim: "The cyclic case of the following dilation result is established in [33,
  Theorem 1], the non-cyclic case is later proved in [28, Proposition 3]." ([28] reported as Sands,
  Bull. LMS 32 (2000) 297–304; the bibliography line itself was not read verbatim.)
- Zhao–Yuan, arXiv:2002.11872v1 (HTML), Prop. 2.1: "If G = A · B is a factorization of the finite
  abelian group G (written multiplicatively) and k is an integer relatively prime to |A|, then
  G = A^k · B is a factorization of the abelian group G, where A^k = {a^k : a∈A}." Cited to
  "([6] Theorem 7.12)" (Szabó–Sands, per the notes; not re-verified).
- **Primary sources not read:** Tijdeman 1995 and Sands 2000 (Wiley returned 403). So every
  literature citation for D is secondary. The proof in `prime_B_reduction.md` §1 makes the step
  independent of them. All three secondary statements need t coprime to the size of the dilated
  factor only, not to |G|: that matches the use here (t = 13 divides |G|).

## 4. Numerical check on small analogues

Script `dilation_check.py` (this folder). For G = H × Z_p with p ∤ |H|, it enumerates every
B ∋ 0 of size m (gcd(m, p) = 1) and up to 200 complements A ∋ 0 per B (exact cover), and checks:
(D) A ⊕ tB = G and |tB| = m for every t ≤ exp(G) with gcd(t, m) = 1; (S) for t = p and for t = k
(k ≡ 0 mod p, k ≡ 1 mod exp H), tB ⊆ H × 0 and A ⊕ tB = G, and kB = π_H(B) × 0. Control: t with
gcd(t, m) > 1 (expected to fail often). `B_not_in_Hx0` counts factorizations where the original B
is not already in H × 0, i.e. where the step does real work. A sampled run covers the mixed
non-cyclic analogue H = Z2 × Z6, p = 5, |B| = 6 = 2·3 (the analogue of 15 = 3·5 with 13 → 5).

Commands (from this folder):
```
python -u dilation_check.py exhaustive > exhaustive.out     # stopped after 10 groups, see below
python -u dilation_mixed.py 3000 1 >  mixed.out             # seconds
python -u dilation_mixed.py 6000 5 >> mixed.out
```
`dilation_mixed.py` is the mixed non-cyclic analogue: B is a random lift {(h, c_h)} of a 6-subset of
H = Z2 × Z6 (≅ Z2² × Z3) with random Z5-parts, so B is generally not in H × 0; it adds a stronger
control (t with gcd(t, 6) > 1 for which tB does *not* collapse).

Results (a counter that is absent from the output line is 0):

| run | factorizations | B not in H×0 | D tests / fails | t=p, t=k tests / fails | kB = π_H(B)×0 fails | control fails |
|---|---|---|---|---|---|---|
| exhaustive, 10 groups: Z4, Z2², Z2³ (m=2,4), Z2×Z4 (m=2,4) with p=3; Z3², Z9 with p=2; Z3² with p=5; Z2² with p=5 | 18 073 | 8 214 | 100 288 / 0 | 18 073 each / 0 | 0 | 75 578 / 75 578 |
| mixed Z2×Z6, p=5, \|B\|=6, seeds 1 and 5 | 2 406 | 2 386 | 24 060 / 0 | 2 406 each / 0 | 0 | 48 120 / 48 120; non-collapsing 13 572 / 13 572 |

So D, and the conclusion tB ⊆ H × 0 with the same A, held in every factorization tested, including
non-cyclic H and mixed |B|, while dilating by t not coprime to |B| broke the tiling every time
(also when tB keeps its size), so the check can detect failure. Limits: complements were capped at
200 (exhaustive) / 20 (mixed) per B; the exhaustive run was stopped before H = Z2 × Z6 (m = 3, 4)
and H = Z2 × Z3 finished (too slow in Python), and a Z3 × Z15, p = 2, |B| = 15 sample (300 lifts,
`mixed_3x15.out`) found no tiling B at all, so it tested nothing. These are small analogues of the
abstract step only; nothing here touches T_195. [numerical: single implementation, own code]

## 5. Verdict

**Correct.** The step G = H × Z13, B' ⊆ H × 0 (literally, not up to a coset or automorphism) holds
for every periodic tiling with m_π = 15, for every H including the non-cyclic ones, with ψ
unchanged. The mathematics rests on D for general finite abelian groups, which has a correct
self-contained proof in `prime_B_reduction.md` §1 and agrees with the secondary statements of
Tijdeman/Sands. The fixes below are citation and wording fixes; none is a gap.

## 6. Findings

1. **FIX (citation).** SPEC §1 justifies the step by "the finite form of Horak–Kim with the roles
   of the two factors swapped". Horak–Kim Thm 8 is a statement on Z^n that dilates the finite tile
   V; in Z^n the roles cannot be swapped (the translation set is infinite). The theorem actually
   used is D for finite abelian groups (dilate B, gcd(t, |B|) = 1). Replace by: "by D
   (`prime_B_reduction.md` §1, own proof; [secondary: Zhou arXiv:2412.18132 Prop. 1, attributing
   the non-cyclic case to Sands, Bull. LMS 32 (2000) Prop. 3; Zhao–Yuan arXiv:2002.11872 Prop. 2.1,
   citing Szabó–Sands Thm 7.12]) applied with gcd(k, 15) = 1". The same point was raised in
   `../pass21_review/REFEREE_NONCYCLIC.md` lines 156–160; I agree with it and find nothing worse.
2. **MINOR (label).** `prime_B_reduction.md` §1 labels D "[paper: Tijdeman 1995, Thm 1] for Z, and
   [paper: Sands / Szabó–Sands] for finite abelian groups", but §5 of the same note says the
   originals were not read. These should be "[secondary]" labels. Coven–Meyerowitz Lemma 2.2 (Z
   only) is the verified secondary statement for Z.
3. **MINOR (state the hypothesis that makes it work).** Neither SPEC §1 nor pass13 says explicitly
   that the step needs 13 ∤ |B|, i.e. m_π = 15 exactly with no factor 13, and that this is also what
   makes G_13 ≅ Z13 of order 13. Add one line: "|G| = 195·15 = 3²5²13, so G_13 ≅ Z13; gcd(k, |B|) =
   gcd(k, 15) = 1". (Both facts hold; this is presentation.)
4. **MINOR (two different dilations).** pass 13 uses t = 13, SPEC uses k ≡ 0 (13), k ≡ 1 (225).
   They give different B' (13·π_H(B) × 0 versus π_H(B) × 0), both valid. SPEC's choice is cleaner
   (B' is just the H-projection of B). Say which one is meant, or note both work.
5. **MINOR (notation).** In pass2 Lemma A, "H" is the whole π-group (here G, order 2925), whereas in
   pass13/SPEC/pass20, H = G_3 × G_5. Also ψ in the setting is k0φ from Lemma A, not the quotient
   map φ. A reader following the chain back has to rename twice; one sentence in SPEC §1 would fix it.
6. **MINOR (scope of what is preserved).** The new factorization corresponds to a different tiling
   L' = ψ^{-1}(B') of Z^44 with a different period lattice. This is harmless because the setting is
   only used as a necessary condition, but SPEC §1 should say "gives" (one direction), not suggest
   that L itself has this shape.

No BLOCKER.

## 7. Sources checked

- Local: `../pass18_noncyclic/SPEC.md` §1, §3; `../pass20_noncyclic/README.md` §1, §5;
  `../pass13_mixed.md` header and §1; `../composite_B.md` §0, §3, §5; `../prime_B_reduction.md`
  §1–§5 and revisions; `../pass2.md` §1–§2; `../pass15_sands/CITATION.md` (good-group citations,
  not used by this step); `../pass21_review/REFEREE_NONCYCLIC.md` lines 150–168.
- Web (via fetch agent, arXiv HTML): Coven–Meyerowitz math/9802122v1 Lemma 2.2; Zhou 2412.18132v5
  Prop. 1; Zhao–Yuan 2002.11872v1 Prop. 2.1. Not obtained: Sands, Bull. LMS 32 (2000) (HTTP 403);
  Tijdeman 1995 (not online).

## Responses (pass 23)

Applied 2026-11-29 by a pass-23 subagent. FIX 1 had already been applied in pass 22 (SPEC §1 now
cites D, not Horak–Kim).

| item | response | where |
|---|---|---|
| 1 FIX (citation) | Applied in pass 22 (before this section). | `../pass18_noncyclic/SPEC.md` §1, first paragraph |
| 2 MINOR (label) | Applied. D's source line now gives the own proof as the primary support and labels every literature source **[secondary: …]**: Coven–Meyerowitz Lemma 2.2 (Z, citing Tijdeman), Zhou Prop. 1 (attributing the non-cyclic case to Sands 2000 Prop. 3), Zhao–Yuan Prop. 2.1 (citing Szabó–Sands Thm 7.12). It also says Horak–Kim dilates the tile and is not the form used for B. | `../prime_B_reduction.md` §1, "Source" bullet |
| 3 MINOR (hypothesis) | Applied. Added "|G| = 195·15 = 3²5²13, so G_13 ≅ Z13; gcd(k, |B|) = gcd(k, 15) = 1", and that the step is not claimed for m_π ∈ {39, 65, 195, …}. | SPEC §1 "Pass-23 additions", "Orders"; `../pass13_mixed.md` header note |
| 4 MINOR (two dilations) | Applied. Both are stated with the B' each gives (13·π_H(B) × 0 for t = 13, π_H(B) × 0 for k), both valid; SPEC and pass20_noncyclic use k. | SPEC §1 "Which dilation"; `../pass13_mixed.md` header note |
| 5 MINOR (notation) | Applied. One paragraph maps Lemma A's "H" (the whole π-group, order 2925) to this chain's G, and says ψ = k0φ, not φ. | SPEC §1 "Notation"; `../pass13_mixed.md` header note |
| 6 MINOR (direction) | Applied. SPEC §1 now says the step gives a factorisation for a new tiling L' = ψ^{-1}(B') with period lattice ker ψ, and is used only as a necessary condition. | SPEC §1 "Direction"; `../pass13_mixed.md` header note |

No mathematical content changed. `../composite_B.md` §5 (t = ∏_{q∈π∖Q} q, which is t = 13 here)
was left as it is; it agrees with the t = 13 choice. The combined document is
`../../MIXED_15.md`.
