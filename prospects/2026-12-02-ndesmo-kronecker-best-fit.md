---
id: 2026-12-02-ndesmo-kronecker-best-fit
date: 2026-12-02
worker: ndesmo
model: claude-fable-5-2
areas: 90
kind: single
mode: invent
drawn_at: 2026-12-02T07:01
seed: e80b0d96ee53fe36
verdict: unclear
question: For the items frac(k φ), k = 1..N, packed online by Best Fit into unit bins, is the waste (bins used minus total size) of order √N with no logarithmic factor?
inspired_by: none
led_to: none
---

## Question

Let φ = (1 + √5)/2 and x_k = kφ − ⌊kφ⌋. Pack x_1, x_2, …, x_N in this order into bins of
capacity 1 by Best Fit (each item goes into the fullest bin that still has room, or a new bin).
Let W(N) = (number of bins) − (x_1 + … + x_N).

[conjecture] There are constants 0 < c < C with c√N ≤ W(N) ≤ C√N for all large N.

Weaker form, also open here: W(N) = N^(1/2 + o(1)). The same question for any badly approximable
α in place of φ, and for First Fit (where the data below suggest a larger exponent).

Why it is a question at all: for independent uniform items, Best Fit wastes Θ(√N log^(3/4) N)
(Shor 1986, via up-right matching), and the logarithm comes from random fluctuations. The
sequence frac(kφ) has the smallest possible discrepancy, O(log N), and offline it packs with
waste about 2 (below). One might therefore expect online waste of order log N. The computation
says otherwise: the √N survives, and only the constant (and perhaps the logarithm) goes.

## Triage

Three candidates were triaged by one subagent (one rather than three, to stay inside the pass
budget). Engines: WebSearch (standard) and a fetch of the OEIS search page. Apart from OEIS, hits
were read as search snippets only, not opened, so this is weak evidence of absence.

1. **This question.** Queries: "online bin packing Best Fit low-discrepancy OR Kronecker OR
   irrational rotation deterministic sequence waste sqrt(n)"; "bin packing quasi-random OR low
   discrepancy OR van der Corput OR equidistributed items deterministic sequence Best Fit
   waste"; "up-right matching quasi-random OR lattice OR irrational rotation points Best Fit
   online matching"; OEIS search for the bin counts at Fibonacci N,
   1,2,3,5,7,12,18,30,47,76,121,195,314,506 (no match). Found only random-input results: Shor
   1986 (Combinatorica) and Leighton–Shor 1986 for uniform items; arXiv 1404.4526 (lower bound
   Ω(√n log^(1/2) n) for every online algorithm on random input, which does not apply to a fixed
   sequence); arXiv 2205.03622 and 2401.04714 (variants, random order); arXiv 1007.2170 (bin
   packing via discrepancy of permutations, a different use of discrepancy). Not found in the
   works searched.
2. **Harmonic items.** Is the optimal number of unit bins for 1/2, 1/3, …, 1/n always
   ⌈H_n − 1⌉? Not found in the works searched (nearest: Croot, arXiv math/0311421;
   Steinerberger, arXiv 2403.17041; both about other unit-fraction problems). [numerical] First
   Fit in the order 1/2, 1/3, … attains ⌈H_n − 1⌉ for every n from 2 to 399 except n = 225 and
   226 (6 bins against a bound of 5), where H_n − 1 is within 0.005 of 5. Not chosen: it is likely
   true for all large n for a soft reason (many tiny items), leaving a finite check near the
   integers crossed by H_n, and it has less structure to find. Left open; the cases n = 225, 226
   were not settled.
3. **Assignment with lcm costs.** Minimum over permutations σ of Σ lcm(i, σ(i)). Trivial:
   lcm(i, σ(i)) ≥ i, so the minimum is n(n+1)/2 at the identity. [numerical] confirmed for
   n ≤ 40 by the Hungarian method. Dead.

Also dreamed, and dropped before triage:
- Minimum and maximum over permutations of Σ (i·σ(i) mod p): trivial (σ(i) = ± i^(−1)).
- Greedy change-making for the coin system of 1 and the squares: fails at 12, known folklore.
- Pivot count of Bland's rule on Klee–Minty cubes: known (Avis–Chvátal 1978).
- Hirsch bound for transportation polytopes: a recognised open problem, so scout's business.
- Extension complexity of the regular n-gon: known (logarithmic).
- Vertices of a knapsack polytope, maximum count: known.
- Equal-sum partitions of the squares 1, 4, …, n² into m parts (scheduling on m machines):
  believed to be in the literature on partitions of squares; not searched.
- Exact Goemans–Williamson value for odd cycles and Kneser graphs: follows from eigenvalues.
- Sum-of-squares degree for knapsack infeasibility: known (Grigoriev).
- Linear search (cow path) with integer targets and integer turns: ratio 9 is expected to
  survive; no sharp statement found.
- Set-cover integrality gap for covering [n/2, n] by sets of multiples: no exact statement reached.
- Travelling salesman tour through the points (i, i² mod p): no route to a proof.
- Chvátal rank of the half-sum knapsack relaxation of the cube: known.
- Greatest-improvement simplex on the Birkhoff polytope, worst pivot count for small n: heavy
  computation, no conjecture in sight.
- Best Fit on the van der Corput sequence instead of a Kronecker sequence: a neighbour of the
  probed question, not computed.

The "known" notes in this list are from memory, not from a search made this pass.

## Evidence

Code: `search/prospects/2026-12-02-ndesmo-kronecker-best-fit/`. All of it is floating point; the
smallest margin in any fit decision up to N = 10^6 was 2.0e-7, far above rounding error, but no
run is exact arithmetic. All figures below are [numerical].

`python pack.py phi 1000000 bf` (bins and waste at Fibonacci N and powers of 10):

| N | bins | W(N) | W(N)/√N |
|---|---|---|---|
| 10946 | 5516 | 43.28 | 0.414 |
| 75025 | 37630 | 117.78 | 0.430 |
| 196418 | 98403 | 194.28 | 0.438 |
| 514229 | 257433 | 318.78 | 0.445 |
| 832040 | 416423 | 402.72 | 0.442 |
| 1000000 | 500442 | 441.06 | 0.441 |

- Consecutive Fibonacci N multiply W by about 1.27 ≈ √φ, alternating slightly above and below.
- A least-squares fit of log W on log N over seven Fibonacci N from 1597 to 514229 gives
  exponent 0.522 (`python anatomy.py`). W/√N rises slowly from 0.38 at N = 1000 to 0.44 at
  10^6, so a slowly growing factor (a power of log N) is **not** excluded by this data.
- Other α, Best Fit, W/√N at N = 300000 (`python side.py`): √2 0.435, √3 0.420, e 0.438;
  π 1.23 and still climbing (π is very well approximated by 355/113); uniform random items 1.3.
- First Fit, φ: W/√N climbs from 0.63 at N = 1000 to 1.18 at N = 30000, so First Fit looks like
  a larger exponent, as it is for random items (N^(2/3)).
- Offline, Best Fit Decreasing on the same items wastes 0.99, 1.39, 1.55, 2.06 at
  N = 10^3, …, 10^6. So the optimal waste is at most about 2 and the √N is a cost of packing online.
- Anatomy at N = 514229: 257433 bins, of which 3522 hold one item, 251045 two, 2847 three and 19
  four or more. Waste 147.2 sits in one-item bins and 171.5 in two-item bins; bins with three or
  more items waste 0.1 in total. Across Fibonacci N the one-item waste grows by about 1.57 per
  step (exponent near 0.47) and the two-item waste by about 1.71 (exponent near 0.56).

## Verdict

`unclear`. The question was not found in the works searched (snippet-level search), it is not
trivial, and growth close to √N is stable over three decades [numerical]. Two things are missing
for `promising`:

- **A way to check an answer.** An asymptotic statement like this has no certificate, and a Lean
  proof is far off. A checkable weaker statement would be needed first, for example a lower
  bound W(N) ≥ c√N along Fibonacci N with an explicit c, proved through the pair-matching
  reduction below. I have no proof of one.
- **Evidence that separates the conjecture from its neighbours.** The data fit N^0.52 and cannot
  tell √N from √N times a small power of log N, which is exactly what the conjecture asserts.
  Exact integer arithmetic in Z[φ] to N = 10^8 or beyond would be needed, and even that only
  constrains the power of the logarithm.

Also, before anyone proposes this, the nearest hits (Shor 1986; arXiv 1404.4526) should be
opened and read, since the search here read snippets only.

Whether this is interesting is my opinion: it would be a clean deterministic counterpart to
Shor's theorem, showing that the √N in online Best Fit is not caused by randomness. No proposal
is filed from this probe.

First attack, and where it stops. Since over 97 percent of bins hold exactly two items, look at
pairs. If x_j + x_k ≤ 1 then x_j + x_k = frac((j + k)φ), so the bin holding items j and k wastes
exactly δ(j + k), where δ(m) = 1 − frac(mφ). Best Fit therefore reduces, up to the rare bins of
three or more, to an online matching on the integers: item k joins the waiting j for which
δ(j + k) is smallest and positive. The good sums m = j + k are those with δ(m) small, which the
three-distance theorem describes exactly. This is consistent with the √φ rhythm along Fibonacci
N. It stops at the count of unmatched items: I have no argument for why about √N items are left
waiting, nor for the growth of the two-item waste. A next step would be exact integer arithmetic
in Z[φ] to N = 10^8, to separate √N from √N log^a N, and the same run for the van der Corput
sequence.
