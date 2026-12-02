# caps2: a stronger cap optimiser for the floor sweep (2026-12-01)

**Verdict (negative).** A stronger optimiser gives **no** improvement on any of the 33 failing profiles
of `../floor` (N_e ≤ 10¹⁵). The coordinate-descent schemes found by `../floor/search.py` look
optimal for Lemma B′ as stated. The floor stays at **121,750,145,141,624**: no new certificate was
produced and no new floor is claimed. [numerical: float search, best values recomputed exactly
with Fractions; the optimality is empirical and not proved.]

## What was tried (all in this folder; inputs `bulk/fails.txt` = the FAIL lines of `../floor/bulk/run_all_1e15.log`)

1. `opt2.py`: simulated annealing with 4 restarts per profile (2 restarts from the coordinate-descent
   (CD) point, 2 from random caps; moves change 1–3 caps by ±1..3; slot 1 ranges over cond and every tree
   scheme with caps in {0,1,2}). Each restart is polished by a full-range descent: every single cap over
   0..p−1, pairs of caps within a slot (±2), and pairs across slots (±1). 20 s per profile, all 33
   profiles in parallel. `python opt2.py bulk/fails.txt 20` (61 s wall). **0/33 improved.**
2. `exh.py`: exhaustive search over every cap at slots 5 and 7 (all of 0..p−1), with slot 3 cond or
   all-ones, and the tail (11, 13, …) re-optimised by full-range descent. This is not fully exhaustive:
   the tail is a local optimum, and a branch is descended only if it comes within 0.02 of the
   incumbent. First failure: `python exh.py bulk/fails.txt 1` (233 s), result 1.004293, the same as CD.
   The three failures closest to 1 (`python exh.py bulk/fails_near.txt`, 106 s, `bulk/exh_near.log`):
   1.000517, 1.000636 and 1.001489, each the same as CD.
3. `perm.py`: permuted stage orders (see below; all transpositions, then random swaps; 30 s per
   profile). `python perm.py bulk/fails.txt 30` (64 s). Only 2/33 improved, by at most 0.003 (order
   5, 3, 7, …, cond at 5), and both still have V > 1.

## Best V per failing profile

The profile is written as exponent digits on 3, 5, 7, 11, …. "CD" is `../floor`, "SA+descent" is
`opt2.py`, and "perm" is the best order found by `perm.py`.

| N_e | profile | CD | SA+descent | perm |
|---|---|---|---|---|
| 121750145141625 | 53321111 | 1.004293 | 1.004293 | 1.004293 |
| 137561852302875 | 632111111 | 1.000517 | 1.000517 | 1.000517 |
| 168131152814625 | 432211111 | 1.013302 | 1.013302 | 1.013302 |
| 198700453326375 | 432121111 | 1.000636 | 1.000636 | 1.000636 |
| 226107412405875 | 53222111 | 1.014179 | 1.014179 | 1.014179 |
| 229269753838125 | 542111111 | 1.006014 | 1.006014 | 1.006014 |
| 260893168160625 | 64221111 | 1.003515 | 1.003515 | 1.003515 |
| 320977655373375 | 533111111 | 1.014399 | 1.014399 | 1.014399 |
| 365250435424875 | 63321111 | 1.011852 | 1.011852 | 1.011852 |
| 376845687343125 | 44222111 | 1.004758 | 1.004758 | 1.004758 |
| 412685556908625 | 732111111 | 1.003085 | 1.003085 | 1.003085 |
| 431659605502125 | 63312111 | 1.002196 | 1.002196 | 1.002196 |
| 473824157932125 | 4321111111 | 1.021574 | 1.021574 | 1.021574 |
| 504393458443875 | 532211111 | 1.035678 | 1.035678 | 1.035060 (order [5, 3]) |
| 527583962280375 | 43322111 | 1.012811 | 1.012811 | 1.012811 |
| 534962758955625 | 443111111 | 1.005606 | 1.005606 | 1.005606 |
| 596101359979125 | 532121111 | 1.022585 | 1.022585 | 1.022585 |
| 608750725708125 | 54321111 | 1.016895 | 1.016895 | 1.016895 |
| 678322237217625 | 63222111 | 1.021670 | 1.021670 | 1.021670 |
| 687809261514375 | 642111111 | 1.013740 | 1.013740 | 1.013740 |
| 706150841821425 | 523211111 | 1.007807 | 1.007807 | 1.007807 |
| 719432675836875 | 54312111 | 1.007087 | 1.007087 | 1.007087 |
| 779517163049625 | 532112111 | 1.010339 | 1.010339 | 1.010339 |
| 782679504481875 | 74221111 | 1.006027 | 1.006027 | 1.006027 |
| 840655764073125 | 442211111 | 1.026642 | 1.026642 | 1.023831 (order [5, 3]) |
| 852251015991375 | 53421111 | 1.008725 | 1.008725 | 1.008725 |
| 852883484277825 | 6221111111 | 1.002146 | 1.002146 | 1.002146 |
| 871225064584875 | 532111211 | 1.004268 | 1.004268 | 1.004268 |
| 887036771746125 | 63221211 | 1.006831 | 1.006831 | 1.006831 |
| 956608283255625 | 54231111 | 1.002282 | 1.002282 | 1.002282 |
| 962932966120125 | 633111111 | 1.022177 | 1.022177 | 1.022177 |
| 991394039010375 | 63221121 | 1.001489 | 1.001489 | 1.001489 |
| 993502266631875 | 442121111 | 1.013467 | 1.013467 | 1.013467 |

## Stage order: sound, but no use here [own argument, unreviewed]

The order of the stages in Lemma B′ may be any fixed permutation of the primes of L.
- **Measure.** Assign each modulus d > 1 with d | L to the *last-processed* prime p of d, and write
  d = m·p^l with m | L_{<p}, where L_{<p} is the product of the prime powers processed before p.
  The tree construction and the cond option at the first processed prime never use the size of p.
  The only constraint is c ≤ p−1.
- **Stage bound and comparison.** The induction over "the last prime q before p" uses only two
  facts: the level-j classes mod q^j have conditional mass ≤ M_q(j), and M_q(j) is nonincreasing
  in j. Both hold for any order.
- **Profile reduction.** Process Q's primes in slot order π: q_{π(1)}, q_{π(2)}, …, where q_i is
  the i-th smallest prime of Q. Since q_i ≥ p_i, each bound only shrinks.
  - Tree bounds ∏ 1/(q−c) are at most ∏ 1/(p−c) (caps valid at p are valid at q).
  - The cond bound q^{−l}/(1−Σ_j q^{−j}) decreases in q.
  - V is nondecreasing in every M, since D stochastically increases in each T.
  - Appending fresh larger primes (longer certificates) keeps the slot ranks.

So V_formal(e, π) < 1 excludes the profile for every π.
- **Caveat.** `../floor/check.py` assumes increasing order. A permuted certificate would need a
  checker extension, and none was needed because no profile cleared.
- **Why it does not help.** Small primes have the largest masses M, so they are cheapest while D is
  still small. The only gains come from swapping 3 and 5, which is worth ≤ 0.003.

## Conclusion

The 33 failures are a limit of the bound V of Lemma B′, not of the optimiser. To push the floor
past 1.2·10¹⁴ the bound itself must improve, for example:
- DLLY-δ stages, once their weighted comparison is re-proved;
- a sharper comparison than the comonotone bound (it treats N_l as r(t+1) classes per modulus);
- non-uniform caps across residue-tree nodes.

All scripts reuse `../floor/search.py` (`V`, `opt`, `P`). Bulk output is in `bulk/`.
