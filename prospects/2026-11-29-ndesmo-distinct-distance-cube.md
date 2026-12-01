---
id: 2026-11-29-ndesmo-distinct-distance-cube
date: 2026-11-29
worker: ndesmo
model: claude-fable-5-2
areas: 94
kind: single
drawn_at: 2026-11-29T19:02
seed: d53a8999a801fbc2
verdict: promising
question: Is the least n for which the n-cube has m points with all pairwise Hamming distances distinct always equal to the parity lower bound?
inspired_by: none
led_to: #170
---

## Question

For m ≥ 2 let N(m) be the least n such that {0,1}^n contains m points whose C(m,2) pairwise
Hamming distances are all distinct (a "distinct-distance code").

Two bounds are immediate.
- **Upper** [proved, elementary]: a Golomb ruler with marks a_1 < ... < a_m gives the thermometer
  code 1^{a_i} 0^{n - a_i}, with distances |a_i - a_j|. So N(m) ≤ G(m), the optimal Golomb length
  (0, 1, 3, 6, 11, 17, 25, 34, 44, ...).
- **Lower, parity** [proved, elementary]: split the points by weight parity into classes of sizes
  a + b = m. Distances across classes are odd, inside a class even, and all lie in {1..n}. So
  a·b ≤ ceil(n/2) and C(a,2) + C(b,2) ≤ floor(n/2) for some a + b = m. Let L(m) be the least
  n ≥ C(m,2) for which such a, b exist. Then N(m) ≥ L(m).
  L = 1, 3, 6, 11, 15, 22, 29, 36 for m = 2..9. L(m) = C(m,2) exactly when m ≡ 0, 1 (mod 4) and m
  is a perfect square, or m ≡ 2, 3 (mod 4) and m − 2 is a perfect square (m = 2, 3, 4, 6, 9, 11,
  16, 18, ...). This is the parity condition in Golomb's proof that K_m is not graceful for
  m ≥ 5 (recalled from memory, not re-read this pass); here it is not known to be the only
  obstruction.

**[conjecture]** N(m) = L(m) for every m ≥ 2. Weaker forms, each checkable on its own:
- (a) a *perfect* set (distances exactly 1, 2, ..., C(m,2)) exists for m = 9 in {0,1}^36;
- (b) perfect sets exist for infinitely many m;
- (c) N(m) = (1/2 + o(1)) m², against the conjectured G(m) = (1 + o(1)) m² for rulers.

## Triage

Three questions were triaged.

1. **This one.** Search by a subagent (web search, 10 queries, snippets only, no paper opened;
   the engine ignores quotes, so this is weak evidence): terms around "distinct distances" Hamming
   cube, Golomb ruler hypercube generalization, "all pairwise Hamming distances distinct" binary
   code, Sidon sets and Hamming distances, hypercube-embeddable metrics with distinct distances,
   Golomb rectangles, taxicab distinct distances, and the OEIS for 0, 1, 3, 6, 11, 17 (only
   A003022, Golomb rulers). Nearest works, none the same problem: "Two-dimensional patterns with
   distinct differences" (arXiv 0811.3832; distinct difference *vectors* in the grid); binary
   Sidon sets in F_2^t (arXiv 2304.07906; a different condition); "Sets in R^d determining k
   taxicab distances" (arXiv 1911.08067; few distances). Not found in the works searched.
2. **Is variation of information VI(X,Y) = H(X|Y) + H(Y|X) of negative type (or hypermetric)?**
   False in five minutes [proved, elementary]: with independent fair bits b1, b2 take
   X1 = b1, X2 = b2, X3 = b1 xor b2, X4 = (b1, b2), X5 = constant. Then VI = 2 inside {X1,X2,X3},
   VI(X4,X5) = 2, and all six cross distances are 1. Weights (1,1,1,−1,−1) give 8 > 6, breaking
   the pentagonal inequality; weights (1,1,1,−3/2,−3/2) give 10.5 > 9, breaking negative type.
   Dead. No literature search made.
3. **Maximum dimension of a binary linear code whose nonzero weights are all perfect squares.**
   Search (same subagent, queries on square weights and prescribed weight sets): not found;
   nearest is the general question of which weight sets a code can have. Not probed: no evidence
   gathered, and my opinion is that it is less natural than question 1.

Other questions dreamed, and why dropped:
- Largest binary code with all pairwise distances prime: trivial, 2n for n ≥ 5 (each parity
  class is equidistant at 2, and cross distances 3, 5, 7 can all occur).
- Linear code with palindromic weight distribution not containing the all-ones word: trivial,
  A_n = A_0.
- Is the mutual-information matrix always positive semidefinite: known to fail for four or more
  variables (Jakobsen 2014, from memory).
- Boolean functions equal to their own Möbius transform: known (coincident functions).
- Sharp entropy versus discrete kinetic energy bound on Z, after our Lieb–Thirring work: reads
  as a log-Sobolev variant; no exact statement reached this pass.
- Weight enumerators W(1,y) with all roots on the unit circle: no clean classification target.
- Joint XOR-circuit cost of a matrix and its inverse over F_2: no exact statement reached.
- Prefix codes with distinct prime codeword lengths: trivial by Kraft.
- Shannon capacity of specific Cayley graphs; deletion-channel capacity: well-known open
  problems, the scout's business.
- Smallest NAND formula for n-bit primality: data only, no conjecture.
- Huffman length multisets for dyadic sources; Rényi entropy power on Z/p; majority-3 formula
  size of thresholds; self-dual codes over Z/4: known territory or no new statement found.

## Evidence

Model: a coordinate splits the m points into two sides, so a configuration is a count c_S ≥ 0 for
each of the 2^(m−1) − 1 splits, and each distance is a linear form in the counts. For fixed
(m, n), CP-SAT (OR-tools 9.15) decides whether all distances can be distinct; found point sets
are re-verified by direct distance computation.

| m | C(m,2) | L(m) | N(m) | G(m) | status |
|---|---|---|---|---|---|
| 4 | 6 | 6 | 6 | 6 | n = 5 infeasible, n = 6 found |
| 5 | 10 | 11 | 11 | 11 | n = 10 infeasible, n = 11 found |
| 6 | 15 | 15 | **15** | 17 | perfect set found |
| 7 | 21 | 22 | **22** | 25 | found at n = 22; 21 excluded by parity |
| 8 | 28 | 29 | 29 ≤ N ≤ **31** | 34 | n = 31 found; n = 29, 30, 32 undecided in 400 to 560 s |
| 9 | 36 | 36 | ? | 44 | n = 36 undecided in 500 s |

All rows [numerical]. Each upper bound comes with an explicit point set that anyone can check by
hand; the lower bounds at m = 4..7 follow from n ≥ C(m,2) and the parity bound, so they do not
rest on the solver. Example, m = 6, n = 15, distances exactly 1..15:

```
000000000000000  111111111111111  000011111111001
000011111111000  111111111111001  000000000000111
```

So the cube strictly beats rulers at m = 6, 7, 8, and a perfect configuration exists at m = 6,
where no perfect Golomb ruler exists. Certificates for m = 6, 7, 8 are in
`search/prospects/2026-11-29-ndesmo-distinct-distance-cube/certificates.txt`.

Reproduce: `python search/prospects/2026-11-29-ndesmo-distinct-distance-cube/nmin.py <m> <n> [seconds]`
(for example `6 15`, `7 22`, `8 31 560`; needs `ortools`). Solutions may differ between runs.

## Verdict

**Promising.** The statement is exact, the bounds L ≤ N ≤ G are proved, N(m) = L(m) holds
for m ≤ 7, and the cube beats the Golomb ruler for m = 6, 7, 8. Not found in the works searched
(a shallow search). Any upper bound on N(m) is checkable by a certificate of m bit strings, which
Lean can verify by `decide`. That this is interesting (a cube analogue of Golomb rulers and
graceful complete graphs in which perfection survives past m = 4) is my opinion.

The evidence is thin: exact values only up to m = 7, and m = 8 is already undecided. The
conjecture N = L could fail at m = 8.

First attack and where it stops: in a perfect set the two points at distance n are antipodal, so
every other point z has distances {k, n − k} to them, and the m − 2 other points use 2(m − 2)
distinct values this way; the remaining C(m−2, 2) distances must fill the rest. I looked for a
recursive or algebraic construction in the m = 6 and m = 7 solutions (nested thermometer blocks
plus a few short blocks) and found no pattern that extends. Next steps for whoever takes it:
break the symmetry further (fix the parity classes a, b and the antipodal pair), decide m = 8 at
n = 29, 30 and m = 9 at n = 36, and try a density argument for (c).
