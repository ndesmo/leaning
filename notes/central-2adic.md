# NOTES: 2-adic valuation of central coefficients of (1+x+…+x¹⁵)ⁿ

Problem P2 of `PROBLEMS.md`, issue #22. Slug `central-2adic`.

Labels: [Lean], [Lean | hyp: …], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref],
[numerical ± err], [conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

Reference: **[A402341]** OEIS A402341, "Central (largest) coefficient of (1 + x + x^2 + ... +
x^15)^n", author Sajid Khan Hussain, Nov 17 2026, status approved, revision #13 (Nov 17 2026
10:25:10; the last revision as of 2026-11-26). https://oeis.org/A402341

## Statement

Let a(n) = [x^⌊15n/2⌋] (1 + x + … + x¹⁵)ⁿ and s₂ = binary digit sum (OEIS A000120).

**Target (comment of [A402341], verbatim):** "Conjecture: for even n, the 2-adic valuation of a(n)
equals A000120(15*n/2). Verified for n <= 1500." [conjecture]

That is: for every even n ≥ 0, v₂(a(n)) = s₂(15n/2).

**Natural generalization (not in the entry; found here independently, but posted earlier by others,
see Literature, "Re-check 2026-12-01").** For q = 2^r and even n,
v₂([x^{(q−1)n/2}] (1 + … + x^{q−1})ⁿ) = s₂((q−1)n/2). Was [conjecture] (numerics in N2); now proved in Attack (Theorem) [own argument, unreviewed]; [Lean] `Central2adic.central_2adic`
For q = 2 this is Kummer's theorem for C(n, n/2) (see Literature, L3).

### Significance (2026-12-02, #165)

**Why it matters:** to Sajid Khan Hussain, who posed the conjecture in OEIS A402341 (Nov 2026),
and to OEIS editors and readers of the entry: a proof turns the entry's comment from a conjecture
checked for n ≤ 1500 into a theorem. Since a(n) is also the largest antichain in a product of n
chains of 16 elements (de Bruijn et al., cited in the entry), it fixes the 2-adic valuation of
those numbers for even n. The interest is local to this entry and its q = 2^r relatives. It is
done: proved in Lean for every q = 2^r and every even n (CA1, CA3), but not new: earlier proofs were posted from
2026-11-25 (G1, G2, G3; unrefereed).

**Significant result:** the conjecture for all even n (done, not new: CA1), or a proven law for
v₂(a(n)) at odd n (CA4), for which we have no conjecture yet. More values of q = 2^r, or longer
ranges of n checked numerically, are special cases.

**Stop when:** the A402341 conjecture is proved in Lean for every even n. Then close #22. Odd n
(CA4) is worth a unit only as a new approved problem, after a conjecture for odd n has been formed
from data.

## Setting

- Exact formula ([A402341] %F, verbatim in L1; also A077042, A273975):
  a(n) = Σ_{j=0..⌊h/16⌋} (−1)^j C(n,j) C(n−1+h−16j, n−1), h = ⌊15n/2⌋, n ≥ 1.
- 1 + x + … + x¹⁵ = (1+x)(1+x²)(1+x⁴)(1+x⁸), so for even n
  a(n) = Σ_{i+2j+4k+8l = 15n/2} C(n,i) C(n,j) C(n,k) C(n,l). [standard]
- By Kummer's theorem (L3), s₂(15n/2) = v₂(C(15n, 15n/2)) for even n, so the conjecture says
  v₂(a(n)) = v₂(C(15n, 15n/2)). [standard: Kummer, Mathlib `sub_one_mul_multiplicity_choose_eq_sub_sum_digits`, statement checked 2026-11-27, L3] + [own argument, unreviewed (one line)]
- Mod 2, 1 + … + x¹⁵ ≡ (1+x)¹⁵, which gives the parity result proved in the entry (L1: a(n) is odd iff n = (16^k−1)/15).
- Symmetric-variable form (the entry's third %F): with u = x^{1/2} + x^{−1/2},
  x^{−1/2}(1+x) = u, x^{−1}(1+x²) = u² − 2, x^{−2}(1+x⁴) = u⁴ − 4u² + 2,
  x^{−4}(1+x⁸) = u⁸ − 8u⁶ + 20u⁴ − 16u² + 2 (each factor is the previous squared minus 2). So
  x^{−15n/2}(1+…+x¹⁵)ⁿ = f(u)ⁿ with f(u) = u(u²−2)(u⁴−4u²+2)(u⁸−8u⁶+20u⁴−16u²+2), and since the
  x⁰-coefficient of u^m is C(m, m/2) for even m, a(n) = Σ_m c(n,m) C(m, ⌊m/2⌋),
  c(n,m) = [u^m] f(u)ⁿ, m ≡ n (mod 2). The top term m = 15n has c = 1 and is C(15n, ⌊15n/2⌋).
  [own argument, unreviewed: the derivation above, following the entry's %F; formula also checked exactly
  for n ≤ 120 by `dominant_term.py`]

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| For even n, v₂(a(n)) = s₂(15n/2) | [Lean] `Central2adic.a402341_conjecture` (PR for #66); not new: first posted proof G1 (Lean, 2026-11-25), also G2, G3 (2026-11-26), unrefereed (Literature, Re-check 2026-12-01); also proved [own argument, unreviewed] (Attack, Theorem row below); was [conjecture] ([A402341]: "Verified for n <= 1500") | Statement |
| a(n) is odd iff n = (16^k − 1)/15 for some k ≥ 0 | [own argument, unreviewed] (short Lucas argument; the proof is given in the A402341 entry, not yet re-checked) | Literature, L1 |
| Conjecture holds for every even n ≤ 4000 | [numerical, exact mod 2^48, no undetermined case; Python, not Lean] | Numerics, N1 |
| Analogue v₂ = s₂((q−1)n/2) holds for all even n ≤ 2000 when q = 4, 8, 32, 64, and for even n ≤ 300 when q = 2 | [numerical, exact mod 2^48; Python, not Lean] | Numerics, N2 |
| The analogue fails for q = 3, 6, 12 (first failures n = 2) | [numerical, exact] | Numerics, N2 |
| For odd n, v₂(a(n)) − s₂(⌊15n/2⌋) takes values from −11 to 10 for n ≤ 4000 (no simple equality) | [numerical, exact mod 2^48] | Numerics, N3 |
| a(n) = Σ_m c(n,m) C(m, ⌊m/2⌋) with c(n,m) = [u^m] f(u)ⁿ | [own argument, unreviewed] (source: the entry's %F); checked exactly n ≤ 120 | Setting |
| Termwise dominance: for every even n ≤ 120 and every m < 15n with c(n,m) ≠ 0, v₂(c(n,m) C(m, m/2)) > s₂(15n/2) (excess ≥ 1) | [numerical, exact integers; Python] | Numerics, N4 |
| q = 4 carry inequality t + v₂(C(n,t)) + s₂(3n/2 − t) > s₂(3n/2) for even n ≤ 2000, 1 ≤ t ≤ n | proved for all even n [own argument, unreviewed] (Attack, Audit: q = 4 case); [numerical, exact] for n ≤ 2000 | Numerics, N5; A1; Attack |
| **Theorem: for q = 2^r and every even n, v₂(a_q(n)) = s₂((q−1)n/2); q = 16 is the A402341 conjecture** | not new: first posted proof G2 (Zenodo + Lean, 2026-11-26), then G4 (2026-11-27), G5, unrefereed; ours independent (Literature, Re-check 2026-12-01). [Lean] `Central2adic.central_2adic` (`halfline_lt/Proofs/Central2adic.lean`, PR for #66; the Lean proof reorganises S0–S5, see the file's docstring); the written proof: [own argument, unreviewed] + [standard: Kummer, Mathlib `sub_one_mul_multiplicity_choose_eq_sub_sum_digits`, statement checked 2026-11-27, L3] + [standard: DLMF 18.5.11_1, text checked 2026-11-27, L7]; S0–S5 checked numerically (`attack_lemma.py 40`) | Attack, S0–S5 |
| v₂(γ_{j,k}) ≥ j − v₂(k) > s₂(k) for 1 ≤ k < 2^{j−1}; γ_{j,2^{j−1}} = ±2 | [standard: DLMF 18.5.11_1, text checked 2026-11-27, L7] + [own argument, unreviewed]; [numerical, exact] j ≤ 6 | Attack, S1–S2 |
| Key lemma: n even, t ≥ 1 ⇒ v₂([u^{2^j n−2t}] g_jⁿ) ≥ s₂(t) + 1 | [own argument, unreviewed]; numerical j ≤ 4, even n ≤ 40 | Attack, S3 |
| Termwise dominance for all even n implies the conjecture | [own argument, unreviewed] (the top term has valuation exactly s₂(15n/2) by Kummer, every other term strictly more) | Attack ideas, A1; Attack S5 |
| Termwise dominance for every even n and every q = 2^r (each t ≥ 1 term has valuation > s₂((q−1)n/2)) | [own argument, unreviewed]; [numerical, exact] q = 4, 8, 16, even n ≤ 40 (`attack_lemma.py`); supersedes N4 as evidence | Attack, S4–S5 |

## Literature (2026-11-26)

**L1. The entry itself.** Retrieved 2026-11-26 in OEIS internal format
(`https://oeis.org/search?q=id:A402341&fmt=text`). Verbatim:
- %N: "Central (largest) coefficient of (1 + x + x^2 + ... + x^15)^n."
- %C: "a(n) is the size of a largest antichain in the product of n chains of 16 elements each (de
  Bruijn, Tengbergen, and Kruyswijk)."
- %C: "a(n) is odd if and only if n = (16^k - 1)/15 for some k >= 0, i.e., n = 0, 1, 17, 273,
  4369, ... Proof: modulo 2, 1 + x + ... + x^15 == (1+x)^15, so a(n) == binomial(15*n,
  floor(15*n/2)) (mod 2). By Lucas's theorem, binomial(N, floor(N/2)) is odd iff N = 0 or N = 2^m
  - 1, and 15*n = 2^m - 1 holds iff 4 | m."
- %C: "Conjecture: for even n, the 2-adic valuation of a(n) equals A000120(15*n/2). Verified for n
  <= 1500."
- %D: "N. G. de Bruijn, Ca. van Ebbenhorst Tengbergen, and D. Kruyswijk, On the set of divisors of a
  number, Nieuw Archief voor Wiskunde (2) 23 (1951), 191-193."
- %H: b-file "Table of n, a(n) for n = 0..829" (by the author).
- %F: "a(n) ~ 16^n * sqrt(2/(85*Pi*n))."; "a(n) = Sum_{j=0..floor(h/16)} (-1)^j * binomial(n,j) *
  binomial(n-1+h-16*j, n-1) with h = floor(15*n/2), n >= 1."; "a(n) = Sum_{m>=0, m==n (mod 2)}
  c(n,m)*binomial(m, floor(m/2)), where c(n,m) is the coefficient of u^m in
  (u*(u^2-2)*(u^4-4*u^2+2)*(u^8-8*u^6+20*u^4-16*u^2+2))^n."
- %Y: "Row 16 of A077042." and "Cf. A005190, A005191, A018901, A025012, A025013, A025014, A025015,
  A201549, A201550, A201551, A201552, A225779, A273975."
- %K nonn,easy,new. %A "_Sajid Khan Hussain_, Nov 17 2026". Programs by Kotesovec, Marcus.
- A search subagent read the history page (https://oeis.org/history?seq=A402341): revisions #4–#13
  all dated Nov 17 2026 (edits by Marcus, Kotesovec, De Vlieger); discussion only "Asymptotics is
  correct." and a reference request; nothing on the 2-adic conjecture. Revisions #1–#3 not shown.
- Remark on the odd-case proof: "binomial(N, floor(N/2)) is odd iff N = 0 or N = 2^m − 1" is
  Lucas's theorem (⌊N/2⌋ ≤ N bitwise iff N's binary digits are all 1); and 15n = 2^m − 1 needs
  15 | 2^m − 1, i.e. 4 | m. We have not yet re-derived this formally; the attack stage should.

**L2. Sibling OEIS entries** (all retrieved 2026-11-26 in internal format). None states a 2-adic
valuation result or conjecture:
- A005190 "Central quadrinomial coefficients: largest coefficient of (1 + x + x^2 + x^3)^n."
  (q = 4; %C "The maximal coefficient is that of x^[3n/2]."; bisections A005721, A005723). No
  2-adic comment. A005721 (= A005190(2n), per the search subagent) has formulas only, e.g. "a(n) =
  Sum_{k = 0..2*n} binomial(2*n, k)*binomial(6*n-2*k, 3*n-k)*(-2)^k" (Peter Bala, Dec 01 2025, as
  relayed by the subagent).
- A025013 "Central octonomial coefficients: largest coefficient of (1+x+...+x^7)^n." (q = 8). No
  2-adic comment.
- A077042 (square array, rows = q; Bottomley 2002), A273975 (all coefficients; Zabolotskii 2016,
  revised Nov 17 2026, keyword "changed" (its %Y list does not mention A402341)), A201552, A005191,
  A018901, A025012, A025014, A025015, A201549, A201550, A201551, A225779: asymptotics, recurrences,
  formulas; no 2-adic statements.
- A000984 (central binomial): %F "A007814(a(n)) = A000120(n). - _Vladimir Shevelev_, Jul 20 2009"
  (the q = 2 case).
- A134660 (number of odd coefficients of (1+x+x²+x³)ⁿ) = 2^{s₂(3n)} per the search subagent;
  a parity count, not a valuation.
- The same author (Sajid Khan Hussain) has no other sibling entry among those cross-referenced.

**L3. Kummer / Legendre.** [standard: E. Kummer, J. Reine Angew. Math. 44 (1852); e.g. Granville,
"Arithmetic properties of binomial coefficients I", CMS Conf. Proc. 20 (1997)] v_p(C(a+b, a)) =
number of carries when adding a and b in base p; in particular v₂(C(2m, m)) = s₂(m). Multinomial
form (Wikipedia "Kummer's theorem", verbatim from the page source as relayed by the search
subagent): "ν_p binom(n; m_1,…,m_k) = (1/(p−1)) ((Σ_{i=1}^k S_p(m_i)) − S_p(n))". Primary source
suggested: D. Singmaster, "Divisibility of binomial and multinomial coefficients by primes and prime
powers", Fibonacci Assoc. 18th Anniv. Vol. (1980) 98–113 (not accessed).
*Checked 2026-11-27 against Mathlib* (`halfline_lt/.lake/packages/mathlib`, rev 31ce06ea,
`Mathlib/NumberTheory/Padics/PadicVal/Basic.lean`, `section multiplicity`, `variable {p : ℕ}`),
verbatim:
```lean
/-- **Kummer's Theorem**
Taking (`p - 1`) times the `p`-adic valuation of the binomial `n` over `k` equals the sum of the
digits of `k` plus the sum of the digits of `n - k` minus the sum of digits of `n`, all base `p`.
-/
theorem sub_one_mul_multiplicity_choose_eq_sub_sum_digits {k n : ℕ} [hp : Fact p.Prime]
    (h : k ≤ n) : (p - 1) * multiplicity p (choose n k) =
    (p.digits k).sum + (p.digits (n - k)).sum - (p.digits n).sum
```
(the old name `sub_one_mul_padicValNat_choose_eq_sub_sum_digits` is a deprecated alias since
2026-10-28; `multiplicity p a : ℕ` from `Mathlib/RingTheory/Multiplicity.lean`, the `toNat` of `emultiplicity`, so 0 when infinite; here p = 2 and C(2m, m) ≥ 1, so it is v₂(C(2m, m))). Specialisation:
p = 2, n := 2m, k := m (h : m ≤ 2m holds): (2 − 1)·v₂(C(2m, m)) = s₂(m) + s₂(m) − s₂(2m), and
s₂(2m) = s₂(m) (doubling shifts the binary digits), so v₂(C(2m, m)) = 2s₂(m) − s₂(m) = s₂(m)
(no truncation issue, since 2s₂(m) ≥ s₂(m)). This is the only form of L3 the proof uses (S5,
with m = N and m = N − t). [own argument, unreviewed] for the one-line specialisation.

**L4. Lucas-type congruence for (1+…+x^{k−1})ⁿ.** R. C. Bollinger, C. L. Burchard, "Lucas's
theorem and some related results for extended Pascal triangles", Amer. Math. Monthly 97 (1990)
198–204. Original not accessed (JSTOR). Statement quoted second-hand from R. Meštrović, "Lucas'
theorem: its generalizations, extensions and applications (1878–2014)", arXiv:1409.3820, pp. 39–40
(pdftotext; spot-checked by us, symbols partly lost): with (1 + x + … + x^{k−1})^n =
Σ_m C_k(n, m) x^m, "if p is a prime, and if n = n0 + n1p + · · · + nsp^s and m = m0 + m1p + · · · +
msp^s are the p-adic expansions of n and m, then (108) Ck(n, m) ≡ Σ_{r0,...,rs} Π_{i=0}^{s}
Ck(ni, ri) (mod p), where the sum is taken over all (s + 1)-tuples (r0, r1, . . . , rs) such that
i) m = r0 + r1p + · · · + rsp^s and ii) 0 ≤ ri ≤ (k − 1)ni for each i = 0, 1, . . . , s; if m is not
representable in this form, then certainly Ck(n, m) ≡ 0 (mod p)." Mod p only; gives parity, not
v₂. [standard: Bollinger–Burchard 1990, second-hand via Meštrović arXiv:1409.3820; original not
checked, verify against it before citing] (background only; no step of the proof uses it)

**L5. Same-shape results for the infinite product ∏(1 − x^{2^j}).** (Background; different
object, but the identical "v₂ = v₂(binomial)" shape and 2-adic recurrence methods.)
- M. Gawron, P. Miska, M. Ulas, "Arithmetic properties of coefficients of power series expansion of
  ∏_{n=0}^∞(1−x^{2^n})^t (with an Appendix by Andrzej Schinzel)", arXiv:1703.01955 v1 (6 Mar 2017),
  no journal ref on arXiv. Theorem 3.3 (read by a subagent in the HTML version, not quoted
  verbatim because of tool limits): for k ∈ ℕ and all n, ν₂(t_{2^k}(n)) = ν₂(C(n+2^k−1, 2^k−1)),
  where t_m(n) = [x^n] ∏(1−x^{2^j})^m. [preprint: GMU17, Thm 3.3; text not checked: a subagent's paraphrase of the HTML version,
  not quoted verbatim] (background only; no step of the proof uses it)
- Z. Shen, "Powers of the Thue–Morse Series: 2-Adic Valuations and Automatic Odd Parts",
  arXiv:2609.16966 (15 Sep 2026). Theorem 1.1 (pdftotext by the search subagent; ν and binomial
  garbled): "Let r ≥ 1 and put m = 2^r. For every n ≥ 0, ν2(tm(n)) = ν2 C(n+m−1, m−1). Moreover,
  for every s ≥ 1, the sequence (odd(tm(n)) mod 2^s)_{n≥0} is 2-automatic." Method: the
  functional equation T(x) = (1 − x)T(x²). [preprint: Shen 2026, Thm 1.1; text not checked: quoted from garbled pdftotext, ν and binomial
  symbols reconstructed, not re-extracted verbatim] (background only; no step of the proof uses it)
- Note the analogy: here ∏_{j<r}(1 + x^{2^j}) = (1 − x^{2^r})/(1 − x) satisfies
  F_r(x) = (1 + x)F_{r−1}(x²), a finite analogue of that functional equation.

**L6. Not relevant (checked).** Straub–Moll–Amdeberhan, "The p-adic valuation of k-central
binomial coefficients", Acta Arith. 140 (2009), arXiv:0811.2028 (coefficients of (1−k²x)^{−1/k});
D. M. Davis, "Some 2-adic Integers Related to the Odd Part of 2^e!", J. Integer Seq. 29 (2026),
Art. 26.3.1 (title and abstract read via pdftotext: about OEIS A359349); Boros–Moll–Shallit
arXiv:math/0308072; Deutsch–Sagan and Pan–Sun / Mikić (central trinomial, odd p or 3-adic).

**L7. Explicit power series of Chebyshev T_n (used in Attack S1).** NIST DLMF §18.5(iii) "Finite
Power Series, the Hypergeometric Function, and Generalized Hypergeometric Functions", paragraph
"Chebyshev" (added in DLMF 1.2.0), eq. 18.5.11_1, https://dlmf.nist.gov/18.5, read 2026-11-27 by a
fetch subagent (page text, fractions flattened in the HTML-to-text rendering; transcription):
"T_n(x) = ½n Σ_{ℓ=0}^{⌊n/2⌋} (−1)^ℓ (n−ℓ−1)! / (ℓ!(n−2ℓ)!) (2x)^{n−2ℓ}
= 2^{n−1} x^n ₂F₁(−½n, −½n+½; 1−n; 1/x²), n ≥ 1" (source line: Erdélyi et al. (1953b, 10.11(22))).
Specialisation to γ_{j,k}: take n = M = 2^j ≥ 2 (so n ≥ 1 holds) and x = u/2, so 2x = u and
⌊M/2⌋ = M/2: g_j(u) = 2T_M(u/2) = M Σ_{k=0}^{M/2} (−1)^k (M−k−1)!/(k!(M−2k)!) u^{M−2k}. Hence
γ_{j,k} = (−1)^k M (M−k−1)!/(k!(M−2k)!) for 0 ≤ k ≤ M/2. Since k ≤ M/2 < M, M − k ≥ 1 and
(M/(M−k)) C(M−k, k) = M (M−k−1)!/(k!(M−2k)!), which is the form written in S1; for k ≥ 1 it also
equals (M/k) C(M−k−1, k−1), the form S1 uses. At k = M/2: γ = (−1)^{M/2} M (M/2−1)!/((M/2)!·0!) =
(−1)^{M/2}·2 = ±2 (−2 for j = 1, +2 for j ≥ 2); at k = 0, γ = M·(M−1)!/M! = 1 (monic). Not part
of the quote: the identity g_j = 2T_{2^j}(u/2) with g_1 = u² − 2, g_{j+1} = g_j² − 2 follows from
T_2(x) = 2x² − 1 and T_{2m} = 2T_m² − 1 (T_n(cos θ) = cos nθ) [own argument, unreviewed], as in S0.
[standard: DLMF 18.5.11_1, text checked 2026-11-27] for the quoted formula only; [own argument, unreviewed] for the specialisation, the alternate forms and the evaluations at k = 0 and k = M/2.

**Search scope (2026-11-26).**
- OEIS: A402341 (entry, b-file, history), A077042, A273975, A201552, A005190, A005721, A005723,
  A005191, A018901, A025012–A025015, A201549–A201551, A225779, A174061, A000984; OEIS full-text
  searches "A402341", "central 2-adic A000120", "quadrinomial 2-adic", "octonomial". The search
  "A402341" returned only A402341 itself.
- Web search queries, including "A402341 OEIS central coefficient 2-adic
  valuation", "2-adic valuation central coefficient (1+x+...+x^{q-1})^n binary digit sum",
  "central coefficient (1+x+x^2+x^3)^n divisible power of 2", Bollinger–Burchard, Granville
  polynomial powers, compositions with bounded parts + valuation).
- arXiv API abstract searches: central coefficient(s) + valuation/2-adic/divisibility, largest
  coefficient + valuation, polynomial coefficients + valuation, central trinomial, quadrinomial,
  central multinomial, extended binomial, antichain + valuation, Lucas + polynomial powers,
  A402341.
- StackExchange API (MathOverflow and Math.SE): "central coefficient 2-adic",
  "1+x+x^2+x^3 coefficients power of 2", "A402341", and all posts since 2026-11-01 matching
  "2-adic", "central coefficient", "x^{15}", "binary digit sum coefficient".
- Not accessed: Bollinger–Burchard original; Singmaster 1980; Granville's polynomial-power formula
  (images only on the HTML page); full verbatim theorem text of GMU17; verbatim text of Shen Thm 1.1; A402341 revisions #1–#3.

**Verdict.** Open: no proof, disproof or discussion of the conjecture (or of the q = 2^r
analogue) found in the works searched, as of 2026-11-26.

**Search scope (2026-11-27), page-stage novelty re-check (#78).** Done by one search subagent plus
two direct fetches. WebFetch returns model summaries, so the OEIS "quotes" below are partly
paraphrase. The Meštrović and Granville quotes are verbatim from the extracted text.
- OEIS: A402341 (`search?q=id:A402341&fmt=text`) is still at revision #13, last revised Nov 17 2026
  10:25:10, with the same conjecture comment ("Verified for n <= 1500"). History
  (`history?seq=A402341`): revisions #4–#13, all Nov 17 2026. The latest are #13 (OEIS Server, b-file
  link) and #12 (De Vlieger, approved; "Installed first b-file as b402341.txt."). The only discussion
  is Kotesovec's "Asymptotics is correct." and a reference request. Nothing on the 2-adic
  conjecture. `search?q=A402341` returns only A402341. A005190 and A025013 (`fmt=text`) have no
  2-adic, digit-sum or A000120 comment.
- Web search: "A402341"; "2-adic valuation central coefficient (1+x+...+x^15)^n"; "2-adic valuation
  central quadrinomial coefficient"; "central multinomial coefficient 2-adic valuation binary digit
  sum"; and a site-restricted MathOverflow/Math.SE query. They found only adjacent work already listed
  (Boros–Moll–Shallit math/0308072, GMU17, Shen arXiv:2609.16966) or unrelated work (arXiv:2407.07103,
  math/0508498, Amdeberhan–Manna–Moll 0707.3104). No MathOverflow or Math.SE page was returned.
- arXiv API: `all:"central coefficient" AND all:2-adic`, `all:"extended Pascal" AND all:2-adic` and
  `all:multinomial AND all:2-adic AND all:central` returned 0 results. `all:quadrinomial AND
  all:valuation` returned one unrelated paper, arXiv:2609.36811, on monogenity.
- MathOverflow and Math.SE: **not checked this round**. Neither api.stackexchange.com nor
  mathoverflow.net could be fetched on 2026-11-27, so the last check of both is the 2026-11-26 one
  above.
- Nothing posted after 2026-11-26 was found.

**Sources that could imply the result (read 2026-11-27).**
- **Bollinger–Burchard [L4]: original still inaccessible.** The Taylor & Francis page
  (doi 10.1080/00029890.1990.11995574) returned HTTP 403. JSTOR was not tried. The subagent re-read
  the survey's account (Meštrović, arXiv:1409.3820, PDF text extracted locally), verbatim: "In 1990
  R. Bollinger and C. Burchard [17] considered the extended pascal's triangles which arise ... as the
  (left-justified) arrays of the coefficients in the expansion (1 + x + x^2 + ... + x^{k-1})^n." The
  survey's [17, Theorem 1] is the mod p congruence quoted in L4. The survey also quotes the identity
  "C_k(n,m) = Σ_j (-1)^j binom(n,j) binom(n-1+m-kj, n-1)" (p. 199 of the paper). The survey reports
  no valuation result beyond mod p. **Verdict:** as far as the survey shows, it gives congruences
  mod p only, so it gives parity but not v₂, and it does not imply the theorem. This is unverified at
  the source.
- **Granville, "Arithmetic properties of binomial coefficients I" (web version
  https://dms.umontreal.ca/~andrew/Binomial/): partly read.** genlucas.html, Theorem 1 (a
  generalized Lucas congruence modulo prime powers; the formula is an image), verbatim opening: "For
  any prime power ... and positive integers m=n+r, we have". It is about binomial coefficients and
  carries. genfns.html, verbatim: "We may also generalize this method to evaluate, modulo p, the
  coefficients of powers of any given polynomial:". Its formula (24) is an image and could not be
  read. highpower.html ("Congruences modulo higher powers of primes"; Proposition 5, Lemma 4): the
  visible text has nothing on coefficients of polynomial powers. Lemma 4 concerns "the power of p
  that divides" a quantity shown only as an image. **Verdict:** the readable text gives polynomial
  power coefficients only modulo p, and nothing on their exact 2-adic valuation. It does not imply
  the theorem, as far as could be read. The formula images and the PDF were not read. Granville's
  "Zaphod Beeblebrox's brain and the fifty-ninth row of Pascal's triangle" (Monthly 1992) was not
  fetched.

**Verdict (2026-11-27).** No proof, disproof or discussion of the A402341 conjecture or of the
q = 2^r theorem was found in the works searched. The page claims at most "not found in the works
searched (as of 2026-11-27)" and names the unread sources (Bollinger–Burchard original, Granville's
formula images, MathOverflow/Math.SE this round).

### Re-check 2026-12-01: GitHub (correction, issue #246)

The novelty watch (#243, 2026-11-30) found public GitHub repositories with Lean proofs of the
conjecture and of the q = 2^r Theorem. The searches of 2026-11-26 and 2026-11-27 above did not
cover GitHub, so they missed them. **Scope added 2026-12-01:** `gh search repos A402341` and
`gh search code A402341` (GitHub repository and code search), plus the GitHub API dates
(`gh api repos/<owner>/<repo>`, commit dates of the relevant files) and DataCite for the Zenodo DOI.
The OEIS entry was re-fetched the same day: still revision #13 of 2026-11-17, conjecture comment
unchanged. Only READMEs and theorem statements were read (plus a `sorry` grep of the G2 and G3
Lean files); no proof was checked and nothing was built. Repository contents were treated as data. Dates are UTC.

- **G1. 257-1807/oeis-a402341** (https://github.com/257-1807/oeis-a402341). Repository created
  2026-11-25T18:43:40Z, last push 2026-11-26T07:37:31Z. README (Chinese), verbatim:
  "\boxed{\nu_2(a(n))=s_2(15n/2)}"; Lean `theorem conjecture_A402341 (n : ℕ) (hn : Even n) :
  multiplicity 2 (a n) = pop (15*n/2)` (in `Width16/Valuation.lean`); reported axiom output
  "'Width16.conjecture_A402341' depends on axioms: [propext, Classical.choice, Quot.sound]".
  File history (checked after /review, 2026-12-01): `Width16/Valuation.lean` first committed in
  f07d8cb7, commit date 2026-11-25T18:45:46Z ("Prove the exact 2-adic valuation formula for every even
  row of OEIS A402341"); that version already has `theorem conjecture_A402341` and none of its five
  Lean files contains `sorry`. The 2026-11-26 push only clarified the argument. Commit dates are set by
  the committer, but this one is two minutes after the server-side repository creation.
  **Verdict:** a Lean proof of the A402341 conjecture (q = 16), and the first posted proof we know of.
  Unrefereed.
- **G2. S. Levinstein, Zenodo preprint doi:10.5281/zenodo.24552348**, "Exact 2-Adic Valuation of
  Central Coefficients of (1 + x + ... + x^(2^r - 1))^(2m) and Proof of the OEIS A402341
  Conjecture", DataCite registered 2026-11-26T07:14:43Z; Lean in **s66lem/conjectures**
  (repository created 2026-11-24), `lean/Conjectures/HussainA402341.lean` first committed
  2026-11-26T07:15:15Z, no `sorry`. README, verbatim: "For every integer $r \ge 1$ and every even
  integer $n = 2m \ge 0$, let $N = (2^r - 1)m$ ... $$v_2(a_r(2m)) = s_2\!\left((2^r - 1)m\right).$$"
  plus the congruence "$$a_r(2m) \equiv \binom{2N}{N} \pmod{2^{s_2(N) + 1}}.$$" Lean:
  `theorem padicValNat_centralPolyCoeff_even (r m : ℕ) : padicValNat 2 (centralPolyCoeff r (2 * m)) =
  popcount ((2 ^ r - 1) * m)` and `theorem oeis_A402341_conjecture (n : ℕ) (hn : Even n)`. Its
  README's proof summary (y = x/(1+x)², "admissible" polynomials kept under squaring, Legendre/Kummer
  for C(2t, t)) is close to our Lean route. **Verdict:** the first posted proof of the q = 2^r Theorem
  we know of, with Lean. Unrefereed. Not in the issue #246 list; found by the GitHub code search.
- **G3. the-omega-institute/trureturing.** `Problems/oeis-a402341-hussain-central-coefficient-valuation.md`
  committed 2026-11-26T09:31:09Z (a proof route). Also, not in the issue's description: PR #34439,
  "math(combinatorics): prove Hussain's even-index A402341 valuation formula", merged
  2026-11-26T09:47:14Z, with `D5/S3/Combinatorics/BinomialBases/HussainA402341CentralCoefficientValuation.lean`
  (first commit 2026-11-26T08:45:00Z, last 2026-11-29; no `sorry`), whose final theorem is
  `theorem result (n : ℕ) (hn : Even n) : 0 < (((∑ j ∈ range 16, (X : ℕ[X]) ^ j) ^ n).coeff (15 * n / 2)) ∧
  padicValNat 2 (...) = (Nat.digits 2 (15 * n / 2)).sum`. **Verdict:** a Lean proof of the q = 16
  case, so issue #246's "proof route only" is out of date. The first committed version
  (7ba9539d, 2026-11-26T08:45:00Z) already has `theorem result` and no `sorry`. Unrefereed.
- **G4. rucmeteor1025/oeis-a402341-lean4** (https://github.com/rucmeteor1025/oeis-a402341-lean4).
  Repository created 2026-11-27T01:06:25Z. README, verbatim: "For **every** $r, m, k \in \mathbb{N}$
  ($K = 2^r - 1$), letting $c_K(2m) = [x^{Km}](1 + x + \dots + x^K)^{2m}$: $$2^k \mid c_K(2m) \iff k
  \le \operatorname{wt}(Km), \qquad\text{and}\qquad v_2(c_K(2m)) = \operatorname{wt}(Km).$$" and the
  A402341 case (`oeis_a402341_conjecture`). **Verdict:** the q = 2^r Theorem (including r = 0) with a
  divisibility "iff" form, posted on the day of our page stage. Unrefereed.
- **G5. IvanGrigin/oeis-lean-proofs** (https://github.com/IvanGrigin/oeis-lean-proofs). First commit
  2026-11-27T14:08:02Z. README row, verbatim: "the exponent of 2 in the central coefficient of
  (1 + x + … + x^(2^m − 1))^(2N) is the binary digit sum of (2^m − 1)N, for every m (the entry is
  m = 4)", proof attributed to Claude. `oeis-b2/lean/A402341.lean` is in that first commit, with no
  `sorry`: `theorem central_valuation (r N : ℕ)` (for the block length 2^(r+1), i.e. every r ≥ 1 in
  our notation, stated as 2^s ∣ c ∧ ¬ 2^(s+1) ∣ c) and `theorem oeis_A402341 (N : ℕ)`.
  **Verdict:** the Theorem and the q = 16 case, later than G4. Unrefereed.
- **Other hits, not proofs of the result:** Sajidsaj/central-coefficient-parity (created
  2026-11-21; parity automata, per its description); Estereg/math-results
  `already-solved-by-others/` (2026-11-27 onward; a Python-checked proof that credits s66lem and
  trureturing as first, not Lean); s66lem's other files; unrelated code-search noise.

**Verdict (2026-12-01).** The result is not new. G1 is the first posted proof of the A402341
conjecture and G2 the first posted proof of the general q = 2^r Theorem that we know of; G3–G5 are
further proofs. All are unrefereed. Our proof was found without knowledge of them, so the page
calls it an independent proof and credits them in the abstract, the Novelty line, the Theorem 1 and
Corollary 2 sections and the Novelty section; `LEDGER.md` and the site index say the same.

## Numerics

Scripts in `search/central-2adic/` (run with `python -I`):
- `check_v2.py [N] [q …] [--bfile PATH]`: computes a_q(n) mod 2^48 for n ≤ N by the recurrence
  P_n = P_{n−1}(1 − x^q)/(1 − x) (truncated at the final centre), cross-checks against the exact
  alternating-sum formula at ≥ 200 sampled n, and (q = 16) against the A402341 b-file.
- `dominant_term.py [N]` (N4 used `python -I dominant_term.py 120`): exact c(n,m), checks the %F u-formula against the exact a(n), and
  tests termwise 2-adic dominance (A1).
- `carry_q4.py [N]`: exact check of the q = 4 carry inequality of N5 (q = 4 form of A1).

Results (2026-11-26):
- **N1.** `python -I check_v2.py 4000 16 --bfile b402341.txt`, with the b-file from
  https://oeis.org/A402341/b402341.txt (downloaded 2026-11-26; not committed): cross-check OK at 220 n; all 830
  b-file terms agree mod 2^48; for every even n ≤ 4000, v₂(a(n)) = s₂(15n/2); no residue was 0 mod
  2^48. [numerical, exact mod 2^48]
- **N2.** `check_v2.py 2000 4 8 32 64`: analogue v₂ = s₂((q−1)n/2) holds for every even n ≤ 2000,
  q = 4, 8, 32, 64; `check_v2.py 300 2 4 8 16 32`: holds for even n ≤ 300 (q = 2 is Kummer).
  For q = 3, 6, 12 it fails (e.g. q = 3, n = 2: v₂ = 0, s₂(2) = 1; q = 6, n = 2: v₂ = 1,
  s₂(5) = 2), so the power-of-2 structure matters. [numerical]
- **N3.** Odd n, q = 16, n ≤ 4000: d(n) = v₂(a(n)) − s₂(⌊15n/2⌋) ranges over −11..10; counts
  {−11:1, −10:1, −9:2, −8:4, −7:8, −6:16, −5:31, −4:62, −3:125, −1:125, 0:63, 1:281, 2:142,
  3:570, 4:288, 5:142, 6:73, 7:36, 8:18, 9:8, 10:4}; d = −2 never occurs. Small values:
  d(1) = −3, d(17) = −7 (the odd a(n)), d(3) = d(7) = 3. No conjecture proposed for odd n.
  [numerical]
- **N4.** `dominant_term.py 120`: the u-formula equals the exact a(n) for all n ≤ 120; for every
  even n ≤ 120, every term m < 15n has v₂(c(n,m) C(m, m/2)) ≥ s₂(15n/2) + 1 (minimum excess 1 to
  8; the values 6 and 8 occur only at n = 32, 96 and n = 64). [numerical, exact integers]
- **N5.** q = 4 form of A1: t + v₂(C(n,t)) + s₂(3n/2 − t) > s₂(3n/2) holds for every even
  n ≤ 2000 and 1 ≤ t ≤ n (exact integers). [numerical]

## Attack ideas

- **A1. Termwise dominance in the u-expansion (best lead).** For even n the conjecture
  would follow from: for every even m < 15n, v₂(c(n,m)) + s₂(m/2) > s₂(15n/2). N4 checks this inequality for n ≤ 120. [own argument,
  unreviewed for the implication; the inequality is numerical for n ≤ 120]. The factor
  g_j(u) = 2T_{2^j}(u/2) (T = Chebyshev) has coefficients with known 2-adic valuations
  (u² − 2; u⁴ − 4u² + 2; u⁸ − 8u⁶ + 20u⁴ − 16u² + 2): lowering the degree by 2t costs a power of 2
  depending on t. Plan: bound v₂(c(n,m)) from below by a multinomial expansion of f(u)ⁿ, and bound
  s₂(15n/2) − s₂(m/2) ≤ (number of "borrows"), via Legendre. Try q = 4 first (f = u(u² − 2), so
  c(n, 3n − 2t) = (−2)^t C(n, t) exactly) — then the claim is
  t + v₂(C(n,t)) + s₂(3n/2 − t) > s₂(3n/2) for 1 ≤ t ≤ n, which is a clean carry inequality and
  should be provable outright; then q = 8, 16 and general q = 2^r.
- **A2. Kummer carries in the 4-fold product.** a(n) = Σ C(n,i)C(n,j)C(n,k)C(n,l) over
  i + 2j + 4k + 8l = 15n/2; v₂ of each term is a sum of carry counts. Identify the terms of minimal
  valuation and show their number is odd (2-adic cancellation control).
- **A3. Recursion F_r(x) = (1 + x)F_{r−1}(x²).** a_{2^r}(n) = Σ_i C(n, i) [x^{(c−i)/2}]
  F_{r−1}(x)ⁿ with c − i even, mirroring Gawron–Miska–Ulas / Shen's T(x) = (1−x)T(x²) (analogy only). Induction on
  r, with q = 2 (Kummer) as base, might go through if the off-centre coefficients
  [x^{c'}]F_{r−1}ⁿ also have controlled valuation — tabulate v₂ of off-centre coefficients first.
- **A4. 2-adic Lucas / Granville-type congruence mod 2^{s+1}.** Use
  1 + … + x^{15} = (1+x)^{15} · ∏ (1 − 2x·(…)/(1+x)^{…}) to compare a(n) with C(15n, 15n/2) modulo
  2^{s₂(15n/2)+1}; equivalent in spirit to A1.
- **First target.** Prove the q = 4 case (A005190, even n: v₂ = s₂(3n/2)) via A1, then q = 8,
  then q = 16. Lean: Mathlib has Kummer-type lemmas `Nat.factorization_choose`
  (`Mathlib/Data/Nat/Choose/Factorization.lean`) and `multiplicity_choose`
  (`Mathlib/NumberTheory/Padics/PadicVal/Basic.lean`); small cases can be checked by `decide`.

## Attack (2026-11-27)

Proof of the conjecture, for every q = 2^r (r ≥ 1) and every even n ≥ 0, by route A1 (termwise
2-adic dominance in the u-expansion), using only Kummer's theorem for central binomials and the
explicit coefficients of 2T_{2^j}(u/2). Write a_q(n) = [x^{(q−1)n/2}](1 + … + x^{q−1})ⁿ, so
a(n) = a_16(n). Notation: s₂ = binary digit sum, v₂(0) = +∞.

**Theorem.** For r ≥ 1, q = 2^r and every even n ≥ 0, v₂(a_q(n)) = s₂((q−1)n/2). In particular
(q = 16) the A402341 conjecture holds. [Lean] (`Central2adic.central_2adic`, `Central2adic.a402341_conjecture`) for the statement; the written proof below: [own argument, unreviewed] + [standard: Kummer, Mathlib `sub_one_mul_multiplicity_choose_eq_sub_sum_digits`, statement checked 2026-11-27, L3] +
[standard: DLMF 18.5.11_1, text checked 2026-11-27, L7]; [numerical, exact] j ≤ 6 for the coefficient formula; steps
checked numerically by `search/central-2adic/attack_lemma.py` (`python -I attack_lemma.py 40`:
S1–S2 for j ≤ 6; S3 for j ≤ 4, even n ≤ 40, all t; S0, S4, the S5 termwise bound and the final
equality for q = 4, 8, 16, even n ≤ 40, exact integers).

**S0 (u-form).** For j ≥ 1 put g_j(u) = 2T_{2^j}(u/2), so g_1 = u² − 2 and g_{j+1} = g_j² − 2. With
u = x^{1/2} + x^{−1/2} one has x^{−2^{j−1}}(1 + x^{2^j}) = g_j(u) (both equal 2cos(2^j θ) at
x^{1/2} = e^{iθ}, u = 2cos θ) and x^{−1/2}(1 + x) = u. Since 1 + … + x^{q−1} = ∏_{j<r}(1 + x^{2^j}),
x^{−(q−1)n/2}(1 + … + x^{q−1})ⁿ = f(u)ⁿ with f = u·g_1⋯g_{r−1}, and
a_q(n) = [x⁰] f(u)ⁿ = Σ_m c(n,m) C(m, m/2), c(n,m) = [u^m] f(u)ⁿ, since [x⁰]u^m = C(m, m/2) for m
even and 0 for m odd. For n even, f(u)ⁿ is even in u (f is odd), so only even m occur; write
m = (q−1)n − 2t, 0 ≤ t ≤ (q−1)n/2. [own argument, unreviewed] (the q = 16 case is the entry's
third %F; checked exactly for n ≤ 120 by `dominant_term.py` and for q = 4, 8, 16 by `attack_lemma.py`)

**S1 (coefficients of g_j).** With M = 2^j, g_j(u) = Σ_{k=0}^{M/2} γ_{j,k} u^{M−2k},
γ_{j,k} = (−1)^k (M/(M−k)) C(M−k, k) [standard: DLMF 18.5.11_1 with n = M, x = u/2, text checked
2026-11-27, L7; [numerical, exact] for j ≤ 6 from the recursion]. For
1 ≤ k ≤ M/2 (so k and M − k are nonzero, and v₂(k) ≤ j − 1), γ_{j,k} = (−1)^k (M/k) C(M−k−1, k−1), so
v₂(γ_{j,k}) ≥ j − v₂(k). [own argument, unreviewed] (one line: C(M−k,k) = ((M−k)/k)C(M−k−1,k−1))

**S2 (bit count).** For 1 ≤ k < 2^{j−1}: j − v₂(k) > s₂(k), because the binary digits of k lie in
positions v₂(k), …, j − 2, so s₂(k) ≤ j − 1 − v₂(k). For k = 2^{j−1}: γ_{j,k} = ±2, valuation
1 = s₂(k). [own argument, unreviewed]

**S3 (key lemma).** For j ≥ 1, n even and 1 ≤ t ≤ 2^{j−1}n:
v₂([u^{2^j n − 2t}] g_j(u)ⁿ) ≥ s₂(t) + 1. [own argument, unreviewed; numerical for j ≤ 4,
even n ≤ 40, minimum excess exactly 1 for each j]
Proof. Expanding the n-fold product, the coefficient is Σ over (k_1,…,k_n), 0 ≤ k_i ≤ 2^{j−1},
Σk_i = t, of ∏γ_{j,k_i}. Group sequences with the same multiset of nonzero k_i; each group equals
(number of arrangements, an integer) × ∏γ, so its valuation is ≥ Σ_{k_i≠0} v₂(γ_{j,k_i}), and the
valuation of the sum is ≥ the minimum over groups. Fix a group.
(A) Some nonzero k_i < 2^{j−1}: by S1–S2 the valuation is > Σ s₂(k_i) ≥ s₂(Σ k_i) = s₂(t)
(subadditivity of s₂).
(B) All nonzero k_i equal 2^{j−1}, say m ≥ 1 of them, so t = m·2^{j−1} and s₂(t) = s₂(m). The group
is C(n, m)(±2)^m, valuation m + v₂(C(n,m)). If m ≥ 2, m > s₂(m). If m = 1, the valuation is
1 + v₂(n) ≥ 2 > 1 = s₂(m), since n is even. ∎
(This is the only use of n even in S3; for odd n, case B with m = 1 gives equality and the
lemma fails, consistent with N3. The grouping is needed only in case B with m = 1, where a single
term has valuation 1 = s₂(t) and the count C(n,1) = n supplies the extra factor 2; in case A each
term already satisfies the bound. A Lean proof by induction on n must keep this factor n.)

**S4 (lower bound).** For n even and t ≥ 1, v₂(c(n, (q−1)n − 2t)) ≥ s₂(t) + 1.
Proof: c(n,(q−1)n−2t) = Σ_{t_1+…+t_{r−1}=t} ∏_j [u^{2^j n − 2t_j}] g_j(u)ⁿ (the factor uⁿ only
shifts degrees). In each product some t_j ≥ 1; by S3 its valuation is ≥ Σ_j s₂(t_j) + 1 ≥
s₂(t) + 1 (factors with t_j = 0 have coefficient 1). [own argument, unreviewed] (for r = 1 the
sum is empty for t ≥ 1: c = 0, and the claim is trivial)

**S5 (conclusion).** Let N = (q−1)n/2. The t = 0 term is c(n,2N)C(2N,N) = C(2N, N) (c(n,2N) = 1 because f
is monic, each g_j being monic), of valuation
s₂(N) by Kummer [standard: Kummer, Mathlib `sub_one_mul_multiplicity_choose_eq_sub_sum_digits`, statement checked 2026-11-27, L3] + [own argument, unreviewed] (central-binomial specialisation in L3). For t ≥ 1 the term c(n,2N−2t)C(2(N−t), N−t) has valuation
≥ s₂(t) + 1 + s₂(N−t) ≥ s₂(N) + 1 (S4, Kummer, subadditivity). Hence
a_q(n) ≡ C(2N, N) ≢ 0 (mod 2^{s₂(N)+1}) and v₂(a_q(n)) = s₂(N). ∎ [own argument, unreviewed]

**Audit.**
- n = 0: a_q(0) = 1, s₂(0) = 0; the proof also covers it (no t ≥ 1 terms). Odd n: not claimed.
- q = 2 (r = 1): f = u, the statement is Kummer's v₂(C(n, n/2)) = s₂(n/2).
- Ranges: in S3, 0 ≤ k_i ≤ 2^{j−1} is the full support of g_j (degree 2^j, even powers only);
  t_j ≤ 2^{j−1}n automatically. No division by a quantity of unknown sign; only lower bounds on
  valuations of sums (ultrametric inequality), plus one exact valuation (the t = 0 term).
- The bound in S3 is sharp in the checked range (excess 1 attained) [numerical, j ≤ 4, even
  n ≤ 40], so no slack is evident; S5 only needs ≥ 1.
- q = 4 (CA2): f = u³ − 2u = u(u² − 2), so c(n, 3n − 2t) = (−2)^t C(n,t), and S4 gives
  t + v₂(C(n,t)) ≥ s₂(t) + 1; with s₂(t) + s₂(3n/2 − t) ≥ s₂(3n/2) this is the carry inequality
  t + v₂(C(n,t)) + s₂(3n/2 − t) > s₂(3n/2) for even n, 1 ≤ t ≤ n. [own argument, unreviewed]
- Lean (issue #66): every step is elementary. Natural units: S1 as a statement about the
  integer coefficients defined by the recursion g_{j+1} = g_j² − 2 (avoids Chebyshev), S2, S3 by
  induction on n (rather than multisets), S5 with `Nat.factorization_choose`/Kummer.

## Review

### 2026-11-26: literature stage, one independent review subagent (budget-limited, not the full two-reviewer `/review`)

No blocking findings; the reviewer re-ran N1 (n ≤ 4000), the u-formula (n ≤ 40) and the q = 4
inequality (n ≤ 2000), and checked that termwise dominance implies the conjecture. Minor findings:
1. Bollinger–Burchard labelled `[paper]` though read second-hand: fixed, now `[standard: via Meštrović …]`.
2. Non-standard labels for the parity proof and the u-formula: fixed, now `[own argument, unreviewed]`.
3. GMU17 / Shen labels hide that the text is a paraphrase / garbled: fixed, caveat added to the label.
4. Combined label on the q = 2^r generalisation: fixed, now `[conjecture]`.
5. N5 had no saved script: fixed, `search/central-2adic/carry_q4.py`.
6. LEDGER omits that q = 2 was only checked to n = 300: rebutted, q = 2 is Kummer's theorem, so not listed.
7. N4's exact command not recorded: fixed, `python -I dominant_term.py 120` noted.

### 2026-11-26: reviewer-loop comment on PR #67 (sha de8e1ac), 1 FIX and 5 MINOR
1. N4 "minimum excess 1 to 4" is wrong (FIX): fixed. Re-ran `dominant_term.py 120`: the minimum
   excess takes the values 1, 2, 3, 4, 6, 8; 6 at n = 32, 96 and 8 at n = 64. Text now says 1 to 8.
2. Four-fold product sum needs n even: fixed, "for even n" added.
3. Bollinger–Burchard cited as if checked: fixed, now "via Meštrović, original not checked".
4. N1 b-file not in the repo: fixed, source URL and download date given (file not committed).
5. "the odd case proved in the entry" ambiguous: fixed, now "the parity result (L1: …)".
6. A1 implication attributed to N4: fixed, the implication is stated on its own and N4 is cited
   only as numerical evidence for the inequality.

### 2026-11-27: `/review` of the Attack section (S0–S5), two fresh reviewers (mathematics; claims)

Both reviewers saw only Statement, Setting, L3, the Attack section and `attack_lemma.py`, not the
derivation. The mathematics reviewer re-derived S0–S5 and found no error (also an independent
brute-force check of the theorem for q = 2, 4, 8, 16, 32, even n ≤ 30). No blocking finding; the
proof survives. Findings (M = mathematics, C = claims):
- M1. S5 uses c(n,2N) = 1 without reason: fixed, "(f is monic, each g_j being monic)".
- M2. The S3 grouping is needed only in case B, m = 1: fixed, remark added (and the factor n must
  survive a Lean induction).
- M3. S1 divides by k and M − k: fixed, range 1 ≤ k ≤ M/2 and v₂(k) ≤ j − 1 stated.
- C1. "S1–S5 checked numerically" overclaimed (the script did not check S4 or the S5 termwise
  bound; docstring wrong): fixed, `attack_lemma.py` L3 now also asserts c(n,2N) = 1, the S4 bound
  and the S5 termwise bound for q = 4, 8, 16, even n ≤ 40; re-run passes; docstring and labels updated.
- C2. Statement still labels the q = 2^r generalisation [conjecture]: fixed ("was [conjecture]; now proved").
- C3. q = 4 carry inequality: ledger row still numerical-only while LEDGER CA2 says proved, and the
  derivation was not written: fixed, one-line derivation in the Audit; row and CA2 updated.
- C4. "[standard: Chebyshev coefficients]" names no reference: fixed by relabelling honestly as
  "[standard: Lucas/Dickson coefficient formula, no reference text checked] + [numerical, exact] j ≤ 6".
  Not a gap: the formula is classical and checked exactly for every j used numerically; the planned
  Lean proof (#66) derives the coefficients from the recursion g_{j+1} = g_j² − 2 instead.
- C5. "S3 bound is sharp" unlabelled: fixed, labelled numerical (j ≤ 4, even n ≤ 40).
- C6. "n ≤ 40" should be "even n ≤ 40": fixed (S3 label and ledger row).
- C7. Ledger row for the conjecture lacked its own label: fixed.
- C8. No row recorded termwise dominance for all even n: fixed, row added (Attack S4–S5); LEDGER
  numerics bullet updated.
- C9. Typo "lower lowering bound": fixed.

Rebutted: none. No proof step changed in substance (only clarifications), so no second review round. Claim labels unchanged in substance: Theorem [own argument, unreviewed] +
[standard: Kummer, L3] + [standard: coefficient formula]; no gap found.

### 2026-11-27: `/review` of the citation stage (L3, L7, labels in S1, S5, Claims ledger, LEDGER), two fresh reviewers (mathematics; claims)

Both reviewers re-read the Mathlib source and fetched DLMF §18.5 on their own. Both quotes are verbatim and both specialisations are correct. No blocking finding. Four wording findings, all fixed:
- R1 (both reviewers). S5 labelled v₂(C(2N, N)) = s₂(N) as cited only, but the central-binomial form is L3's own one-line specialisation. Fixed: added [own argument, unreviewed].
- R2. Setting (Kummer bullet) still had a bare `[standard]`. Fixed: it now names the Mathlib theorem.
- R3. L3 did not say that Mathlib's `multiplicity` is ℕ-valued (0 when infinite). Fixed: it is v₂ here since C(2m, m) ≥ 1.
- R4. L7's closing `[standard]` tag covered our own specialisation algebra. Fixed: `[standard]` now covers the quoted formula only, and `[own argument, unreviewed]` covers the specialisation and evaluations.

### 2026-11-27: issue #76 (pre-existing label findings from the review of PR #72)

1. Setting attributed the %F formula to Bollinger–Burchard property d) via Meštrović; the verbatim
   L1 extract has no such attribution (and the parenthesis was unbalanced). Fixed: attribution
   deleted; the bullet now cites only [A402341] %F (verbatim in L1).
2. L5 GMU17 Thm 3.3 (paraphrase) and Shen Thm 1.1 (garbled pdftotext) carried plain `[preprint]`
   labels. Fixed: both labels now say "text not checked" with the reason, and mark the items as
   background that no proof step uses.
3. Bollinger–Burchard `[standard]` tags. The only one is in L4; it now says "second-hand via
   Meštrović, original not checked". The other mentions (search scope, "Not accessed", earlier
   Review entries) are not tags.

Checked by one fresh review subagent (budget-limited, not the full two-reviewer `/review`): no FIX,
2 MINOR, both fixed: A3 now says "(analogy only)" for the GMU17/Shen mention, and the "Not
accessed" list now records Shen's verbatim text as still to check.

### 2026-11-27: `/review` of the proof page `docs/central-2adic/index.html` (#78), two fresh reviewers (mathematics; claims and Lean)

No mathematical error found; both reviewers recomputed the table (a₁₆(2) = 16, a₁₆(4) = 2736, v₂ = s₂(N) in every column), the q = 3, 6 counterexamples and the odd-n range −11..10 except −2. All findings were wording; all fixed on the page:

- M1/C5. Step 5 said "the only place where n even is used"; evenness also makes N = (q−1)n/2 an integer in steps 2 and 6. Fixed.
- M2/C1. Lean section said the only outside input is Kummer; `s₂_add_le` also uses Legendre's formula `Nat.Prime.sub_one_mul_multiplicity_factorial` and `Nat.digit_sum_le`. Fixed: all three named.
- M3. Count "34 lemmas and theorems" missed `@[simp] lemma s₂_zero`; the file has 35. Fixed (two places). (C reviewer counted 34 with the same grep miss; verified 35.)
- M4. Step 2 identity B^{2N}z^t = X^t(1+X)^{2(N−t)} only for t ≤ N. Fixed: added the t > N case.
- C2. Abstract "no formula is known" for odd n is a literature claim beyond scope. Fixed: "we found no formula in the works searched, and we propose none".
- C3. Novelty item implied [BB90] was read; it was read only via [Meš14]. Also the [Gra97] PDF and Granville's 1992 Monthly paper were unread but not listed. Fixed both.
- C4. Corollary 2 called the central coefficient "largest", unproved and unlabelled. Fixed: "central coefficient, which is how the entry defines a(n)".
- C6. "For odd n the bound of step 6 fails" was unsupported. Fixed: the setup of steps 2–6 does not apply since (q−1)n is odd.
- C7 (nit). `SG.WG` missing from the Lean table's steps 3–5 row. Fixed.

No theorem statement or proof step changed, so no Lean rerun and no second review round.

### 2026-11-28: reviewer-loop comment on PR #102 (sha 2e95165), no blocking findings

1. FIX, "Other q" said the statement needs q to be a power of 2, but only q = 3, 6, 12 are refuted: fixed, now "fails for some q that are not powers of 2; we do not know whether it fails for every such q".
2. MINOR, Conjecture chip on a proved statement: fixed, now "Conjectured in A402341 (17 November 2026); proved here as Corollary 2".
3. MINOR, odd-n bullet credited the factor 2 to step 5: fixed, now "steps 4–5", the squaring in step 4 applied in step 5 via F^n = (F²)^m.
4. MINOR, step 3 lists `WG.sub` without mentioning differences: fixed, step 3 now says differences of weakly good polynomials are weakly good.
5. MINOR, ℕ[X] to ℤ[X] cast not mentioned: fixed, one sentence in "What Lean checks" on `hcast`.
6. MINOR, q = 16 table lacked a Numerical chip: fixed, chip added.
7. MINOR, "which ... which" in Corollary 2 step 1: fixed, reworded.
8. MINOR (optional), related results of L5 not on the page: fixed, a "Related results" item in Novelty names GMU17 Thm 3.3 and Shen Thm 1.1 as a different object, unused, texts not checked verbatim.

No Lean or claim label changed (the chip change in 2 removes an under-label of a proved result; the Lean label of Corollary 2 is unchanged).

### 2026-11-28: reviewer-loop comment on PR #102 (sha a6aaf6a), no blocking findings

1. MINOR, the odd-n sentence joined two points (where the factor 2 comes from; why odd n is not covered): fixed, split into two sentences after "with n = 2m".

No mathematical content, Lean or claim label changed.

### 2026-11-28: reviewer-loop comments on PR #102 (sha 758143e and 20f121a), no findings

Both rounds found nothing: the first confirmed the a6aaf6a fix, the second covered only a merge of `origin/main`. The page's Review line said "not yet been reviewed" after this; corrected under #117.

### 2026-12-01: `/review` of the correction for #246 (page and Literature), two fresh reviewers (mathematics; claims and Lean)

Both reviewers re-checked the mathematics, the table, the Lean statements and names, and the
35-lemma count: no error. Findings concerned the credit wording (M = mathematics, C = claims):

- M1/C1. "[W16] first posted proof, 25 November" rested on the repository creation date only; if the
  proof came in the 26 November 07:37 push, [Lev26] (07:15) would be first. **Checked and fixed:** the
  proof file was first committed 2026-11-25T18:45:46Z, already sorry-free (Literature, G1). The page
  now says "committed 25 November 2026, 18:45 UTC" and the priority stands.
- M2/C1 (smaller part). [TrT] sorry-free status and [IG] date were not tied to the posted versions.
  **Checked and fixed:** both first committed versions have the theorem and no `sorry`; the IG Lean
  file is in the repository's first commit (G3, G5). The page now says so.
- M3. [TrT] pull-request title quoted truncated. **Fixed:** full title.
- C2. The `<meta name="description">` still said "settling the conjecture". **Fixed:** now "an
  independent proof of a result first proved elsewhere".
- C3. "The novelty watch found them" was wrong for [Lev26] and the [TrT] Lean proof, found by the
  1 December GitHub search. **Fixed.**
- C4. The abstract's odd-n sentence ("no formula in the works searched") now covers GitHub works
  read only in summary. **Fixed:** qualified.
- C5. The "Other q" counterexamples had no evidence label (pre-existing). **Fixed:** Numerical label
  (the N2 computation, exact integers).
- C6. Corollary 2's credit list omitted [RM] (and [IG]), which also prove the A402341 case. **Fixed.**

No theorem statement, proof step or Lean file changed, so no Lean rerun and no second round.

### 2026-12-02: reviewer-loop comment on PR #270 (sha 9469f2a), 1 BLOCKER
1. Significance, "Why it matters" said "proved in Lean for every q = 2^r", but CA3 covers even n
   only (BLOCKER): fixed; now "for every q = 2^r and every even n (CA1, CA3)".

## Log

- **2026-11-26.** Literature stage (issue #22, branch `agent/central-2adic-literature`). Re-checked
  openness: A402341 still at revision #13 of 2026-11-17, no comment on the conjecture beyond the
  original; no proof found elsewhere (scope above). Quoted the entry verbatim and collected L2–L6.
  Numerics N1–N4 (scripts in `search/central-2adic/`): conjecture holds for even n ≤ 4000; the
  q = 2^r analogue holds for q = 4, 8, 32, 64 up to n = 2000 and fails for q = 3, 6, 12; termwise
  2-adic dominance of the top term in the u-formula holds for even n ≤ 120 (attack lead A1).
  [numerical, Python, not Lean] P2 marked `taken (#22)` in `PROBLEMS.md`; LEDGER entry added.
  Review: one independent subagent, 7 minor findings, 6 fixed and 1 rebutted (see Review).
- **2026-11-26.** Opened PR #67 (literature + setup, closes #64).
- **2026-11-26.** Addressed the reviewer-loop comment on PR #67 (1 FIX, 5 MINOR; all fixed).
- **2026-11-27.** Attack stage (issue #65, branch `agent/central-2adic-attack`). Route A1 closes:
  proved v₂(a_q(n)) = s₂((q−1)n/2) for all q = 2^r and all even n (Attack, S0–S5), which includes
  the A402341 conjecture (q = 16) and the q = 4 case CA2. Key input: γ_{j,k} = ±(2^j/k)C(2^j−k−1,k−1)
  and the n-even case split in S3. Steps checked by `search/central-2adic/attack_lemma.py`.
  [own argument, unreviewed; Lean pending, #66]
- **2026-11-27.** Citation stage (issue #77, branch `agent/central-2adic-citations`). Checked the
  two `[standard]` inputs of the Theorem. S1 coefficient formula: DLMF 18.5.11_1 read (L7),
  specialised to γ_{j,k} with n = M, x = u/2 (including γ_{j,0} = 1, γ_{j,M/2} = ±2); agrees with
  S1. L3/S5 Kummer: Mathlib `sub_one_mul_multiplicity_choose_eq_sub_sum_digits` (statement quoted
  in L3), specialised to p = 2, C(2m, m). Labels upgraded from "no reference text checked" to
  "text/statement checked 2026-11-27" in the Theorem line, S1, S5 and the Claims ledger; own steps
  stay [own argument, unreviewed]. No discrepancy found.
- **2026-11-27.** `/review` of the citation stage: no error, 4 wording findings, all fixed (Review).
- **2026-11-27.** Issue #76 (branch `agent/ndesmo/central-2adic-citation-labels`): fixed the three
  pre-existing label findings (Review). No mathematical claim changed.
- **2026-11-27.** Lean stage (issue #66, branch `agent/ndesmo/lean-central-2adic`). Proved the
  Theorem in Lean, for every r ≥ 1 and every even n: `Central2adic.central_2adic`, with the q = 16
  case `Central2adic.a402341_conjecture` (`halfline_lt/Proofs/Central2adic.lean`; standard axioms
  only, no sorry). The Lean proof uses the same ingredients as S0–S5, organised differently: the
  u-form S0 becomes a ring-hom identity in ℤ⟦X⟧ with w = u⁻² = X(1+X)⁻², and S1–S4 become the
  fact that the square of a polynomial whose t-th coefficient is divisible by 2^{s₂(t)} has its t-th
  coefficients (t ≥ 1) divisible by 2^{s₂(t)+1}. This removes the need for the DLMF formula of S1
  and the multiset grouping of S3. Kummer enters through Mathlib
  `sub_one_mul_multiplicity_choose_eq_sub_sum_digits`.
- **2026-11-27.** Page stage (issue #78, branch `agent/ndesmo/central-2adic-page`). Novelty
  re-checked (Search scope 2026-11-27): nothing new, and nothing found implies the theorem.
  Bollinger–Burchard's original is still not accessible. Granville was partly read (mod p only).
  MathOverflow and Math.SE could not be fetched. Wrote `docs/central-2adic/index.html`, presenting
  the Lean route (steps 1–6, each step [Lean]) with S0–S5 as a remark, and quoting both Lean
  statements verbatim. Added the page to `docs/index.html` and `README.md`. The page has not been
  reviewed yet (`/review` next).
- 2026-11-27: `/review` of the page (two fresh reviewers): no mathematical error, 11 wording findings, all fixed (Review).
- 2026-11-28: answered the reviewer-loop comment on PR #102: 1 FIX and 7 MINOR, all fixed on the page (Review).
- 2026-11-28: answered the second reviewer-loop comment on PR #102: 1 MINOR, fixed (Review).
- 2026-11-28: page Review line updated to record the page reviews (#117).
- **2026-12-01.** Correction (issue #246, branch `agent/ndesmo/central-2adic-credit`): the novelty
  watch (#243) found earlier Lean proofs on GitHub and Zenodo. Added GitHub repository and code search
  (`gh search repos A402341`, `gh search code A402341`) to the Literature scope and recorded G1–G5
  (Literature, Re-check 2026-12-01). Found two items not in the issue: G2 (Levinstein, Zenodo +
  s66lem/conjectures, 2026-11-26) predates G4 for the general Theorem, and G3 has a finished Lean
  proof (PR #34439), not just a route. Page, site index and `LEDGER.md` now say "not new", credit
  G1 and G2 as the first posted proofs, and call ours independent. No mathematical claim changed.
  `/review` (two fresh reviewers): no mathematical error, 8 credit-wording findings, all fixed (Review).
- **2026-12-02.** Added the three significance fields (Why it matters, Significant result, Stop when) under the Statement (#165). Judgement only; no claim or label changed.
