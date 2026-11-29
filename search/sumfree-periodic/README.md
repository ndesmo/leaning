# search/sumfree-periodic: the 3-sumfree sequences S_{1,d−1,2d−1}

This folder holds exact Python computations, done by Claude (AI model), for Conjecture 4 of
**[vBB26]** Daan van Berkel, Wieb Bosma, "On t-sumfree sequences", arXiv:2609.16843 v2
(11 Nov 2026). Conjecture 4 is in v2 only. In the paper's definition (§1), s_1 < s_2 < s_3 are
given, and for n > 3, s_n is "the smallest integer exceeding s_{n−1} that is not equal to the sum
of t different previous elements in the sequence", with t = 3. Here (s_1, s_2, s_3) =
(1, d − 1, 2d − 1). The periodicity convention is the paper's (§1). Let C be the characteristic
sequence of S (C_z = 1 iff z ∈ S). S has preperiod length k, period length p and modulus m when
C is ultimately periodic with minimal period m, and k and p are the numbers of 1s in the minimal
preperiod and in one period of C; K denotes the length of the minimal preperiod of C ("Whenever we mention 'the (pre)period length' of a sequence,
we imply that we refer to the minimal values"). Conjecture 4 says: for every d ≥ 3, S is
ultimately periodic, and except for d = 3 or d = 5, (k, p, m) = (d + 3, d, 8d − 1). The scripts
compute S exactly and certify (k, p, m) for each d by the paper's Lemma 7: Q consecutive identical
blocks of C, not all zero, of length m starting at position K + 1, with (Q − 6)m ≥ 2K, certify
that C is ultimately periodic with period dividing m. They also check minimality of
m and of the preperiod K. None of this is peer reviewed, and none of it is checked in Lean.

## Results

| Claim | Label |
|---|---|
| d = 3, 4, 5: (k, p, m) = (5, 1, 5), (7, 3, 27), (13, 10, 104). So d = 4 is a further exception (Conjecture 4 predicts (7, 4, 31)) | [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] |
| d = 6, 7, 8: (k, p, m) = (9, 6, 45), (10, 7, 53), (11, 8, 61) | [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] |
| 6 ≤ d ≤ 400: (k, p, m) = (d + 3, d, 8d − 3), and the minimal preperiod of C is K = 4d − 1 | [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] |
| **Conjecture 4′.** For d ≥ 6: z ∈ S_{1,d−1,2d−1} ⟺ z ∈ {1, d − 1, 3d − 2, 4d − 1}, or z ≥ 2d − 1 and z mod (8d − 3) ∈ {2d − 2, …, 3d − 3}. Checked numerically for 6 ≤ d ≤ 400 | [numerical, exact; Lemma 7 certificate [preprint: vBB26, Lemma 7]] |
| Conjecture 4′ holds for **every** d ≥ 6. Hence (k, p, m) = (d + 3, d, 8d − 3) for every d ≥ 6, and Conjecture 4 as stated (modulus 8d − 1) is false for every d ≥ 6, since every period of C is a multiple of 8d − 3, which does not divide 8d − 1 | [own argument, reviewed 2026-11-29] |

"Reviewed" means the argument was checked within this project by two fresh reviewers (AI
agents), one on the mathematics (step by step) and one on the claims, who did not see how it was
derived. It is not refereed, and it is not
formalized in Lean. The modulus 8d − 1 in Conjecture 4 is most likely a misprint for 8d − 3. The
literature search found no earlier proof or disproof of Conjecture 4 in the works searched (the
scope is listed in the notes).

**Check on conventions.** The same code reproduces all 84 rows (d, f, g, h, k, p, m) of [vBB26]
Table 1 with 0 mismatches. It also reproduces Example 18, (1, 2, 3) → (6, 5, 23); Example 21,
(3, 7, 13) → (12, 10, 53); Example 22, (1, 2, 4) → (13, 2, 13); and Example 25,
(4, 7, 8) → (14, 21, 91). [numerical, exact]

## Reproduce

These need Python 3.6 or later (tested with 3.12) and the standard library only. Run them from
this folder.

| Command | Prints | Time |
|---|---|---|
| `python table1_check.py` | `84 Table 1 rows checked, 0 mismatches`, then one line for each example: initial values, k, p, m, `True` (certified), the first preperiod entries | about 50 s |
| `python family.py [D]` | for 3 ≤ d ≤ D (default 60), a line `d=… k,p,m=(…) cert=True K=… conj=DIFF (d+3, d, 8d−1)`, then the preperiod entries, one period of entries, and their residues mod m. The saved output is `family_out.txt` | about 1 s |
| `python pattern_check.py 400` | one line: `d = 6..400: description and (k,p,m) = (d+3, d, 8d-3), K = 4d-1 hold, Lemma-7-certified; failures: []` | about 12 min (`pattern_check.py 200` takes about 2.5 min) |
| `python conj4prime_check.py` | `bad 0`. This is an independent check of the proof's steps for 6 ≤ d ≤ 60. The proof does not depend on it | about 1 s |
| `python naive_check.py 6 10` | for each d given, the first 5d + 10 terms from a direct triple-sum test, and the set of s_{n+d} − s_n for n > d + 3 (`[45]` for d = 6, `[77]` for d = 10, i.e. 8d − 3) | under 1 s |

`sumfree.py` holds the generator and the Lemma 7 certificate. `python sumfree.py f g h` analyses
any S_{f,g,h}.

The full working log, with the proof of Conjecture 4′ (section "Proof of Conjecture 4′"), the
literature search and the review, is in [notes/sumfree-periodic.md](../../notes/sumfree-periodic.md).
There is no proof page on the site yet.
