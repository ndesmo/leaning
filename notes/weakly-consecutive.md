# NOTES: weakly consecutive sequences start or end with 1

Problem P1 of `PROBLEMS.md`, issue #21. Slug `weakly-consecutive`.

Labels: [Lean], [Lean | hyp: …], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref],
[numerical ± err], [conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

Reference: **[GSK24]** T. Garrison, C. Seiler, A. Knowles, "Weakly Consecutive Sequences",
arXiv:2401.09497 v1 (17 Jan 2024, 14 pages, math.CO / math.NT; PDF dated October 2023).
https://arxiv.org/abs/2401.09497. Unrefereed preprint: no journal version found, and the first
author's homepage still lists it as a preprint (2026-11-25).

## Statement

**Target (Conjecture 5.2 of [GSK24]).** Let k ≥ 1 and let σ be a permutation of [k] = {1, …, k}
such that for all i, j ∈ [k] and all integers m, if m ∣ σ(i) and m ∣ (i − j) then m ∣ σ(j). Then
σ(1) = 1 or σ(k) = 1. [conjecture]

### Significance (2026-12-02, #165)

**Why it matters:** to Garrison, Seiler and Knowles, who posed Conjecture 5.2 in [GSK24] and wrote
that they could not prove it from the definition, and to readers of OEIS A395372 (the counts N(k)).
A proof tells them where the value 1 must sit in every WCS. That answer now exists: a proof for
every k, with Lean, was posted on 2026-11-27 (K1, unrefereed, third-party build receipt ACCEPTED;
WC1), before our page. Our proofs of classes of k (WC1a, WC1c) are independent and not new, so
further classes change nothing for these readers.

**Significant result:** for Conjecture 5.2, nothing that remains to us: the full statement is
posted (WC1). What would still count is a proof or disproof of [GSK24] Conjecture 5.1 (every WCS
is generated from 4 seeds by 3 rules), which would describe all WCS rather than one property of
them. Another class of k for Conjecture 5.2 (189, 192, 26533, …) is a special case of a posted
proof and does not count.

**Stop when:** a complete proof of Conjecture 5.2 for every k is available, ours or one posted
elsewhere whose Lean has been built by us or a third party. Then stop all work on classes of k for
5.2 and close #21; Conjecture 5.1 would be a new problem needing its own approval.

## Setting

- σ is a *WCS* ("weakly consecutive sequence") of length k. Only m ∈ [2, k] matter: m = 1 is
  vacuous, and for m > k no value is divisible by m. Negative m reduce to |m|.
- N(k) = number of WCS of length k. OEIS A395372 (Charles R Greathouse IV, 20 Apr 2026),
  "Number of weakly consecutive sequences of length n", cites only [GSK24] and has no comment on
  Conjecture 5.2.
- Reversal R(σ)(i) = σ(k − i + 1) maps WCS to WCS ([GSK24] Rule 3), so the target is symmetric
  under i ↦ k + 1 − i.

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| Conjecture 5.2: every WCS has σ(1) = 1 or σ(k) = 1 | [conjecture] here (not proved by us); a proof for every k with Lean was posted earlier in K1 (2026-11-27), unrefereed, not built by us | Statement; Re-check 2026-12-01 |
| Conjecture 5.1 (4 seeds, 3 rules generate every WCS) verified by computer up to k = 500 | [preprint: GSK24, §5] (authors' claim, not re-run) | Literature |
| Conjecture 5.1 implies Conjecture 5.2 | [preprint: GSK24, §5] (stated: check on the seeds, preserved by the rules) | Literature |
| σ is a WCS iff S_m^σ = T_m^σ for all m ∈ [k] | [preprint: GSK24, Lemma 2.2] | Literature |
| For a WCS, m ∈ [k] and every x ∈ [k] with m ∣ x, σ^{-1}(x) ∈ [(k mod m) + 1, k − (k mod m)] (in particular for x = m) | [preprint: GSK24, Lemma 2.3, read with m ∣ x] + [own argument, unreviewed: the reading and a re-derivation] | Literature, item 4 |
| Division slices D_d(σ) of a WCS are WCS | [preprint: GSK24, Lemma 2.4] + [own argument, unreviewed: the reading m = k] | Literature, item 5 |
| Reversal preserves WCS | [preprint: GSK24, Rule 3]; re-proved from Def. 1.1 [Lean] `WeaklyConsecutiveEnds.reversal` | Literature; Attack ideas, A6.0 (b) |
| Class lemma: for a WCS and m ∈ [k], T_m is the residue class of σ^{-1}(m) mod m inside [k], of size ⌊k/m⌋ (direction WCS ⇒ classes of GSK24 Lemma 2.2) | [Lean] `WeaklyConsecutiveEnds.class_lemma`, `class_of_mem` | Attack ideas, A6.0 (a) |
| Conjecture 5.2 holds for every k ≤ 16: every WCS σ of [k] (Def. 1.1 verbatim, m ∈ ℤ) has σ(1) = 1 or σ(k) = 1 (`conjecture_5_2_le_16`) | [Lean] (`halfline_lt/Proofs/WeaklyConsecutive.lean`; kernel `decide +kernel` on a pruned enumerator proved complete, no `native_decide`) | Log 2026-11-25 (Lean) |
| Conjecture 5.2 holds for every k ≤ 29 (`conjecture_5_2_le_29`: k ≤ 16 from the kernel check, 17 ≤ k ≤ 29 from the structural theorems: prime powers, pq, 2·3², 4r, 8r; k = 30 = 2·3·5 is the first length not covered) | [Lean] (`halfline_lt/Proofs/WeaklyConsecutiveLe29.lean`, #59) | Log 2026-11-29 (Lean, #59) |
| N(k) for k = 1..16 is 1, 2, 2, 4, 4, 4, 4, 4, 8, 16, 16, 4, 4, 2, 2, 8 (`wcs_count_le_16`: `Nat.card {σ // IsWeaklyConsecutive σ} = countTable.getD (k - 1) 0`) | [Lean] (`halfline_lt/Proofs/WeaklyConsecutiveCount.lean`: the enumerator is sound and duplicate-free, `sound_of_mem_level`, `toPerm_wc`, `nodup_level`, `card_eq_length`; kernel `decide +kernel` on its lengths, no `native_decide`) | Log 2026-11-28 (Lean, #58) |
| N(k) for k = 17..23 is 8, 8, 8, 4, 12, 16, 16, and no WCS with 16 < k ≤ 23 violates Conjecture 5.2 | [numerical, exact enumeration, Python, not Lean] | Log 2026-11-25 |
| σ^{-1}(1) is the unique position not in ⋃_{p ≤ k prime} T_p; so Conjecture 5.2 ⇔ for every WCS the prime classes T_p cover {2, …, k − 1} | [own argument, unreviewed] | Attack ideas, A1 |
| T_m ∩ T_n = T_{lcm(m,n)} if lcm(m,n) ≤ k, and = ∅ otherwise | [own argument, unreviewed] | Attack ideas, A2 |
| For every m ∈ (k/2, k] (prime or not), T_m = {σ^{-1}(m)} and σ^{-1}(m) ∈ [k − m + 1, m] | [preprint: GSK24, Lemmas 2.2, 2.3] + [own argument, unreviewed] | Attack ideas, A3 |
| For every m ∈ (k/3, k/2] (prime or not), T_m = {ρ, ρ + m} with ρ ∈ (k − 2m, m], and σ^{-1}(m) ∈ {ρ, ρ + m} | [preprint: GSK24, Lemma 2.2] + [own argument, unreviewed] | Attack ideas, A3 |
| For odd k, every even value sits at an even position, so σ^{-1}(1) is odd | [preprint: GSK24, Lemmas 2.2, 2.3] + [own argument, unreviewed] | Attack ideas, A3 |
| If Conjecture 5.2 holds for all lengths ≤ ⌊k/2⌋, then for every WCS of length k and every d ∈ [2, k], σ^{-1}(d) is the first or the last element of T_d | [preprint: GSK24, Lemma 2.4] + [own argument, unreviewed] | Attack ideas, A4 |
| Window lemma: if m ∈ [2, k] divides σ(i) then k mod m < min(i, k + 1 − i); hence σ(1) ∣ k and σ(k) ∣ k | [Lean] `WeaklyConsecutiveEnds.window`, `first_dvd`, `last_dvd` | Attack ideas, A6.1 |
| gcd(σ(1), σ(k)) = 1 for every WCS; so if 1 < σ^{-1}(1) < k, σ(1) and σ(k) are coprime divisors of k, both ≥ 2 | [Lean] `WeaklyConsecutiveEnds.coprime_ends`, `interior_ends` | Attack ideas, A6.2 |
| Conjecture 5.2 holds when k is a prime power (or k = 1) | [Lean] `WeaklyConsecutiveEnds.conjecture_5_2_prime_pow`; independent proof, not new: proved earlier in Lean in R1 (2026-10-02, same route via first/last terms dividing k and coprime), unrefereed, not built by us; also a special case of K1 | Attack ideas, A6.3; Re-check 2026-12-01 |
| σ is a WCS iff σ(i) = λ(Y + i) for some integer Y (unique mod lcm(1..k)), λ(N) = lcm{m ∈ [k] : m ∣ N}; and iff (a) λ ≤ k on [Y + 1, Y + k] and (b) (Y mod m) + (k mod m) < m for all m ∈ [2, k] | [preprint: GSK24, Lemma 2.2] + [own argument, unreviewed] | Attack ideas, A6.4 |
| For m ∈ [2, k] dividing k + 1, T_m = {m, 2m, …}; hence gcd(σ^{-1}(1), k + 1) = 1 | [preprint: GSK24, Lemma 2.2] + [own argument, unreviewed] (via A6.4) | Attack ideas, A6.4 |
| gcd(σ(i), i − σ^{-1}(1)) = 1 for all i ≠ σ^{-1}(1) | [own argument, unreviewed] | Attack ideas, A6.4 |
| A6.1, A6.2 and the Y-form, k + 1 and unit-class parts of A6.4 hold on every WCS with k ≤ 20; enumerating Y mod lcm(1..k) gives exactly N(k) WCS for k ≤ 13 | [numerical, Python, not Lean] | Log 2026-11-25 (attack) |
| Class sizes + compatibility alone admit an interior 1 (e.g. k = 8, 12); adding disjointness of coprime prime-power classes with product > k excludes it for k ≤ 18, primes only do not (k = 6, 14) | [numerical, Python, not Lean] | Attack ideas, A6.5 |
| Slice lemma: if 1 < σ^{-1}(1) < k, d = σ(1), d′ = σ(k), then σ(k − d + 1) = d·e with e ∣ k/d, e ≥ 2 and gcd(e, d′) ∣ d − 1; mirror: σ(d′) = d′·e′ with e′ ∣ k/d′, e′ ≥ 2, gcd(e′, d) ∣ d′ − 1 | [Lean] `WeaklyConsecutiveSlice.slice`, `slice_mirror` | Attack ideas, A7.1 |
| Conjecture 5.2 holds for k = r·s^b (r, s distinct primes, b ≥ 1) with s ∤ r − 1; in particular for every squarefree k = pq and every k = 2·s^b | [Lean] `WeaklyConsecutiveSlice.conjecture_5_2_r_mul_s_pow` (pq case: `conjecture_5_2_mul_primes`; 2·s^b: instance r = 2, since s ∤ 1) | Attack ideas, A7.2 |
| General form of the slice lemma (σ(1) = d ≥ 2, k/d ≥ 2 ⇒ d ∣ σ(k − d + 1), e ∣ k/d, e ≥ 2, gcd(σ(k − d + 1), σ(k)) ∣ d − 1, and the mirror) holds on every WCS with k ≤ 20 | [numerical, Python, not Lean] (`search/weakly-consecutive/wc_slice_check.py`) | Log 2026-11-26 |
| Conjecture 5.2 holds for k = 4r, r ≥ 5 prime (with k = 12 from Lean: for every k = 4r, r an odd prime) | [Lean] `WeaklyConsecutiveS2R.conjecture_5_2_four_mul` (all odd primes r; via `conjecture_5_2_s_sq_mul_r` with s = 2, and `conjecture_5_2_le_16` for k = 12) | Attack ideas, A7.4 |
| No WCS of length 4r with σ(1) ∈ {2, 4}, σ(4r) = r for r = 3, 5, 7 | [numerical, Python, not Lean] (`search/weakly-consecutive/wc_4r_check.py`) | Attack ideas, A7.4 |
| Conjecture 5.2 holds for k = s²·r (r, s distinct primes, s ∣ r − 1) when r ∤ s² − s + 1, and for k = 63 and k = 2107 (generalizes A7.4: s = 2) | [Lean] `WeaklyConsecutiveS2R.conjecture_5_2_s_sq_mul_r` (i), `conjecture_5_2_63`, `conjecture_5_2_2107` (ii), combined `conjecture_5_2_s_sq_mul_r'` (#96) | Attack ideas, A7.5 |
| For primes s < 60, the pairs with s ∣ r − 1 and r ∣ s² − s + 1 are (2, 3), (3, 7), (7, 43), (13, 157); A7.5's k + 1 step closes 63 and 2107, not 12 or 26533 | [numerical, Python, not Lean] (`search/weakly-consecutive/wc_s2r_check.py`) | Attack ideas, A7.5 |
| Conjecture 5.2 holds for k = s^b·r (r, s distinct primes, b ≥ 1) with r > s^b; not covered by A7.2 or A7.5 (first proof in these notes) for b ≥ 3, s ∣ r − 1 (e.g. 8r, r ≥ 11) | [Lean] `WeaklyConsecutiveSBR.conjecture_5_2_s_pow_mul_r` (#110) | Attack ideas, A7.6 (i) |
| Conjecture 5.2 holds for k = 24, 40, 56; with A7.6 (i), for every k = 8r, r an odd prime | [Lean] `WeaklyConsecutiveSBR.conjecture_5_2_24_40_56`, combined `conjecture_5_2_eight_mul` (#110) | Attack ideas, A7.6 (ii) |
| On every WCS of length s^b·r (listed for 20 such k between 24 and 513) the values s^b and k sit at the two ends of T_{s^b}; no WCS with an interior 1 for k ≤ 100 (search via the A6.4 form; completeness rests on A6.4 [own argument, unreviewed]) | [numerical, Python, not Lean] (`search/weakly-consecutive/wc_sbr_check.py`, `wc_yform_search.py`) | Attack ideas, A7.6 |
| Parity lemma: if T_2 is the set of odd positions and m ∈ [k] is odd, the odd points of T_m number ⌊k/(2m)⌋; so T_m = {m, 2m, …} forces ⌊k/m⌋ even | [own argument, unreviewed] | Attack ideas, A7.7, step 2 |
| Conjecture 5.2 holds for k = 2^b·r, r an odd prime with r ≡ 2 (mod 3), b ≥ 1 (new for b ≥ 4, r < 2^b: 80, 160, 176, 320, 352, …) | [Lean] `WeaklyConsecutive2BR.conjecture_5_2_two_pow_mul_r` (#124) | Attack ideas, A7.7 (i) |
| Conjecture 5.2 holds for k = 48, 112, 208; with A7.6 (i) and A7.7 (i), for every k = 16r, r an odd prime | [Lean] `WeaklyConsecutive2BR.conjecture_5_2_48_112_208`, combined `conjecture_5_2_sixteen_mul` (#124) | Attack ideas, A7.7 (ii), Corollary |
| Class propagation from T_2 = odd positions, T_r = multiples of r, σ(k) = r alone leaves no WCS for every k = 2^b·r, r < 2^b, k ≤ 1100 (29 values, incl. 96, 224, 416); every case of A7.6 steps 1–5 for 16r (r < 16) and 32r (r < 32) dies the same way | [numerical, Python, not Lean] (`search/weakly-consecutive/wc_16r_cert.py`, modes `weak`, `prop`) | Attack ideas, A7.7 |
| Conjecture 5.2 holds for k = 32r, r ∈ {3, 7, 13, 19, 31} (k = 96, 224, 416, 608, 992) | [Lean] `WeaklyConsecutive32R.conjecture_5_2_32r` (#142) | Attack ideas, A7.8 |
| Conjecture 5.2 holds for every k = 32r, r an odd prime (A7.8 with A7.7 (i) for r ≡ 2 (mod 3) and A7.6 (i) for r ≥ 37) | [Lean] `WeaklyConsecutive32R.conjecture_5_2_thirty_two_mul` (#142) | Attack ideas, A7.8, Corollary |
| The hand certificates of A7.8 (candidate lists, hit and count witnesses) are arithmetically correct | [numerical, Python, not Lean] (`search/weakly-consecutive/wc_32r_cert.py`) | Attack ideas, A7.8 |
| Conjecture 5.2 for the remaining k with two distinct prime factors: p^a q^b with a, b ≥ 2, or r·s^b with s ∣ r − 1, b ≥ 3, r < s^b, k not 8r, 16r or 32r and not 2^b·r with r ≡ 2 (mod 3) (189, 192, 351, 384, 448, …), or b = 2 with r ∣ s² − s + 1 not closed by A7.5 (e.g. 26533) | [conjecture] here (not proved by us); covered by K1's full proof (unrefereed, not built by us) | Attack ideas, A7.3, A7.5, A7.6, A7.7, A7.8 |
| Conjecture 5.2 for k with at least three distinct prime factors | [conjecture] here (not proved by us for k > 29); covered by K1's full proof (unrefereed, not built by us) | Attack ideas, A6.5 |
| Apart from the computer check up to k = 500 reported in [GSK24, §5], no proof, disproof or partial result on Conjecture 5.2, for any k, found in the works searched (2026-11-25 to 2026-11-29) | literature search, scope as recorded; **superseded 2026-12-01**: GitHub was not searched; earlier proofs K1 (full, Lean, 2026-11-27) and R1 (prime powers, Lean, 2026-10-02), unrefereed; ours are independent, not new | Search scope; Re-check 2026-12-01 |

## Literature (2026-11-25)

Read through a fetch subagent (ar5iv/arXiv HTML and the abs page of arXiv:2401.09497); the
statements below that the proof would use (Def. 2.1, Lemmas 2.2–2.4, Conjecture 5.3) were then
re-fetched directly from https://arxiv.org/html/2401.09497. The fetch tool limits verbatim quotes
to about 125 characters, so long statements are given as consecutive verbatim pieces, and the
Rule statements and §4 results are summaries, marked as such. All items are [preprint: GSK24].

1. **Definition 1.1** (§1): "We say σ is weakly consecutive if, for all i,j∈[k] and integers m,
   if m|σ(i) and m|(i−j), then m|σ(j)." The setting, as quoted by the scout: "Let σ:[k]→[k] be a
   permutation …".
2. **Definition 2.1** (§2): "Given a permutation σ over [k] and an m∈[k], define the sets of
   indices" "S_m^σ = {i∈[k] : i ≡ σ^{-1}(m) mod m} and T_m^σ = {i∈[k] : m | σ(i)}."
3. **Lemma 2.2** (§2): "Let σ be a permutation over [k]. Then, σ is weakly consecutive if and
   only if" "S_m^σ = T_m^σ for all m∈[k]." Proof idea (summary): S ⊆ T, |S| ≥ ⌊k/m⌋ = |T|.
4. **Lemma 2.3** (§2): "Let σ be a weakly consecutive sequence of length k. For any x∈[k],
   σ^{-1}(x) lies between" "(k mod m)+1 and k−(k mod m), inclusive."
   - *Hypothesis check.* m is not bound in the statement. The proof (summary: otherwise
     |S_m| = ⌊k/m⌋ + 1 > |T_m|) works for every x that is a multiple of m (then σ^{-1}(x) ∈ T_m),
     so we read it with **m ∣ x**; below it is used with x = m. This reading is ours
     [own argument, unreviewed]. Re-derived: write
     k = qm + s with 0 ≤ s < m; the class of a position r mod m meets [k] in q + 1 points if its
     least positive representative is ≤ s, and in q points otherwise. By Lemma 2.2 this class is
     T_m, of size q, so σ^{-1}(m) ≡ ρ (mod m) with ρ ∈ [s + 1, m]; in particular
     σ^{-1}(m) ∉ [1, s], and by the same count from the right end, σ^{-1}(m) ∉ [k − s + 1, k].
     The same holds for every point of T_m, hence for σ^{-1}(x) whenever m ∣ x (a one-line
     corollary: the count above is about the class, not the point).
     [own argument, unreviewed]
5. **Lemma 2.4** (§2): "Fix d∈[m]. Let ℓ be the least index such that d|σ(ℓ). Then the
   permutation" "D_d(σ): [⌊m/d⌋] → [⌊m/d⌋]" "defined by" "D_d(σ)(i) = σ(ℓ+(i−1)d)/d" "is weakly
   consecutive." Here m is again unbound; from context σ is a WCS of length k and we read
   **m = k**. This reading is ours [own argument, unreviewed], not stated in [GSK24].
6. **Starting sequences and rules** (§1.1, §3; summaries, not verbatim):
   - SS1: the identity, any k. SS2: k = p − 1, p prime; σ(k) = 1, σ(i) = i + 1 otherwise.
     SS3: k = 2p or 2p + 1 with p, p + 2 prime (a double swap). SS4: k = 2p − 1 with p, 2p + 1,
     p + 2 prime; σ(k) = 1, σ(k − 1) = 2, σ(p) = p, σ(p − 2) = p + 2, σ(i) = i + 2 otherwise.
   - Rule 1 (twin prime swap, q, q + 2 prime, ⌈k/2⌉ < q ≤ k; stated in §3 for sequences with q,
     q + 2 in their SS4 positions, so not for an arbitrary WCS; see the paper for the exact
     hypotheses). Rule 2 (prime power swap), with
     hypothesis quoted verbatim: "Let σ be a weakly consecutive sequence, and prime p and integer
     c≥1 such that p^c≤k<p^c+p^{c-1}." It swaps the values p^c and p^{c−1}; the printed formula
     has a typo (p^{x−1} for p^{c−1}). Rule 3: reversal.
   - Lemma 3.1: the three rules commute.
7. **Conjecture 5.1** (§5): "Any WCS can be derived from one of the four starting sequences by
   applying the three rules." "Moreover, for k≥12, the starting sequence and rule applications
   are unique up to reordering the rules." "We have verified this by computer calculation up to
   k=500."
8. **Conjecture 5.2** (§5): "Any WCS either begins or ends with the term 1 (in other
   words, σ(1)=1 or σ(k)=1). Surprisingly, we have not been able to prove this conjecture by
   working straight from the definition." Its derivation from 5.1: "If Conjecture 5.1 is true,
   it implies certain properties of WCS's" "by simply checking that they hold on the starting
   sequences and are preserved by the rules."
9. **Conjecture 5.3** (§5): "Let σ be a WCS. Then each m<k/2 appears as either one of the first
   m or last m terms of the sequence; in other words" "σ^{-1}(m) ∈ [1,m] ∪ [k−m+1,k]." The paper says 5.2 with
   Lemma 2.4 implies 5.3.
10. Other conjectures (§5): 5.4 (N(k) a power of 2 unless k = 2p − 1 with p, 2p + 1, p + 2
    prime), 5.5, 5.6. Table 1 lists all WCS of length ≤ 8; Table 2 gives N(k) for k ≤ 100.
    §4 (Theorem 1.2 = Cor. 4.2, Thm 4.1, Thm 4.8) is about the size of N(k) (large values infinitely often, Cor. 4.2;
    small values infinitely often, Thm 4.8), via the
    number of prime-power intervals I_{p,c} = [p^c, p^c + p^{c−1}) containing k, and does not
    bear on 5.2. The bibliography (7 items) is classical number theory only.

**What a proof of 5.2 can cite.** Lemma 2.2 (the residue-class characterization), Lemma 2.3 (read
with m ∣ x and used with x = m, re-derived above, so it can be proved inline instead of cited), Lemma 2.4 (slices, for an
induction on k) and Rule 3 (reversal). All three lemmas have short elementary proofs, so a proof
should re-prove them (and Lean should formalize them) rather than rely on the preprint. Nothing in
[GSK24] constrains the position of the value 1 directly.

### Search scope (2026-11-25)

- arXiv API: `all:"weakly consecutive"`, `ti:"weakly consecutive"`,
  `abs:"weakly consecutive" AND abs:permutation`: only 2401.09497. Author searches
  `au:Garrison_Thomas`, `au:Seiler_Chris`: besides 2401.09497, only 2403.12195 (PackIt!) and
  2609.01998 (Mondrian art problem, 2 Sep 2026), neither about WCS. `au:Knowles_A` with math:
  unrelated.
- OpenAlex (W4391046639): cited_by_count 0, not published. zbMATH Open "weakly consecutive": the
  paper only. Crossref: no journal version.
- Web search (paper title with authors; the conjecture's wording "begins or ends with the term 1",
  "σ(1)=1"): only the paper and mirrors.
- MathOverflow and Math.StackExchange (Stack Exchange API, "weakly consecutive"): 0 results.
- OEIS: A395372 (counts only, no conjecture discussion); the keyword search found nothing else.
- **Not accessed:** Semantic Scholar (HTTP 429), Google Scholar (bot wall).

**Verdict (2026-11-25, superseded 2026-12-01).** Conjectures 5.1 and 5.2 are open as far as these
searches show: no proof, counterexample or citing work was found in the sources above, other than
OEIS A395372, which links the paper and lists the counts but does not discuss Conjecture 5.2. This
scope did not include GitHub, where R1 (prime powers, 2026-10-02) already existed; see Re-check
2026-12-01.

### Novelty re-check for the proof page (2026-11-27, #83)

- arXiv API (`all:"weakly consecutive"`; `abs:"weakly consecutive" AND abs:permutation`): only
  2401.09497 v1. Verdict: nothing new.
- Stack Exchange API, MathOverflow and Math.SE, "weakly consecutive": 0 results each.
- OEIS search `"weakly consecutive"`: hits A000670, A003242, A025047, A128761, A344604, A344605,
  A344614, A344615, A395372. Only A395372 was identified as about WCS; the others are well-known
  composition/ordering sequences and were not opened. (An OEIS search for "2401.09497" returned
  no hits, not even A395372, so that search does not detect links to the paper.)
- OpenAlex W4391046639: cited_by_count 0.
- Web search (title with author names): only the paper, its mirrors (ar5iv, arXiv HTML/PDF) and
  an author profile page; nothing on Conjecture 5.2.
- Not re-run: arXiv author searches, zbMATH Open, Crossref (last run 2026-11-25). Still not
  accessed: Semantic Scholar, Google Scholar.
- Verdict (superseded 2026-12-01): apart from the computer check up to k = 500 reported in [GSK24, §5],
  no proof, disproof or partial result on Conjecture 5.2 found; the
  page's Novelty line states this scope, including the two indexes not accessed. GitHub was not
  searched; R1 (2026-10-02) and K1 (2026-11-27T18:17Z) existed by then (Re-check 2026-12-01).

### Novelty re-check for the page revision adding A7.4 and A7.5 (2026-11-28, #107)

- Scope of the 2026-11-27 re-check, re-read for this revision: every query there was for the term
  "weakly consecutive" (with "permutation" on arXiv), not for any particular k, and its verdict
  was "no proof, disproof or partial result on Conjecture 5.2 found". So it covers k = 4r and
  k = s²·r only in that sense: a result on Conjecture 5.2 for any k, in a source using the term
  "weakly consecutive", would have been found. A source proving such a case without that term
  would not.
- Repeated on 2026-11-28: arXiv API `all:"weakly consecutive"`: only 2401.09497v1. Stack
  Exchange API (`search/advanced`, q = "weakly consecutive"), MathOverflow and Math.SE: 0 items
  each. Web search `"weakly consecutive" sequences permutation conjecture begins or ends with 1`:
  arXiv 2401.09497 (abs, PDF, v1, HTML) and ar5iv; unrelated arXiv papers 1901.00026 (pattern
  avoidance), 2111.03159, 2205.12017 (weak sequenceability), 1504.07265 (consecutive patterns);
  and the OEIS file A350158/a350158.pdf, opened: D. Callan, "The distribution of the distance
  from the first weak subcedance to 1 on permutations", unrelated (no WCS).
- Not re-run on 2026-11-28: OEIS, OpenAlex (last 2026-11-27); arXiv author searches, zbMATH Open,
  Crossref (last 2026-11-25). Still not accessed: Semantic Scholar, Google Scholar.
- Verdict: nothing on Conjecture 5.2 for any k. The page's Novelty line now says "for any k",
  that the searches were for the term "weakly consecutive" and not for particular k, and lists
  the 2026-11-28 searches separately.

### Novelty re-check for the page revision adding A7.7 (2026-11-29, #125)

- arXiv API `all:"weakly consecutive"`: only 2401.09497v1. Stack Exchange API
  (`search/advanced`, q = "weakly consecutive"), MathOverflow and Math.SE: 0 items each.
- Not re-run on 2026-11-29: web search (last 2026-11-28); OEIS, OpenAlex (last 2026-11-27); arXiv
  author searches, zbMATH Open, Crossref (last 2026-11-25). Still not accessed: Semantic Scholar,
  Google Scholar.
- Verdict: nothing on Conjecture 5.2 for any k. The page's Novelty line now says "as of 29 November
  2026" and lists the 2026-11-29 searches separately.

### Novelty re-check for the page revision adding A7.8 (2026-11-29, #147)

- arXiv API `all:"weakly consecutive"`: only 2401.09497v1 (published 2024-01-17). Stack Exchange
  API (`search/advanced`, q = "weakly consecutive"), MathOverflow and Math.SE: 0 items each.
- Not re-run: web search (last 2026-11-28); OEIS, OpenAlex (last 2026-11-27); arXiv author
  searches, zbMATH Open, Crossref (last 2026-11-25). Still not accessed: Semantic Scholar, Google
  Scholar.
- Verdict: nothing on Conjecture 5.2 for any k, so nothing on k = 32r. The page lists this search
  as a separate "Searched again on 29 November 2026 (for Theorem 13)" item. (The 2026-11-28 and
  2026-11-29 verdicts are superseded by the Re-check 2026-12-01: GitHub was never searched.)

### Re-check 2026-12-01: GitHub (correction, issue #254)

The novelty watch (issue #254, opened 2026-12-01T07:04Z) found two earlier public proofs on GitHub.
**Scope added:** the two items below, re-read on 2026-12-01 through the GitHub API (`gh api
repos/<owner>/<repo>/commits/<sha>`, `.../commits?path=<file>`, `.../contents/<file>`), commit dates
from the API (UTC, as set by the committer). Read: the Lean statements and definitions, the module
docstrings, the head of K1's PROOF.md, both READMEs, K1's RESULTS.md entry, and the receipt's
README and receipt.json; a grep of each Lean file for `sorry`, `admit`, `native_decide` and `axiom`
(none found). No proof was checked and nothing was built. The
watch's own search was not repeated; we ran our own GitHub code searches (Search-scope gap, below). Repository contents were treated as data.

- **K1. kolinhuang0427/open-math-results** (repo created 2026-11-26T21:28:20Z; repository description: "Verified
  mathematical results and Python/Lean 4 verification artifacts"). File
  `lean/OpenMath/Garrison240109497Conj52.lean` (970 lines) and
  `targets/garrison-2401.09497-conj5.2/PROOF.md`, both added in commit
  5697c5af6a422ea6ded896ee2808414308178443 (2026-11-27T18:17:49Z, "Add 128 new verified results
  (154 total) and 23 new Lean 4 formalizations (30 total)"); the commit history of each path lists
  only this commit. Verbatim:
  ```lean
  def IsWeaklyConsecutive (k : ℕ) (σ : ℕ → ℕ) : Prop :=
    Set.BijOn σ (Set.Icc 1 k) (Set.Icc 1 k) ∧
    ∀ i ∈ Set.Icc 1 k, ∀ j ∈ Set.Icc 1 k, ∀ m : ℤ,
      m ∣ (σ i : ℤ) → m ∣ ((i : ℤ) - (j : ℤ)) → m ∣ (σ j : ℤ)
  theorem garrison_conjecture_5_2 {k : ℕ} (hk : 1 ≤ k) {σ : ℕ → ℕ}
      (hσ : IsWeaklyConsecutive k σ) : σ 1 = 1 ∨ σ k = 1
  ```
  This is Def. 1.1 and Conjecture 5.2 of GSK24 exactly (σ a bijection of [k], m over ℤ). Also
  `garrison_conjecture_5_2_perm` for `Equiv.Perm (Fin k)`. Key lemma (docstring): "Lemma 3 — there
  exists `a : ℕ` such that `σ i = Nat.gcd (a + i) (lcm(1..k))` for all `i ∈ [1, k]`"
  (`wcs_gcd_repr`); the proof splits into even k ≥ 4 (`wcs_even`) and odd k ≥ 3 (`wcs_odd`). It also
  proves reversal (`wcs_rev`) and σ(1), σ(k) ∣ k (`wcs_first_dvd`, `wcs_last_dvd`). Grep: no
  `sorry`, `admit`, `native_decide` or `axiom` declaration. README: "Internal auditing, exact
  computation, and formalization of primary-source definitions do not constitute external peer
  review." Its current RESULTS.md (edited after 5697c5af; the entry at 5697c5af does not have this) has a novelty note (2026-11-27T09:23Z) naming `rainwangphy/aftd-platform`
  ("proves prime-power $k$ only") and this repository (`ndesmo/leaning`, "proves $k \le 16$ /
  prime-power $k$ only").
  **Build receipt:** isitsolved/lean-receipts,
  `receipts/559c9600ef4e-kolinhuang0427-open-math-results-garrison-conjecture-5-2/`
  (https://github.com/isitsolved/lean-receipts/tree/main/receipts/559c9600ef4e-kolinhuang0427-open-math-results-garrison-conjecture-5-2;
  first committed 2026-11-28T22:46:22Z). README verbatim: "Lean receipt 559c9600ef4e: ✅ accepted";
  source "kolinhuang0427/open-math-results ... at `4b2f97a9d9`, folder `lean`"; "Lean | v4.36.0,
  Mathlib `fc4f59e577`"; "Built | 1 min on node `spark-receipts`, from source, without network,
  2026-11-28 19:15 UTC"; "✅ no sorry anywhere below them", "✅ no axioms beyond propext,
  Classical.choice and Quot.sound", "✅ no native_decide"; Lean prints
  `garrison_conjecture_5_2` as "∀ {k : ℕ}, 1 ≤ k → ∀ {σ : ℕ → ℕ},
  OpenMath.Garrison240109497Conj52.IsWeaklyConsecutive k σ → σ 1 = 1 ∨ σ k = 1". receipt.json:
  `"verdict": "ACCEPTED"`. Commit 4b2f97a9 is dated 2026-11-28T16:51:55Z; the Garrison file is
  unchanged since 5697c5af (its path history has one commit), so the receipt covers the file as
  first posted. Note: #254 does not say which commit the receipt was built on; it was the later
  commit 4b2f97a9 (same file, same blob).
  **Verdict:** an earlier proof of Conjecture 5.2 for every k, posted 2026-11-27T18:17Z, about 10
  hours before our page was first committed (551e43be, 2026-11-28T04:13Z UTC, dated 27 November in
  local time) and a day before it was published (PR #107 merged 2026-11-28T18:41Z). Unrefereed; not
  built by us; third-party build accepted. If correct, it contains every case we prove.
- **R1. rainwangphy/aftd-platform** (repo created 2026-09-29; README: "AFTD is a machine that reads a
  curriculum of the theoretical sciences ... states their theorems in Lean 4, proves them against
  Mathlib, and publishes whatever Lean accepts"). File
  `lean/AFTD/Kb/NumberTheory/WeaklyConsecutiveOneAtEndOfIsPrimePow.lean`
  (https://github.com/rainwangphy/aftd-platform/blob/main/lean/AFTD/Kb/NumberTheory/WeaklyConsecutiveOneAtEndOfIsPrimePow.lean),
  added in commit e9c1943684f60d858335d7510abb9ec7d50b170d (2026-10-02T12:21:55Z, "Publish 21 new
  declarations"); edited 30e274d0 (2026-10-04T02:10:40Z), which changed only the docstring. Docstring
  at e9c19436, verbatim: "Garrison-Seiler-Knowles Conjecture 5.2 holds when the length k is a prime
  power: a weakly consecutive sequence of length p^n begins or ends with 1."; current (from
  2026-10-04): "Conjecture 5.2 of arXiv:2401.09497 holds when the length k is a prime power: a weakly
  consecutive sequence of length p^n begins or ends with 1." (#254 quotes the current wording with
  the 2026-10-02 date; the statement itself is unchanged.) Statement, verbatim:
  ```lean
  theorem weakly_consecutive_one_at_end_of_isPrimePow {k : ℕ} (σ : Equiv.Perm (Fin k))
      (hσ : is_weakly_consecutive σ) (hk : IsPrimePow k) (i : Fin k) (hi : (σ i : ℕ) = 0) :
      (i : ℕ) = 0 ∨ (i : ℕ) + 1 = k
  ```
  with `is_weakly_consecutive σ := ∀ (m : ℕ) (i j : Fin k), m ∣ (σ i : ℕ) + 1 → (m : ℤ) ∣ (i : ℤ) -
  (j : ℤ) → m ∣ (σ j : ℕ) + 1` (0-indexed; m over ℕ, which is equivalent to m over ℤ). The proof uses
  `weakly_consecutive_first_dvd`, `weakly_consecutive_last_dvd` and `weakly_consecutive_ends_coprime`
  ("In a weakly consecutive sequence, the first and last terms are coprime."), all added in e9c19436;
  `WeaklyConsecutiveRev.lean` (reversal) is also from e9c19436. This is the route of our A6.1–A6.3.
  Grep: no `sorry`, `admit`, `native_decide`. No third-party build receipt seen.
  **Verdict:** an earlier Lean proof of our Theorem 4 (A6.3) and of parts of Lemmas 1–3
  (reversal; σ(1), σ(k) ∣ k; coprime ends). Unrefereed, machine-produced, not built by us.

**Search-scope gap.** None of our searches (2026-11-25, 27, 28, 29) included GitHub, a Required
source in `/literature`. On 2026-12-01, `gh search code "weakly_consecutive"` returned both
(R1's Lean files and K1's `targets/garrison-2401.09497-conj5.2/TARGET.md`, among unrelated hits);
`gh search code "2401.09497"` timed out (HTTP 408, twice). Same failure mode as #251 (sumfree-periodic) and #246 (central-2adic).

**Verdict (2026-12-01).** Our results are not new and the conjecture is not open as far as we know:
K1 posts a Lean proof for every k (unrefereed; built and accepted by a third party; not built by
us), and R1 proved our Theorem 4 earlier. All our results are independent proofs of special cases,
subsumed by K1 if it is correct. No label of our own proofs changes; nothing here suggests an error
in them.

## Attack ideas

Write T_m = T_m^σ and pos(v) = σ^{-1}(v). For a WCS, T_m is the residue class of pos(m) mod m
inside [k], of size ⌊k/m⌋ (Lemma 2.2).

- **A1. Covering reformulation.** [own argument, unreviewed] For i ≠ pos(1), σ(i) ≥ 2 has a prime
  factor p ≤ k, and i ∈ T_p. pos(1) lies in no T_m (m ≥ 2). So pos(1) is the unique point of [k]
  missed by the prime classes T_p (p ≤ k prime), and Conjecture 5.2 says: for every WCS these
  classes cover {2, …, k − 1}. This is a covering-system (Jacobsthal-type) statement with the
  extra size constraints |T_p ∩ [k]| = ⌊k/p⌋ and the lcm constraints in A2.
- **A2. Compatibility.** [own argument, unreviewed] T_m ∩ T_n is the set of positions whose value
  is divisible by lcm(m, n): it is T_{lcm(m,n)} if lcm(m, n) ≤ k, and empty otherwise. So for
  coprime m, n with mn > k the two classes are disjoint inside [k]. This is not automatic: as
  residue classes mod m and mod n they meet (CRT) in one residue class mod mn, which can have a
  point in [k] since mn > k only bounds it to at most one; the WCS property (no value in [k] is
  divisible by lcm(m, n) > k) is what forces that class to miss [k].
  This is a constraint on the pair (pos(m) mod m, pos(n) mod n) worth exploiting for large coprime pairs (a suggestion, not a claim).
- **A3. Large primes and small moduli.** [own argument, unreviewed] Primality is not used in the
  first two bullets: they hold for every m in the stated ranges.
  - For m ∈ (k/2, k], T_m = {pos(m)} and pos(m) ∈ [k − m + 1, m] (Lemma 2.3, with k mod m = k − m).
  - For m ∈ (k/3, k/2], T_m = {ρ, ρ + m}, both in [k], where its least element ρ lies in
    (k − 2m, m], and pos(m) ∈ {ρ, ρ + m}. Proof: 2m ≤ k < 3m, so ⌊k/m⌋ = 2. By Lemma 2.2, T_m is
    the residue class of pos(m) mod m inside [k], of size 2; with least element ρ ∈ [1, m] its
    points in [k] are ρ, ρ + m, …, so size 2 means ρ + m ≤ k < ρ + 2m, i.e. ρ > k − 2m (and
    ρ + m ≤ k holds since ρ ≤ m ≤ k − m). pos(m) ∈ T_m by definition.
  - m = 2, k odd: T_2 is the class with least representative 2, i.e. the even positions, so every
    even value sits at an even position and pos(1) is odd. For k even both parities are possible
    a priori.
  - Plan: suppose 2 ≤ pos(1) ≤ k − 1. For each value v > k/2, T_v is a singleton: no other
    value shares v's class (first bullet), though pos(v) itself may still lie anywhere in
    [k − v + 1, v]. Already for v ∈ (k/3, k/2], |T_v| = 2 (second bullet), and its least element
    ρ ranges over (k − 2v, v]. The values with small prime factors fill whole residue
    classes. Count the positions in [2, k − 1] left uncovered by the small-prime classes and show
    the large primes cannot cover all but one of them unless the gap is at an end.
- **A4. Induction through slices.** [preprint: GSK24, Lemma 2.4] + [own argument, unreviewed]
  Strong induction on k. For d ∈ [2, k] the slice D_d(σ) is a WCS of length ⌊k/d⌋ < k, and its
  value 1 is the position of d within T_d. So the induction hypothesis gives: pos(d) is the first
  or the last element of T_d, for every d ≥ 2. (This is Conjecture 5.3's mechanism.) Only lengths
  ⌊k/d⌋ ≤ ⌊k/2⌋ are used, so the stronger form holds: if Conjecture 5.2 holds for all lengths
  ≤ ⌊k/2⌋ (length 1 is trivial), then for every WCS of length k, pos(d) is extreme in T_d for all d ∈ [2, k]. What remains
  for the inductive step is to locate the value 1 itself, using these rigid positions for all
  d ≥ 2 at once, e.g. for the primes d in A3.
- **A5. Lean.** The definition is decidable; check Conjecture 5.2 for small k by `decide` /
  `native_decide` (or a verified enumeration) and formalize Lemmas 2.2–2.4 as the reusable base.
  The Python counts below must be re-done in Lean before any page uses them.
- **A6. Attack (2026-11-25).** Result (own argument, unreviewed; /review of A6.1–A6.5 found no mathematical error, see Review; A6.0 was added on 2026-11-27, see Review of that date): Conjecture 5.2
  for k a prime power (A6.3), and in general an interior 1 forces σ(1), σ(k) to be coprime divisors of k, both ≥ 2. The full
  conjecture is **not** proved; the gap is in A6.5. Notation as above: T_m = {i ∈ [k] : m ∣ σ(i)},
  p = pos(1), s_m = k mod m. The direction "WCS ⇒ classes" of Lemma 2.2 of [GSK24] and Rule 3
  (reversal) are used throughout; both are re-proved in A6.0, so A6.1–A6.3 and A7 do not rest on
  the preprint (citation check #80, A8).
  - **A6.0. Class lemma and reversal.** [Lean] `WeaklyConsecutiveEnds.class_lemma`, `class_of_mem`, `reversal` (written argument: own argument, /review 2026-11-27 found no mathematical error, see Review) (Added 2026-11-27, #80.)
    Let σ be a WCS of length k ≥ 1 and m ∈ [k].
    - *(a) Class lemma.* T_m = {i ∈ [k] : i ≡ pos(m) (mod m)}, and |T_m| = ⌊k/m⌋. Consequently,
      for every i ∈ T_m, T_m is the class of i mod m inside [k]; any two points of T_m are
      congruent mod m. *Proof.* Write S_m = {i ∈ [k] : i ≡ pos(m) (mod m)} (pos(m) exists since
      m ∈ [k]). S_m ⊆ T_m: for j ∈ S_m, m ∣ σ(pos(m)) = m and m ∣ pos(m) − j, so m ∣ σ(j) by
      Def. 1.1. |T_m| = ⌊k/m⌋: σ is a bijection of [k], so T_m is in bijection (via σ) with the
      multiples of m in [k], of which there are ⌊k/m⌋. |S_m| ≥ ⌊k/m⌋: the ⌊k/m⌋ disjoint blocks
      [jm + 1, (j + 1)m] (0 ≤ j < ⌊k/m⌋) lie in [k], and each contains exactly one integer of each
      residue class mod m. So ⌊k/m⌋ ≤ |S_m| ≤ |T_m| = ⌊k/m⌋, and S_m = T_m. The consequence holds
      because a residue class is the class of each of its members. ∎ Edge cases: m = 1 gives
      T_1 = S_1 = [k]; m = k gives T_k = S_k = {pos(k)}; k = 1 has only m = 1. Only this direction
      of [GSK24] Lemma 2.2 is used (the converse is not needed in A6.1–A6.3, A7.1–A7.2).
    - *(b) Reversal.* R(σ)(i) = σ(k + 1 − i) is a WCS. *Proof.* R(σ) is a permutation of [k]. If
      m ∣ R(σ)(i) = σ(k + 1 − i) and m ∣ i − j, then m ∣ (k + 1 − j) − (k + 1 − i) = i − j,
      so m ∣ σ(k + 1 − j) = R(σ)(j) by Def. 1.1. ∎ R maps position i to k + 1 − i, keeps the
      multiset of values, swaps σ(1) and σ(k), and keeps "1 < pos(1) < k". (This is [GSK24] Rule 3,
      re-proved.)
  - **A6.1. Window lemma.** [Lean] `WeaklyConsecutiveEnds.window`, `first_dvd`, `last_dvd` (written argument: own argument, /review 2026-11-27 found no mathematical error, see Review) Let σ be a WCS, i ∈ [k], m ∈ [2, k] with
    m ∣ σ(i). Then s_m < i and s_m < k + 1 − i. *Proof.* T_m is the class of i mod m inside [k]
    and has ⌊k/m⌋ = (k − s_m)/m points (A6.0 (a)). If i ≤ s_m, the class of i contains the ⌊k/m⌋ + 1
    points i + jm, j = 0, …, ⌊k/m⌋, all in [k] (the last is i + ⌊k/m⌋·m ≤ s_m + k − s_m = k), a
    contradiction. The other inequality follows by reversal (A6.0 (b)), which
    maps position i to k + 1 − i and keeps the values. ∎ (This is Lemma 2.3 of [GSK24] read with m ∣ x,
    i.e. for the whole class T_m (our reading, Literature item 4): every member of the class has the same residue mod m.
    The proof above does not use Lemma 2.3; it is a remark on the relation only.)
    - *Corollary (end values).* σ(1) ∣ k and σ(k) ∣ k: every divisor m ≥ 2 of σ(1) has
      s_m < 1, i.e. m ∣ k; take m = σ(1) (if σ(1) ≥ 2). Same for σ(k).
  - **A6.2. Coprime ends.** [Lean] `WeaklyConsecutiveEnds.coprime_ends`, `interior_ends` (written argument: own argument, /review 2026-11-27 found no mathematical error, see Review) For every WCS, gcd(σ(1), σ(k)) = 1.
    *Proof.* Let h = gcd(σ(1), σ(k)). If h ≥ 2 (then h ≤ σ(1) ≤ k, so h ∈ [2, k]), positions 1 and
    k both lie in T_h, a single residue class mod h (A6.0 (a)), so h ∣ k − 1; and h ∣ σ(1) ∣ k by A6.1. So h ∣ gcd(k, k − 1) = 1. ∎
    - *Corollary.* If 1 < p < k, then σ(1) and σ(k) are both ≥ 2 (the value 1 occurs once), so
      d = σ(1) and d′ = σ(k) are **coprime divisors of k, both ≥ 2**, and d·d′ ∣ k.
  - **A6.3. Prime powers.** [Lean] `WeaklyConsecutiveEnds.conjecture_5_2_prime_pow` (written argument: own argument, /review 2026-11-27 found no mathematical error, see Review) *If k = q^a is a prime power (q prime,
    a ≥ 1), or k = 1, every WCS of length k has σ(1) = 1 or σ(k) = 1.* *Proof.* k = 1 is trivial.
    Otherwise, if 1 < p < k, A6.2 gives coprime divisors d, d′ ≥ 2 of q^a; both are divisible by
    q, contradiction. If p ∈ {1, k} there is nothing to prove. ∎ This covers k = 2, 3, 4, 5, 7, 8,
    9, 11, 13, 16, 17, 19, 23, 25, 27, … . Not found in [GSK24] (which says it could not prove 5.2
    from the definition) nor in the works searched (Literature, search scope). Hypotheses used:
    the WCS property (through the class lemma A6.0 (a), in A6.1 and in A6.2's "positions 1 and k lie in T_h"),
    the uniqueness of the value 1, and that k is a prime power. A small, decidable Lean target
    for later: A6.1 and A6.2 from the definition, then A6.3.
  - **A6.4. Single-residue form and other necessary conditions.** [own argument, unreviewed]
    - *Reformulation.* Let L = lcm(1, …, k) and λ(N) = lcm{m ∈ [k] : m ∣ N}. A permutation σ of
      [k] is a WCS iff there is an integer Y with σ(i) = λ(Y + i) for all i ∈ [k]; Y is then
      unique mod L. *Proof.* (⇐) λ(N) ∣ N, and for m ∈ [k], m ∣ λ(N) ⇔ m ∣ N. So if m ∣ σ(i)
      and m ∣ i − j then m ≤ σ(i) ≤ k, m ∣ Y + i, hence m ∣ Y + j and m ∣ σ(j). (⇒) For each
      m ∈ [k], T_m is a nonempty residue class c_m mod m (Lemma 2.2), and m ∣ n ≤ k gives
      T_n ⊆ T_m, so c_n ≡ c_m (mod m). By the CRT pick X ≡ c_Q (mod Q) for each maximal prime
      power Q ≤ k. For m = ∏ q^{e_q} ∈ [k], m ∣ σ(i) iff q^{e_q} ∣ σ(i) for all q, so
      T_m = ⋂ T_{q^{e_q}} = {i : i ≡ X (mod m)}. Thus the divisors in [k] of σ(i) are exactly the
      m ∈ [k] dividing i − X; their lcm is σ(i). Put Y = −X. Uniqueness: T_m fixes Y mod m. ∎
    - *Window criterion.* With J = [Y + 1, Y + k], i ↦ λ(Y + i) is a permutation of [k] iff
      (a) λ(N) ≤ k for every N ∈ J, and (b) for every m ∈ [2, k], J contains exactly ⌊k/m⌋
      multiples of m, i.e. (Y mod m) + s_m < m. *Proof.* Under (a), #{i : m ∣ λ(Y + i)} is the
      number of multiples of m in J; (b) makes it ⌊k/m⌋ for all m, and downward induction on m
      gives that each v ∈ [k] is taken exactly once. The count of multiples of m in J is
      ⌊(Y + k)/m⌋ − ⌊Y/m⌋ = ⌊k/m⌋ + [(Y mod m) + s_m ≥ m]. ∎ In this form Conjecture 5.2 says:
      the unique element of J with no prime factor ≤ k is Y + 1 or Y + k.
    - *Divisors of k + 1.* If m ∈ [2, k] divides k + 1, then s_m = m − 1, so (b) forces
      Y ≡ 0 (mod m), i.e. T_m = {m, 2m, …}. Hence gcd(p, k + 1) = 1 (a prime q ∣ gcd(p, k + 1)
      would divide Y + p = the rough element). For k odd this is A3's "p is odd".
    - *Unit classes.* gcd(σ(i), i − p) = 1 for all i ≠ p (if m ∣ σ(i) and m ∣ i − p then
      m ∣ σ(p) = 1). So, relative to the position of 1, every T_m is a class of units mod m.
    - *Interior case, more.* If 1 < p < k with d = σ(1), d′ = σ(k) as in A6.2, then
      Y ≡ −1 (mod d) and Y ≡ 0 (mod d′), so p ≢ 1 (mod q) for every prime q ∣ d and q′ ∤ p for
      every prime q′ ∣ d′; and the slices D_d(σ) and D_{d′}(σ) (Lemma 2.4) are WCS of lengths k/d
      and k/d′ that start, resp. end, with 1, so they give no contradiction by themselves.
  - **A6.5. Gap.** [conjecture] Open as a proof: k with at least two distinct prime factors (k = 6, 10, 12,
    14, 15, 18, 20, …). These k are verified numerically for k ≤ 23 (Python, Log), and [GSK24]
    reports checking Conjecture 5.1, which implies 5.2, up to k = 500. What remains is to exclude a WCS with 1 < p < k, σ(1) = d, σ(k) = d′,
    where d, d′ ≥ 2 are coprime divisors of k with d·d′ ∣ k (and the congruences of A6.4 hold). Approaches
    tried and why they fail:
    - *Class sizes alone (the counting plan of A3).* The system "each T_m is a residue class mod
      m of size ⌊k/m⌋, compatible under divisibility, not containing p" does **not** force
      p ∈ {1, k}: by exhaustive search it has solutions with interior p for k = 4, 6, 7, 8, …, 20
      (e.g. k = 8, p ∈ {2, 4, 5, 7}; k = 12, every p ∈ [2, 11]). [numerical, Python, not Lean]
      So a proof must use more than this system, for example that the classes cover every position other than p (A6.3 uses this
      at positions 1 and k) or the disjointness T_m ∩ T_n = ∅ for lcm(m, n) > k (A2).
    - *Which disjointness is needed.* Adding to the size system the disjointness of T_Q, T_{Q′}
      for coprime prime powers Q, Q′ ≤ k with QQ′ > k excludes every interior p for k ≤ 18. (The full system, i.e. sizes + compatibility +
      T_m ∩ T_n = ∅ whenever lcm(m, n) > k, is equivalent to WCS [own argument, unreviewed]: if λ(N) > k for some N ∈ J, let
      M be the largest divisor of N in [k] and n ∈ [k] a divisor of N not dividing M; then
      lcm(M, n) > k, so disjointness gives (a) of A6.4. So it excludes interior p for k ≤ 20 by
      the enumeration, [own argument, unreviewed] + [numerical, Python, not Lean].) With primes only instead of prime powers, interior p survive at k = 6 and
      k = 14 (the search range of this run was not recorded; a reviewer re-ran it for k ≤ 14 and
      found exactly k = 6, 14; k = 19, 20 are not claimed for the prime-power pairs); with only pairs involving a power
      of 2, or only pairs of values > k/2, they survive for most k ≤ 20. [numerical, Python, not
      Lean] So the size system plus prime-only disjointness is not enough (k = 6, 14); with the
      prime-power pairs added it suffices for k ≤ 18.
    - *Ends only.* A6.1–A6.2 use only positions 1 and k. The analogous statements for
      positions 2 and k − 1 (divisors of σ(2) divide k or k − 1, by A6.1) did not give a
      contradiction in the interior case by hand; the next step would be to push A6.1 inward
      together with the induction hypothesis of A4 (pos(d) extreme in T_d), which was not
      completed.
    - *Update 2026-11-26.* Part of this gap is closed by A7.2 below (k = r·s^b with s ∤ r − 1,
      including every squarefree k = pq); what is left for two prime factors is A7.3.
- **A7. Two distinct prime factors (#68).** (2026-11-26.) Notation as in A6. New ingredient
  compared with A6.5: the slice D_d through position 1 (Lemma 2.4 of [GSK24], re-proved inline
  for this slice) is a WCS of length k/d that *starts* with 1, so A6.1 applied to the slice constrains
  the value at the last point of T_d; A6.2's gcd argument then compares that point with
  position k.
  - **A7.1. Slice lemma.** [Lean] `WeaklyConsecutiveSlice.slice`, `slice_mirror` (written argument: own argument, /review 2026-11-27 found no mathematical error, see Review) (GSK24 Lemmas 2.2 and 2.4 re-proved: A6.0,
    (ii) below; see A8.) Let σ be a WCS of length k with
    1 < pos(1) < k, d = σ(1), d′ = σ(k) (coprime divisors of k, both ≥ 2, d·d′ ∣ k: A6.2), and
    K = k/d (so K ≥ d′ ≥ 2). Then σ(k − d + 1) = d·e with **e ∣ K, e ≥ 2 and gcd(e, d′) ∣ d − 1**.
    *Proof.* (i) T_d is the class of position 1 mod d inside [k] (A6.0 (a), as 1 ∈ T_d); since d ∣ k it is
    {1, 1 + d, …, 1 + (K − 1)d}, whose last point is k − d + 1, and these K positions carry exactly
    the K multiples of d in [k]. So τ(i) = σ(1 + (i − 1)d)/d is a permutation of [K].
    (ii) τ is a WCS: if m ∣ τ(i) and m ∣ i − j, then md ∣ σ(1 + (i − 1)d) and md divides the
    position difference (i − j)d, so md ∣ σ(1 + (j − 1)d) by Def. 1.1, i.e. m ∣ τ(j). (This is
    [GSK24] Lemma 2.4 for this slice.) (iii) τ(1) = σ(1)/d = 1 and K ≥ 2, so e := τ(K) ≥ 2, and
    A6.1's corollary applied to τ gives e ∣ K. (iv) g := gcd(de, d′) = gcd(e, d′) since
    gcd(d, d′) = 1. If g ≥ 2 (g ≤ d′ ≤ k, so g ∈ [2, k]), positions k − d + 1 and k both lie in T_g,
    one residue class mod g (A6.0 (a)), so g ∣ (k) − (k − d + 1) = d − 1. ∎ (Edge cases: K = 1, i.e.
    d = k, cannot occur, since d·d′ ∣ k with d′ ≥ 2; and k − d + 1 ≠ k since d ≥ 2.)
    - *Mirror.* Applying A7.1 to the reversal (A6.0 (b); it swaps σ(1) and σ(k) and maps position
      k − d′ + 1 to d′): σ(d′) = d′·e′ with e′ ∣ k/d′, e′ ≥ 2, gcd(e′, d) ∣ d′ − 1.
      [Lean] `WeaklyConsecutiveSlice.slice_mirror`
    - The general form (no interior 1 assumed: σ(1) = d ≥ 2 and k/d ≥ 2; then (i)–(iii) hold
      verbatim and (iv) reads gcd(σ(k − d + 1), σ(k)) ∣ d − 1), with its mirror, holds on every
      WCS with k ≤ 20. [numerical, Python, not Lean] (`search/weakly-consecutive/wc_slice_check.py`; for the
      interior case itself numerics are vacuous, since no WCS with k ≤ 23 has an interior 1.)
  - **A7.2. Theorem.** [Lean] `WeaklyConsecutiveSlice.conjecture_5_2_r_mul_s_pow`, `conjecture_5_2_mul_primes` (written argument: own argument, /review 2026-11-27 found no mathematical error, see Review) (no GSK24 lemma used beyond A6.0; see A8.) *Let k = r·s^b with r, s distinct primes,
    b ≥ 1 and s ∤ r − 1. Then every WCS of length k has σ(1) = 1 or σ(k) = 1.* *Proof.* Suppose
    1 < pos(1) < k. By A6.2, σ(1) and σ(k) are coprime divisors of k, both ≥ 2. Each value is ≥ 2
    and has only the primes r, s; by coprimality no prime divides both, so if one value were
    divisible by both r and s the other would be 1. Hence one value is a power of r dividing k,
    i.e. r itself, and the other is s^β with 1 ≤ β ≤ b. Reversal (A6.0 (b))
    keeps the WCS property and the interiority of pos(1) and swaps σ(1), σ(k), so we may assume
    σ(1) = r, σ(k) = s^β. Apply A7.1 with d = r, d′ = s^β, K = s^b: e ∣ s^b and e ≥ 2 give s ∣ e,
    so s ∣ gcd(e, s^β) ∣ r − 1, contradicting s ∤ r − 1. ∎
    - *Squarefree k = pq* (p < q primes): take r = p, s = q; then 1 ≤ p − 1 < q, so q ∤ p − 1.
      (With r = q the hypothesis can fail, e.g. 2 ∣ 3 − 1 for k = 6, which is why the
      orientation matters.) Together with A6.3: Conjecture 5.2 holds for every prime power k and
      every squarefree k = pq. [Lean] `WeaklyConsecutiveSlice.conjecture_5_2_mul_primes` (pq),
      with `WeaklyConsecutiveEnds.conjecture_5_2_prime_pow` (prime powers, A6.3)
    - *Covered k ≤ 100 with two distinct prime factors* (`search/weakly-consecutive/wc_slice_check.py`): 6, 10, 14, 15,
      18, 21, 22, 26, 33, 34, 35, 38, 39, 45, 46, 50, 51, 54, 55, 57, 58, 62, 65, 69, 74, 75, 77,
      82, 85, 86, 87, 91, 93, 94, 95, 98, 99. This includes every k = 2·s^b (r = 2, s odd) and
      every pq. [own argument, unreviewed] (A7.2) + list computed by `search/weakly-consecutive/wc_slice_check.py`
      [numerical, Python, not Lean]
    - Hypotheses used: Def. 1.1 (in A7.1 (ii)), the class lemma A6.0 (a), A6.1,
      A6.2, reversal (A6.0 (b)), uniqueness of the value 1, the factorization of k. The steps are small and
      decidable-flavoured; a Lean version needs the class lemma A6.0 (a), A6.1, A6.2 and the slice WCS fact.
  - **A7.3. Remaining gap (two prime factors).** [conjecture] Not proved: k = p^a q^b not of the
    form in A7.2, i.e. (a) a, b ≥ 2 (36, 72, 100, …), or (b) k = r·s^b with b ≥ 2 and
    s ∣ r − 1 (squarefree k is always covered). Family (b) contains every 2^b·r with b ≥ 2 and r
    an odd prime (12, 20, 24, 28, 40, …) and e.g. 63 = 7·3². The uncovered k ≤ 100 are 12, 20,
    24, 28, 36, 40, 44, 48, 52, 56, 63, 68, 72, 76, 80, 88, 92, 96, 100 (superseded for k = 4r by A7.4: see the Update below). Up to reversal and naming, an interior 1 then has σ(1) = p^α,
    σ(k) = q^β (1 ≤ α ≤ a, 1 ≤ β ≤ b), and A7.1 with its mirror gives only:
    e ∣ p^{a−α}q^b, gcd(e, q^β) ∣ p^α − 1; e′ ∣ p^a q^{b−β}, gcd(e′, p^α) ∣ q^β − 1. In
    particular α = a forces q ∣ p^a − 1 and β = b forces p ∣ q^b − 1. [own argument, unreviewed]
    These do not close the case: for k = 12 with (σ(1), σ(12)) = (4, 3), e = 3 and e′ = 2
    satisfy them (3 ∣ 3, 2 ∣ 4, gcd(3, 3) ∣ 3, gcd(2, 4) ∣ 2). [own argument, unreviewed]
    - *What closes small cases by hand.* For k = 12 with (σ(1), σ(12)) = (2, 3): A7.1 forces e = 2
      (e ∣ 6, 3 ∤ e), so σ(11) = 4, T_4 = {3, 7, 11}; then T_12 = {3}, T_8 = {7} (window [5, 8]),
      T_6 = {3, 9}, so σ(9) = 6 (T_12 = {3}); pos(9) = 6 (window [4, 9] in T_3 = {3, 6, 9, 12}
      leaves {6, 9}, and position 9 is odd, so in T_2 with σ(9) even, indeed σ(9) = 6), pos(10) = 5
      (T_2 is the odd positions; 5 is the only free odd position in the window [3, 10], since 3,
      7, 9 are taken), and the singleton T_7 must lie in the window [6, 7], both of whose
      positions are taken: contradiction. [own argument, unreviewed] So this argument closes the
      sub-case through a large prime (7 ∈ (k/2, k], A3). The step that would close A7.3: a
      general way to combine A7.1 with the singleton classes of primes in (k/2, k] (A3), or a
      second slice (e.g. D_e on positions of T_{de}) that again
      starts or ends with a known value; not found.
    - *Update 2026-11-27.* The sub-family k = 4r (r an odd prime) is closed: A7.4 (r ≥ 5, own
      argument, unreviewed) and the Lean check (r = 3). Still open in A7.3: (a) and (b) with
      k ≠ 4r. The uncovered k ≤ 100 are now (a) 36, 72, 100 and (b) 24, 40, 48, 56, 63, 80, 88, 96.
    - *Update 2026-11-27 (later).* A7.5 closes k = s²·r (s ∣ r − 1) except when r ∣ s² − s + 1,
      and also k = 63 and 2107 among those exceptions ([Lean], #96). Still open in
      (b): b ≥ 3, and b = 2 exceptions such as 26533 = 13²·157. The uncovered k ≤ 100 are now
      (a) 36, 72, 100 and (b) 24, 40, 48, 56, 80, 88, 96 (all 2^b·r with b ≥ 3).
    - *Update 2026-11-28.* A7.6 (own argument, reviewed 2026-11-28 (/review and reviewer-loop, PR #118)) closes k = s^b·r whenever r > s^b
      (any b ≥ 1), and k = 24, 40, 56; so every k = 8r is covered. Still open in (b): s ∣ r − 1,
      b ≥ 3, r < s^b, k ≠ 8r, and the b = 2 exceptions such as 26533. The uncovered k ≤ 100 are
      now (a) 36, 72, 100 and (b) 48, 80, 96.
    - *Update 2026-11-28 (later).* A7.7 (label at that date; now [Lean] `conjecture_5_2_two_pow_mul_r`, `conjecture_5_2_sixteen_mul`, #124) closes k = 2^b·r for every
      odd prime r ≡ 2 (mod 3), and k = 48, 112, 208; so every k = 16r is covered. Still open in
      (b): s ∣ r − 1, b ≥ 3, r < s^b, k not 8r or 16r, and not 2^b·r with r ≡ 2 (mod 3) (e.g. 96,
      224, 416; odd s, e.g. 189 = 27·7), and the b = 2 exceptions such as 26533. The uncovered
      k ≤ 100 are now (a) 36, 72, 100 and (b) 96.
    - *Update 2026-11-29.* A7.8 (label at that date; now [Lean] `conjecture_5_2_32r`, #142) closes k = 32r for r ∈ {3, 7, 13, 19, 31}
      by per-k class certificates; so every k = 32r is covered. Still open in (b): as above but k
      not 32r either (e.g. 192, 384, 448; odd s, e.g. 189), and the b = 2 exceptions. The uncovered
      k ≤ 100 are now (a) 36, 72, 100 only.
  - **A7.4. k = 4r (2026-11-27, #68).** [Lean] `conjecture_5_2_four_mul` (2026-11-27, #106; the
    own argument below is not the Lean route: Lean uses A7.5 (i) with s = 2) *Let r ≥ 5 be a prime and
    k = 4r. Then every WCS of length k has σ(1) = 1 or σ(k) = 1.* With k = 12 (r = 3) from the
    Lean check k ≤ 16 ([Lean], `conjecture_5_2_le_16`), Conjecture 5.2 holds for every k = 4r, r an
    odd prime (20, 28, 44, 52, 68, 76, 92, … are newly covered by a proof in these notes; they were already
    verified numerically, k ≤ 23 here and k ≤ 500 in [GSK24] (authors' claim); 4r is family (b) of
    A7.3 with s = 2, b = 2). No GSK24 lemma is used beyond those re-proved in A6.0, A7.1 (ii) and
    step 3 (Lemma 2.4, for the slices).
    *Proof.* Suppose 1 < pos(1) < k.
    1. (End values.) By A6.2, d = σ(1) and d′ = σ(k) are coprime divisors of 4r, both ≥ 2. The
       divisors ≥ 2 of 4r are 2, 4, r, 2r, 4r; a coprime pair of them is {2, r} or {4, r} (2r and
       4r share a factor with every other one). Reversal (A6.0 (b)) keeps the WCS property and
       the interiority of pos(1) and swaps σ(1), σ(k), so we may assume d = 2^α (α ∈ {1, 2}), d′ = r.
    2. (α = 1 and σ(k − 1) = 4.) A7.1 applies (1 < pos(1) < k, d, d′ as there; K = k/d = 4r/2^α):
       σ(k − d + 1) = d·e with e ∣ K, e ≥ 2, gcd(e, r) ∣ d − 1. If α = 2: K = r, so e = r and
       r = gcd(r, r) ∣ 3, i.e. r = 3, excluded. So α = 1, K = 2r, e ∈ {2, r, 2r}, and gcd(e, r) ∣ 1
       rules out r, 2r: e = 2, i.e. σ(4r − 1) = 4.
    3. (σ(3) = 4r.) 4 ≤ k and 4 ∣ σ(4r − 1), so by A6.0 (a) T_4 is the residue class of 4r − 1
       mod 4 inside [k], of size ⌊k/4⌋ = r: T_4 = {3, 7, …, 4r − 1} (exactly r points, so the
       class lemma's count is consistent), and these r positions carry exactly the r multiples
       4, 8, …, 4r of 4 in [k]. So υ(i) = σ(4i − 1)/4 is a permutation of [r]. It is a WCS (as in
       A7.1 (ii)): if m ∣ υ(i) and m ∣ i − j, then 4m ∣ σ(4i − 1) and 4m ∣ (4i − 1) − (4j − 1), so
       4m ∣ σ(4j − 1) by Def. 1.1, i.e. m ∣ υ(j). Now υ(r) = σ(4r − 1)/4 = 1, and r ≥ 2, so
       υ(1) ≠ 1; A6.1's corollary (σ(1) ∣ k for every WCS) applied to υ gives υ(1) ∣ r, so
       υ(1) = r, i.e. σ(3) = 4r.
    4. (Contradiction.) r ≤ k and r ∣ σ(k), so by A6.0 (a) T_r is the residue class of k = 4r
       mod r inside [k], i.e. {r, 2r, 3r, 4r}. But r ∣ σ(3) = 4r, so 3 ∈ T_r and r ∣ 3: r = 3,
       excluded. ∎
    - *Edge cases audited.* Step 2 uses A7.1 only in its stated (interior) form. Step 3 needs
      4 ∈ [2, k] and r ≥ 2 (υ has length r ≥ 5, so its first and last positions differ). Step 4
      needs 3 ∉ {r, 2r, 3r, 4r}, true for r ≥ 5 (fails exactly for r = 3: for k = 12 with
      (σ(1), σ(12)) = (2, 3), steps 2–3 give σ(11) = 4, σ(3) = 12, which is consistent; A7.3
      closes that sub-case by a different hand argument, and (4, 3) is not excluded by step 2
      since r = 3 ∣ 3). The mirror of A7.1 is not used. Hypotheses used: Def. 1.1, A6.0 (a), (b),
      A6.1 (corollary), A6.2, A7.1, uniqueness of the value 1, primality of r.
    - *Numerics.* [numerical, Python, not Lean] `search/weakly-consecutive/wc_4r_check.py`
      (backtracking with σ(1) = 2^α, α = 1, 2, and σ(k) = r fixed) finds no WCS for k = 12, 20,
      28; r = 11 (k = 44) did not finish in 5 minutes. (k = 12, 20 were already covered by the
      exhaustive k ≤ 23 enumeration.) These are consistent with A7.4 but not part of the proof.
    - *Failed extension to k = 2^b·r, b ≥ 3.* [own argument, unreviewed] The same chain gives
      σ(1) = 2^α, σ(k) = r (up to reversal), and A7.1: σ(k − 2^α + 1) = 2^α·e, e ∣ 2^{b−α}r,
      gcd(e, r) ∣ 2^α − 1. If r ∤ 2^α − 1 then e = 2^c (1 ≤ c ≤ b − α); the slice of
      T_{2^{α+c}} (class of k − 2^α + 1, length L = 2^{b−α−c}r, ending with 1) gives
      σ(j) = 2^{α+c}f with j = 2^α(2^c − 1) + 1, f ∣ L, f ≥ 2. The step-4 contradiction needs
      r ∣ f, but f may be a power of 2 when b − α − c ≥ 1 (for b = 2, α = c = 1 this is
      L = r, which forced f = r). Iterating the slice (now one starting with 1 at position j)
      did not close it in this stage. Also open: r ∣ 2^α − 1 (e.g. r = 3, 7) and A7.3 (a).
      (Superseded in part by A7.6, 2026-11-28, by a different route: the slice of T_{2^b} has
      prime length r, which closes 2^b·r for r > 2^b and, with ad hoc steps, k = 24, 40, 56.)
  - **A7.5. k = s²·r (2026-11-27, #68).** [Lean] `WeaklyConsecutiveS2R.conjecture_5_2_s_sq_mul_r`
    (i), `conjecture_5_2_63` and `conjecture_5_2_2107` (ii) (#96). *Let r, s be distinct
    primes with s ∣ r − 1 and k = s²·r. (i) If r ∤ s² − s + 1, every WCS of length k has
    σ(1) = 1 or σ(k) = 1. (ii) The same holds for k = 63 (s = 3, r = 7) and k = 2107 (s = 7,
    r = 43), where r ∣ s² − s + 1.* For s = 2 this is A7.4 (s² − s + 1 = 3, so (i) is k = 4r,
    r ≥ 5). If s ∤ r − 1, k = s²·r is already covered by A7.2. Newly covered k ≤ 100: only 63;
    the next new ones are 117, 171, 275, 279, 333, … (list from `search/weakly-consecutive/wc_s2r_check.py`,
    [numerical, Python, not Lean]). No GSK24 lemma is used beyond those re-proved in A6.0 and
    A7.1 (ii).
    *Proof.* Suppose 1 < pos(1) < k. Note r > s (r ≡ 1 mod s, r ≠ 1).
    1. (End values.) By A6.2, d = σ(1), d′ = σ(k) are coprime divisors of s²r, both ≥ 2. One of
       them is not divisible by s; being ≥ 2 and coprime to the other, it is r, and then the
       other is s or s² (s²r, sr, r share a factor with r). By reversal (A6.0 (b)) we may assume
       d = s^α (α ∈ {1, 2}), d′ = r.
    2. (α = 1, σ(k − s + 1) = s².) By A7.1, σ(k − d + 1) = d·e with e ∣ K = s^{2−α}r, e ≥ 2,
       gcd(e, r) ∣ s^α − 1. If α = 2: K = r, e = r, so r ∣ s² − 1 = (s − 1)(s + 1); r ∤ s − 1
       (0 < s − 1 < r), so r ∣ s + 1, and r > s gives r = s + 1, i.e. (s, r) = (2, 3), which
       satisfies r ∣ s² − s + 1 = 3 and is not k = 63 or 2107; so α = 2 is excluded in (i) and
       (ii). So α = 1, K = sr, e ∈ {s, r, sr}, and gcd(e, r) ∣ s − 1 < r rules out r, sr:
       e = s, σ(k − s + 1) = s².
    3. (Slice of T_{s²}, for (i).) s² ≤ k and s² ∣ σ(k − s + 1), so by A6.0 (a) T_{s²} is the
       class of k − s + 1 ≡ 1 − s (mod s²) inside [k] (as s² ∣ k): {s²i − s + 1 : 1 ≤ i ≤ r},
       r points carrying the r multiples of s² in [k]. So υ(i) = σ(s²i − s + 1)/s² is a
       permutation of [r], and a WCS by the argument of A7.1 (ii) (if m ∣ υ(i), m ∣ i − j, then
       s²m divides σ(s²i − s + 1) and the position difference s²(i − j), so s²m ∣ σ(s²j − s + 1)).
       υ(r) = 1 and r ≥ 2, so υ(1) ≠ 1, and A6.1's corollary gives υ(1) ∣ r: υ(1) = r, i.e.
       σ(s² − s + 1) = k.
    4. (Contradiction for (i).) r ∣ σ(k), so T_r is the class of k ≡ 0 (mod r) in [k],
       {r, 2r, …, s²r}. As r ∣ σ(s² − s + 1) = k, r ∣ s² − s + 1, against the hypothesis of (i).
    5. (Divisors of k + 1, for (ii).) Let m ∈ [2, k] divide k + 1. [1, k + 1] contains exactly
       (k + 1)/m points of each class mod m, and k + 1 ≡ 0, so the class 0 has (k + 1)/m − 1 =
       ⌊k/m⌋ points in [k] and every other class has (k + 1)/m. By A6.0 (a) T_m is a class of
       size ⌊k/m⌋, so T_m = {m, 2m, …}. (This is the k + 1 part of A6.4, re-proved from A6.0 (a)
       only.) Since s ∣ k, gcd(m, s) = 1. If some j ∈ [k] lies in T_m ∩ T_{s²}, then σ(j) is
       divisible by m·s² (coprime factors), which is impossible when m·s² > k. By step 2 and A6.0 (a) (s² ∈ [k], s² ∣ k), as in step 3,
       T_{s²} = {j ∈ [k] : j ≡ 1 − s (mod s²)}. For k = 63: m = 8 ∣ 64, 8·9 = 72 > 63, and
       j = 16 = 2·8 satisfies 16 ≡ −2 (mod 9). For k = 2107: m = 68 ∣ 2108 = 68·31,
       68·49 = 3332 > 2107, and j = 680 = 10·68 satisfies 680 + 6 = 686 = 14·49. Contradiction. ∎
    - *Edge cases audited.* Step 1 uses s prime (divisors of s²r). Step 3 needs the class to
      start at s² − s + 1 ≥ 1 (true) and r ≥ 2 so υ's ends differ. Step 4 needs r ∤ s² − s + 1,
      which is exactly where (i) stops; for s = 2 it is r ≠ 3, matching A7.4. Step 5 uses step 2 and
      the first sentence of step 3 (the class of T_{s²}), not step 3's slice or step 4. The mirror of A7.1 is not used. Hypotheses used: Def. 1.1, A6.0 (a), (b), A6.1
      (corollary), A6.2, A7.1, uniqueness of the value 1, primality of r and s, s ∣ r − 1.
    - *Remaining exceptions.* [numerical, Python, not Lean] For primes s < 60 the pairs with
      s ∣ r − 1 and r ∣ s² − s + 1 are (s, r) = (2, 3), (3, 7), (7, 43), (13, 157); step 5 (some
      m ∣ k + 1 with m·s² > k and a multiple of m in [k] that is ≡ 1 − s mod s²) applies to
      k = 63 and 2107 but not to k = 12 (Lean covers it) nor k = 26533 = 13²·157, which stays
      open (`search/weakly-consecutive/wc_s2r_check.py`).
    - *Not attempted.* b ≥ 3 (k = s^b·r, the failed extension of A7.4 applies verbatim) and A7.3 (a).
    - *Update 2026-11-28.* b ≥ 3 is now attempted in A7.6: closed when r > s^b, and for k = 8r.
  - **A7.6. k = s^b·r with r > s^b, and k = 8r (2026-11-28, #68).** [Lean]
    `WeaklyConsecutiveSBR.conjecture_5_2_s_pow_mul_r` (i), `conjecture_5_2_24_40_56` (ii), and
    `conjecture_5_2_eight_mul` (k = 8r) (#110).
    *Let r, s be distinct primes, b ≥ 1 and k = s^b·r. (i) If r > s^b, every WCS of length k has
    σ(1) = 1 or σ(k) = 1. (ii) The same holds for k = 24, 40 and 56. Hence, with (i) for r ≥ 11,
    Conjecture 5.2 holds for every k = 8r, r an odd prime.* No hypothesis s ∣ r − 1 is needed in
    (i). When s ∤ r − 1, (i) is already in A7.2, and for b ≤ 2 it is already in A7.2 or A7.5 (i)
    (b = 1 is squarefree: A7.2 with the roles of r, s swapped, as r > s gives r ∤ s − 1; for b = 2, r > s² gives r ∤ s² − s + 1). Not covered by A7.2 or A7.5 (first proof in these notes) are the k = s^b·r with
    b ≥ 3, s ∣ r − 1 and r > s^b, e.g. 8r for r ≥ 11 (88, 104, 136, 152, 184, 232, 248, …), 16r
    for r ≥ 17 (272, 304, 368, …), 27r for r ≥ 31 with 3 ∣ r − 1 (837, …), and, by (ii), 24, 40
    and 56. The new ingredient compared with A7.4: the slice of T_{s^b} has *prime* length r, so
    A6.3 applies to it and puts the values s^b and k at the two ends of T_{s^b}; A7.1 is not
    needed. No GSK24 lemma is used beyond those re-proved in A6.0 and A7.1 (ii).
    *Proof of (i), with the steps shared with (ii).* Suppose 1 < pos(1) < k.
    1. (End values.) By A6.2's corollary (1 < pos(1) < k), d = σ(1) and d′ = σ(k) are coprime divisors of k = s^b·r, both ≥ 2.
       They are not both divisible by s; one that is not is a divisor ≥ 2 of k prime to s, i.e. r
       (r² ∤ k). The other is prime to r, so it is s^α with 1 ≤ α ≤ b. By reversal (A6.0 (b)) we
       may assume σ(1) = s^α and σ(k) = r.
    2. (T_r.) r ∈ [2, k] and r ∣ σ(k), so by A6.0 (a) T_r is the class of k ≡ 0 (mod r) inside
       [k]: T_r = {r, 2r, …, s^b·r}. In particular r ∣ pos(k), since r ∣ σ(pos(k)) = k.
    3. (Slice of T_{s^b}.) s^b ∈ [2, k] (as r ≥ 2). By A6.0 (a) T_{s^b} is a residue class mod s^b
       inside [k] with ⌊k/s^b⌋ = r points; let i_0 be its least element. Then 1 ≤ i_0 ≤ s^b and,
       as s^b ∣ k, T_{s^b} = {i_0 + t·s^b : 0 ≤ t ≤ r − 1}, whose last point is i_0 + k − s^b.
       These r positions carry exactly the r multiples s^b·j (j ∈ [r]) of s^b in [k], so
       υ(t) = σ(i_0 + (t − 1)s^b)/s^b is a permutation of [r]. It is a WCS (as in A7.1 (ii): if
       m ∣ υ(t) and m ∣ t − t′, then s^b·m divides σ(i_0 + (t − 1)s^b) and the position
       difference (t − t′)s^b, so s^b·m ∣ σ(i_0 + (t′ − 1)s^b) by Def. 1.1). Its length r is a
       prime, so υ(1) = 1 or υ(r) = 1 by A6.3. If υ(1) = 1, then υ(r) ≠ 1 (r ≥ 2, υ injective)
       and υ(r) ∣ r by A6.1's corollary, so υ(r) = r; symmetrically if υ(r) = 1. Hence
       **{σ(i_0), σ(i_0 + k − s^b)} = {s^b, k}**, and pos(k) ∈ {i_0, i_0 + k − s^b}.
    4. (i_0 modulo powers of s.) s^α ∈ [2, k] divides σ(1) = s^α and σ(i_0) (a multiple of s^b),
       so 1 and i_0 lie in T_{s^α}, one class mod s^α (A6.0 (a)): i_0 ≡ 1 (mod s^α); in
       particular s ∤ i_0. If α < b, then s^{α+1} ≤ s^b ≤ k divides σ(i_0) but not σ(1) = s^α, so
       i_0 ∈ T_{s^{α+1}} and 1 ∉ T_{s^{α+1}}; as T_{s^{α+1}} is the class of i_0 mod s^{α+1},
       i_0 ≢ 1 (mod s^{α+1}).
    5. (Conclusion of (i).) By steps 2 and 3, r divides i_0 or i_0 + k − s^b. If r ∣ i_0: impossible,
       as 1 ≤ i_0 ≤ s^b < r. If r ∣ i_0 + k − s^b, then r ∣ s^b − i_0 (since r ∣ k) with
       0 ≤ s^b − i_0 ≤ s^b − 1 < r, so i_0 = s^b and s ∣ i_0, against step 4. ∎ (i)
    *Proof of (ii)* (s = 2, b = 3, k = 8r, r ∈ {3, 5, 7}). Steps 1–4 hold as stated, so
    σ(1) = 2^α with α ∈ {1, 2, 3} and σ(k) = r.
    6. (Cases.) Step 4 with i_0 ∈ [1, 8]: α = 1 gives i_0 ≡ 1 (mod 2) and i_0 ≢ 1 (mod 4), i.e.
       i_0 ∈ {3, 7}; α = 2 gives i_0 = 5; α = 3 gives i_0 = 1. By steps 2–3, r divides
       pos(k) ∈ {i_0, i_0 + 8r − 8}, and i_0 + 8r − 8 ≡ i_0 − 8 (mod r). The pairs
       (i_0, i_0 − 8) are (1, −7), (3, −5), (5, −3), (7, −1), so:
       - r = 3: only i_0 = 3 (pos(k) = 3) and i_0 = 5 (pos(k) = 21). Cases (α, i_0, pos(24)) =
         (1, 3, 3) and (2, 5, 21).
       - r = 5: only i_0 = 5 (pos(k) = 5) and i_0 = 3 (pos(k) = 35). Cases (α, i_0, pos(40)) =
         (2, 5, 5) and (1, 3, 35).
       - r = 7: only i_0 = 7 (pos(k) = 7) and i_0 = 1 (pos(k) = 49). Cases (α, i_0, pos(56)) =
         (1, 7, 7) and (3, 1, 49).
       In each case pos(k) is r or 7r = k − r.
    7. (pos(k) = 7r is impossible: the slice of T_r.) By step 2 the positions r, 2r, …, 8r = k
       carry exactly the 8 multiples r·j (j ∈ [8]) of r in [k], so ω(t) = σ(tr)/r is a
       permutation of [8], and a WCS by the argument of step 3 (with r in place of s^b).
       ω(8) = σ(k)/r = 1 and, if pos(k) = 7r, ω(7) = k/r = 8. Then, for ω: T^ω_4 is the class of
       7 mod 4 inside [8], i.e. {3, 7} (A6.0 (a) for ω, 4 ∈ [2, 8], 4 ∣ ω(7)). T^ω_3 has
       ⌊8/3⌋ = 2 points and lies in [3, 6] by A6.1 for ω (8 mod 3 = 2 < t and 2 < 9 − t); a
       class mod 3 with 2 points in [3, 6] is {3, 6}. So 3 ∈ T^ω_3 ∩ T^ω_4 and 12 ∣ ω(3) ≤ 8:
       contradiction. This closes (2, 5, 21) for k = 24, (1, 3, 35) for k = 40 and (3, 1, 49) for
       k = 56.
    8. (pos(k) = r: the three remaining cases.) Here i_0 = r, and for j ≤ 3, T_{2^j} is the class
       of r mod 2^j inside [k] (A6.0 (a); 2^j ∣ σ(r) = k).
       - k = 24, (α, i_0) = (1, 3): T_4 = {i ∈ [24] : i ≡ 3 (mod 4)} and T_3 = {3, 6, …, 24}
         (step 2). T_5 has ⌊24/5⌋ = 4 points, all in [5, 20] by A6.1 (24 mod 5 = 4); its least
         element c satisfies c ≥ 5 and c ≤ 5 (a class mod 5 meets [1, 5]), so
         T_5 = {5, 10, 15, 20}. Position 15 is ≡ 3 (mod 4) and a multiple of 3 and of 5, so
         60 ∣ σ(15) ≤ 24: contradiction.
       - k = 40, (α, i_0) = (2, 5): T_8 = {5, 13, 21, 29, 37}. T_7 has ⌊40/7⌋ = 5 points, all in
         [6, 35] by A6.1 (40 mod 7 = 5), so its least element c ∈ {6, 7} and T_7 is
         {6, 13, 20, 27, 34} or {7, 14, 21, 28, 35}. Either meets T_8 (in 13, resp. 21), so 56
         divides a value ≤ 40: contradiction.
       - k = 56, (α, i_0) = (1, 7): T_4 = {i ∈ [56] : i ≡ 3 (mod 4)}. T_3 has ⌊56/3⌋ = 18 points,
         all in [3, 54] by A6.1 (56 mod 3 = 2), so its least element is 3 and T_3 = {3, 6, …, 54}.
         Every position in T_3 ∩ T_4 carries a multiple of 12, so T_3 ∩ T_4 ⊆ T_12. But
         T_3 ∩ T_4 = {i ∈ [56] : i ≡ 3 (mod 12)} = {3, 15, 27, 39, 51} has 5 points, while
         |T_12| = ⌊56/12⌋ = 4 (A6.0 (a)): contradiction. ∎ (ii)
    - *Edge cases audited.* Step 1: r, s prime and distinct; r² ∤ k. Step 3: s^b ≤ k needs
      r ≥ 2; υ has length r ≥ 2, so its ends differ; A6.3 needs r a prime (power). Step 4:
      s^{α+1} is used only when α < b (for α = b, i_0 ≡ 1 mod s^b and i_0 ∈ [1, s^b] give
      i_0 = 1, which step 5 does not need). Step 5 uses r > s^b twice (r ∤ i_0, and
      s^b − i_0 < r); for r < s^b both alternatives can occur (step 6). r = 2 cannot satisfy
      r > s^b, so in (i) r is odd. Step 7: ω has length 8 and the moduli used (3, 4) are in
      [2, 8]. Step 8: each T_m used has m ∈ [2, k], and the lcm of the moduli of the classes forced to
      meet exceeds k (lcm(3, 4, 5) = 60 > 24, lcm(7, 8) = 56 > 40), resp. the count 5 ≠ 4 (k = 56). A7.1 is not used: step 1 alone
      fixes the end values, and step 3 replaces A7.4's use of A7.1 and of the slice of T_4.
      Hypotheses used: Def. 1.1 (the two slices), A6.0 (a), (b), A6.1 (window and corollary),
      A6.2, A6.3, uniqueness of the value 1, primality of r and s.
    - *Numerics.* [numerical, Python, not Lean] `search/weakly-consecutive/wc_sbr_check.py`
      reproduces the case lists of step 6 for k = 24, 40, 56 and finds none for 8r with
      r = 11, …, 31 (as step 5 says). It also checks step 3 in general form (no interior 1
      assumed: on every WCS of length s^b·r the values s^b and k sit at the two ends of T_{s^b})
      on all WCS of length 24, 40, 56, 88, 104, 136, 152, 184, 232, 248 (8r), 48, 80, 112, 176,
      208, 272 (16r), 96 (32·3), 189, 351, 513 (27r), and finds no WCS with an interior 1 for
      these k. The WCS are listed by `search/weakly-consecutive/wc_yform_search.py` (prime-by-prime
      search over Y mod q^e in the single-residue form of A6.4, leaves re-checked against
      Def. 1.1); it reproduces N(k) for k ≤ 23 (the earlier enumeration) and k = 24, 25 (N = 2,
      4; a plain backtracking run, not committed, agreed), and finds no WCS with an interior 1 for any k ≤ 100.
      Its completeness rests on A6.4 [own argument, unreviewed]. These runs are consistent with
      A7.6 but not part of the proof.
    - *Remaining gap: k = s^b·r, s ∣ r − 1, b ≥ 3, r < s^b, k ≠ 8r.* [conjecture] Steps 1–5
      leave the cases (α, i_0, pos(k)) with i_0 as in step 4 and r ∣ pos(k) ∈
      {i_0, i_0 + k − s^b}. For k ≤ 100 these k are 48 = 16·3, with cases (1, 3, 3),
      (1, 7, 39), (1, 15, 15), (2, 13, 45), (3, 9, 9), (4, 1, 33); 80 = 16·5, with (1, 11, 75),
      (1, 15, 15), (2, 5, 5), (4, 1, 65); and 96 = 32·3, with ten cases (lists from
      `wc_sbr_check.py`). Steps 7–8 are ad hoc: step 7 uses that a WCS of length 8 ending with 1
      cannot have 8 at position 7, and step 8 a collision of two explicit classes in each case.
      Neither was generalized. What would close the family: a general form of step 7 (where can
      s^b sit in a WCS ω of length s^b ending with 1, with pos(k) = r·t forcing ω(t) = s^b),
      together with a uniform replacement for step 8. Not found in this stage. A7.3 (a) and the
      b = 2 exceptions (e.g. 26533) are not touched.
    - *Update 2026-11-28 (later).* Closed for 16r by A7.7 by a different route (steps 6–8 are not
      generalized; A7.7 uses only the classes T_2 and T_r fixed by the end values).
  - **A7.7. k = 2^b·r with r ≡ 2 (mod 3), and every k = 16r (2026-11-28, #68).** [Lean]
    `WeaklyConsecutive2BR.conjecture_5_2_two_pow_mul_r` (i), `conjecture_5_2_48_112_208` (ii), and
    `conjecture_5_2_sixteen_mul` (Corollary) (#124).
    *Let r be an odd prime, b ≥ 1 and k = 2^b·r. (i) If r ≡ 2 (mod 3), every WCS of length k has
    σ(1) = 1 or σ(k) = 1. (ii) The same holds for k = 48, 112 and 208. Hence, with (i) for
    r = 5, 11 and A7.6 (i) for r ≥ 17, Conjecture 5.2 holds for every k = 16r, r an odd prime.*
    Newly covered by (i) (not in A7.2, A7.4–A7.6; first proof in these notes): the k = 2^b·r with
    b ≥ 4, r < 2^b and r ≡ 2 (mod 3), e.g. 80, 176 (16r), 160, 352, 544, 736, 928 (32r), 320,
    704, 1088, … (64r); by (ii), 48, 112, 208. For b ≤ 3, (i) only re-proves cases of A7.2
    (b = 1), A7.4 and A7.6. The new ingredient compared with A7.6: its steps 3–8 are not used.
    Only the two classes fixed by the end values are used, T_2 = the odd positions and T_r = the
    multiples of r; their parity interaction (step 2) pins down T_3 and, for (ii), T_9 (and T_27, T_5 where needed). No GSK24
    lemma is used beyond those re-proved in A6.0.
    *Proof.* Suppose 1 < pos(1) < k. Throughout, for every n ≥ 1, |T_n| = ⌊k/n⌋ (σ is a
    bijection of [k] and T_n is the set of positions of the multiples of n in [k]; T_n = ∅ if
    n > k), and for coprime m, n, T_m ∩ T_n = T_{mn} (mn ∣ v ⇔ m ∣ v and n ∣ v).
    1. (End classes.) By A7.6 step 1 with s = 2 (it uses only A6.2's corollary, the factorization
       of k and reversal), we may assume σ(1) = 2^α (1 ≤ α ≤ b) and σ(k) = r. By A6.0 (a):
       T_2 is the class of 1 mod 2 (2 ∣ σ(1)), i.e. **T_2 = the odd positions**; T_r is the class
       of k ≡ 0 mod r, i.e. **T_r = {r, 2r, …, 2^b·r}**. As σ(1) = 2^α, position 1 lies in no T_q
       with q odd.
    2. (Parity lemma.) Let m ∈ [k] be odd. The odd points of T_m are T_2 ∩ T_m = T_{2m}, so there
       are exactly ⌊k/(2m)⌋ of them. In particular, if T_m = {m, 2m, …}, then N = ⌊k/m⌋ is even:
       the odd points are the mu with u ≤ N odd, ⌈N/2⌉ of them, while ⌊k/(2m)⌋ = ⌊N/2⌋.
    3. (Window.) For n ∈ [k], T_n is a class mod n with ⌊k/n⌋ points (A6.0 (a)); a class mod n
       whose least element c ∈ [1, n] has c ≤ k mod n has ⌊k/n⌋ + 1 points in [k] (namely c + jn,
       0 ≤ j ≤ ⌊k/n⌋), so **the least element of T_n lies in (k mod n, n]** (also A6.1).
    *Proof of (i).* r ≡ 2 (mod 3), so r ≥ 5, 3 ∤ k and 3 ∈ [k]. By step 1, 1 ∉ T_3, so T_3 is the
    class of 0 or of 2 mod 3.
    4. (b even.) 2^b ≡ 1, so k ≡ 2 (mod 3), and by step 3 the least element of T_3 is 3:
       T_3 = {3, 6, …}. Then T_{3r} = T_3 ∩ T_r = {3r, 6r, …} with N = ⌊k/(3r)⌋ = (2^b − 1)/3
       points; 3N = 2^b − 1 is odd, so N is odd, against step 2 (m = 3r).
    5. (b odd.) 2^b ≡ 2, so k ≡ 1 (mod 3). If T_3 = {3, 6, …}, then N = ⌊k/3⌋ = (k − 1)/3 is odd
       (k − 1 is odd), against step 2 (m = 3). If T_3 is the class of 2 mod 3, then
       T_{3r} = T_3 ∩ T_r = {ru : 1 ≤ u ≤ 2^b, ru ≡ 2 (mod 3)} = {ru : u ≤ 2^b, u ≡ 1 (mod 3)}
       (as r ≡ 2), which has (2^b + 1)/3 points (u = 1, 4, …, 2^b − 1), while
       |T_{3r}| = ⌊2^b/3⌋ = (2^b − 2)/3: contradiction. ∎ (i)
    *Proof of (ii).* Steps 1–3 hold.
    6. (k = 48, r = 3.) T_3 = T_r = {3, 6, …, 48}. T_9 ⊆ T_3 is a class mod 9 with least element
       in (48 mod 9, 9] = (3, 9] (step 3) divisible by 3: 6 or 9. If 9: T_9 = {9, 18, …, 45}, and
       N = ⌊48/9⌋ = 5 is odd, against step 2. If 6: T_9 = {6, 15, 24, 33, 42}. T_27 ⊆ T_9 has
       ⌊48/27⌋ = 1 point, in (48 mod 27, 27] = (21, 27] (step 3) and ≡ 6 (mod 9): T_27 = {24}.
       T_5 has least element in (48 mod 5, 5] = (3, 5]. If 5: 15 ∈ T_5 ∩ T_9 ∩ T_2 (15 is odd), so
       90 ∣ σ(15) ≤ 48. If 4: 24 ∈ T_5 ∩ T_27, so 135 ∣ σ(24) ≤ 48. Contradiction.
    7. (k = 112, r = 7.) 112 ≡ 1 (mod 3) and 1 ∉ T_3 (step 1), so T_3 is the class of 0 or 2
       mod 3. If 0: N = ⌊112/3⌋ = 37 is odd, against step 2. If 2: T_9 ⊆ T_3 has least element in
       (112 mod 9, 9] = (4, 9] (step 3) and ≡ 2 (mod 3): 5 or 8. Class 5 mod 9 contains 77, class
       8 mod 9 contains 35; both are odd multiples of 7, so they would lie in
       T_2 ∩ T_7 ∩ T_9 = T_126 = ∅ (126 > 112). Contradiction.
    8. (k = 208, r = 13.) As in step 7, 208 ≡ 1 (mod 3) and N = ⌊208/3⌋ = 69 is odd, so T_3 is
       the class of 2 mod 3. T_9 has least element in (208 mod 9, 9] = (1, 9] and ≡ 2 (mod 3): 2,
       5 or 8. Class 2 mod 9 contains 65 and class 8 mod 9 contains 143, odd multiples of 13, which
       would lie in T_{2·9·13} = T_234 = ∅. Class 5 mod 9: T_27 ⊆ T_9 has least element in
       (208 mod 27, 27] = (19, 27] and ≡ 5 (mod 9), so T_27 = {23, 50, 77, 104, 131, 158, 185};
       its odd points 23, 77, 131, 185 form T_54 (step 2), but |T_54| = ⌊208/54⌋ = 3.
       Contradiction. ∎ (ii)
    - *Corollary.* Conjecture 5.2 holds for every k = 16r, r an odd prime: r ≥ 17 by A7.6 (i)
      (r > 16 = 2^4), r ∈ {5, 11} by (i), r ∈ {3, 7, 13} by (ii). [Lean]
      `WeaklyConsecutive2BR.conjecture_5_2_sixteen_mul` (#124).
    - *Edge cases audited.* Step 1: r odd, so 2 and r are distinct primes as A7.6 step 1 needs;
      α ≥ 1, so 1 ∈ T_2. Step 2: m odd gives gcd(2, m) = 1; when 2m > k, ⌊k/(2m)⌋ = 0 and the
      argument still applies (T_{2m} = ∅). Step 3 needs n ∈ [k] for A6.0 (a); every modulus whose
      least element is located (3, 9, 27, 5) is ≤ k; the moduli 3r, 54, 126, 234 are used only
      through |T_n| = ⌊k/n⌋, valid for every n ≥ 1. (i) with b = 1: 3r > k, so |T_{3r}| = 0, and
      the count (2 + 1)/3 = 1 (b odd) still contradicts it (b = 1 is anyway squarefree, A7.2). In
      step 5, r ≡ 2 is what makes u ≡ 1 (mod 3); for r ≡ 1 with b even (the case k ≡ 1 mod 3)
      the class of 2 mod 3 passes the count (u ≡ 2 (mod 3), (2^b − 1)/3 = ⌊2^b/3⌋ points), which
      is why (ii) needs T_9 for k = 112, 208. Residues checked: 77 ≡ 5, 35 ≡ 8, 65 ≡ 2, 143 ≡ 8 (mod 9); 185 + 27 > 208.
      The interior hypothesis enters only through step 1 (it makes T_2 the odd positions and T_r
      the multiples of r). Hypotheses used: Def. 1.1 (through A6.0 (a)), A6.0 (a), (b), A6.1
      (corollary, inside A6.2), A6.2, uniqueness of the value 1, primality of r. A Lean target:
      (i) needs only A6.0 (a), (b) and A6.2 plus arithmetic mod 3 and mod 2.
    - *Numerics.* [numerical, Python, not Lean] `search/weakly-consecutive/wc_16r_cert.py`
      (constraint propagation on the classes T_Q, Q ≤ k a prime power, using only consequences
      of A6.0 (a): class sizes, nesting, F(i) ≤ k for the product F(i) of the fixed prime powers
      whose class contains i, intersection counts, and the known values). Mode `prop`: every case
      (α, i_0, pos(k)) of A7.6 steps 1–5 for k = 48, 80, 112, 176, 208 and for 32r (r < 32)
      dies by propagation alone. Mode `weak` (only the input of step 1, no case split): every
      k = 2^b·r with r an odd prime, r < 2^b and k ≤ 1100 (29 values, e.g. 96, 224, 416, 448,
      608, 832, 896, 992, 192, 384, 768) dies by propagation alone (about one to two minutes in total).
      Each elimination is a valid inference, so these runs are an exact check of those k, but a
      computer check in Python, not Lean, and not part of the proof of (i)–(ii).
    - *Failed first: a general form of A7.6 step 7.* Step 7 used that a WCS ω of length 8 ending
      with 1 cannot have ω(7) = 8. For length 16 the analogue is false: ω = (2, 3, …, 16, 1) is a
      WCS (it is λ(1 + i) in the form of A6.4; directly, T_m^ω = {m − 1, 2m − 1, …} for every
      m ∈ [2, 16], since 17 is prime) with ω(16) = 1 and ω(15) = 16. [own argument, unreviewed]
      So the slice of T_r alone cannot exclude pos(k) = k − r for 16r; A7.7 avoids slices.
    - *Remaining gap: k = 2^b·r with r ≡ 1 (mod 3) or r = 3, r < 2^b, b ≥ 5* (smallest 96, 192,
      224, 384, 416). [conjecture] The `weak` run closes those with k ≤ 1100 [numerical, Python,
      not Lean], but no uniform argument was found: for b odd and r ≡ 1, steps 2–3 give
      T_3 = {3, 6, …} and nothing more (both parity counts are even); for b even and r ≡ 1, T_3
      is the class of 2 mod 3, and the T_9 step of (ii) depends on k mod 9 and on which classes
      mod 9 contain odd multiples of r (for 832 = 64·13 propagation needs T_27); for r = 3 the
      chain T_9 ⊇ T_27 ⊇ … and T_5 is needed (48, 96). The step that would close the family: a
      uniform form of the parity step along the chain T_3 ⊇ T_9 ⊇ T_27 ⊇ … (where step 2's
      counts first fail). Odd s (27r with 3 ∣ r − 1, r < 27: 189, 351, 513), A7.3 (a) and the
      b = 2 exceptions (e.g. 26533) are not touched.
  - **A7.8. k = 32r for r ∈ {3, 7, 13, 19, 31}, and every k = 32r (2026-11-29, #68).** [Lean]
    `WeaklyConsecutive32R.conjecture_5_2_32r` and, for the Corollary,
    `conjecture_5_2_thirty_two_mul` (#142).
    *Let k = 32r with r ∈ {3, 7, 13, 19, 31}. Every WCS of length k has σ(1) = 1 or σ(k) = 1.
    Hence, with A7.7 (i) for r ∈ {5, 11, 17, 23, 29} (the odd primes r < 32 with r ≡ 2 (mod 3))
    and A7.6 (i) for r ≥ 37 (r > 32 = 2^5), Conjecture 5.2 holds for every k = 32r, r an odd
    prime.* The five k are 96, 224, 416, 608, 992; they are in the remaining gap of A7.7 and in
    no earlier result of these notes (first proof in these notes; the `weak` run of
    `wc_16r_cert.py` already closed them numerically). Coverage: the odd primes below 32 are
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31; those ≡ 2 (mod 3) are 5, 11, 17, 23, 29, the rest are
    the five above; every odd prime r ≥ 37 has r > 32. No uniform argument: each k gets a short
    hand certificate built from A7.7 steps 1–3 only.
    *Proof.* Suppose 1 < pos(1) < k. As in A7.7, |T_n| = ⌊k/n⌋ for every n ≥ 1 and
    T_m ∩ T_n = T_{mn} for coprime m, n.
    1. (Input.) A7.7 step 1 (b = 5): up to reversal, σ(1) = 2^α (α ≥ 1), σ(k) = r,
       **T_2 = the odd positions**, **T_r = the multiples of r**, and position 1 lies in no T_q
       with q an odd prime, hence in no T_Q with Q a power of an odd prime (T_Q ⊆ T_q).
    2. (Candidates.) Let Q = q^e ≤ k be a power of a prime q. By A6.0 (a), T_Q is the class mod Q
       of its least element c ∈ [1, Q]; by A7.7 step 3 (window), c ∈ (k mod Q, Q]; T_Q ⊆ T_{Q/q}
       gives c ≡ (the class of T_{Q/q}) mod Q/q when e ≥ 2; and c ≠ 1 when q is odd (step 1).
       Each step below lists the candidates c allowed by these conditions and kills all but at
       most one.
    3. (Kills.) A candidate c for T_Q is killed by either witness:
       - *hit* "i ∈ c_1 mod M_1, …, c_t mod M_t": the M_j are pairwise coprime, each class
         c_j mod M_j is T_{M_j} (already fixed, or the candidate T_Q itself), and i ∈ [k] lies in
         all of them; then M_1⋯M_t ∣ σ(i), so σ(i) ≥ M_1⋯M_t > k: impossible.
       - *count* "|c_1 mod M_1 ∩ … ∩ c_t mod M_t| = n ≠ ⌊k/M⌋": same conditions on the classes,
         M = M_1⋯M_t; the intersection is T_M, so it has ⌊k/M⌋ points in [k], not n. (With
         T_2 and T_m, m odd, this is A7.7 step 2, the parity lemma.)
       If every candidate for some T_Q is killed, there is no WCS with an interior 1.
    Below, "c mod M" is the class of c inside [k] (a set of positions). For r ≠ 3, r ≡ 1 (mod 3)
    and 2^5 ≡ 2, so k ≡ 2 (mod 3), the window for T_3 is (2, 3] and **T_3 = 0 mod 3**; for r = 3,
    T_3 = T_r = 0 mod 3.
    4. (k = 224 = 32·7.) T_9: window (224 mod 9, 9] = (8, 9], so c = 9 only. Kill 9 (count):
       0 mod 9 ∩ odd ∩ 0 mod 7 = odd multiples of 63 in [224] = {63, 189}, 2 ≠ ⌊224/126⌋ = 1.
       No candidate: contradiction.
    5. (k = 416 = 32·13.)
       - T_9: window (2, 9], ≡ 0 (mod 3): 3, 6, 9. Kill 3 (count): 3 mod 9 ∩ 0 mod 13 =
         {13u : u ≤ 32, u ≡ 3 (mod 9)} (13 ≡ 4 and 4·3 ≡ 3 mod 9) = {39, 156, 273, 390}, 4 ≠
         ⌊416/117⌋ = 3. Kill 9 (count): odd multiples of 117 = {117, 351}, 2 ≠ ⌊416/234⌋ = 1.
         **T_9 = 6 mod 9.**
       - T_27: window (416 mod 27, 27] = (11, 27], ≡ 6 (mod 9): 15, 24. Kill 15 (count):
         15 mod 27 = {15 + 27j : 0 ≤ j ≤ 14}, odd for j even: 8 ≠ ⌊416/54⌋ = 7.
         **T_27 = 24 mod 27.**
       - T_81: window (416 mod 81, 81] = (11, 81], ≡ 24 (mod 27): 24, 51, 78. Kill 51 (count):
         51 mod 81 = {51, 132, 213, 294, 375}, odd points 51, 213, 375: 3 ≠ ⌊416/162⌋ = 2.
         Kill 78 (hit): 78 = 6·13 ∈ 78 mod 81, 0 mod 13; 81·13 = 1053 > 416.
         **T_81 = 24 mod 81 = {24, 105, 186, 267, 348}.**
       - T_5: window (416 mod 5, 5] = (1, 5]: 2, 3, 4, 5. Kill 5 (hit): 105 ∈ 0 mod 5, 24 mod 81,
         odd; 5·81·2 = 810 > 416. Kill 2 (hit): 267 ∈ 2 mod 5, 24 mod 81 (267 = 243 + 24), odd;
         810 > 416. Kill 3 (hit): 78 ∈ 3 mod 5, 24 mod 27 (78 = 54 + 24), 0 mod 13;
         5·27·13 = 1755 > 416. Kill 4 (count): 4 mod 5 ∩ 0 mod 3 = {3u : u ≤ 138, u ≡ 3 (mod 5)}
         (u = 3, 8, …, 138): 28 ≠ ⌊416/15⌋ = 27. No candidate: contradiction.
    6. (k = 608 = 32·19.)
       - T_9: window (608 mod 9, 9] = (5, 9], ≡ 0 (mod 3): 6, 9. Kill 9 (count): odd multiples of
         171 = {171, 513}, 2 ≠ ⌊608/342⌋ = 1. **T_9 = 6 mod 9.**
       - T_5: window (608 mod 5, 5] = (3, 5]: 4, 5. Kill 5 (hit): 285 = 15·19 ∈ 0 mod 5, 6 mod 9
         (285 = 279 + 6), odd, 0 mod 19; 5·9·2·19 = 1710 > 608. Kill 4 (hit): 114 = 6·19 ∈
         4 mod 5, 6 mod 9 (114 = 108 + 6), 0 mod 19; 5·9·19 = 855 > 608. No candidate:
         contradiction.
    7. (k = 992 = 32·31.)
       - T_9: window (992 mod 9, 9] = (2, 9]: 3, 6, 9. Kill 3 (count): 3 mod 9 ∩ 0 mod 31 =
         {31u : u ≤ 32, u ≡ 3 (mod 9)} (31 ≡ 4) = {93, 372, 651, 930}, 4 ≠ ⌊992/279⌋ = 3.
         Kill 9 (count): odd multiples of 279 = {279, 837}, 2 ≠ ⌊992/558⌋ = 1. **T_9 = 6 mod 9.**
       - T_5: window (992 mod 5, 5] = (2, 5]: 3, 4, 5. Kill 5 (hit): 465 = 15·31 ∈ 0 mod 5,
         6 mod 9 (465 = 459 + 6), odd, 0 mod 31; 5·9·2·31 = 2790 > 992. Kill 4 (hit):
         744 = 24·31 ∈ 4 mod 5, 6 mod 9 (744 = 738 + 6), 0 mod 31; 5·9·31 = 1395 > 992.
         **T_5 = 3 mod 5.**
       - T_25: window (992 mod 25, 25] = (17, 25], ≡ 3 (mod 5): 18, 23. Kill 18 (hit):
         93 = 3·31 ∈ 18 mod 25, 0 mod 3, odd, 0 mod 31; 25·3·2·31 = 4650 > 992. Kill 23 (count):
         23 mod 25 = {23 + 25j : 0 ≤ j ≤ 38}, odd for j even: 20 ≠ ⌊992/50⌋ = 19.
         No candidate: contradiction.
    8. (k = 96 = 32·3.)
       - T_9: window (96 mod 9, 9] = (6, 9], ≡ 0 (mod 3): 9 only. **T_9 = 0 mod 9.**
       - T_27: window (96 mod 27, 27] = (15, 27], ≡ 0 (mod 9): 18, 27. Kill 27 (count): odd
         multiples of 27 = {27, 81}, 2 ≠ ⌊96/54⌋ = 1. **T_27 = 18 mod 27 = {18, 45, 72}.**
       - T_5: window (96 mod 5, 5] = (1, 5]: 2, 3, 4, 5. Kill 5 (hit): 45 ∈ 0 mod 5, 18 mod 27,
         odd; 5·27·2 = 270 > 96. Kill 2 (hit): 72 ∈ 2 mod 5, 18 mod 27; 5·27 = 135 > 96. Kill 3
         (hit): 18 ∈ 3 mod 5, 18 mod 27; 135 > 96. **T_5 = 4 mod 5.**
       - T_25: window (96 mod 25, 25] = (21, 25], ≡ 4 (mod 5): 24 only. **T_25 = {24, 49, 74}.**
       - T_7: window (96 mod 7, 7] = (5, 7]: 6, 7. Kill 7 (hit): 49 ∈ 0 mod 7, 24 mod 25, odd;
         7·25·2 = 350 > 96. Kill 6 (hit): 27 ∈ 6 mod 7, 0 mod 9, odd; 7·9·2 = 126 > 96.
         No candidate: contradiction. ∎
    - *Corollary.* Conjecture 5.2 holds for every k = 32r, r an odd prime: r ≥ 37 by A7.6 (i)
      (r > 32 = 2^5), r ∈ {5, 11, 17, 23, 29} by A7.7 (i) (b = 5), r ∈ {3, 7, 13, 19, 31} by
      A7.8. [Lean] `WeaklyConsecutive32R.conjecture_5_2_thirty_two_mul` (#142), which uses
      A7.7 (i) `WeaklyConsecutive2BR.conjecture_5_2_two_pow_mul_r` (#124) and A7.6 (i)
      `WeaklyConsecutiveSBR.conjecture_5_2_s_pow_mul_r` (#110).
    - *Edge cases audited.* Every modulus Q whose least element is located (3, 9, 27, 81, 5, 25,
      7) is ≤ k, so A6.0 (a) and the window apply and T_Q ≠ ∅. The moduli of count witnesses
      (15, 50, 54, 117, 126, 162, 234, 279, 342, 558) are used only through |T_n| = ⌊k/n⌋
      (valid for every n ≥ 1), and each is a product of pairwise coprime moduli of fixed
      classes or of the candidate, so the intersection is T_n. In every hit the moduli are
      powers of distinct primes, and each class is a fixed T_M or the candidate. No window
      used contains 1 (k mod Q ≥ 1 for every Q stepped), so the condition c ≠ 1 is never
      needed. The candidate lists are complete: every c in the window that meets nesting is
      listed (checked again by the script). For r = 3, T_r = T_3 is the parent of T_9.
      T_2 = odd positions needs α ≥ 1 (A7.7 step 1). The interior hypothesis enters only
      through step 1. Hypotheses used: those of A7.7 steps 1–3 (Def. 1.1 via A6.0 (a), reversal
      A6.0 (b), A6.1, A6.2), uniqueness of the value 1, primality of r.
    - *Numerics.* [numerical, Python, not Lean] `search/weakly-consecutive/wc_32r_cert.py`
      (`python -I search/weakly-consecutive/wc_32r_cert.py`, under a second) re-checks each
      step above: the candidate list of each T_Q (window, nesting, c ≠ 1), and for each kill the
      coprimality, the memberships and product > k (hit) or the intersection count (count). For
      416 it also fixes T_243 = {186}, which the proof does not need. Not part of the proof.
    - *Remaining gap.* 2^b·r with r ≡ 1 (mod 3) or r = 3, r < 2^b, b ≥ 6 (192, 384, 448, 768,
      832, …), uniformly; odd s with b ≥ 3, s ∣ r − 1, r < s^b (e.g. 189, 351, 513, 567, …); A7.3 (a); the b = 2 exceptions (e.g. 26533).
      [conjecture] (k ≤ 1100 with s = 2 closed numerically, A7.7 Numerics.) The certificates
      use T_3, T_9, T_27, T_81, T_5, T_25, T_7 with no common pattern, so A7.8 does not suggest
      the uniform step.
- **A8. Citation check (#80) (2026-11-27).** Finishing item 2 for A6.1–A6.3 and A7.1–A7.2. Each
  [GSK24] ingredient these steps used is now re-proved in the notes, so none is cited; the only
  thing taken from the paper is Definition 1.1 itself (the statement of the problem, quoted
  verbatim in Literature item 1). No fetch of arXiv:2401.09497 was needed. All re-proofs are
  [own argument, unreviewed].
  - *A6.1 (window lemma).* Uses: T_m is the class of i mod m with ⌊k/m⌋ points ([GSK24] Lemma 2.2,
    direction WCS ⇒ classes): re-proved in A6.0 (a). Reversal ([GSK24] Rule 3): re-proved in
    A6.0 (b). Lemma 2.3: not used (A6.1 is its own derivation; the relation to Lemma 2.3 read with
    m ∣ x is a remark). Corollary σ(1), σ(k) ∣ k: from A6.1 only.
  - *A6.2 (coprime ends).* Uses: positions 1 and k in T_h are congruent mod h (Lemma 2.2):
    A6.0 (a), with h ∈ [2, k] checked; σ(1) ∣ k: A6.1. Nothing cited.
  - *A6.3 (prime powers).* Uses A6.2 and uniqueness of the value 1 only. Nothing cited.
  - *A7.1 (slice lemma).* (i) T_d is the class of 1 mod d (Lemma 2.2): A6.0 (a). (ii) the slice τ is
    a WCS ([GSK24] Lemma 2.4 for the slice through position 1): re-proved in (ii) from Def. 1.1,
    so the reading m = k of Lemma 2.4 (Literature item 5) is not needed. (iii) e ∣ K: A6.1's
    corollary applied to τ. (iv) congruence of positions k − d + 1 and k mod g (Lemma 2.2):
    A6.0 (a). Mirror: reversal, A6.0 (b). Lemma 2.3: not used (the old label listed it because
    A6.1 is its relative). Nothing cited.
  - *A7.2 (k = r·s^b, s ∤ r − 1).* Uses A6.2, reversal (A6.0 (b)), A7.1 and the factorization of k.
    Lemma 2.2 enters only through A6.0; Lemma 2.3 is not used. Nothing cited.
  - *Checked edge cases.* k = 1 (no m ∈ [2, k]; A6.3 trivial); m = k in A6.0 (T_k a singleton);
    m = 1 (T_1 = [k]); in A7.1, d = k (K = 1) is excluded by d·d′ ∣ k, d′ ≥ 2, so K ≥ 2 and
    τ(K) ≠ τ(1) = 1; the gcds h, g in A6.2 and A7.1 (iv) are ≤ k, so A6.0 applies to them. Author's
    re-check, not a /review: no error found in A6.1–A6.3, A7.1–A7.2.
  - *Not covered by this check.* The other rows of the Claims ledger that cite [GSK24] (A3, A4,
    A6.4, and the paper's own claims in Literature) keep their labels.

## Review

### 2026-11-25: literature stage, `/review` (two independent subagents)

Mathematics reviewer (brute-forced every claim for k ≤ 23 and checked them by hand): no blocking
problems. Two wording findings, both fixed:
- M1. A3: "T_p = {pos(p), pos(p) ± p}" read as three elements. Fixed: T_p = {ρ, ρ + p} with
  ρ ∈ (k − 2p, p] and pos(p) ∈ {ρ, ρ + p}.
- M2. A2: "as residue classes mod mn they meet" was imprecise. Fixed: the classes mod m and mod n
  meet in a residue class mod mn, which has no point in [k].

Claims and citation reviewer (checked the quotes against the arXiv HTML, plus Table 2 and OEIS
A395372): seven wording findings, all fixed:
- C1. The verdict and LEDGER said no citing work was found, but OEIS A395372 links the paper.
  Fixed in both places.
- C2. The quote of Conjecture 5.3 dropped "in other words". Restored.
- C3. "p. 12" for Conjecture 5.2 was not checked against the PDF. Dropped.
- C4. The §4 summary said only "how large N(k) can be", but Thm 4.8 is about small values. Fixed.
- C5. The claims-ledger row for large primes lacked p ≤ k. Fixed to p ∈ (k/2, k].
- C6. "[idea]" is not a claim label. Replaced with "(a suggestion, not a claim)".
- C7. The Rule 1 summary omitted its SS4 setting. Added a caveat pointing to the paper.

The search was not re-run by the reviewer; the openness verdict stays limited to the stated
scope.

### 2026-11-25: attack stage (A6), `/review` (two independent subagents)

Mathematics reviewer (re-derived A6.1–A6.4 and re-ran a brute force for k ≤ 14 that matched every
number it covers): no mathematical error. Five wording findings, all fixed:
- M1. Preamble: the Lemma 2.2 sketch also needs that every residue class mod m has ≥ ⌊k/m⌋ points
  in [k]. Added.
- M2. A6.1: it is Lemma 2.3 extended from pos(m) to the whole class T_m, not Lemma 2.3 itself.
  Reworded.
- M3. A6.5: "full system" was undefined and its equivalence to WCS unproved. Defined, and the
  one-line proof via the A6.4 window criterion added.
- M4. A6.5: the search ranges of the relaxations were not stated. Stated what is known; the range of
  the primes-only run was not recorded, so the note says so instead of guessing.
- M5. A6.5: the gap omitted the numerical status. Added (k ≤ 23 here; [GSK24] reports k ≤ 500),
  and d·d′ ∣ k.

Claims reviewer: one blocking finding and three wording findings, all fixed:
- C1 (blocks). LEDGER row WC1a said prime-power k "done". Now "own argument, unreviewed".
- C2. "Any proof must use …" and "a proof … needs the prime-power pairs" over-read the numerics on
  one relaxation. Weakened to statements about that relaxation.
- C3. The ledger row said the window criterion was enumerated separately. It was not; row now
  records only the Y-enumeration.
- C4. The k + 1 row rests on Lemma 2.2 too; label now includes it. A6.1 row now also cites
  Lemma 2.3, and reversal is justified from the definition.

### 2026-11-25: issue #52 (review points left open when PR #49 merged), `/review` (two independent subagents)

The seven points from the last reviewer-loop comment on PR #49, all fixed:
1. FIX. A3's second bullet had no ledger label. Now proved inline (⌊k/m⌋ = 2 and Lemma 2.2) and
   given its own ledger row, [own argument, unreviewed].
2. The m = k reading of Lemma 2.4 (and the reading of Lemma 2.3) is ours. Labelled
   [own argument, unreviewed] in the ledger and in Literature items 4 and 5.
3. "The intended reading is x = m" was too strong. Now: the argument works for every x with
   m ∣ x; used with x = m.
4. A3 never uses primality. Both bullets and the ledger row now state every m in the range.
5. "Pinned to a single position" holds only for values > k/2. A3's plan now says so.
6. A2's CRT sentence. Now says the CRT class mod mn can have one point in [k] and the WCS property
   is what empties it.
7. A4. The stronger induction form (lengths ≤ ⌊k/2⌋) is stated, in the prose and the ledger.

`/review` of these changes. Mathematics reviewer (brute force over all permutations, k ≤ 9; it used
the divisibility-class form, not Def. 1.1 verbatim): no problems; one nit (length 1 trivial).
Claims reviewer: three wording findings, all fixed:
- C1. A6.1 still said "Lemma 2.3 extended to the whole class", which now contradicts the m ∣ x
  reading. Reworded. (The historical M2 entry above is left as it was.)
- C2. The m ∣ x extension was only one sentence. It now says it is a corollary of the class count.
- C3 (with the mathematics nit). A4: added "length 1 is trivial".

### 2026-11-26: reviewer-loop comment on PR #63 (3 minor findings, all fixed)

- R1. A3 Plan said each v > k/2 "is pinned to a single position" and values in (k/3, k/2] "have
  two candidate positions". That overstates the bullets. Fixed: T_v is a singleton (pos(v) still
  free in [k − v + 1, v]); |T_v| = 2 with ρ ranging over (k − 2v, v].
- R2. Claims-ledger row for m ∈ (k/2, k] cited only Lemma 2.3; T_m = {σ^{-1}(m)} uses Lemma 2.2.
  Fixed: label now cites Lemmas 2.2, 2.3.
- R3. Claims-ledger row for Lemma 2.3 stated the window only for σ^{-1}(m). Fixed: now stated for
  every x with m ∣ x, as in Literature item 4 and A6.1.

### 2026-11-26: attack stage A7 (#68), `/review` (two independent subagents)

Nine wording and label findings, no mathematical error; all fixed:
1. Claims-ledger row for the remaining k lacked b ≥ 2 in "r·s^b with s ∣ r − 1". Fixed: b ≥ 2
   added, as in A7.3.
2. A7.3: "the sub-case closes only through a large prime" claimed no other route exists. Fixed:
   now "this argument closes the sub-case through a large prime".
3. A7.3 k = 12 hand check: the window for 9 left {6, 9} without excluding 9, and "last odd
   position" for 10 was wrong. Fixed: σ(9) = 6 (T_6 = {3, 9}, T_12 = {3}) and 9 is odd, so
   pos(9) = 6; position 5 is the only free odd position in [3, 10].
4. A7 intro: "pins the value" overstated A6.1. Fixed: "constrains the value".
5. LEDGER WC1a listed prime-power k (A6.3) as progress on two prime factors. Fixed: moved to its
   own row WC1c.
6. A7.1 and A7.2 (headers and claims-ledger rows) cited only the own argument. Fixed: labelled
   [preprint: GSK24, Lemmas 2.2, 2.3] + [own argument, unreviewed]; A7.1 also cites Lemma 2.4,
   re-proved inline.
7. A7.2 "Covered k ≤ 100" list was labelled own argument only. Fixed: own argument (A7.2) + list
   computed by `search/weakly-consecutive/wc_slice_check.py` [numerical, Python, not Lean].
8. LEDGER "Approaches that failed" said the slice constraints are satisfiable "in the uncovered
   cases" and k = 12 closes "only via" 7. Fixed: "in at least one uncovered case (k = 12,
   (4, 3))", and the hand check closes it "using" the singleton class of 7; "only" dropped (also
   in A7.3, see 2).
9. A6.5: the "full system is equivalent to WCS" parenthesis had no label. Fixed: the equivalence
   is [own argument, unreviewed], and the k ≤ 20 consequence that argument + [numerical, Python,
   not Lean].

### 2026-11-27: citation check (#80), `/review` (two independent subagents)

Mathematics reviewer (A6.0–A6.3, A7.1–A7.2, A8 against Def. 1.1; re-derived the covered k ≤ 100
list): no mathematical error, no silent use of a GSK24 result, A7.2's case split exhaustive.
Claims reviewer: every dropped GSK24 label rests on a re-proof in the notes; cross-references
resolve. Wording findings, all fixed:
1. A6.1 "blocks [i + jm]" are points, not blocks. Fixed.
2. A7.2 "Coprimality puts r and s in different ones" was compressed. Spelled out.
3. A7.2 hypotheses line "a Lean version needs Lemma 2.2" read as a citation. Now "the class lemma A6.0 (a)".
4. A6 header's "/review found no mathematical error" read as covering A6.0, added later. Scoped to A6.1–A6.5.
5. A8, A7.2 bullet contradicted A8's own statement that Lemma 2.3 is unused. Fixed.
6. A8 "No error found" read like a review finding. Now marked as the author's re-check.

### 2026-11-27: attack stage A7.4 (#68, k = 4r), `/review` (two independent subagents)

Mathematics reviewer: no mathematical error; every step, hypothesis (interior 1, d·d′ ∣ k, K ≥ 2,
coprimality), the slice construction and the edge cases (r = 2, 3, position collisions) checked;
`wc_4r_check.py` re-run. Claims reviewer: labels, the Lean coverage of k = 12
(`conjecture_5_2_le_16`), the script's scope and the uncovered-k lists all recomputed and correct.
Wording findings, all fixed:
1. A7.4 header said no GSK24 lemma is used beyond A6.0, but Lemma 2.4 (slices) is used, re-proved
   in A7.1 (ii) and step 3. Fixed: the sentence now names them. The A7.2 header ("see A8") is left
   as is: A8 records the A7.1 (ii) re-proof.
2. "20, 28, 44, … are new" read as a novelty claim; these k were already verified numerically
   (k ≤ 23 here, k ≤ 500 in [GSK24]). Fixed: "newly covered by a proof in these notes", with that
   caveat.
3. The e.g. lists after "(b) for k ≠ 4r" (notes A7.3 Update and LEDGER.md) included 36, 72, 100,
   which are family (a). Fixed: split into (a) and (b).
4. The original A7.3 list of uncovered k ≤ 100 still contained the 4r values. Fixed: marked as
   superseded for k = 4r by A7.4.

### 2026-11-27: attack stage A7.5 (#68, k = s²·r), `/review` (two independent subagents)

No mathematical error found; two wording points, both fixed:
1. Step 5 attributed T_{s²} = {j ≡ 1 − s (mod s²)} to step 2 alone, and the edge-case note said step 5
   does not use steps 3–4. Fixed: it comes from step 2 with A6.0 (a), as in step 3's first sentence;
   the note now says so.
2. `wc_s2r_check.py` defaulted to s < 200 (slow; did not finish in 120 s) while the claims cite s < 60.
   Fixed: the default bound is now 60, matching the stated output.

### 2026-11-27: proof page docs/weakly-consecutive/index.html (#83), `/review` (two independent subagents)

Reviewers saw only the page, the Literature section and the three Lean files. Both found no
mathematical error and nothing blocking; the claims reviewer confirmed every Lean name and quoted
statement against the source, no `sorry`/`axiom`/`native_decide`, the 11/14/7 counts and the list
of uncovered k ≤ 100; the mathematics reviewer re-ran the k ≤ 100 list and brute-forced the counts
for k ≤ 18. Nine wording points (one raised by both), all fixed in the page:
1. (both) Lemma 2 remark said the page's lemma is [GSK24, Lemma 2.3] "for every multiple of m, not
   just the value m", misdescribing the cited lemma, whose m is unbound. Fixed: "whose statement
   leaves m unbound; we read it as applying to every x with m ∣ x".
2. (maths) What remains open, case (b) as written contained k = 12, which Theorem 8 proves. Fixed:
   the open cases are stated for k > 16 with k = 12 noted as settled; "every 2^b·r > 16".
3. (claims) Lemma 5 step 2 carried a Lean chip for the slice τ being a WCS, which Lean never builds.
   Fixed: that part is labelled Own argument; the Lean chip is on "e ≥ 2 and e ∣ K" only, with the
   note on how Lean proves it.
4. (claims) Theorem 6 step 1 said "the other is s^β" under a Lean chip, but Lean
   (`s_dvd_of_not_r_dvd`) proves only s ∣ the other end. Fixed: the text says it is divisible by s
   (indeed a power of s, but only divisibility is used and only that is in Lean); steps 2–3 use
   s ∣ d′ instead of d′ = s^β.
5. (claims) Theorem 6 step 2 cited `reversal` for "we may assume σ(1) = r", but Lean does not reduce
   by symmetry. Fixed: the chip is `conjecture_5_2_r_mul_s_pow`, with a note that Lean treats the
   two orientations separately via `slice` and `slice_mirror` (checked: Slice.lean lines 196, 207).
   (The reviewer also mentioned Lemma 1 step 3; that step's `reversal` chip is on "R(σ) is a WCS",
   which `reversal` does prove, plus the elementary end swap; no change.)
6. (claims) Novelty said "OEIS (only [A395372] …)", but the search had nine hits, eight not opened.
   Fixed: "nine hits; only [A395372] concerns WCS …; the other eight were not opened".
7. (claims) The "In progress" label was not in the legend. Fixed: added.
8. (claims) Legend read "Own argument: written by us". Fixed: "written by Claude".
9. (claims) "Only m ∈ [2, k] matter" had no reason. Fixed: one-clause reason added (m = 0, ±1,
   sign, |m| > k).
No theorem statement or proof step in Lean changed, so no Lean re-check or second review was run.
Masthead Review line updated.

### Review of PR #107 (reviewer-loop on 05dd0a0, 2026-11-28)
1. (blocker, overclaim) Novelty said only A395372 "concerns WCS" although eight OEIS hits were not
   opened. Fixed: "only [A395372] was identified as concerning WCS (the other eight, well-known
   composition and ordering sequences, were not opened)".
2. LEDGER had no page-stage entry. Fixed: added "Page stage 2026-11-27 (#83/#107)".
3. Theorem 8 step 1 omitted the distinctness check in `pairOK` (`!(Nat.beq a b)`). Fixed: the step
   now states σ(i) ≠ σ(j) as part of the pair test.
4. s_m = k mod m clashed with the prime s from Theorem 6 on. Fixed: renamed the remainder ρ_m on
   the page (6 occurrences).
5. Masthead Review line. Fixed: it now also reports this pass.
No Lean or theorem statement changed.

### Review of PR #107 (reviewer-loop on 7f4acbd, 2026-11-28)
1. CI `check-pages.ps1` read `<code>native_decide</code>` (page lines 304, 593) as a cited Lean
   name. Fixed: both now plain text; `check-pages.ps1` reports CLEAN locally. Wording unchanged.

### 2026-11-28: Lean, reviewer-loop re-review of #106 (abb8ba4)

1. Earlier findings 1–3: resolved (reviewer's confirmation). No change.
2. MINOR: the A7.4 italic statement says "r ≥ 5 prime" while the Lean name covers every odd prime r.
   Rebutted, no change: the italic statement is the scope of the human proof (r = 3 comes from the
   k ≤ 16 enumeration instead), the next sentence and the label line name the Lean form, and the
   claims-ledger row already reads "(Lean: all odd primes r)".

### Reviewer findings on 4188f4f (PR #107, 2026-11-28)

1. Page `#in-progress` still said k = 4r is "not checked in Lean" and k = s²r "in progress, not
   merged", false since #106 merged. Fixed: the section is replaced by Theorem 9 (A7.5, k = s²·r,
   `WeaklyConsecutiveS2R.conjecture_5_2_s_sq_mul_r'`, statement quoted from the Lean file: r, s
   prime, r ≠ s, s ∣ r − 1, k = s²·r, and r ∤ s² − s + 1 or k = 63 or k = 2107) and Corollary 10
   (A7.4, `conjecture_5_2_four_mul`: r prime, r ≠ 2, k = 4r), each step with its Lean name
   (`reduce`, `core`, `conjecture_5_2_s_sq_mul_r`, `dvd_of_dvd_succ`, `conjecture_5_2_63`,
   `conjecture_5_2_2107`). Step 3 is written in the Lean route (window lemma at s² − s + 1 with
   modulus s²u), with a note that the notes use the slice; the direct A7.4 argument is mentioned as
   own argument, reviewed 2026-11-27, not the Lean route. Masthead (title, byline, abstract,
   Method, Lean, Review), the site index entry and the README title were updated to match; the
   unused "In progress" legend chip was removed.
2. `#open` listed 20, 28, 44, 63 as open and put every 2^b·r, b ≥ 2, in (b). Fixed: the open set
   is now LEDGER row WC1a: (a) a, b ≥ 2; (b) r·s^b with b ≥ 3, s ∣ r − 1; (c) b = 2 with
   r ∣ s² − s + 1 other than 12, 63, 2107 (smallest 26533 = 13²·157). Example lists recomputed by
   a Python check from the hypotheses of Theorems 4, 6, 8, 9: open k ≤ 100 with two prime factors
   are 24, 36, 40, 48, 56, 72, 80, 88, 96, 100; Theorem 9 adds 20, 28, 44, 52, 63, 68, 76, 92
   (next with s odd: 117, 171, 275, 279, 333); the b = 2 exceptions for s < 2000 are (s, r) =
   (2, 3), (3, 7), (7, 43), (13, 157), (67, 4423), …, and the step-5 search (m ∣ k + 1,
   m·s² > k, a multiple of m ≡ 1 − s mod s²) succeeds for 63 (m = 8, j = 16) and 2107 (m = 68,
   j = 680) and fails for 12 and 26533. The Corollary 7 note on uncovered k ≤ 100 now says which
   are in Theorem 9.
3. LEDGER "Page stage 2026-11-27 (#83/#107)" entry. Fixed: it now says the page presents A7.4 and
   A7.5 as [Lean], and the remaining-gap examples no longer include 63.
4. README Lean column lacked `WeaklyConsecutiveS2R.lean`. Fixed: added.
5. Novelty scope for k = 4r and k = s²r. Answered: the 2026-11-27 re-check searched the term
   "weakly consecutive", not particular k, and found nothing on Conjecture 5.2 for any k; it was
   repeated (arXiv, Stack Exchange, web) on 2026-11-28 with the same result (Literature, "Novelty
   re-check for the page revision"). The page's Novelty line now states exactly that scope.
No Lean changed. `check-pages.ps1`: CLEAN.

### Reviewer findings on 877cf97 (PR #107, 2026-11-28)

1. BLOCKER, masthead "Method" said Theorems 4, 6 and 9 are proved "without decide"; false for
   Theorem 9 (`conjecture_5_2_63`, `conjecture_5_2_2107` use `by decide` at S2R lines 240, 242,
   260, 262). Fixed: now "without a computer search: decide appears only for four fixed arithmetic
   facts in the cases k = 63 and 2107".
2. BLOCKER, abstract said the s²r family plus 63, 2107 "includes every k = 4r with r an odd prime";
   k = 12 is in neither (3 ∣ 2² − 2 + 1). Fixed: "every k = 4r with r ≥ 5 prime" (k = 12 is in the
   k ≤ 16 check, as the next sentence and Corollary 10's proof say).
3. MINOR, Lean counts named no files. Fixed: each count is now given with its file name.

### 2026-11-28: attack stage A7.6 (#68), `/review` (two independent subagents)

Mathematics reviewer (re-derived steps 1–8, ran `wc_sbr_check.py`): no blocking findings. Three
wording findings, all fixed: (1) step 1 cited A6.2, but the ends being ≥ 2 divisors of k is A6.2's
corollary: now says so. (2) step 8 audit said "m·m′ > k for the two classes"; for k = 24 three
classes meet: now "lcm of the moduli … lcm(3, 4, 5) = 60 > 24, lcm(7, 8) = 56 > 40". (3) "b = 1 is
squarefree" now says A7.2 applies with r, s swapped (r > s gives r ∤ s − 1).
Claims reviewer (ran both scripts; checked the open list k ≤ 100 from the stated coverage): no
blocking findings. Four wording findings, all fixed: (1) "new" in A7.6 and its ledger row read as
literature novelty (GSK24 checked k ≤ 500 by computer): now "not covered by A7.2 or A7.5 (first
proof in these notes)". (2) the "plain backtracking" cross-check of N(24), N(25) is not a
committed script: now marked as an uncommitted run. (3) the ledger row's "no interior 1 for
k ≤ 100" now says its completeness rests on A6.4 [own argument, unreviewed]. (4) LEDGER WC1a
"Where" now includes A7.6. Labels unchanged: A7.6 stays [own argument, unreviewed] until the
reviewer loop has passed it.

### 2026-11-28: proof page, Theorem 11 (A7.6, #111), `/review` (two independent subagents)

Mathematics: no errors in Theorem 11 or the revised open lists (Steps 1–8, the overlap with
Theorems 6 and 9, the case lists re-run with `wc_sbr_check.py 2 3 3 5 7 11`, and the open k ≤ 100:
36, 48, 72, 80, 96, 100). Claims and Lean: no Lean name in the changed text; Theorem 11 is never
sold as Lean-checked; numbers agree with LEDGER WC1a. Findings: (1) both reviewers: the page's
evidence labels said "reviewed" while the notes and ledger label A7.6 [own argument, unreviewed].
Fixed: the page's labels now read "Own argument, not checked in Lean", and the abstract and index
card drop "reviewed"; the Review section of the page keeps the fact of the 28 November review.
Aligning the notes' stale labels is #108. (2) Index chip "One case own argument" undersold a
family. Fixed: "Theorem 11 own argument, not yet in Lean", and the card now says A7.6 adds k =
s^b r with b ≥ 3, s ∣ r − 1, r > s^b (the b ≤ 2 part is already in Lean). (3) "20 such k between
24 and 513" not checkable from the repo. Rebutted: the runs are listed as commands in the Log entry
of the A7.6 attack (2026-11-28).

### 2026-11-28: reviewer-loop on PR #118 (sha 0d70703)

No blocking findings; the reviewer re-derived Theorem 11 (A7.6) Steps 1–8, the overlap with
Theorems 6 and 9 and the coverage lists. Four minor findings, all fixed: (1) LEDGER WC1a and the
notes still said A7.6 "[own argument, unreviewed]" although the page records the review. Fixed:
A7.6 has now passed both `/review` and the reviewer loop, the condition set in the A7.6 review entry
above, so its labels (Claims rows, A7.6 header, the 2026-11-28 update, LEDGER WC1a) now read
[own argument, reviewed 2026-11-28]. The other stale labels (A6–A7.5) stay with #108. (2) Title,
h1, index heading and README row omitted the 8r case: "and k = 8r" added. (3) Index chip named
"Theorem 11", which the card never names: now names the s^b r (r > s^b) and 8r cases. (4) The
abstract now restates "r, s distinct primes" for k = s^b·r; Step 7 now says "a WCS by the
argument of Lemma 5, step 2" instead of "as in step 3".

### 2026-11-28: reviewer-loop on PR #118 (sha cca1d70)

No blocking findings. One finding, fixed: the PR body's "Still open" paragraph still said the notes
and ledger label A7.6 "[own argument, unreviewed]", which 504d415 had changed. Fixed in the PR body:
A7.6 is now labelled "[own argument, reviewed 2026-11-28]" in the notes and LEDGER WC1a, and #108
covers only the stale labels of A6–A7.5 and WC2. No change to the page, notes' mathematics or labels.


### Review of A7.7 (2026-11-28, #68, /review with two fresh reviewers)

Mathematics reviewer: every step of A7.7 rechecked (steps 1-8, Corollary, remaining gap, b = 1
edge case, residues mod 9 and 27); no mathematical error. Claims reviewer: labels, k-lists and
script scope checked; `weak 1100` rerun (29 values, all contradiction). Findings and responses:
1. Branch predated the A7.6 Lean merge (#119), so new text cited A7.6 (i) as "reviewed" rather
   than [Lean]. Fixed: merged origin/main; A7.6 (i) now cited as [Lean]
   `conjecture_5_2_s_pow_mul_r` (#110) in the WC1a row, the 16r Claims row and the Corollary.
2. Numerics timing "under a minute" was wrong on the reviewer's machine (about 110 s). Fixed:
   "about one to two minutes".
3. Lean-target sentence omitted reversal A6.0 (b), used in step 1. Fixed.
4. (Optional) intro line mentioned only T_3, T_9; (ii) also uses T_27 and T_5. Fixed.

### Review of A7.8 (2026-11-29, #68, /review with two fresh reviewers)

Notes-level review (no page). Mathematics reviewer: every window, candidate list (completeness
under window and nesting), residue, hit membership, coprimality, product and count of A7.8
rechecked by hand, plus the class-by-class logic, the Corollary's coverage split and the
hypotheses of A7.6 (i) with s = 2, b = 5; no mathematical error. Claims reviewer: script output
matches every certificate; `conjecture_5_2_s_pow_mul_r` gives k = 32r for r ≥ 37; labels agree
across the notes and LEDGER. Findings and responses (all fix-wording):
1. (Both reviewers) The edge-case list of count moduli included 171, which is never a count
   modulus (the 608 count is T_342). Fixed: 171 deleted.
2. Remaining gap (and LEDGER bullet) listed "odd s (189, 351, 513)" as if complete; 567 = 81·7,
   1375 = 125·11 are also open. Fixed: "odd s with b ≥ 3, s ∣ r − 1, r < s^b (e.g. 189, 351, 513,
   567, …)".
3. Log 2026-11-29 omitted r < 2^b (r > 2^b is closed by A7.6 (i)) and the other open families.
   Fixed.
4. LEDGER bullet omitted T_7 from the classes used. Fixed.
5. Date 2026-11-29 is a day after the reviewers' "today". Rebutted: the dating 2026-11-29 for this
   stage was set by the task; no content depends on it.
Labels: A7.8 has passed /review only (not yet the reviewer loop); following A7.6, whose label was
changed only after both, it stays [own argument, unreviewed] in the claims rows, header and LEDGER
until the reviewer loop also passes.

Reviewer loop on 61527f9 (2026-11-29, PR #143): no blocking findings, two FIX.
1. The Corollary and its claims row labelled A7.7 (i) as [own argument, unreviewed]; it is [Lean]
   `WeaklyConsecutive2BR.conjecture_5_2_two_pow_mul_r` (#124). Fixed in both.
2. No page issue for A7.8. Fixed: filed #147 (proof page update for A7.8, under #21).

Reviewer loop on bada365 (2026-11-29, PR #143): no blocking findings, one FIX.
1. The PR body's "Claimed" bullet gave A7.7 (i) no [Lean] label. Fixed: the PR body now labels it
   [Lean] `WeaklyConsecutive2BR.conjecture_5_2_two_pow_mul_r` (#124), as the notes do.

### 2026-11-28: page update for #123 (Theorem 11 / A7.6 relabelled Lean), `/review` (two fresh subagents)

Mathematics; claims and Lean, on the changed sections of the page, the index card and the README.
No mathematical error. Findings and responses (all wording or labels):
1. Step 1's label cited only `WeaklyConsecutiveSBR.reduce`, which only reduces (by reversal) to an
   interior 1 with σ(k) = r; s ∣ σ(1) is derived inside the proof of `core`, not in a stated lemma.
   Fixed: the label says so.
2. Step 2 was labelled Lean as a whole, but `core` states only r ∣ pos(k). Fixed: Lean for
   r ∣ pos(k) via `core`; the description T_r = {r, 2r, …, s^b r} labelled own argument.
3. Step 3's written route (υ, Theorem 4, Lemma 2) and the set equality of the two end values had no
   label. Fixed: added "Own argument: the route as written (υ, Theorem 4) and the set equality of
   the two end values, not checked in Lean".
4. Step 8's case headers use (α, i₀) from step 6, which Lean never uses. Fixed: the label notes
   that the α in the case headers is not used in Lean.
5. The commentary "Lemma 5 is not used" contradicted steps 3 and 7, which use the argument of
   Lemma 5, step 2. Fixed: "Lemma 5 itself is not applied (only the argument of its step 2)", and
   the Lean route (Lemma 2 at the two ends of T_{s^b}, no slice, no Theorem 4) is stated.
6. The index card did not say that r, s are distinct primes and b ≥ 1. Fixed at their first use
   on the card.
Rebutted (deferred): "What remains open" (b) and the k ≤ 100 two-prime open list still list 48, 80,
112, 176, although `WeaklyConsecutive2BR.lean` (A7.7, #124) proves them. This is an under-claim
that predates this PR, and adding A7.7 to the page is exactly issue #125, the next unit; left for
that PR.

### 2026-11-29: reviewer-loop on PR #153 (sha 87ac05d)

1. FIX: the LEDGER A7.6 attack entry still said "own argument, unreviewed". Fixed: it now cites
   `conjecture_5_2_s_pow_mul_r`, `conjecture_5_2_24_40_56`, `conjecture_5_2_eight_mul` (#119).
2. MINOR: the index card's "Lean source" linked only `WeaklyConsecutiveSlice.lean`. Fixed: it links
   the `halfline_lt/Proofs` folder.
3. MINOR: "the Lean proof uses neither the slice nor Theorem 4" overlooked that `reduce` calls
   `s_dvd_of_not_r_dvd` and `eq_r_of_not_s_dvd` from `WeaklyConsecutiveSlice`. Fixed: the commentary
   says "the `slice` lemma", and the step 1 label names both helpers.
4. MINOR: step 8 for k = 24, 40 is proved differently in Lean (`window_mod` on σ⁻¹(5) / σ⁻¹(7) plus
   the class property; T_5, T_7 never determined). Fixed: a "proved differently" note.
5. MINOR: the table row omitted the helpers of steps 6–8. Fixed: `val_eq_of_window`, `cls`,
   `window_mod`, `val_symm` are listed.

### 2026-11-29: reviewer-loop on PR #153 (sha 22b2fe7)

1. FIX: the Lean-table row for Theorem 11 said "steps 1–4 are `reduce` and `core`, steps 6–8 are
   `not_24`, `not_40`, `not_56`", which reads as if those steps were formalized as written; the
   step labels say parts are own argument or proved differently. Fixed: the row now says "the Lean
   parts of steps 1–4 (see each step's label) are in `reduce` and `core`; those of steps 6–8 are
   in `not_24`, `not_40`, `not_56`".

### 2026-11-29: reviewer-loop on PR #153 (sha fc440af)

1. MINOR: the Log entry "2026-11-28: page update for #123" sat after the 2026-11-29 entries and
   had no final period. Fixed: moved above the 2026-11-29 entries, period added.

### 2026-11-29: page update for #125 (Theorem 12 = A7.7 added), `/review` (two fresh subagents)

Mathematics (Theorem 12 and "What remains open"); claims and Lean (the diff of the page, index card
and README). Reviewers saw only the page, the Literature section and the Lean files. No
mathematical error; the Lean blocks match the source; the k-lists (added: 80, 160, 176, 320, …;
open (b): 96, 189, 192, 224, …; open k ≤ 100: 36, 72, 96, 100) and the file counts were re-derived.
Findings and responses:
1. (claims) The page cited a 2026-11-29 search not recorded in the notes. Fixed: Literature,
   "Novelty re-check for the page revision adding A7.7".
2. (claims) Step 8's label did not say that Lean excludes the class of 0 mod 3 by a position
   (207) rather than by parity. Fixed: "proved differently as in step 7 (position 207)".
3. (claims) The Method line described Theorem 12 (ii) as divisibilities closed by `omega`, but Lean
   also uses the window lemma. Fixed: "by divisibilities and the window lemma at a few positions".
4. (claims, nit) Step 3 said n ∈ [k]; the Lean helpers need n ≥ 2. Fixed: n ∈ [2, k].
5. (maths, nit) Open item (b)'s "k ≠ 8r, 16r" only matters for s = 2. Rebutted: accurate as
   written, and the s = 2 description follows in the same item.
6. (maths, nit) The open lists carry a Conjecture label though computed by a script. Rebutted: the
   label states that the cases are open, and the same label already says the lists are computed
   by a Python script; this convention predates this revision.
7. (maths, nit) Step 2 could note that every use has m ≤ k. Rebutted: step 2 already assumes
   m ∈ [k], and the reviewer confirmed every use (3r with b ≥ 2, 3, 9) satisfies it.

### 2026-11-29: reviewer-loop on PR #160 (sha d7521de)

1. BLOCKER: "What remains open" listed 96, 224 and 416 in (b) and said the open k ≤ 100 with two
   distinct prime factors are 36, 72, 96 and 100, but #154 (merged, and merged into this branch)
   proves every k = 32r, r an odd prime, in Lean (`WeaklyConsecutive32R.conjecture_5_2_thirty_two_mul`).
   Fixed: (b) now excludes k = 32r (k ≠ 8r, 16r, 32r; for s = 2, b ≥ 6), its examples are 189,
   192, 351, 384, 448, …, a sentence names the Lean theorem (#154) and says its page entry is
   pending (#147), and the k ≤ 100 list is 36, 72 and 100. The PR body's "Still open" paragraph
   is updated.

### 2026-11-29: reviewer-loop on PR #160 (sha 5752d7a)

No blocking findings.

1. FIX: the k = 32r sentence had no Lean evidence tag, and the evidence note said the lists come
   from Theorems 4, 6, 8, 9, 11 and 12 only. Fixed: a `Lean` tag "k = 32r (#154)" is added, and
   the note now ends "… and the Lean theorem for k = 32r".
2. MINOR: "(#154)" and "(#147)" were bare text. Fixed: they link to PR #154 and issue #147, and
   the theorem name links to `halfline_lt/Proofs/WeaklyConsecutive32R.lean`.

### 2026-11-29: page update for #147 (Theorem 13 = A7.8 added), `/review` (two fresh subagents)

Mathematics (Theorem 13 and "What remains open"); claims and Lean (Theorem 13, the summaries that
mention it, the index card and README). Reviewers saw only the page, the Literature section and the
Lean files. No mathematical error: every window, candidate list, membership, product and count of
steps 4-8 was recomputed, the positions and rho values the page gives for Lean's count route match
the `early` calls in `WeaklyConsecutive32R.lean`, and the pre.lean block matches the source.
Findings and responses (all fix-wording, all fixed):
1. (maths) "There is no uniform argument" asserted a negative nobody has shown. Fixed: "We have no
   uniform argument".
2. (maths) Corollary 7's k <= 100 coverage sentence left 48, 80 and 96 unassigned. Fixed: "48 and 80
   are in Theorem 12, 96 is in Theorem 13, and 36, 72 and 100 remain open".
3. (claims) Step 1's evidence line named only `cls` and `val_pos`; the nesting into T_3 uses
   `mod_eq_of_val`, and for r = 3, T_3 = T_r enters through the last position. Fixed: both added.
4. (claims, predates this revision) The meta description ended "for k at most 16", while the page
   proves every k <= 29. Fixed: "for every k at most 29 (a direct check for k at most 16)".

### 2026-12-01: correction for #254 (earlier proofs on GitHub), `/review` (two fresh subagents)

Reviewer A (external sources and dates, re-fetched with `gh api`) confirmed the K1 statement is
Conjecture 5.2 exactly, the dates, hashes and quotes, that the receipt's commit 4b2f97a9 has the same
blob of the K1 file (869fabed), and the "same route" for Theorem 4. Reviewer B (claims, labels,
consistency) found no label upgrade, no new claim of ours and no external name in `<code>` that
check-pages would treat as ours. No blocking findings. Findings and responses:

1. (A1, B1) The page quoted R1's current docstring ("Conjecture 5.2 of arXiv:2401.09497 holds …")
   while citing commit e9c19436, whose docstring reads "Garrison-Seiler-Knowles Conjecture 5.2
   holds …". Fixed: the page quotes the e9c19436 wording.
2. (A2) Page said our searches were 27–29 November; the 25 November searches also omitted GitHub.
   Fixed: "25–29 November 2026" in the Novelty line and section.
3. (A3) The heading "What remains open" contradicted the new first item. Fixed: "What remains open
   in our proofs"; the "Three or more" chip now reads "Conjecture on this page" like the first item.
4. (A4, B3) "Posted on 27 November 2026, before this page" is ambiguous next to the byline/card date
   27 November. Fixed: abstract and site index give 18:17 UTC, "about ten hours before this page
   was first committed"; the Novelty line already gives both UTC times.
5. (A5) Notes said #254 gave the receipt as built on 5697c5af; the issue names no commit for it.
   Fixed. Notes cited K1's RESULTS.md novelty note without saying it is the current file, not the
   one at 5697c5af. Fixed.
6. (A6) PROBLEMS.md P1 still presents the conjecture as open. Rebutted for this unit: PROBLEMS.md
   is outside the files this correction covers (page, index, LEDGER, notes); flagged for a
   follow-up.
7. (B2) Credit only at Theorem 4, not where Lemmas 1–3 and the other theorems are stated
   (proof-page step 4). Fixed: "Earlier proofs" lines in the Lemma 1 (reversal), Lemma 2 (end terms
   divide k) and Lemma 3 (coprime ends) sections, a paragraph after the conjecture in Setting saying
   every theorem and corollary here is a special case of [KH26], and K1's reversal and divisibility
   lemmas added to its Novelty item.
8. (B4) External file paths in `<code>` on the page and `garrison_conjecture_5_2` in backticks in
   LEDGER.md read like our own Lean. Fixed: italics on the page, plain text in LEDGER.md.
9. (B5) The legend now reads "Conjecture: not proved on this page", unlike "Conjecture: open" on the
   other pages. Rebutted: on this page "open" would be false (a proof is posted in K1); the change
   only weakens the chip's meaning. Recorded as the pattern for corrected pages; the owner may
   want DESIGN.md and the prove skill's label list to say so.

check-pages after the fixes: CLEAN.

## Log

- **2026-11-25.** Literature stage. Re-checked openness (search scope above): nothing found after
  the scout or beyond it; P1 marked `taken` in `PROBLEMS.md`. Extracted Def. 1.1, Def. 2.1,
  Lemmas 2.2–2.4, Conjectures 5.1–5.3 from [GSK24]; noted the unbound m in Lemmas 2.3 and 2.4
  and the intended readings. Brute-force sanity check (throwaway Python backtracking script over
  m ∈ [2, k], not committed): N(k) for k = 1..23 is 1, 2, 2, 4, 4, 4, 4, 4, 8, 16, 16, 4, 4, 2,
  2, 8, 8, 8, 8, 4, 12, 16, 16, matching [GSK24] Table 2 (as reported) and OEIS A395372 where
  they overlap; no WCS with k ≤ 23 violates Conjecture 5.2. A second, independent script by a
  search subagent gave the same counts for k ≤ 22. [numerical, exact enumeration; not Lean]
- **2026-11-25.** `/review` done (9 wording findings, all fixed; see Review). PR #49 opened.
- **2026-11-25.** Lean (issue #47). `halfline_lt/Proofs/WeaklyConsecutive.lean` states
  Def. 1.1 on `Equiv.Perm (Fin k)` with the 1-indexing shifts written out and m ranging over ℤ
  (`IsWeaklyConsecutive`), and proves `conjecture_5_2_le_16`: Conjecture 5.2 for 1 ≤ k ≤ 16.
  [Lean] Method: a backtracking enumerator over partial sequences that prunes with the pair test
  gcd(d, σ(i)) = gcd(d, σ(j)) for positions at distance d (implied by Def. 1.1: take
  m = either gcd); completeness (every WCS survives) is proved, and the kernel evaluates the
  enumerator by `decide +kernel`. Written with `List.rec`/`Nat.rec` directly: the
  equation-compiler version was ~10× slower in the kernel. `check.ps1` on the file: CLEAN, 162 s
  (all of k = 1..16 in one `decide +kernel`). One-off single-k runs (not committed) were erratic:
  k = 15 alone 429 s, k = 16 alone 137 s; k = 17 did not finish in 20 min, so going further needs
  stronger pruning (e.g. a Lean proof of Lemma 2.3, or the residue-class structure of Lemma 2.2)
  or a smaller search space. Counts N(k) are not proved (soundness of the enumerator not
  formalized).
- **2026-11-25.** PR #57 opened (issue #47). `/review` not run (budget); left to the reviewer loop.
- **2026-11-25.** Attack stage (issue #48). Own arguments (unreviewed) for the window lemma,
  coprime ends, and Conjecture 5.2 for prime-power k (A6.1–A6.3), plus a single-residue
  reformulation of WCS (A6.4). Full conjecture not proved; gap: k with two or more distinct prime
  factors (A6.5). Throwaway Python scripts, not committed: backtracking enumeration of all WCS for
  k ≤ 20 (counts as in the earlier log line), a check of A6.1, A6.2 and the Y-form, k + 1 and unit-class parts of A6.4 on all of them, an
  enumeration of Y mod lcm(1..k) for k ≤ 13 (count equals N(k)), and a residue-system search for
  the relaxations in A6.5. [numerical, Python, not Lean]
- **2026-11-25.** Attack stage `/review` done (1 blocking + 8 wording findings, all fixed; see
  Review). PR opened for #48.
- **2026-11-25.** Issue #52: fixed the seven review points left open on PR #49 (see Review);
  `/review` done (3 wording findings + 1 nit, all fixed).
- **2026-11-26.** Addressed the reviewer-loop comment on PR #63 (3 minor findings, all fixed;
  see Review).
- **2026-11-26.** Attack stage for issue #68 (two distinct prime factors). Own arguments
  (unreviewed): slice lemma A7.1 and Conjecture 5.2 for k = r·s^b with s ∤ r − 1 (A7.2), which
  includes every squarefree k = pq and every 2·s^b. Gap A7.3: p^a q^b with a, b ≥ 2, or r·s^b
  with b ≥ 2 and s ∣ r − 1 (e.g. 12, 20, 36, 63). `search/weakly-consecutive/wc_slice_check.py` (kept in the repo, run with `python -I`):
  re-enumerates all WCS for k ≤ 20 (counts as in the 2026-11-25 line), checks the general
  form of A7.1 and its mirror on all of them (no failures), and lists the covered k ≤ 100.
  [numerical, Python, not Lean] `/review` (two subagents) found no mathematical error; 9 wording/label findings fixed (Review section).
- 2026-11-27: opened PR #69 for the A7 attack stage (#68).
- **2026-11-27.** Citation check (#80, finishing item 2) for A6.1–A6.3 and A7.1–A7.2: added A6.0
  (class lemma = Lemma 2.2 direction WCS ⇒ classes, and reversal = Rule 3, both from Def. 1.1)
  and A8 (step-by-step list). Every GSK24 ingredient of these steps is now re-proved; their
  labels drop the [preprint: GSK24 …] part and stay [own argument, unreviewed]. No fetch needed.
- **2026-11-27.** `/review` of the citation check: no mathematical error; 6 wording findings fixed (Review).
- **2026-11-27.** Attack stage for #68 on A7.3: A7.4 proves Conjecture 5.2 for k = 4r, r ≥ 5
  prime (own argument, unreviewed; A6.2 + A7.1 force σ(1) = 2, σ(k − 1) = 4 up to reversal, the
  slice of T_4 then forces σ(3) = 4r, contradicting T_r = multiples of r); k = 12 is in the Lean
  check. `search/weakly-consecutive/wc_4r_check.py`: no WCS with σ(1) ∈ {2, 4}, σ(4r) = r for
  r = 3, 5, 7 [numerical, Python, not Lean]. Extension to 2^b·r, b ≥ 3, failed (A7.4). Not yet reviewed.
- **2026-11-27.** Attack stage for #68 on A7.3 (b), b = 2: A7.5 runs A7.4's chain for k = s²·r,
  s ∣ r − 1 (σ(1) = s, σ(k − s + 1) = s², σ(s² − s + 1) = k up to reversal), contradicting
  T_r = multiples of r unless r ∣ s² − s + 1; for k = 63 and 2107 a divisor m of k + 1 with
  T_m = multiples of m meets T_{s²} with m·s² > k (own argument, unreviewed). Newly covered
  k ≤ 100: 63. `search/weakly-consecutive/wc_s2r_check.py` lists the exceptions for s < 60
  [numerical, Python, not Lean]; 26533 = 13²·157 stays open. Not attempted: b ≥ 3, A7.3 (a). Not yet reviewed.
- **2026-11-27.** Lean stage for A6.0–A6.3 (#81): `halfline_lt/Proofs/WeaklyConsecutiveEnds.lean`
  proves the class lemma, reversal, the window lemma and its corollary, coprime ends and its
  corollary, and Conjecture 5.2 for every k = q^a (q prime, a ≥ 0, so k = 1 included), for all k,
  not by `decide`. `check.ps1`: CLEAN, standard axioms only. Ledger rows relabelled [Lean].
- **2026-11-27.** Lean stage for A7.1–A7.2 (#82): `halfline_lt/Proofs/WeaklyConsecutiveSlice.lean`
  proves the slice lemma A7.1 and its mirror, Theorem A7.2 (k = r·s^b, r, s distinct primes,
  b ≥ 1, s ∤ r − 1) and its squarefree case k = pq, for all such k, not by `decide`. The Lean
  proof of e ∣ K applies the window lemma A6.1 to σ at position k − d + 1 with modulus d·e
  instead of building the slice τ; the statement is unchanged. `check.ps1`: CLEAN, standard
  axioms only. Ledger rows relabelled [Lean].
- **2026-11-27.** Proof page drafted (#83): `docs/weakly-consecutive/index.html`, with entries in
  `docs/index.html` and `README.md`. It presents A6.0–A6.3, A7.1–A7.2 and `conjecture_5_2_le_16`
  as [Lean]; A7.4 only as [own argument, unreviewed] under "In progress, not proved here"; A7.5 as
  in progress (Lean PR not merged); A7.3 and ≥ 3 prime factors as open. Novelty re-checked the same
  day (Literature, re-check). Page not yet reviewed.
- **2026-11-28.** Addressed the PR #107 reviewer comment (1 blocker, 4 minor; all fixed, see Review).
- **2026-11-28.** Fixed the CI page-name check failure from the second PR #107 review (see Review).
- **2026-11-28.** Lean for A7.5 (#96), `Proofs/WeaklyConsecutiveS2R.lean`: (i)
  `conjecture_5_2_s_sq_mul_r`, (ii) `conjecture_5_2_63` and `conjecture_5_2_2107`, and the
  combined form of #96, `conjecture_5_2_s_sq_mul_r'`, for all such k, not by `decide`. Step 3
  (σ(s² − s + 1) = k) applies the window lemma A6.1 to σ at position s² − s + 1 with modulus
  s²·u instead of building the slice υ, and step 5 proves T_m = {m, 2m, …} for m ∣ k + 1 from
  A6.0 (a) and A6.1 instead of counting; the statement is unchanged. `check.ps1`: CLEAN,
  standard axioms only. Ledger row relabelled [Lean].
- 2026-11-27: Lean, review of #106. A7.4 (k = 4r, r an odd prime) added as the corollary
  `WeaklyConsecutiveS2R.conjecture_5_2_four_mul`: r ≥ 5 is A7.5 (i) with s = 2
  (s² − s + 1 = 3), r = 3 is `conjecture_5_2_le_16`. `check.ps1`: CLEAN (8 theorems, standard
  axioms only). A7.4 and its ledger rows relabelled [Lean].
- 2026-11-28: reviewer-loop re-review of #106 answered (one MINOR note rebutted, no math change).
- **2026-11-28.** Answered the reviewer findings on 4188f4f (PR #107; 5 findings, all fixed, see
  Review): the page now presents A7.5 as Theorem 9 and A7.4 as Corollary 10 with their Lean names,
  the open list matches LEDGER row WC1a, and the novelty re-check was repeated (Literature).
- **2026-11-28.** Answered the reviewer findings on 877cf97 (PR #107; 3 findings, all fixed,
  wording only, see Review).
- **2026-11-28.** Attack stage A7.6 (#68, k = s^b·r with b ≥ 3): the slice of T_{s^b} has prime
  length r, so (A6.3) the values s^b and k sit at its two ends; with T_r = multiples of r this
  proves Conjecture 5.2 for every k = s^b·r with r > s^b, and ad hoc class collisions close
  k = 24, 40, 56, so every k = 8r is covered (own argument, unreviewed). Open in A7.3 (b):
  s ∣ r − 1, b ≥ 3, r < s^b, k ≠ 8r (48, 80, 96 for k ≤ 100). New scripts
  `search/weakly-consecutive/wc_yform_search.py` (exhaustive WCS search through the A6.4 form;
  reproduces N(k), k ≤ 25; no interior 1 for k ≤ 100) and `wc_sbr_check.py` (A7.6 case lists and
  step 3), [numerical, Python, not Lean]. Reproduce: `python -I search/weakly-consecutive/wc_yform_search.py count 1 100`;
  `python -I search/weakly-consecutive/wc_sbr_check.py 2 3 3 5 7 11 13 17 19 23 29 31`, `… 2 4 3 5 7 11 13 17`,
  `… 2 5 3`, `… 3 3 7 13 19` (each under a minute).
- 2026-11-28: `/review` of A7.6: no blocking findings, seven wording fixes (Review section).
- 2026-11-28: proof page updated with A7.6 as Theorem 11 and the narrowed open set (#111); `/review`: no mathematical errors, two wording fixes, one rebuttal (Review section).
- 2026-11-28: answered reviewer-loop review of PR #118 (four minor findings fixed; A7.6 relabelled reviewed; Review section).
- 2026-11-28: answered reviewer-loop review of PR #118 at cca1d70 (one finding, PR body only; Review section).
- 2026-11-28: Lean for A7.6 (#110): `halfline_lt/Proofs/WeaklyConsecutiveSBR.lean` proves (i)
  `conjecture_5_2_s_pow_mul_r`, (ii) `conjecture_5_2_24_40_56` and `conjecture_5_2_eight_mul`
  (every k = 8r, r an odd prime); standard axioms only. Route differs from the notes in two
  places, same statements: step 3 uses the window lemma at the two ends of T_{s^b} (σ there is
  s^b·u with u ∣ r) instead of building υ and citing A6.3; step 7 uses the class lemma for T_{4r}
  and the window lemma for T_{3r} instead of building ω, and step 8 for k = 56 uses the window
  lemma for T_12 instead of the count |T_12| = 4.
- 2026-11-28: attack stage A7.7 (#68, 16r): Conjecture 5.2 for k = 2^b·r with r ≡ 2 (mod 3), and for k = 48, 112, 208, so for every k = 16r (own argument, unreviewed; parity of T_2 = odd positions against T_r = multiples of r and T_3, T_9). Exact class-propagation check (`wc_16r_cert.py`, Python, not Lean) closes every 2^b·r with r < 2^b, k ≤ 1100. Open: 2^b·r with r ≡ 1 (mod 3) or r = 3, b ≥ 5 (96, 224, …), uniformly.
- 2026-11-28: Lean for A7.7 (#124): `halfline_lt/Proofs/WeaklyConsecutive2BR.lean` proves (i)
  `conjecture_5_2_two_pow_mul_r`, (ii) `conjecture_5_2_48_112_208` and the Corollary
  `conjecture_5_2_sixteen_mul` (every k = 16r, r an odd prime); standard axioms only. Same
  statements; the route replaces each count (parity lemma, |T_n| = ⌊k/n⌋) by one concrete
  position in T_2 ∩ T_3 ∩ T_r (or T_9, T_27) and the window lemma A6.1 for the product modulus:
  positions k − r and k − 1 in (i); 45, 15, pos(27) for 48; 111, 77, 35 for 112; 207, 65, 143, 23
  for 208 (23 ∈ T_54 against 208 mod 54 = 46, instead of |T_54| = 3).
- 2026-11-28 (Lean, #58): `WeaklyConsecutiveCount.wcs_count_le_16` proves N(k) for k ≤ 16 (1, 2, 2,
  4, 4, 4, 4, 4, 8, 16, 16, 4, 4, 2, 2, 8). New: soundness of the enumerator (every list in
  `level k n` has length n, values < k and passes the pair test at every pair of positions, so a full
  list is the value list of a WCS) and no duplicates; with `mem_level` this gives
  N(k) = (level k k).length, evaluated by `decide +kernel`. Standard axioms only. The counts for
  17 ≤ k ≤ 23 stay [numerical].
- 2026-11-28: page update for #123 (Theorem 11 now cites Lean).
- 2026-11-29: attack stage A7.8 (#68, 32r): Conjecture 5.2 for k = 32r, r ∈ {3, 7, 13, 19, 31} (96, 224, 416, 608, 992) by hand class certificates (window, nesting, hit and count witnesses on top of A7.7 steps 1–3); with A7.7 (i) and A7.6 (i), for every k = 32r, r an odd prime (own argument, unreviewed). Arithmetic re-checked by `search/weakly-consecutive/wc_32r_cert.py` (Python, not Lean). Open in the s = 2 family: 2^b·r with r ≡ 1 (mod 3) or r = 3, r < 2^b, b ≥ 6 (192, 384, 448, …), uniformly; also odd s, A7.3 (a) and the b = 2 exceptions (A7.8, Remaining gap). `/review` of A7.8: no mathematical errors, five wording findings (four fixed, one rebutted; Review section).
- 2026-11-29: reviewer loop on PR #143 (A7.8): two FIX, both fixed (A7.7 (i) labelled [Lean] in the Corollary and claims row; page issue #147 filed).
- 2026-11-29: reviewer loop on bada365: one FIX (PR body label for A7.7 (i)), fixed in the PR body.
- 2026-11-29: reviewer loop on PR #153 (87ac05d): one FIX and four MINOR, all fixed.
- 2026-11-29: reviewer loop on PR #153 (22b2fe7): one FIX (Lean-table row wording), fixed.
- 2026-11-29: reviewer loop on PR #153 (fc440af): one MINOR (Log order and period), fixed.
- 2026-11-29: page update for #125: Theorem 12 (A7.7 (i), (ii) and k = 16r, [Lean] `WeaklyConsecutive2BR`) added to docs/weakly-consecutive/index.html, with title, abstract, facts, open list (k ≤ 100 open: 36, 72, 96, 100), Lean table, index card and README; novelty re-check (arXiv, Stack Exchange); `check-pages.ps1` clean; `/review`: no mathematical error, four wording fixes, three nits rebutted (Review section). A7.8 not added (unreviewed).
- 2026-11-29: Lean for A7.8 (#142): `halfline_lt/Proofs/WeaklyConsecutive32R.lean` proves
  `conjecture_5_2_32r` (k = 32r, r ∈ {3, 7, 13, 19, 31}) and the Corollary
  `conjecture_5_2_thirty_two_mul` (every k = 32r, r an odd prime); `check.ps1` CLEAN (10
  theorems, standard axioms only). Same route as the A7.7 Lean: each T_Q is the class of the
  position of the value Q (window and nesting give the candidates); a hit witness is kept as in
  the notes, and each count witness is replaced by the least point j of the intersection, which
  lies in T_M with j ≤ k mod M, against the window lemma (63 for 224; 39, 117, 15, 51, 9 for 416;
  171 for 608; 93, 279, 23 for 992; 27 for 96). A7.8 and its Corollary are now [Lean].
- 2026-11-29: reviewer-loop on PR #160: open list (b) and the k ≤ 100 list now exclude k = 32r, proved in Lean in #154 (open k ≤ 100: 36, 72, 100).
- 2026-11-29: reviewer-loop on PR #160 (5752d7a): Lean evidence tag and links for the k = 32r sentence.
- 2026-11-29: Lean (#59): Conjecture 5.2 for every k ≤ 29, `WeaklyConsecutiveLe29.conjecture_5_2_le_29`, combining `conjecture_5_2_le_16` with `conjecture_5_2_prime_pow` (17, 19, 23, 25, 27, 29), `conjecture_5_2_mul_primes` (21, 22, 26), `conjecture_5_2_r_mul_s_pow` (18), `conjecture_5_2_four_mul` (20, 28) and `conjecture_5_2_eight_mul` (24). No larger enumeration was needed; k = 30 = 2·3·5 is the first length not covered in Lean.
- 2026-11-29: page update for #147: Theorem 13 (A7.8, k = 96, 224, 416, 608, 992, and every k = 32r; [Lean] `WeaklyConsecutive32R.conjecture_5_2_32r`, `conjecture_5_2_thirty_two_mul`) added to docs/weakly-consecutive/index.html, with title, meta, h1, abstract, facts, open list (k = 32r now cites Theorem 13), Lean section and table, index card and README; novelty re-check (arXiv, Stack Exchange); `check-pages.ps1` clean; `/review`: no mathematical error, four wording fixes (Review section).
- 2026-12-01: correction (issue #254). The novelty watch found earlier proofs on GitHub: K1
  kolinhuang0427/open-math-results (Conjecture 5.2 for every k, Lean, 2026-11-27T18:17Z; third-party
  build receipt ACCEPTED, 2026-11-28) and R1 rainwangphy/aftd-platform (prime-power case, Lean,
  2026-10-02), both unrefereed. Our searches had not covered GitHub. Page, site index and LEDGER.md
  now describe our results as independent proofs of special cases, not new, and the conjecture as
  no longer open as far as we know; old novelty verdicts marked superseded; no claim added, no label
  of our own proofs changed (Literature, Re-check 2026-12-01).
- 2026-12-02: added the three significance fields (Why it matters, Significant result, Stop when) under the Statement (#165). Judgement only; no claim or label changed.
- 2026-12-03: correction for #162, #155, #108 (no new claim). The old novelty verdict (claims ledger; Novelty re-check 2026-11-27) now names the prior partial result it omitted, the computer check up to k = 500 in [GSK24, §5]; the page's Novelty fact and section mention it too. The A7.3 update of 2026-11-28 (later) marks A7.7's label as the label at that date, now [Lean] (#124). Headers A6.0–A6.3, A7.1, A7.2 and the A7.1 mirror no longer lead with [own argument, unreviewed]: they are [Lean], with the written arguments covered by the 2026-11-27 /review (citation check, #80). LEDGER.md WC2 now says the direction WCS ⇒ classes of Lemma 2.2 is in Lean (A6.0) and Lemmas 2.3, 2.4 are not formalized. A7.4, A7.5 headers, their claims rows and LEDGER.md WC1a were already [Lean]; unchanged.
