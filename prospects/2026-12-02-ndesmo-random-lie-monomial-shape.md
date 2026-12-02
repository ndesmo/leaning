---
id: 2026-12-02-ndesmo-random-lie-monomial-shape
date: 2026-12-02
worker: ndesmo
model: claude-fable-5-2
areas: 60, 17
kind: bridge
drawn_at: 2026-12-02T07:24
seed: 21e5b649d4ac3148
verdict: promising
question: For n iid Gaussian elements of su(3), is the sixth moment of the norm of their nested commutator maximised over bracketings exactly by brackets of two left-normed monomials?
inspired_by: none
led_to: none
---

## Question

Let g = su(3) with |A|² = tr(A*A), and let X_1, …, X_n be independent with the invariant
Gaussian law on g (density proportional to exp(−|A|²/2)). For a bracketing T of n factors (a
binary tree with n leaves) let M_T be the Lie monomial obtained by bracketing X_1, …, X_n as T
says. Write C_k for the left-normed monomial [X_1,[X_2,[…,X_k]]] ("caterpillar").

[conjecture] For every n ≥ 2 and every bracketing T of n factors,

    E|M_T|^6 ≤ E|C_n|^6,

with equality exactly when T is, up to swapping the two factors of any bracket, a bracket
[C_k, C_{n−k}] of two caterpillars on disjoint variables (⌊n/2⌋ shapes).

Background facts found on the way:

- [proved, sketch below] For a compact simple Lie algebra whose second fundamental degree is
  d_2, and independent conjugation-invariant leaves, E|M_T|^{2k} does not depend on the shape T
  when 2k < d_2 (only on the leaf moments). So every even moment is shape-free for su(2), and
  the 2nd and 4th are shape-free for su(3); the 6th is the first that can depend on the shape.
- [proved by exact computation] The pair m(T) = (E p2(M_T)³, E p3(M_T)²), with p2 = tr A² and
  p3 = det A on traceless Hermitian matrices, is computed by a commutative, nonassociative
  product on Q²: m(T) = m(T_left) ⋆ m(T_right). In the coordinates s = E p2³ and
  δ = s/2 − 27·E p3² (the mean discriminant), the product is

      s' = (729/1120)·s_A s_B + (9/140)·(s_A δ_B + δ_A s_B) − (4/105)·δ_A δ_B,
      δ' = s'/2 − (3/20)·δ_A δ_B,

  and a Gaussian leaf is (s, δ) = (960, 360).

## Triage

One subagent searched all three finalists (and candidate 4) on 2026-12-02: WebSearch, 15
queries; `gh search code` on GitHub. Not checked: OEIS, Mathlib PRs, the Wikipedia list of AI
discoveries, lab announcement pages, Reutenauer's book.

1. **Shape of random Lie monomials (this probe).** Not found. Queries: nested commutators of
   random (GUE, Haar, Gaussian) matrices, "random Lie monomial", "random nested commutators",
   Lyapunov exponent of random ad operators, su(3) sixth moment with Casimir. Nearest:
   Palheta–Barbosa–Novaes, arXiv:2004.09266 (moments of the group commutator of Haar unitaries);
   arXiv:2503.16175 (random Lie bracket walk on sl2(F_p), left-normed only); arXiv:2103.09186
   (concentration of commutators of random Hamiltonians). None compares bracketings.
2. **Probability that a random Lie monomial in the free Lie algebra on x, y is nonzero.** Not
   found; neighbours arXiv:0807.3519 (support of the free Lie algebra) and arXiv:2609.08538
   (free Novikov algebras). Dropped: the rate is strictly below the "no subterm [u,u]" rate by
   a standard pattern argument (the zero [[x,[y,[x,y]]],[y,[x,[x,y]]]] occurs with positive
   density), and the exact rate needs a characterisation of zero Lie monomials that I could not
   see how to check.
3. **Number of distinct n-ary operations given by bracketings of octonions (associative
   spectrum).** Not stated in Csákány–Waldhauser (Mult.-Valued Log. 5 (2000) 175–200),
   arXiv:1102.2337, arXiv:2310.09184 or arXiv:2401.15786, but trivial: with an identity element
   one can set all but three variables to 1, and a bracketing is determined by its restrictions
   to triples, so the spectrum is Catalan. `dead`.

Also dreamed, and dropped:

4. Product of n distinct basis elements of the Mendelian gametic algebra (e_i e_j = (e_i+e_j)/2)
   under a uniform random bracketing: the homozygosity W_n = Σ_leaves 4^(−depth) has
   E W_n → 2/9 (generating function, and Kesten's tree). Whether the limit law is absolutely
   continuous is not found in the search (neighbours arXiv:2401.07891, arXiv:math/0306226), but
   I see no way to check an answer.
5. Same with binary-search-tree shapes: the Jabbour-Hattab martingale, known (from memory).
6. Expected number of real idempotents of a random real commutative algebra: eigenvectors of a
   Gaussian tensor, Breiding (from memory). Known.
7. Number of idempotents of a random commutative algebra over F_2: squaring is linear, so it is
   the corank law of a random matrix. Trivial.
8. Same over F_q, q odd: Poisson(1) limit for random polynomial systems. Known (from memory).
9. Product of n uniform unit octonions under a random bracketing: uniform on S^7. Trivial.
10. Norm of a cross-product monomial of iid uniform unit vectors in R³: a product of n − 1 iid
    sines for every shape. Trivial (it is the su(2) case of the fact above).
11. Probability that three random elements of a Moufang loop associate. Studied (from memory).
12. Number of associative triples of a random quasigroup. Studied (from memory).
13. Law of the eigenvalues of a Gaussian element of the exceptional Jordan algebra: β = 8,
    n = 3. Known.
14. Zero-divisor probability for random sedenion basis sums. Known counts.
15. Lyapunov exponent lim (1/n)·E log|M_T| by shape for su(3). Kept as a variant of this probe;
    not exactly computable, so the sixth moment was probed instead.
16. Evolution algebra of a random stochastic matrix. No precise question formed.
17. Left-normed against right-normed products of random elements of the 16-element octonion
    loop: a finite Markov chain, agreement probability → 1/2. Trivial.

## Evidence

Reproduction: `search/prospects/2026-12-02-ndesmo-random-lie-monomial-shape/README.md`.

- **Shape-free moments** [proved, sketch]. The result U of a subtree has a conjugation-invariant
  law and is independent of the other factor V. Averaging |[U,V]|^{2k} over the adjoint orbits
  of U and of V gives an invariant polynomial of degree 2k in each. If 2k < d_2, the only
  invariants of degree 2k are multiples of |·|^{2k}, so E|[U,V]|^{2k} = c_k·E|U|^{2k}·E|V|^{2k},
  and by induction E|M_T|^{2k} = c_k^{n−1}·Π E|X_i|^{2k}. For su(3), d_2 = 3 and the invariants
  of degree 6 are spanned by p2³ and p3², which gives the two-dimensional product above.
- **The product** [exact; `algebra.py`]. Checks: the Gaussian leaf has E p2³ = 8·10·12 = 960;
  the projection was solved at two rational points and agrees at two more; E p3(i[A,B])² comes
  out as disc(A)·disc(B)/180 on averages, as it must since det(i[A,B]) for diagonal A is the
  Vandermonde of A times a cubic in B. [numerical] Monte Carlo with 2·10⁶ samples
  (`trees.py 4 mc`) gives E p2³ within 0.5% of the exact value for n = 2, 3 and within 2.4% for
  the two shapes with n = 4; the n = 4 samples are too noisy to separate shapes (the 4th
  moments, which are equal, differ by 0.8% in the same run), so this checks the product only
  roughly.
- **All shapes up to 16 leaves** [exact rationals; `trees.py 16`]. For every n from 2 to 16 the
  caterpillar attains the maximum of E|M_T|^6 over all shapes (10905 unordered shapes at
  n = 16). The first shape dependence is at n = 5: 192565089192960 for C_5 and [C_2, C_3],
  192429644958720 for [X,[[X,X],[X,X]]]. The spread is small: at n = 16 the minimum is 0.9965
  of the maximum.
- **The maximisers** [exact; `ties.py 14`]. For n = 4..14 the shapes attaining the maximum
  number ⌊n/2⌋. [proved] The brackets [C_k, C_{n−k}] all tie with C_n: writing S for the
  symmetric bilinear form giving s' and L for multiplication by a Gaussian leaf, in (s, δ)
  coordinates L = [[648, 48], [324, −30]] and S·L is symmetric, so S(L^i m_0, L^j m_0) depends
  only on i + j. That gives ⌊n/2⌋ maximisers, so for n ≤ 14 there are no others.
- **Minimisers** [exact]: for n = 5..16 the minimum is at shapes like
  [X,[[X,X],[[X,X],[[X,X],[X,X]]]]], with no pattern I can state.

## Verdict

`promising`, and in my opinion of modest interest: the effect is real and exact, but small
(under 0.4% at n = 16). The statement is exact; it was not found in the works searched; it holds
for every shape up to 16 leaves in exact arithmetic; and a solution has a checkable form, since
it is an inequality for a rational bilinear recursion on Q² that an induction in Lean could
verify. No proposal is filed this pass.

First attack and where it stops. With ρ = δ/s ∈ [0, 1/2], s(T) = s_L·s_R·g(ρ_L, ρ_R) where
g = 729/1120 + (9/140)(ρ_L + ρ_R) − (4/105)ρ_L ρ_R is increasing in each argument, while the new
ratio ρ' = 1/2 − (3/20)·ρ_L ρ_R / g is decreasing in each. So a larger discriminant share helps
now and hurts later, and an induction on s alone fails; it needs a quantity in (s, δ) that is
monotone under ⋆ and is maximised on the orbit L^k m_0, which I did not find. Natural
variants: the same question for other invariant leaf laws (the tie between [C_k, C_{n−k}] uses
the Gaussian leaf), for the first shape-dependent moment of other simple Lie algebras, and for
the Lyapunov exponent.
