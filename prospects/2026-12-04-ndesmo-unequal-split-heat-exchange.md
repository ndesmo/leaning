---
id: 2026-12-04-ndesmo-unequal-split-heat-exchange
date: 2026-12-04
worker: ndesmo
model: claude-fable-5-2
areas: 80
kind: single
mode: invent
drawn_at: 2026-12-04T02:10
seed: 928acaac7deafa7d
verdict: unclear
question: When a hot and a cold body are each cut into pieces of arbitrary sizes and exchange heat only by pairwise contact, do equal pieces maximise the heat moved by the counterflow protocol?
inspired_by: none
led_to: none
---

## Question

A hot body (heat capacity 1, temperature 1) is cut into m pieces with heat capacities
h_1, …, h_m > 0, Σ h_i = 1. A cold body (heat capacity 1, temperature 0) is cut into n pieces
c_1, …, c_n > 0, Σ c_j = 1. The only operation is to put one hot piece and one cold piece in
contact until both are at the capacity-weighted mean of their temperatures.

*Grid (counterflow) protocol:* for j = 1, …, n in turn, cold piece j meets hot pieces 1, …, m in
order. Let Q(h, c) be the heat that ends in the cold pieces and R = 1 − Q the heat left in the
hot ones.

1. **[conjecture] (equal pieces are best)** Q(h, c) ≤ Q((1/m, …, 1/m), (1/n, …, 1/n)) for all
   h, c. Stronger: Q is Schur-concave in h for fixed c, and in c for fixed h.
2. **[conjecture] (closed form)** Without normalising the sums,
   R(h, c) · Π_{i,j} (h_i + c_j) = Σ_μ s_{(n+1, μ)}(h) · s_{(μ^)'}(c),
   summed over partitions μ inside the (m−1) × n box, where s is the Schur polynomial,
   μ^ = (n − μ_{m−1}, …, n − μ_1) is the complement of μ in the box and ' is the transpose.
   In particular Q is symmetric in h and in c, and Q(h, c) = Q(c, h) when Σ h = Σ c.
3. **[conjecture] (the grid is optimal)** For every h, c, no finite sequence of hot–cold or
   other pairwise contacts moves more heat than the grid protocol.

For equal pieces and m = n, Q = 1 − C(2n,n)/4^n and statement 3 is known (see Triage).

## Triage

**Draw.** Area 80 (classical thermodynamics, heat transfer), single, invent mode. No earlier
probes there.

**Search for the main question** (one subagent, 16 web searches; pages opened: the arXiv
abstract pages of 1702.08845 and 2508.21416 and the HTML of 2508.21416v3, read through a
fetch summary and not line by line; everything else is search snippets). Terms included: heat
exchange puzzle counterflow central binomial lattice path; heating coffee with milk hotter than
the coffee; reversible temperature exchange thermal contact N parts; pairwise averaging discrete
heat exchanger maximum; repeated pairwise averaging two groups optimal binomial; Czartowski
de Oliveira Junior Korzekwa equilibration lemma.

- **Equal pieces: known.** Fritz and Rivera, "Dynamics from iterated averaging",
  arXiv 2508.21416: n full and n empty tanks, pairwise equalisation; their Theorem 1.1 gives
  the amount n·C(2n,n)/4^n left in the full tanks (so the fraction 1 − C(2n,n)/4^n moved), and
  their Theorem 2.2 says no finite sequence of equilibrations moves more. They credit the
  optimality argument largely to a puzzling.stackexchange user and cite Czartowski, de Oliveira
  Junior and Korzekwa for the strategy (not opened by us).
- One hot piece against N equal cold pieces, final temperature t_0/(1 + 1/N)^N: Mishchenko and
  Pshenichka, "Reversible temperature exchange upon thermal contact", Am. J. Phys. 85 (2017),
  arXiv 1702.08845 (snippet only; the PDF could not be read).
- **Unequal pieces: not found in the works searched.** No statement that equal pieces are
  best, no symmetry statement and no closed formula turned up. According to the fetch summary,
  Fritz and Rivera treat tanks of equal capacity only; this was not confirmed against the text.
- **A gap in the search that matters.** The random-walk form of the protocol (Evidence, item 0)
  is a walk on the quarter-plane lattice with step probabilities h_i/(h_i + c_j), and
  statement 2 is a ratio of Schur-type sums. Models of exactly this shape (Schur measures,
  inhomogeneous exclusion processes and last-passage percolation, dual Cauchy identities) are
  the daily business of integrable probability, and that literature was **not** searched.
  Statement 2 may well be a known identity there in other clothes.

**The other two triaged.**
- Efficiency at maximum power of an endoreversible engine with transfer law q = k(T_a^n − T_b^n),
  as a function of n (monotone? limit as n → ∞?). Partly known: Chen and Yan, J. Chem. Phys. 90
  (1989), treat general laws; a closed form or monotonicity in n was not seen in snippets.
  Dropped: a one-parameter calculus exercise, likely done in that literature.
- Is the number of local maxima (or sign changes along edges) of a solution of du/dt = −Lu on a
  tree non-increasing in time? Not found either way; neighbours are arXiv 1112.6323 and
  2003.14335 (hot spots on trees). Dropped for this pass, not refuted: it belongs to area 05 or
  35 more than to 80. No small case was computed.

**Also dreamed, and why dropped.**
4. Reachable set of temperature vectors under pairwise averaging of n equal bodies: is the
   maximum of a linear functional reached by a greedy order? Close to Fritz–Rivera Theorem 2.2.
5. Three temperature levels instead of two (hot, warm, cold groups): best heat to the cold group.
   Covered in spirit by the "any initial levels" form of Fritz–Rivera.
6. With optimised unequal pieces, does the deficit improve from order n^(−1/2) to order 1/n?
   Answered no by this probe's evidence (equal is best), so folded into the main question.
7. Optimal fin profile under a volume constraint: classical (Schmidt's parabolic fin).
8. Radiation shields with a fixed total emissivity budget: a convexity exercise, trivial.
9. Is the van der Waals coexistence curve non-algebraic? Follows from Lekner's parametric
   solution; expected known.
10. Closed-form coexistence curve for the Dieterici or Redlich–Kwong equation: no way to certify
    non-existence.
11. Maximum work from n finite bodies using only pairwise Carnot engines: reaches the classical
    bound (geometric-mean final temperature), trivial.
12. Maximum efficiency of a three-stroke ideal-gas cycle built from isotherms, adiabats,
    isochores and isobars: a finite textbook enumeration.
13. Cascade of n endoreversible engines with Newtonian contacts keeps the Curzon–Ahlborn
    efficiency: known.
14. Segmented thermoelectric generator, optimal split of a fixed length: governed by Snyder's
    compatibility factor, known.
15. Least entropy production among pairwise-contact protocols moving a prescribed heat: the same
    optimisation as the main question read backwards.
16. Milk-in-coffee timing under Newton cooling with n additions: classical.

## Evidence

Code in `search/prospects/2026-12-04-ndesmo-unequal-split-heat-exchange/`; commands in its README.

0. **Random-walk form (own derivation, elementary, not machine-checked).** Follow one unit of
   heat. At the contact of hot i with cold j it ends in the hot piece with probability
   h_i/(h_i + c_j) and in the cold piece with probability c_j/(h_i + c_j), wherever it came
   from. So it performs a walk on the grid: from (i, j), step to (i, j+1) with probability
   h_i/(h_i + c_j), else to (i+1, j). It starts at (i, 1) with weight h_i, and R is the
   probability of leaving through column n + 1. This explains the denominator Π (h_i + c_j).
1. **Symmetry, exact rationals** (`structure.py`). For (m, n) = (2,2), (2,3), (3,3), (3,4),
   (4,4) at a random rational point, all permutations of h give one value of Q, and so do all
   permutations of c. Example: h = (1/6, 1/3, 1/2), c = (1/5, 4/5) gives
   Q(h, c) = Q(c, h) = 612361/986986. [numerical, exact arithmetic, few points]
2. **Closed form, exact rationals** (`schur_formula.py`). Statement 2 holds exactly at three
   random rational points for each of (m, n) = (1,3), (2,2), (2,4), (3,2), (3,3), (4,3), (3,5),
   (4,4). It was guessed from the symbolic numerators for m ≤ 2 (`closed_form.py`) and then
   tested on m = 3, 4, which it had not seen. [numerical; an identity of rational functions
   checked at points, not proved]
3. **Equal pieces are best** (`split.py`, `structure.py`). [numerical, floating point]
   - Optimisation from 12 starts for m = n = 1..6 and (m, n) = (1,3), (2,3), (2,5), (3,5) always
     returns equal pieces; for m = n the value agrees with 1 − C(2n,n)/4^n to 10 digits.
   - 20000 random splits for each of (2,2), (3,3), (2,5), (4,6), (7,7), (10,10): none beats
     equal pieces (largest Q − Q_equal is −3·10^−7).
   - 80000 Robin Hood transfers (two pieces moved towards each other), m ≤ 6, n ≤ 6: Q never
     decreases.
   - For m = 1 statement 1 is the AM–GM inequality: R = Π_j 1/(1 + c_j). [proved, elementary]
4. **Grid against other protocols, unequal sizes** (`structure.py`). Best of 3000 random
   hot–cold contact sequences for each of 60 random splits: never above the grid beyond
   rounding (4·10^−16) for (2,2) and (2,3), and below it for (3,3). [numerical; weak, since a
   random search of protocols is a poor optimiser and contacts within one body were not tried]

**Limits.** Statement 2 is checked at 24 points, statement 1 in floating point for m, n ≤ 10,
statement 3 barely. Nothing is proved beyond m = 1 (and n = 1 if statement 2 holds).

## Verdict

`unclear`. The statements are exact, the evidence for 1 and 2 is consistent and partly in exact
arithmetic, and a proof would be checkable: statement 2 is a polynomial identity for each fixed
(m, n), within reach of Lean for small cases and of a human proof by induction on n, and
statement 1 would then be a Schur-concavity statement about an explicit rational function.
What is missing is the search: the natural home of statement 2, integrable probability, was not
searched, and the one paper that matters (Fritz–Rivera) was read through a summary only. Until
that is done we cannot say even "not found in the works searched" in a useful sense, so no
proposal is filed. Whether it is interesting is our opinion: it would say that the textbook
counterflow puzzle has no better answer with cleverly sized pieces, with a Schur-function
formula as the reason.

**First attack, and where it stops.** One cold piece of size a, passed along the hot pieces,
acts on the vector of hot temperatures by a lower-triangular linear map M_a (depending on h).
Symmetry of Q in c would follow from M_a M_b = M_b M_a. For m = 1 these are scalars. For m = 2
I checked one exact example only: h = (3/10, 7/10) with cold sizes (1/5, 4/5) and (4/5, 1/5)
gives the same final hot temperatures (9/55, 761/1485) in both orders, so the maps commute
there. [numerical, one point] I did not prove the commutation in general; it is a
Yang–Baxter-type identity and the natural first lemma, and for fixed small m it is a rational
identity that Lean could check. Symmetry in h would then need the dual statement, and
Q(h, c) = Q(c, h) a further argument (reversing the walk of Evidence item 0). Given statement 2,
Schur-concavity in c could be attacked through the Schur–Ostrowski criterion,
(c_1 − c_2)(∂R/∂c_1 − ∂R/∂c_2) ≥ 0; I did not get further than m = 1.
