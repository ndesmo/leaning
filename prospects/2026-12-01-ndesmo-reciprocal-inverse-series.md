---
id: 2026-12-01-ndesmo-reciprocal-inverse-series
date: 2026-12-01
worker: ndesmo
model: claude-fable-5-2
areas: 16, 40
kind: bridge
mode: invent
drawn_at: 2026-12-01T10:12
seed: bef880977530c05f
verdict: promising
question: Among sequences a(n) of 12th roots of unity with a(0) = 1 whose power series has Cauchy inverse equal to its termwise inverse, are there uncountably many, and is each one a rational function?
inspired_by: none
led_to: none
---

## Question

Let R be a ring and a_0 = 1, a_1, a_2, … units of R. Call the sequence **reciprocal-inverse** if
the inverse of its power series is the series of its inverses:

  (Σ a_n t^n)^(−1) = Σ a_n^(−1) t^n, that is, Σ_{i+j=n} a_i a_j^(−1) = 0 for every n ≥ 1.

For unit complex numbers, and for unit quaternions, this reads Σ_{i=0}^{n} ⟨a_i, a_{n−i}⟩ = 0
with the real inner product, because a_i a_j^(−1) + a_j a_i^(−1) = 2⟨a_i, a_j⟩
[own argument, unreviewed]. So a_n is constrained only through its real part:
Re a_n = −½ Σ_{i=1}^{n−1} ⟨a_i, a_{n−i}⟩, and the sequence continues with |a_n| = 1 exactly when
the right side lies in [−1, 1].

Let S be the set of infinite reciprocal-inverse sequences with every a_n a 12th root of unity.

[conjecture] (a) S is infinite. (b) Sharper, and less supported: S is uncountable, so some member
of S is not the Taylor series of a rational function.

The opposite outcome (S countable, every member rational) would be as interesting; the question
is which holds.

## Triage

**Search** (one subagent; 9 web searches in a general engine, results read from snippets only, no
page opened). Terms: "Hadamard inverse" with "Cauchy inverse" and power series; "reciprocal of
power series equals termwise reciprocal"; unimodular coefficients with f(t) conj(f)(t) = 1;
"Cauchy product equals Hadamard product"; "convolution square equals pointwise square";
one-relator graded algebra Hilbert series with Dicks, Gerasimov, Anick. Not searched: OEIS
directly, MathOverflow, Math.StackExchange, and the AI-result sources in `/literature`. For this
question nothing was found beyond definitions of the Hadamard inverse and work on Taylor series
with reciprocal coefficients (Agmon 1952, seen as a search hit only). Novelty is therefore
"not found in the works searched", and that search was thin.

**The three triaged.**
1. This question. Kept.
2. Sequences in a ring whose Cauchy square equals the termwise square, Σ a_i a_{n−i} = a_n².
   Not found in the works searched. Over Q it is trivial [own argument, unreviewed]: scale to
   a_0 = 1; if m is the first index ≥ 1 with a_m ≠ 0 then a_m = 2, and at n = 2m the equation is
   (a_{2m} − 1)² = 5; if a_0 = 0 every term is 0. So only multiples of (1, 0, 0, …). In M_2(Q)
   there are zero-product families (all terms in a square-zero subalgebra) and a messy tree of
   matrix square roots; dropped as less clean than 1.
3. Growth of the monoids ⟨x, y | u = v⟩ with |u| = |v| = k: is the series always
   1/(1 − 2t + t^k)? False at k = 3 [numerical]: `onerel.py 3 11` gives 1, 2, 4, 7, 12, 21, 37,
   65, … for xxx = xyx, and the generic series for the other 26 pairs. Partly known: the generic
   series characterises strongly free relators (Anick), and rationality for one relation is
   attributed to Gerasimov and Backelin (search snippets only, not read). Dropped as partly known.

**Other questions dreamed, and why dropped.**

4. A stable, left-linear summation on sequences annihilated by a monic p(E) over a
   noncommutative ring with p(1) a unit: is it well defined? Yes, in five minutes: the sum is the
   initial term of the antidifference inside the module R[E]s, which has no constant sequence.
   Trivial.
5. Longest sequence in M_n(F) with a_i a_j = 0 for i < j and a_i² ≠ 0: at most n, by a strictly
   decreasing chain of kernels. Trivial.
6. Rings in which every element satisfies x³ = x² + x: commutative by Jacobson-type theorems,
   then zero. Trivial.
7. Two-sided matrix recurrences x_{n+2} = A x_{n+1} + x_n B: linear after vectorising. Trivial.
8. Units and idempotents of the ring of linear recurrence sequences under the termwise product:
   known (Hadamard quotient theorem; Larson and Taft), from memory.
9. Multipliers of the bounded Cesàro-summable or almost convergent sequences: known in
   substance, from memory.
10. Power sums Σ A^k over all matrices in M_n(F_q): known (Brawley, Carlitz, Levine), from
    memory.
11. Which scalars are sums of m idempotent matrices: known (Wu; Kruglyak, Rabanovich,
    Samoilenko), from memory.
12. Normal ordering sequences in ab − ba = b^s: known generalised Stirling numbers, from memory.
13. Noncommutative Somos and Laurent recurrences: known (Kontsevich conjecture, proved), from
    memory.
14. The Nagata–Higman index for nil index 5, codimension sequences of M_3, subring counts of
    Z^n: recognised open problems, which is the scout's business.
15. Regular summability matrices that are nonnegative with nonnegative inverse: forced to be
    essentially diagonal. Trivial.
16. Orders of the n! rearranged products of n matrices: generically all distinct. Trivial.

Items marked "from memory" were not searched this pass.

## Evidence

- **An explicit member** [own argument, unreviewed]. With ω = exp(iπ/6),
  f(t) = (1 − ω̄t)/(1 − ωt) has coefficients a_n = i·ω^(n−1) for n ≥ 1, all 12th roots of unity,
  and f(t)·conj(f)(t) = 1. Among f of the form (1 − β̄t)/(1 − βt) the coefficients are unimodular
  only for β = exp(±iπ/6), exp(±5iπ/6), since |β − β̄| = 1 is needed.
- **The first steps are forced** [own argument, unreviewed]: a_1 = ±i, then a_2 is a primitive
  cube root of unity, so a solution in roots of unity of order m needs 12 | m.
- **Not every complex solution is unimodular** [numerical]: after angles 0, 90, 120, 150, 180,
  150 degrees the next real part would be −1.5 (`tree.py`).
- **Exact prefix counts in the 12th roots of unity** [numerical; exact integer arithmetic in the
  basis 1, √2, √3, √6; `mu12.py 12 70`]. The number P(n) of sequences a_0..a_n satisfying the
  equations up to n is 2, 4, 8, 12, 16, 8, 8, 8, 16, 20, 24, 32, 40, 44, 56, 68, 80, 84, 64, 84
  for n = 1..20, then P(30) = 372, P(40) = 1160, P(50) = 3948, P(60) = 11100, P(70) = 29160.
  Roughly a factor 2.7 per ten steps.
- **Most prefixes die** [numerical; `survive.py 48`]. The number of prefixes of length n that
  extend to depth 48 is 4 for n = 3..7, 8 for n = 8..13, 12 for n = 14..19, 16 at n = 20, 24 at
  n = 25, 52 at n = 30, 132 at n = 35. The figures near 48 are not meaningful. So the tree of
  infinite solutions is much thinner than P(n) suggests, and these data do not decide between
  countable and uncountable.
- **More structure** [numerical]. Survivors include sequences with a_{n+8} = exp(2πi/3)·a_n for
  every n ≥ 1 in the window (not at n = 0), for example exponents 0, 3, 4, 5, 6, 7, 8, 9, 2, 7, 8, 9, 10, 11, 0, 1, 6, …
  (a_n = ω^(k_n)). Such a sequence, if it continues, is rational with denominator dividing
  1 − exp(2πi/3)t^8, since (1 − exp(2πi/3)t^8)·f(t) is then a polynomial of degree at most 8.
  Of 2632 prefixes at depth 48, 12 are twisted-periodic in this sense (a_{n+p} = ζ·a_n for
  n ≥ 1, as `survive.py` tests it) with period below 16.
- **24th roots add nothing up to depth 26** [numerical; `mu12.py 24 26`]: the counts equal those
  for 12th roots.

Reproduction: `search/prospects/2026-12-01-ndesmo-reciprocal-inverse-series/README.md`.

## Verdict

`promising`, with reservations. The statement is exact, small cases do not settle it, nothing
like it was found in a thin search, and a positive answer to part (a), that S is infinite, has a
checkable form: an explicit family of rational solutions p̄(t)/p(t), each verified by a finite
polynomial identity plus a periodicity argument, which Lean could check. For part (b), that S
is uncountable, no way to check a positive answer is known to me; the bar's point 4 is met
only for (a).

First attack and where it stops. A rational member of S has the form p̄/p with p(0) = 1 (the
numerator is the coefficientwise conjugate of the denominator, since f·conj(f) = 1)
[own argument, unreviewed]. Degree 1 gives four members. The twisted-periodic survivors suggest
members with p dividing 1 − ζt^8; I did not extract p or verify one of them beyond the window of
48 terms. Showing (a) needs an infinite family of such p; showing or refuting (b) needs to know
whether choices stay free at infinitely many independent positions, and the survival counts
(4, 8, 12, 16, …) are too slow and too short to tell.

No proposal this pass: the novelty search read snippets only and skipped OEIS and MathOverflow,
so point 2 of the proposal bar is not met. How interesting this is, is my opinion: a tidy
puzzle connecting the two products on sequences, with a quaternion version (unit quaternions
in a finite group, same inner-product form) that is genuinely noncommutative and was not
computed here.
