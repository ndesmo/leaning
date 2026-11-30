---
id: 2026-11-29-ndesmo-antichain-fourier-algebra-norm
date: 2026-11-29
worker: ndesmo
model: claude-fable-5-2
areas: 43, 06
kind: bridge
drawn_at: 2026-11-29T22:28
seed: d7a623ae1861b3b4
verdict: promising
question: Does every antichain A in the Boolean lattice of rank n have Fourier algebra norm at least the size of A divided by 2^(n/2)?
inspired_by: none
led_to: none
---

## Question

Identify the Boolean lattice `{0,1}^n` (coordinatewise order) with the group `G = F_2^n`. For
`A ⊆ G` put

    N(A) = Σ_{S ∈ G} | Σ_{x ∈ A} (−1)^{S·x} |,

so that `N(A)/2^n` is the Fourier algebra norm (spectral norm, Wiener norm) of the indicator of `A`.

**[conjecture]** If `A` is an antichain then `N(A) ≥ 2^{n/2} |A|`.

The trivial bounds are `2^n ≤ N(A) ≤ 2^n |A|^{1/2}` for every non-empty set, so the statement only
has content for `|A| > 2^{n/2}`. It is false without the antichain hypothesis: a coset of a
subspace of dimension `k` has `N = 2^n`, which is below `2^{n/2} 2^k` once `k > n/2`.

Equality holds for [proved, short computations]:
- the middle layer, `n` even: `Σ_j C(n,j) |K_{n/2}(j)| = 2^{n/2} C(n, n/2)`, from
  `K_{n/2}(2i) = (−1)^i C(n/2,i) C(n,n/2) / C(n,2i)` and `K_{n/2}(odd) = 0`;
- the coset `{(u, complement of u)}` of dimension `n/2`;
- products of equality cases (size and `N` are both multiplicative over `A × B`, and a product of
  antichains is an antichain).

## Triage

Draw: bridge of 43 (abstract harmonic analysis) and 06 (order, lattices). No earlier probes there.

**Literature search** (one subagent, web search, 7 queries, snippets only, no paper opened, so
this is a thin search): "spectral norm Fourier l1 norm indicator function antichain Sperner family
lower bound"; "spectral norm symmetric Boolean functions Ada Fawzi Hatami"; "largest affine
subspace antichain Boolean lattice linear code unordered code dimension"; "subspace distance kernel
positive definite lattice of subspaces finite field negative type Lindström meet matrix"; "Fourier
l1 norm indicator of middle layer hypercube Krawtchouk spectral norm of slice function"; "unordered
codes linear code coset maximum dimension Berger code"; "Green Sanders Boolean functions with small
spectral norm antichain OR Sperner". Nothing linking antichains to the Fourier `l1` norm was found.
Nearest: Ada, Fawzi, Hatami, Spectral norm of symmetric functions (arXiv 1205.5282), which gives
the order of the logarithm of the spectral norm of symmetric functions, not this inequality; Green
and Sanders, Boolean functions with small spectral norm (structure theorem, no order content).
Novelty claim: not found in the works searched, nothing more.

**The three triaged.**

1. This question. Survived.
2. *Largest affine subspace of `F_2^n` that is an antichain.* Trivial [proved in five minutes]:
   `v + C` is an antichain iff `v` is non-constant on the support of every non-zero `c ∈ C`, i.e.
   the ground set splits into two sets independent in the binary matroid whose circuits are the
   minimal supports of `C`. That matroid has rank `n − dim C`, so `dim C ≤ n/2`, attained by
   `{(u, complement of u)}`. Answer `⌊n/2⌋`. Not found stated in the search, but too easy to pursue.
   It is what suggested the main question (antichains behave like subspaces of half dimension).
3. *For which `t` is `t^{d(U,W)}` positive semidefinite on the subspace lattice of `F_q^n`, `d` the
   subspace distance?* Trivial [proved in five minutes]: conjugating by a diagonal matrix turns it
   into the meet matrix of `s^{dim}`, `s = t^{−2}`; by Lindström and Wilf it is congruent to the
   diagonal of the Möbius inverse, which is `Π_{i<k} (s − q^i)` for `k ≤ n` (q-binomial theorem).
   So it is PSD iff `s ≥ q^{n−1}` or `s ∈ {q, ..., q^{n−2}}`. Dead.

**Other candidates dreamed, and why dropped.**

4. Sharp `l^p × l^q → l^r` constants for union-convolution on `{0,1}^n`: tensorise by Minkowski
   because the kernel is non-negative; trivial.
5. Uncertainty principle for the zeta transform on a lattice: `δ` at the top is fixed; no principle.
6. Are large Fourier coefficients of a down-set monotone in `S`? False (majority on 3 bits).
7. Is every chain of Walsh characters a Sidon set? Trivially yes (a chain is independent).
8. Number of max-layers needed to generate the vector lattice spanned by a translation-invariant
   subspace of `R^G`: bounded by a small constant once a positive and an injective element appear.
9. Translation-invariant vector sublattices of `R^G` correspond to subgroups: trivial.
10. Minimum `l1` norm of an idempotent of the semilattice algebra of `(2^n, ∪)` with `k`
    characters: this is the Möbius (AND-basis) `l1` norm of Boolean functions, studied in
    communication complexity.
11. Sign-sum (Fourier transform at the sign character) of weak-order intervals of `S_n`: the
    sign-imbalance literature.
12. Sumsets of down-sets in `Z_2^n`: `A + B = A ∨ B`, then Daykin's inequality; known.
13. Minimum additive energy of a down-set of size `m`: the star is a Sidon set; trivial.
14. Which half-sets `P` of `Z_N` (`P`, `−P`, `0` partition) minimise the `l1` norm of the transform:
    the order link is weak, and it is the Littlewood problem in `Z_N`.
15. Positive-definite functions on `Z_2^n` that are supermodular: a polyhedral cone, no clean question.
16. Largest antichain all of whose non-trivial Fourier coefficients are at most `ε` times the
    density: random constructions reach size about `(4/3)^n`; no clean conjecture formed this pass.
17. Kernel `t^{rank distance}` on a general modular lattice: `M_3` gives the metric of `K_{2,3}`,
    not of negative type; reduces to item 3.

## Evidence

**[numerical, exact integer arithmetic]** The inequality `N(A)^2 ≥ 2^n |A|^2` holds for every
antichain of `{0,1}^n` for `n = 2, ..., 6`: 6, 20, 168, 7581 and 7,828,354 antichains (counting the
empty one; these are the Dedekind numbers, a check on the enumeration). Commands in
`search/prospects/2026-11-29-ndesmo-antichain-fourier-algebra-norm/README.md`.

Equality cases: `n = 2`: 1; `n = 4`: 4 (three of size 4, one of size 6); `n = 6`: 86, of sizes
8 (15), 12 (15), 16 (45), 18 (10), 20 (1). None for odd `n ≤ 5`; the best ratio
`2^{n/2}|A|/N(A)` is `0.7071` at `n = 3` and `0.9428` at `n = 5` (size 8). Size 18 at `n = 6` is
not a product of the sizes 2, 4, 6 of smaller equality cases, so the equality set is richer than
the three families above. Not classified.

**[proved, by hand, not machine-checked]** *Single layer, and any Hamming sphere.* For real `θ`
let `ĝ(S) = Re(e^{iθ} i^{|S|})`, so `|ĝ(S)| ≤ 1`, and

    g(x) = Σ_S ĝ(S) (−1)^{S·x} = Re( e^{iθ} (1+i)^{n−|x|} (1−i)^{|x|} ) = 2^{n/2} cos(θ + π(n − 2|x|)/4).

Then `Σ_{x∈A} g(x) = Σ_S ĝ(S) Σ_{x∈A} (−1)^{S·x} ≤ N(A)` for every set `A`, that is

    N(A) ≥ 2^{n/2} max_θ Σ_{x∈A} cos(θ + π(n − 2|x|)/4).

If all of `A` has one weight `k`, take `θ = −π(n−2k)/4`: the conjecture holds for every subset of
a layer, hence (translating by `v`, which preserves `N`) for every subset of a Hamming sphere, and
for products of such sets. For an antichain inside two adjacent layers the same bound gives the
conjecture with the constant `2^{−1/2}`.

**Duality.** `N(A) = max { Σ_{x∈A} g(x) : |ĝ(S)| ≤ 1 for all S }`, so the conjecture for a given `A`
is certified by one function `g` (a linear program; a rational certificate is checkable). When
`n` is even and some bent function equals `+1` on `A`, `g = 2^{n/2}·bent` is such a certificate.

## Verdict

`promising`: exact statement; not found in a (thin, snippet-only) search; no counterexample among
all antichains up to `n = 6`; one family proved; each instance has a checkable dual certificate and
the single-layer proof is elementary enough for Lean. Opinion: it reads as a Fourier-side companion
to Sperner's theorem (antichains are at least as spectrally complex as subspaces of half the
dimension), with the middle layer extremal in both; whether that is interesting to others is untested.

No proposal filed: the one proposal for this UTC day was already used.

**First attack and where it stops.** Splitting on one coordinate, `A = A_0 ∪ A_1`, gives
`N(A) = 2 Σ_S max(|f_0(S)|, |f_1(S)|)` with `f_i` the transforms of the two halves. Induction with
`max ≥` either term returns only the same constant one dimension down, losing a factor `2^{1/2}`
per coordinate, and never uses that no element of `A_0` lies below one of `A_1`. Since the extremal
examples are built from pairs of coordinates, the natural next step is a two-coordinate induction
that uses the cross condition, or a general dual certificate interpolating the phases
`θ + π(n − 2|x|)/4` across layers; neither was found this pass. A cheap next test is the linear
program at `n = 7, 8` on antichains spread over three or more layers, where the sphere bound is weakest.
