# NOTES: periodicity of the 3-sumfree sequences S_{1,d−1,2d−1} (van Berkel–Bosma, Conjecture 4)

Problem P4 of `PROBLEMS.md`, issue #24. Slug `sumfree-periodic`.

Labels: [Lean], [Lean | hyp: …], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref],
[numerical ± err], [conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

Reference: **[vBB26]** Daan van Berkel, Wieb Bosma, "On t-sumfree sequences", arXiv:2609.16843,
v1 15 Sep 2026 (17 KB), **v2 11 Nov 2026** (41 KB, 41 pages, 3 tables; dated "November 13,
2026" in the PDF), math.NT, unrefereed. https://arxiv.org/abs/2609.16843 (read: abs page; full
text of the v2 and v1 PDFs, extracted with `pdftotext`).

**Version note.** Conjecture 4 is in **v2 only**. In v1 the family was (erroneously, per v2)
inside Theorem 3 ("every g ≥ max(f + 1, d − 1)"), and v1's Conjecture 4 is the folklore
conjecture (v2's Conjecture 5). `PROBLEMS.md` cites "v1 15 Sep 2026"; the statement it quotes
is v2's. Theorem numbers below are v2's (v2 Theorem 19 = v1 Theorem 18; v2 Theorem 20 = v1
Theorem 19).

## Statement

**Target, Conjecture 4 of [vBB26] v2 (§1), verbatim:** "Conjecture 4. For every d ≥ 3 the
3-sumfree sequence S1,d−1,2d−1 is ultimately periodic, and, with the exception of d = 3 or d = 5,
the preperiod length is d + 3 and the period length is d modulo 8d − 1." [conjecture]
[preprint: vBB26 v2, Conj. 4]

**Finding (N2, N3): the statement as written fails numerically (Lemma 7 certificate) for d = 4 and 6 ≤ d ≤ 400, and by the Corollary in "Proof of Conjecture 4′" it is false for every d ≥ 6 [own argument, reviewed 2026-11-29]; the modulus is 8d − 3.** For every
6 ≤ d ≤ 400 the sequence is ultimately periodic with preperiod length d + 3 and period length d,
but the minimal modulus (period of the characteristic sequence) is **8d − 3**, not 8d − 1. Every
period of C is a multiple of the minimal one, and 8d − 3 ∤ 8d − 1, so S is not periodic modulo
8d − 1 in the paper's sense for any of these d. Also d = 4 is a further exception (period length
3, modulus 27), besides d = 3 and d = 5. [numerical, exact; certified per d by
[preprint: vBB26, Lemma 7]] This is most likely a misprint in the conjecture (the authors say
they "have not written down a full proof"); not yet reported to the authors.

**Corrected target (Conjecture 4′, ours from data):** for every d ≥ 6,

  z ∈ S_{1,d−1,2d−1}  ⟺  z ∈ {1, d − 1, 3d − 2, 4d − 1}, or z ≥ 2d − 1 and
                          z mod (8d − 3) ∈ {2d − 2, 2d − 1, …, 3d − 3}.

In particular S is ultimately periodic modulo 8d − 3 with preperiod length d + 3 and period
length d. [conjecture] when stated; now proved for all d ≥ 6 [own argument, reviewed 2026-11-29] ("Proof of
Conjecture 4′"); also holds for 6 ≤ d ≤ 400 [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] (N3)

For d = 3, 4, 5: (k, p, m) = (5, 1, 5), (7, 3, 27), (13, 10, 104). [numerical, exact; Lemma 7
certificate [preprint: vBB26, Lemma 7]] (N2)

This mirrors the form of [vBB26] Theorem 19 (L4).

### Significance (2026-12-02, #165)

**Why it matters:** to van Berkel and Bosma, who stated Conjecture 4 in [vBB26] v2 without a
written proof, and to readers of their paper, where ultimate periodicity of 3-sumfree sequences is
proved family by family (Theorems 3, 19, 20) and the general case is folklore (Conjecture 5). A
proof settles one more family and corrects the printed statement (modulus 8d − 3, not 8d − 1; d = 4
a further exception). The result is modest. It is done (SP2, SP3, SP4) but not new: earlier proofs
were posted on 2026-11-26 (R1, with Lean) and 2026-11-27 (R2), produced with AI and unrefereed.

**Significant result:** the corrected Conjecture 4 for every d ≥ 6, with d = 3, 4, 5 certified
(done, not new: SP2–SP4). Beyond it, only progress on Conjecture 5 (every 3-sumfree sequence is
ultimately periodic) or a proof for a whole family outside Theorem 3 would count. Another single
f, g, h checked by Lemma 7 is a special case.

**Stop when:** the corrected Conjecture 4 is proved for every d ≥ 6 and the values for d = 3, 4, 5
are certified, here or elsewhere. Then close #24. Telling the authors about the 8d − 1 misprint is
the owner's decision, not a unit; Conjecture 5 would be a new problem needing its own approval.

## Setting

- **Definition ([vBB26] §1, verbatim):** "initialize the first t ≥ 1 values s1 < s2 < · · · < st,
  and for n > t let sn be the smallest integer exceeding sn−1 that is not equal to the sum of t
  different previous elements in the sequence; these are greedy, strict t-sumfree sequences,
  which we will refer to in what follows in short as t-sumfree sequences." §6: "they are
  specified by the first 3 values, denoted by f < g < h for Sf,g,h". So S_{1,d−1,2d−1} has
  s1 = 1, s2 = d − 1, s3 = 2d − 1 (in the f, g, g + d notation of §6: f = 1, g = d − 1, gap d).
- **Periodicity convention ([vBB26] §1, verbatim):** "Cf,g,h is ultimately periodic with
  preperiod K and period P if and only if Df,g,h is ultimately periodic and there exist integers
  k ≥ 0, p ≥ 1 and m ≥ 2 such that Sf,g,h consists of entries a1 < a2 < · · · < ak and all
  integers of the form bi + j · m for j ≥ 0, with 1 ≤ i ≤ p and b1 < b2 < · · · < bp. Here the
  `modulus' m corresponds to the period length #P of Cf,g,h and k equals the number of 1s in the
  preperiod K of Cf,g,h, while p equals the number of 1s in the period P of Cf,g,h." and
  "Whenever we mention `the (pre)period length' of a sequence, we imply that we refer to the
  minimal values." Here C is the characteristic sequence (C_z = 1 iff z ∈ S) and D the first
  difference sequence.
- So "preperiod length d + 3 and period length d modulo 8d − 1" means k = d + 3, p = d, m = 8d − 1
  (minimal values).
- Family position: Theorem 20 needs f + g ≥ d + 1, here f + g = d (one short); Theorem 19 needs
  g ≥ d + 1, here g = d − 1. Theorem 20's formulas would give modulus 5g + 2d + 3(f − 1) = 7d − 5,
  preperiod g + f + 2 = d + 2, period g + f = d. The data agree only on the period. [own argument,
  unreviewed] (arithmetic)

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| Conjecture 4 as stated (modulus 8d − 1) | [preprint: vBB26 v2, Conj. 4]; **false for 6 ≤ d ≤ 400 and d = 4** [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]]; false for every d ≥ 6 [own argument, reviewed 2026-11-29] (Corollary); not new: shown earlier for d = 4 and every d ≥ 6 in R1 (with Lean, 2026-11-26) and for d ≥ 6 in R2 (2026-11-27), produced with AI, unrefereed (Re-check 2026-12-01) | Statement, N2, Proof of Conjecture 4′ |
| Lemma 7 (finite certificate of ultimate periodicity) | [preprint: vBB26, Lemma 7] (proof read, not re-checked line by line) | L3 |
| Implementation reproduces all 84 rows of Table 1 and Examples 18, 21, 22, 25 | [numerical, exact] | N1 |
| d = 3, 4, 5: (k, p, m) = (5, 1, 5), (7, 3, 27), (13, 10, 104) | [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] | N2 |
| 6 ≤ d ≤ 400: (k, p, m) = (d + 3, d, 8d − 3), minimal preperiod of C is K = 4d − 1, and the explicit description of Conjecture 4′ | [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] | N3 |
| Conjecture 4′ for all d ≥ 6 (S = Σ) | [Lean] `SumfreePeriodic.greedySet_eq_sig` (`halfline_lt/Proofs/SumfreePeriodic.lean`, #182); independent proof, not new: R1 (2026-11-26), R2 (2026-11-27), produced with AI, unrefereed | Proof of Conjecture 4′ |
| (k, p, m) = (d + 3, d, 8d − 3) for all d ≥ 6 (Corollary) | [own argument, reviewed 2026-11-29]; not in our Lean; independent proof, not new: R1 states a Lean proof (`all_d_ge_6_minimal`, not built by us), R2 a written proof, produced with AI, unrefereed | Proof of Conjecture 4′ |
| No proof or disproof of Conjecture 4 found in the works searched (2026-11-29) | literature search, scope as recorded; **superseded 2026-12-01**: earlier proofs R1, R2 on GitHub (2026-11-26, 2026-11-27), produced with AI, unrefereed; ours is independent, not new | Search scope; Re-check 2026-12-01 |
| No neighbouring family ((1,d,2d+1), (1,d−1,2d), (1,d,2d), (1,d−2,2d−2), (2,d−1,2d−1), (1,d,2d−1)) has modulus 8d − 1 for 6 ≤ d ≤ 9 | [numerical, exact] | N4 |

## Literature (2026-11-29)

All quotes are from the v2 PDF text (pdftotext), checked by eye against the extraction; symbols
lost in extraction (≥, ∈, ∪) restored by context.

**L1. Conjecture 4 and its context ([vBB26] v2, §1).** "In an initial version of this paper we
erroneously included the family f = 1, g = d − 1, h = 2d − 1 for d ≥ 3 in Theorem 3, although this
is not covered by Theorem 20. In fact, this family behaves slightly differently, and although our
proof methods apply here and we are convinced the following result is correct, we have not
written down a full proof and so it is correct to state this case as a conjecture. It is just one
example of various other parameter families for which computations of small values readily
provide conjectural period and preperiod lengths." Then Conjecture 4 (Statement).

**L2. Theorem 3 ([vBB26] v2).** "For every d ≥ 1, every f ≥ 1 and every g ≥ max(f + 1, d) the
3-sumfree sequence Sf,g,g+d is ultimately periodic." (v1: "g ≥ max(f + 1, d − 1)".) Proved via
Theorems 20, 24 and Example 22. Also Conjecture 5 (folklore): "Every 3-sumfree sequence Sf,g,h is
ultimately periodic." Theorem 6: among f ≤ 25, d ≤ 25 "there are at most 12 exceptions"; Table 1
lists "all cases with d ≤ 10 for which neither Theorem 3 nor Conjecture 4 does apply"; Remark 26
(Shimizu) settles 7 of the 12.

**L3. Lemma 7 ([vBB26] §3).** "Let t ≥ 1. Suppose that the characteristic sequence C
corresponding to a t-sumfree sequence S contains Q consecutive, identical, non-null blocks of
length M ≥ 1 from position K + 1 on, such that (Q − t(t+1)/2) M ≥ (t − 1)K. Then C is ultimately
periodic, with a period E of length m, a divisor of M. Hence S, when taken modulo m is also
ultimately periodic, with period length p equal to the number of 1s in E, with preperiod length
k, where k is at most the number of 1s among the first K entries of C." For t = 3 the condition
is (Q − 6) M ≥ 2K. Corollary 8 (K ≤ M, Q = 8: nine blocks). The proof (shift the largest summand
by M; uses strictness) was read; not re-checked line by line.

**L4. Theorem 19 ([vBB26] v2, §6; the model for the attack).** "Let d ≥ 2. For every g ≥ d + 1
the greedy 3-sumfree sequence S1,g,g+d is characterized as follows: z ∈ S1,g,g+d ⟺ z ∈ {1, g,
2g + d − 1, 2g + d} or z ≥ g + d and z ∈ {g + d − 2, g + d − 1, . . . , 2g + d − 2} mod 5g + 2d. In
particular, for d ≥ 2 and every g ≥ d + 1 after the first g + 3 entries (in a preperiod) the
sequence S1,g,g+d modulo 5g + 2d is periodic with period g + 1."
Proof outline (paraphrase, with verbatim pieces): blocks B_j = {1 + (j − 1)m, …, jm}. (The proof
says "put m = 5g + 2", evidently a misprint for 5g + 2d.) It shows "S ∩ B1 = {1} ∪ {g} ∪
{g + d, . . . , 2g + d}", and "by induction that for j ≥ 1: S ∩ Bj+1 = {g + d − 2 + j · m, . . . ,
2g + d − 2 + j · m}". (a) B1 and B2 by explicit 3-sum lists covering every gap. (b) Exclusion
in B_{j+1}: the gaps are covered by the same triples with one summand shifted by (j − 1)m (using
d ≤ g − 1 so the summands stay distinct). (c) Survival: if z in the surviving interval of
B_{j+1} were a 3-sum a + b + c, subtract m from one summand w to get z − m as a 3-sum,
contradicting z − m ∈ S ∩ B_j. This fails only when w ∈ B1, w − m is another summand, or
w − m ∉ S; that leaves five cases "(i) a, b, c ∈ S ∩ B1; (ii) a, b ∈ S ∩ B1 and c ∈ {6g + 3d − 2,
6g + 3d − 1}; (iii) a, b ∈ S ∩ B1 and c = a + m or c = b + m; (iv) a ∈ S ∩ B1 and b = a + m and
c = a + 2m; (v) a ∈ {6g + 3d − 2, 6g + 3d − 1} and b = a + m and c = a + 2m". (i), (ii) give sums
in gaps; (iii)–(iv) are re-written by moving 1 between two summands ("S ∩ Bi contains g + 1 ≥ 4
> 2 integers"); (v) gives two explicit sums that land in a gap (between B7 and B8).

**L5. Other families ([vBB26] v2, §6).** Theorem 17 (S_{1,g,g+1}, g ≥ 2): "z ∈ S1,g,g+1 ⟺ z ∈ {1,
2g + 1, 6g + 1} or z ∈ {g, g + 1, . . . , 2g} ∪ {6g + 2, 6g + 3, . . . , 7g + 1} mod 10g + 3", same
block method with two surviving segments per block; "An independent proof by Orion Shtrezi was
published before in [16]" (arXiv:2606.17447). Theorem 20: "Let d ≥ 2, and if d = 2 assume
(f, g) = (1, 2). Then for every f ≥ 1 and every g ≥ f + 1 such that f + g ≥ d + 1 the greedy
3-sumfree sequence Sf,g,g+d is ultimately periodic modulo 5g + 2d + 3(f − 1), with preperiod
length g + f + 2 and period length g + f." (proof sketched, "We leave the further details … to the
reader"). Theorem 24: "For every f ≥ 1 and every g ≥ f + 1 the greedy 3-sumfree sequence Sf,g,g+1
is ultimately periodic modulo 10g + 6f − 3, with preperiod length g + f + 3 and period length
2g + 2f − 1" (proof left to the reader). Companion paper on t = 2: arXiv:2609.18522.

### Search scope (2026-11-29)

arXiv abs page of 2609.16843 (versions v1, v2; no v3); v1 and v2 PDFs in full; arXiv API
searches `abs:sumfree`, `abs:"sumfree sequence"`, `abs:"sum-free sequences"`,
`abs:"sum-free" AND abs:greedy`, `all:"van Berkel"` (sorted by date; latest relevant hit is
2609.18522, 16 Sep 2026; nothing after 2026-11-11 on t-sumfree sequences); two web searches
(van Berkel Bosma 3-sumfree; "3-sumfree"/"t-sumfree" conjecture S_{1,d−1,2d−1}) found only
the paper, Shtrezi arXiv:2606.17447 (S_{1,g,g+1}) and Bosma et al. (J. Integer Seq. 28, Walnut);
google-deepmind/formal-conjectures `FormalConjectures/Arxiv` listing (no 2609.16843 entry);
fifth-postulate/subsumfree commit list (last commit 2026-01-15).
Not accessed: Semantic Scholar (HTTP 429 twice), Google Scholar, MathOverflow, Shimizu [15].

**Verdict (2026-11-29, superseded 2026-12-01).** No proof or disproof of Conjecture 4 found in the
works searched. The literal statement fails numerically (N2, N3); the corrected Conjecture 4′ is open
as far as found. This scope did not include a GitHub code search (`gh search code "2609.16843"`),
which finds the two earlier proofs below.

### Re-check 2026-12-01: GitHub (correction, issue #251)

The novelty watch (2026-11-30) found two earlier public proofs on GitHub of the page's main result.
**Scope added:** GitHub code search for `2609.16843`, run by the novelty watch on 2026-11-30 (#251), not re-run by us; the two items
below were re-read on 2026-12-01 from raw.githubusercontent.com, with commit dates from the GitHub
commits API (dates are UTC, set by the committer). Only READMEs, the R2 file and the R1 Lean theorem
statements were read (plus a `sorry` grep of R1's `lean/SumfreeConj4.lean`: none); no proof was
checked and nothing was built. Repository contents were treated as data.

- **R1. rpinho/math-certificates, `conjectures/2609-16843-conj4/`**
  (https://github.com/rpinho/math-certificates/tree/main/conjectures/2609-16843-conj4). Commits
  7c0bd7a5 (2026-11-26T03:23:58Z, "Conjecture disproof: van Berkel & Bosma (arXiv:2609.16843v2)
  Conjecture 4 + full d>=3 theorem") and 041de308 (2026-11-26T17:10:00Z, "Lean 4 upgrades:
  standalone zero-Mathlib proofs ..."). README title "Disproof and Complete Resolution of van Berkel
  and Bosma (arXiv:2609.16843v2) Conjecture 4"; verbatim: "Conjecture 4 is false as stated at
  **$d = 4$** (where both the minimal period and the modulus fail) and for **every $d \ge 6$**
  (where the true minimal modulus is $8d - 3$, not $8d - 1$)." Table: minimal (k, p, m) = (5, 1, 5),
  (7, 3, 27), (13, 10, 104) for d = 3, 4, 5, and `(d + 3, d, 8d - 3)` for every d ≥ 6, with preperiod
  `1, d - 1, [2d - 1, 3d - 2], 4d - 1` and block `[10d - 5, 11d - 6]` (mod `8d - 3`): the same set
  as our Theorem. Lean (core Lean 4, no Mathlib): `theorem all_d_ge_6_minimal (d : Nat) (hd : d ≥ 6) :
  IsMinimalPeriodicity (seq d) (d + 3) d (8 * d - 3)`, `all_d_ge_6_refutes_conj4`, `d3_minimal`,
  `d4_minimal`, `d5_minimal`; README: "zero `sorry`, zero `axiom`, zero `native_decide`". README:
  "This is AI work. No human has checked it." **Verdict:** an earlier proof of our Theorem and
  Corollary and of SP3, with a Lean proof of the (k, p, m) values that our Lean leaves out (not
  built by us). Unrefereed.
- **R2. raghavs1729/Research-Math,
  `2026-11-number-theory-q-series/07-other/conj-sweep/R06-3-sumfree.md`**
  (https://github.com/raghavs1729/Research-Math/blob/main/2026-11-number-theory-q-series/07-other/conj-sweep/R06-3-sumfree.md),
  commit 15c61989 (2026-11-27T06:51:48Z). Title "R06. The 3-sumfree sequence `S_{1,d−1,2d−1}`:
  printed conjecture false (modulus; `d = 4`); corrected statement PROVED". Verbatim: "For every
  `d ≥ 6`, with `m := 8d − 3`, S_{1,d−1,2d−1} = {1, d−1} ∪ [2d−1, 3d−2] ∪ {4d−1} ∪ ⋃_{j≥0}
  [10d−5+jm, 11d−6+jm]." (our Σ), with minimality of the preperiod and period, and a Theorem 2 for
  general f (`S_{f,d−f,2d−f}`, `d ≥ max(6, 2f+1)`, modulus `8d−2f−1`), which we do not cover. d = 4
  by simulation. No Lean proof of the theorem; a native_decide check of the d = 4, 6 sequences up to
  200 in `lean/ConjSweep.lean` (`r06_d4`, `r06_d6`, core Lean; verified 2026-12-01 by curl). The repository README: "carried out with AI (Anthropic's Claude models)".
  **Verdict:** an earlier written proof of our Theorem and Corollary. Unrefereed.
- For information only: tangle-network/agent-eval (commit d85d8773, 2026-11-30, as reported in #251)
  gives the 8d − 3 modulus as a computation for 26 ≤ d ≤ 1000. It postdates our page (2026-11-29).
  Not re-read.

**Verdict (2026-12-01).** The result is not new. Our Theorem (S = Σ, [Lean]) and Corollary
([own argument, reviewed 2026-11-29]) are an independent proof of results posted earlier in R1 and
R2, both produced with AI and unrefereed. Same failure mode as the A402341 miss (central-2adic, #246).

## Numerics (2026-11-29, Python, not Lean; `search/sumfree-periodic/`)

Generator `sumfree.py`: big-integer bitsets S1, S2, S3 of elements, sums of 2 and of 3 distinct
elements; adding x (larger than all earlier) does S3 |= S2≪x, S2 |= S1≪x. The guessed (m, K)
is certified by Lemma 7 (t = 3): C is recomputed up to K + Qm with Q = 6 + ⌈2K/m⌉, the Q blocks
are checked identical and non-null, m is checked minimal (no proper divisor period of the block)
and K minimal (C_K ≠ C_{K+m}). `naive_check.py` is an independent itertools triple test.

**N1. Sanity check** (`table1_check.py`): all 84 rows (k, p, m) of Table 1 reproduced, 0
mismatches; S_{1,2,3} = (1, 2, 3, 4, 5, 13, 14, 15, 25, …), (6, 5, 23), residues 2, 3, 4, 14, 15
mod 23 (Example 18); (1,2,4): (13, 2, 13) (Example 22); (3,7,13): (12, 10, 53) (Example 21,
Thm 20); (4,7,8): (14, 21, 91) (Example 25, Thm 24). [numerical, exact]

**N2. Small d** (`family.py`, output `family_out.txt`). [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]]

| d | (k, p, m) found | Conj. 4 says | preperiod entries | one period |
|---|---|---|---|---|
| 3 | (5, 1, 5) | exception | 1, 2, 5, 6, 7 | 11 |
| 4 | (7, 3, 27) | (7, 4, 31) | 1, 3, 7, 8, 9, 10, 15 | 29, 35, 36 |
| 5 | (13, 10, 104) | exception | 1, 4, 9–13, 19, 37, 45, 46, 72, 79 | 80, 81, 114–116, 123, 149, 150, 158, 176 |
| 6 | (9, 6, 45) | (9, 6, 47) | 1, 5, 11–16, 23 | 55–60 |
| 7 | (10, 7, 53) | (10, 7, 55) | 1, 6, 13–19, 27 | 65–71 |
| d ≥ 6 | (d + 3, d, 8d − 3) | (d + 3, d, 8d − 1) | 1, d − 1, 2d − 1…3d − 2, 4d − 1 | 10d − 5 … 11d − 6 |

The naive generator agrees (d = 4, 6, 7, 10: s_{n+d} − s_n = 8d − 3 for n > d + 3, d ≥ 6).

**N3. Explicit pattern** (`pattern_check.py 400`): for every 6 ≤ d ≤ 400, C is Lemma-7-certified
periodic with minimal m = 8d − 3, minimal K = 4d − 1, (k, p) = (d + 3, d), and C agrees on
[1, K + m] with the description in Conjecture 4′ (hence everywhere). Equivalently
D = (d − 2, d, 1^{d−1}, d + 1, 6d − 4, then period (1^{d−1}, 7d − 2)); residues in one period:
{2d − 2, …, 3d − 3} mod 8d − 3. [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]]

**N4. Neighbouring families** (d = 6..9, (k, p, m)): (1,d,2d+1) → (d+4, d+1, 8d+5);
(1,d,2d) → (d+3, d+1, 7d); (1,d,2d−1) and (2,d−1,2d−1) → (d+3, d+1, 7d−2); (1,d−1,2d) and
(1,d−2,2d−2) irregular. None gives 8d − 1. [numerical, exact]

## Next target (attack unit)

*Done 2026-11-29: see "Proof of Conjecture 4′" (a simpler route than planned: a residue bound
for survival, one summand in I_j for exclusion). Next: /review of that section, then Lean.*

**Block-induction claim (Conjecture 4′), modelled on Theorem 19.** Let d ≥ 6, S = S_{1,d−1,2d−1},
m = 8d − 3, B_j = [1 + (j − 1)m, jm]. Prove
- (B1) S ∩ B1 = {1, d − 1} ∪ [2d − 1, 3d − 2] ∪ {4d − 1};
- (B2) S ∩ B2 = [10d − 5, 11d − 6];
- (Bj) for j ≥ 2, S ∩ B_{j+1} = [2d − 2 + jm, 3d − 3 + jm],
by (a) explicit 3-sum covers of the gaps [3d − 1, 4d − 2], [4d, 8d − 3], [8d − 2, 10d − 6],
[11d − 5, 16d − 6] (the least 3-sum is 1 + (d − 1) + (2d − 1) = 3d − 1; the gaps below 2d − 1 are
just skipped by the initial values), shifted by (j − 1)m for later blocks; (b) the survival argument of L4(c),
with the exceptional configurations re-derived for this block shape (the surviving interval has
d ≥ 6 elements; the second block's first element 10d − 5 has 10d − 5 − m = 2d − 2 ∉ S, so
summands 10d − 5, and 4d − 1 / 3d − 2 / 1 / d − 1 from B1 are the special cases). Then
(k, p, m) = (d + 3, d, 8d − 3) follows. Small d (3 ≤ d ≤ 400) is already settled by N2/N3; a
uniform proof for d ≥ d₀ with a finite Lemma 7 check below d₀ also suffices. A Lean route: state
the description as a decidable predicate and prove the block step for general d.
Also: report the misprint (8d − 1 → 8d − 3, d = 4 exceptional) to the owner.

## Proof of Conjecture 4′ (attack, 2026-11-29, issue #174)

All steps [own argument, reviewed 2026-11-29] unless labelled otherwise. Fix d ≥ 6, m = 8d − 3, and put
J = [2d − 2, 3d − 3] (d integers), I0 = [2d − 1, 3d − 2], I_j = jm + J (j ≥ 1),
A = {1, d − 1} ∪ I0 ∪ {4d − 1}, T = ⋃_{j≥1} I_j, Σ = A ∪ T. Σ is exactly the set described in
Conjecture 4′: in [1, m] the residue condition with z ≥ 2d − 1 gives [2d − 1, 3d − 3], to which
1, d − 1, 3d − 2, 4d − 1 are added; above m it gives T. "3-sum" means a sum of three *distinct*
elements (the quoted definition, Setting); write 3^∧X for the set of 3-sums of X. The plan in
"Next target" (block induction with Theorem 19's shift reduction) turned out to be unnecessary:
survival follows from a residue bound, and exclusion from one summand in I_j, uniformly in j.

**P0 (reduction to a static property).** S = S_{1,d−1,2d−1} is the unique set with
S ∩ [1, 2d − 1] = {1, d − 1, 2d − 1} and, for every z ≥ 2d, z ∈ S ⟺ z ∉ 3^∧(S ∩ [1, z − 1]).
Proof: S is infinite (3^∧ of a finite set is finite). For z ≥ 2d let s_{n−1} be the largest
element below z (it exists: s3 = 2d − 1 < z); then s1, …, s_{n−1} is S ∩ [1, z − 1] and s_n ≥ z,
and by the definition s_n = z iff z is not a 3-sum of s1, …, s_{n−1}. Uniqueness: strong
induction on z. Since all elements are positive, a 3-sum equal to z uses only elements < z, so it
suffices to show
  (Σ0) Σ ∩ [1, 2d − 1] = {1, d − 1, 2d − 1}, and for z ≥ 2d: z ∈ Σ ⟺ z ∉ 3^∧Σ;
then Σ satisfies the characterization in P0, so S = Σ. First part of (Σ0): the only elements of
Σ below 2d are 1, d − 1 and 2d − 1 = min I0 (T starts at m + 2d − 2 > 2d).

**P1 (residues).** Write each x ∈ Σ as x = qm + ρ(x) with ρ(x) = x for x ∈ A (q = 0; A ⊂
[1, 4d − 1] ⊂ [1, m]) and ρ(x) ∈ J for x ∈ T. So ρ(x) ∈ {1, d − 1, 4d − 1} ∪ [2d − 2, 3d − 2],
and each of the values 1, d − 1, 3d − 2, 4d − 1 is ρ of exactly one element of Σ (itself), because
none of them lies in J (d − 1 < 2d − 2 for d ≥ 2; 3d − 2, 4d − 1 > 3d − 3).

**P2 (survival: no 3-sum lies in T or in [2d, 3d − 3]).** Let z = a + b + c with a, b, c ∈ Σ
distinct, and s = ρ(a) + ρ(b) + ρ(c), so z ≡ s (mod m). Then 3d − 2 ≤ s ≤ 10d − 6:
- lower: at most two of the ρ's are in {1, d − 1} (each value is used at most once, P1), and
  every other ρ is ≥ 2d − 2, so s ≥ 1 + (d − 1) + (2d − 2) = 3d − 2;
- upper: at most one ρ equals 4d − 1 and at most one equals 3d − 2 (P1); all others are
  ≤ 3d − 3. So s ≤ (4d − 1) + (3d − 2) + (3d − 3) = 10d − 6.
The integers ≡ J (mod m) in [3, 12d − 3] are J ∪ (J + m) = [2d − 2, 3d − 3] ∪ [10d − 5, 11d − 6]
(J + 2m starts at 18d − 8), and [3d − 2, 10d − 6] meets neither. Hence no 3-sum of Σ is ≡ J
(mod m). Every element of T, and every z ∈ [2d, 3d − 3] ⊂ J, is ≡ J (mod m), so none is in 3^∧Σ.

**P3 (survival of 3d − 2 and 4d − 1).** The least 3-sum is 1 + (d − 1) + (2d − 1) = 3d − 1 > 3d − 2.
A 3-sum ≤ 4d − 1 cannot use 4d − 1, nor two elements of I0 (1 + (2d − 1) + 2d = 4d), so it is
1 + (d − 1) + x with x ∈ I0, which lies in [3d − 1, 4d − 2]. So 3d − 2, 4d − 1 ∉ 3^∧Σ.
P2 and P3 give: z ∈ Σ, z ≥ 2d ⟹ z ∉ 3^∧Σ (as Σ ∩ [2d, ∞) = [2d, 3d − 2] ∪ {4d − 1} ∪ T).

**P4 (the gaps).** [2d, ∞) \ Σ = [3d − 1, 4d − 2] ∪ [4d, 10d − 6] ∪ ⋃_{j≥1} [jm + 3d − 2, jm + 10d − 6]
(the gap after I_j ends at min I_{j+1} − 1 = (j + 1)m + 2d − 3 = jm + 10d − 6; the gap after
4d − 1 ends at min I_1 − 1 = 10d − 6).

**P5 (exclusion in the first block; uses d ≥ 6).** With x, y, w distinct elements of I0
(|I0| = d ≥ 3; the sums of k distinct elements of an interval form an interval):
- 1 + (d − 1) + x covers [3d − 1, 4d − 2];
- 1 + x + y covers [4d, 6d − 4]; (d − 1) + x + y covers [5d − 2, 7d − 6];
- x + y + w covers [6d, 9d − 9]; x + y + (4d − 1) covers [8d − 2, 10d − 6].
These overlap or abut: 5d − 2 ≤ 6d − 3; 6d ≤ 7d − 5 (d ≥ 5); 8d − 2 ≤ 9d − 8 (d ≥ 6). So
[3d − 1, 4d − 2] ∪ [4d, 10d − 6] ⊂ 3^∧Σ. This is the only place d ≥ 6 is used. (For d = 5 these
families miss 37 = 9d − 8, consistent with d = 5 being exceptional, N2.)

**P6 (pair sums of A).** The sums of two distinct elements of A are d (1 + (d − 1)),
[2d, 3d − 1] (1 + x), [3d − 2, 4d − 3] ((d − 1) + x), [4d − 1, 6d − 5] (x + y, x ≠ y in I0), 4d,
5d − 2, and [6d − 2, 7d − 3] (x + (4d − 1)), with x, y ∈ I0. So the pair-sum set P satisfies
P ∩ [2d, 7d − 3] = [2d, 7d − 3] \ {4d − 2, 6d − 4, 6d − 3}, and d ∈ P.

**P7 (exclusion in every later block, j ≥ 1).** Let z = jm + r with r ∈ [3d − 2, 10d − 6]. If
a + b ∈ W_r := r − J = [r − 3d + 3, r − 2d + 2] for distinct a, b ∈ A, then c := z − a − b ∈
jm + J = I_j ⊂ Σ and c > m > a, b, so z = a + b + c ∈ 3^∧Σ. W_r has d ≥ 6 consecutive integers.
- r ∈ [3d − 2, 4d − 3]: d ∈ W_r (⟺ 3d − 2 ≤ r ≤ 4d − 3), so z = 1 + (d − 1) + (jm + r − d).
- r ∈ [4d − 2, 10d − 6]: max W_r = r − 2d + 2 ≥ 2d and min W_r = r − 3d + 3 ≤ 7d − 3, so
  W_r ∩ [2d, 7d − 3] is a non-empty interval. If it avoided P it would lie in
  {4d − 2, 6d − 4, 6d − 3} (P6) and so have at most 2 < d elements; then W_r sticks out of
  [2d, 7d − 3] on one side (it cannot on both: 5d − 2 > d), so the intersection contains the
  endpoint 2d or 7d − 3, both of which are in P. Contradiction; so W_r ∩ P ≠ ∅.
With P4 and P5: z ∉ Σ, z ≥ 2d ⟹ z ∈ 3^∧Σ.

**Theorem (Conjecture 4′).** For every d ≥ 6, S_{1,d−1,2d−1} = Σ. Equivalently, with
B_j = [1 + (j − 1)m, jm]: S ∩ B1 = {1, d − 1} ∪ [2d − 1, 3d − 2] ∪ {4d − 1}, S ∩ B2 =
[10d − 5, 11d − 6], and S ∩ B_{j+1} = [2d − 2 + jm, 3d − 3 + jm] for all j ≥ 1 (j = 1 is B2).
Proof: P2, P3, P5, P7 give (Σ0); apply P0. [own argument, reviewed 2026-11-29]
[Lean] `SumfreePeriodic.greedySet_eq_sig` for S = Σ (P0: `greedySet_eq`; P1–P3:
`not_isSum3_of_mem`; P4–P7: `isSum3_of_not_mem`); the block-by-block restatement is not in Lean.

**Corollary ((k, p, m)).** For d ≥ 6, C is ultimately periodic with minimal preperiod K = 4d − 1
and minimal period length 8d − 3, so (k, p, m) = (d + 3, d, 8d − 3); hence Conjecture 4 as stated
(modulus 8d − 1) is false for every d ≥ 6. Proof: for z ≥ 4d, z ∈ S ⟺ z mod m ∈ J (z ∈ [4d, m − 1]
has residue z ∉ J, m has residue 0 ∉ J, and T is exactly the set of z > m with residue in J), so C_z = C_{z+m} for
z ≥ 4d, while C_{4d−1} = 1 ≠ 0 = C_{4d−1+m} (residue 4d − 1 ∉ J); so K = 4d − 1 is minimal. In the
tail, the positions z with C_z = 1 and C_{z−1} = 0 are exactly jm + 2d − 2 (j ≥ 1), spaced m
apart; a period must map this set into itself, so every period is a multiple of m, and 8d − 3
does not divide 8d − 1. The period contains |J| = d ones; the preperiod [1, 4d − 1] contains the
d + 3 ones 1, d − 1, I0, 4d − 1. [own argument, reviewed 2026-11-29]

**Audit.** d ≥ 6 is used only in P5 (8d − 2 ≤ 9d − 8; it also gives 6d ≤ 7d − 5 and |I0| ≥ 3);
P7 needs d ≥ 3 (window of length > 2), P1 needs d ≥ 2, and P0 needs d ≥ 3 (so that
1 < d − 1 < 2d − 1). Distinctness of summands: P5 uses
distinct elements of I0 together with 1, d − 1, 4d − 1, which are not in I0 for d ≥ 3; in P7,
c > m > a, b. P2 does not assume the summands lie in different blocks (ρ's may repeat inside J,
and the bounds allow this). B2 is the case j = 1 of P7, so the only base case is B1 (P3, P5). The
definition is used exactly as quoted (strict: three different previous elements, no repeats).

**Numerical sanity check** (2026-11-29, Python; `python -I search/sumfree-periodic/conj4prime_check.py`, prints `bad 0`): for 6 ≤ d ≤ 60 the
greedy sequence equals Σ on [1, 12m]; every gap z = jm + r (1 ≤ j ≤ 10) has a P7 cover, checked as
an identity with distinct members of Σ; P ∩ [2d, 7d − 3] misses exactly {4d − 2, 6d − 4, 6d − 3};
brute force finds no 3-sum of Σ equal to an element of Σ in [2d, 4m]. [numerical, exact]
(evidence only; the proof does not depend on it.)

## Review

/review 2026-11-29 (one fresh reviewer; it saw the notes, the ledger diff and the scripts, not the
derivation). The main claim held up: the generator matches the quoted definition, the reviewer's
own naive generator (d = 6, 7, 11, 20, up to about 96d) agrees with Conjecture 4′, and the tail is
not (8d − 1)-periodic. Findings and responses:
1. Theorem 20's preperiod g + f + 2 is d + 2, not d + 1. Fixed (Setting).
2. The Lemma 7 label differed between LEDGER and these notes. Fixed: one label everywhere,
   "[numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]]".
3. LEDGER said "as stated is false" without qualification. Fixed: "fails numerically (Lemma 7
   certificate)".
4. PROBLEMS.md cited v1 and "mod 8d−1" in the first target. Fixed (v2 cited, 8d − 3).
5. `python -I` could not import `sumfree`. Fixed: the scripts add their own directory to the path.
6. "[numerical, exact]" is not in the skill's label list. Rebutted: the project already uses this
   variant for exhaustive exact computations (LEDGER, min-modulus MM2, MM4), meaning error 0.

The review above covered the setup and numerics only, not the proof below.

/review 2026-11-29 of "Proof of Conjecture 4′" (two fresh reviewers, mathematics and claims; they
saw the proof section, the Setting and Statement, and LEDGER, not the derivation). Mathematics:
P0–P7, the Theorem and the Corollary checked step by step, no blocking error. Findings and
responses:
1. Corollary: "z ∈ [4d, m] has residue z" is wrong at z = m (residue 0). Fixed: [4d, m − 1], and
   m has residue 0 ∉ J.
2. Audit omitted that P0 needs d ≥ 3. Fixed.
3. Claims-ledger row for Conjecture 4 lacked the "false for every d ≥ 6" claim that LEDGER SP1
   carries. Fixed.
4. "Proved" was used while the argument was unreviewed. Fixed by this review: labels are now
   [own argument, reviewed 2026-11-29].
5. Statement heading said "false" on numerics alone. Fixed: "fails numerically …, and by the
   Corollary false for every d ≥ 6".
6. The d = 3, 4, 5 values sat under the Conjecture 4′ label. Fixed: own paragraph and label (N2).
7. LEDGER SP4 described block induction, not the proof written. Fixed (LEDGER).
8. The previous Review entry could read as covering the proof. Fixed: note added above.
9. Sanity-check script was outside the repo. Fixed: `search/sumfree-periodic/conj4prime_check.py`.

**2026-11-29, README (`search/sumfree-periodic/README.md`, #187).** One fresh claims reviewer
(the README adds no argument, so no mathematics reviewer). It checked labels, quotes, numbers and
command outputs against these notes and the scripts; 3 wording findings, none blocking, all fixed:
1. "Checked step by step by two reviewers" overstated the review: only the mathematics reviewer
   checked step by step. Fixed: the README says which reviewer did what.
2. "False since every period is a multiple of 8d − 3" omitted that 8d − 3 ∤ 8d − 1. Fixed.
3. The Lemma 7 summary dropped "consecutive, from position K + 1" and used K undefined. Fixed.

**2026-11-29, proof page (`docs/sumfree-periodic/index.html` and its `docs/index.html` entry).**
/review with two fresh reviewers (mathematics; claims and Lean). They saw the page, the Literature
section of these notes and `SumfreePeriodic.lean`, not the Statement, Setting, proof or Log. The
mathematics reviewer checked steps 1–8, Corollary 2 and the Lean definitions, and ran its own greedy
generator (S = Σ on [1, 12m] for 6 ≤ d ≤ 29; d = 3..7 values as in the table). No mathematical
error, nothing blocking. Findings (M = mathematics, C = claims) and responses:
1. (M1, C3) Abstract "Nothing is open for d ≥ 6" contradicted "What remains open" (Lean for
   Corollary 2). Fixed: "Nothing mathematical is open …, though Corollary 2 is not yet checked in Lean".
2. (M2, C1) The §1 periodicity convention was paraphrased without a quote, and "k entries plus
   b_i + jm" alone does not fix k (for this sequence 4 leftover entries suffice, via
   b_d = m + 2d − 2). Fixed: the verbatim §1 quote (already in Setting above) is on the page with a
   Preprint label, plus a sentence saying k and p are counted on C with minimal preperiod and period,
   as the paper states, and that the disproof depends only on the modulus. The reviewers' concern
   that the quote was unverifiable came from the excerpt they were given; the quote is in Setting.
3. (C2) Index entry attached "checked in Lean" to the Corollary 2 values. Fixed: "described exactly
   (checked in Lean); from this, by our own argument, it is periodic modulo 8d − 3 …".
4. (C4) Corollary 2 concluded the minimal preperiod from the single shift m. Fixed: states
   C_{4d−1+km} = 0 for all k ≥ 1 and concludes after the every-period-is-a-multiple-of-m step.
5. (C5) Step 1's Lean label omitted `greedySet_eq`'s hypotheses f, g ≤ h and unboundedness.
   Fixed (and says unboundedness of Σ is discharged in `greedySet_eq_sig`).
6. (C6) The equivalence of the two forms and the block form had no evidence label. Fixed: Own
   argument label. The §1 definition now carries a Preprint label (item 2).
7. (C7) Novelty "arXiv, the web" was broader than the recorded scope. Fixed: five arXiv searches,
   two web searches, v1 and v2; not-accessed sources listed.
8. (C8) "The misprint (…, and d = 4 as a further exception)" called d = 4 a misprint. Fixed:
   "The likely misprint (8d − 1 for 8d − 3) and the further exception d = 4 …".
9. (C, unnumbered) The verbatim Conjecture 4 was not in the Literature excerpt. Rebutted: the
   verbatim quote is in Statement above (from the v2 PDF); the page quote matches it.
Corollary 2's proof step changed, so one more reviewer checked the changed sections only. It found
the logic complete and three wording points, all fixed: the 8d − 3 ∤ 8d − 1 remark moved to its own
closing sentence; C is said to be indexed from z = 1 (so the preperiod is 4d − 1, not 4d);
Shimizu's work (the paper's [15]) added to the facts-box not-accessed list. Stopped there per the
skill. `check-pages.ps1`: CLEAN. No unresolved blocking issue; the page's Review entry now says it
was reviewed by the /review subagents on 29 Nov 2026.

/review 2026-12-01 (two reviewers) of the #251 correction: no blocking findings; 5 minor, all fixed.
- Page chip "first shown in [RP26]" claimed priority; now "shown earlier in [RP26] (26 November 2026) and [RS26]; also shown here".
- Page meta description "a result first proved elsewhere"; now "An independent proof; the result was posted earlier elsewhere (see Novelty)".
- R2 described as having no Lean; it has `lean/ConjSweep.lean` with native_decide checks `r06_d4`, `r06_d6` (verified by curl); notes, page and LEDGER.md corrected.
- Page said we ran the GitHub code search on 2026-12-01; it was run by the novelty watch on 2026-11-30 (#251) and not re-run by us; page and notes now say so.
- [RS26] called "AI-produced"; its README says "carried out with AI", so now "produced with AI" for RS26 and for sentences covering both (RP26 keeps "AI-produced"). Author names added to the reference entries.

## Log

- **2026-11-29.** Literature + setup stage (issue #24, branch
  `agent/ndesmo/sumfree-periodic-setup`). Read [vBB26] v1 and v2 in full; Conjecture 4 is v2's.
  Openness re-checked (scope above): no proof found. Implemented the generator with a Lemma 7
  certificate, reproduced Table 1 (84 rows) and Examples 18, 21, 22, 25; found that Conjecture 4's
  modulus should be 8d − 3 (true for 6 ≤ d ≤ 400) and that d = 4 is also exceptional; read off the
  explicit residue pattern (Conjecture 4′) and set the block-induction target.
- 2026-11-29: /review (one reviewer), 5 findings fixed and 1 rebutted (Review).
- 2026-11-29: /attack (issue #174): proved Conjecture 4′ for all d ≥ 6, hence (k, p, m) =
  (d + 3, d, 8d − 3) and Conjecture 4 as stated is false for every d ≥ 6 [own argument,
  unreviewed]; numerical sanity check for 6 ≤ d ≤ 60 (Proof of Conjecture 4′).
- 2026-11-29: /review of the proof (two reviewers), 9 wording findings fixed, none blocking;
  labels now [own argument, reviewed 2026-11-29] (Review).
- 2026-11-29: README for `search/sumfree-periodic/` for outside readers (#187); claims review,
  3 wording findings fixed (Review).
- 2026-11-29: Lean (issue #182): the Theorem S = Σ for all d ≥ 6 is [Lean]
  `SumfreePeriodic.greedySet_eq_sig`, with the greedy sequence defined from the quoted definition;
  the Corollary is not formalized.
- 2026-11-29: proof page docs/sumfree-periodic/ written (#183). Novelty re-check before writing
  (arXiv API: `abs:sumfree` sorted by date, and `id_list=2609.16843`): [vBB26] still at v2
  (updated 2026-11-11); the only newer `abs:sumfree` hit (2026-11-01, "Extremal zero-sum
  sequences without elements of maximal order") is unrelated. Verdict unchanged.
- 2026-12-01: correction (issue #251). The novelty watch (2026-11-30) found earlier proofs on GitHub:
  R1 rpinho/math-certificates (2026-11-26, with Lean, including the (k, p, m) values and d = 3, 4, 5)
  and R2 raghavs1729/Research-Math (2026-11-27, written), both produced with AI and unrefereed. The
  2026-11-29 search had not run `gh search code "2609.16843"`. Our result is now described as an
  independent proof, not new, on the page, the site index and LEDGER.md; no claim added and no label
  of our own proofs changed (Literature, Re-check 2026-12-01).
- 2026-12-02: added the three significance fields (Why it matters, Significant result, Stop when) under the Statement (#165). Judgement only; no claim or label changed.
