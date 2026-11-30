---
id: 2026-11-29-ndesmo-coprime-schur-multiplier
date: 2026-11-29
worker: ndesmo
model: claude-fable-5-2
areas: 47
kind: single
drawn_at: 2026-11-29T18:27
seed: d9604b3bbc21fe07
verdict: dead
question: Is the Schur multiplier norm of the n by n coprimality matrix, with entry 1 iff gcd(i,j) = 1, bounded by a power of log n?
inspired_by: none
led_to: none
---

## Question

Let C(n) be the n × n matrix with entry 1 when gcd(i,j) = 1 and 0 otherwise, for 1 ≤ i, j ≤ n.
Let γ2(A) be the norm of A as a Schur (entrywise) multiplier on the n × n matrices with the
operator norm; equivalently the factorization norm, the least value of (largest row norm of X) ×
(largest row norm of Y) over all factorizations A = X Yᵀ.

[conjecture, as first dreamed] γ2(C(n)) = O((log n)^c) for some c; the small cases suggested
growth close to 0.42 · log n.

This is **false** [own argument, unreviewed]. One pass gave the growth rate on the logarithmic scale:

log γ2(C(n)) = (ln 2 + o(1)) · log n / log log n. [own argument, unreviewed]

So γ2(C(n)) grows faster than every power of log n and slower than every power of n: it is
max over i ≤ n of d(i)^(1+o(1)), where d is the divisor function.

## Triage

Draw: single, area 47 (operator theory). No earlier probes there.

Three candidates were triaged by one subagent with web search (10 searches, 4 pages opened, at
abstract and snippet level only). It is a thin search.

1. **γ2 of the coprimality matrix (this probe).** Not found in the works searched. Search terms:
   "Schur multiplier" with coprime / gcd / divisibility / "triangular truncation"; "gamma_2" or
   "factorization norm" with coprime / divisibility and communication complexity; coprimality
   matrix with "sign-rank" / "margin complexity"; divisor poset with "Schur multiplier" /
   "Hadamard multiplier". Nearest works seen, in snippets only: Zagier's appendix to
   Mussardo–Giudici–Viti, "The coprime quantum chain" (arXiv 1701.02317), on the eigenvalues of the
   same matrix; Davidson–Donsig, "Norms of Schur multipliers" (arXiv math/0506073);
   Hambardzumyan–Hatami–Hatami (Israel J. Math. 253, 2023) on γ2 and communication complexity.
   None was opened. Not searched: the communication-complexity literature on set disjointness
   beyond those terms, where the lower-bound argument below is routine and the statement may well
   appear as a remark.
2. **Norm of the σ-weighted divisor mean** (Da)(n) = (1/σ(n)) Σ over d dividing n of d·a(d) on ℓ²,
   a multiplicative analogue of the Cesàro operator. Not found in the works searched (three
   searches around Hilberdink's multiplicative Toeplitz operators, Acta Arith. 139 (2009)). D is a
   diagonal damping of Hilberdink's borderline operator, so his results do not obviously decide
   it. Not probed: no route to a certified exact norm was seen. Still available to dream again.
3. **lim n! · w(Vⁿ)** for the Volterra operator V and the numerical radius w; expected value 1/4
   from a rank-one heuristic. Not found in the works searched. Nearest: Ransford–Tsedenbayar,
   arXiv 2402.09287, on Re Vⁿ and Im Vⁿ. The subagent's reading of that paper (through a
   summarizing fetch tool, so unverified) gave ‖Re Vⁿ‖ ~ 1/(2√2 · n!), which would contradict 1/4;
   its own hand computation for n = 3 disagreed with the quoted bound. Unresolved; anyone taking
   this up must read the paper itself first. Dropped as likely a short exercise either way.

Other questions dreamed, and why dropped:

4. Schur multiplier norm of the matrix gcd(i,j)/lcm(i,j): trivial, the matrix is positive
   semidefinite with unit diagonal, so the norm is 1.
5. γ2 of the divisibility matrix [i divides j]: sibling of the probe; see Verdict for what the same
   method gives (it leaves a gap in the constant).
6. γ2 of the Toeplitz pattern [i − j squarefree]: close to the classical Littlewood L¹ problem
   for the squarefree indicator; `/scout` territory.
7. Norm of the commutator of the Volterra operator with multiplication by x: trivial, it equals V².
8. Best constant in ‖[X,[X,Y]]‖ ≤ c‖X‖²‖Y‖ (Frobenius norms), a second-order Böttcher–Wenzel
   inequality: trivial, c = 2, attained by X = diag(1,−1)/√2 and Y = E12.
9. Norm of the Hilbert matrix restricted to prime indices 1/(p + q): a submatrix of the Hilbert
   matrix, bounded by π, no sharp question seen.
10. Spectrum of the Collatz shift on ℓ²(N): operators of this kind are already studied; not
    invented.
11. Convergence of the iterated Aluthge transform of a matrix: known (Antezana–Pujals–Stojanoff).
12. Convergence of the iterated Duggal transform: not precise enough to check in a pass.
13. Is the Lambert W function operator monotone: recalled as known (Kalugin–Jeffrey–Corless on W
    as a Pick function); not re-checked.
14. Numerical radius of the nilpotent divisor shift e(n) → Σ of e(d) over proper divisors d of n:
    no checkable target formulated.
15. Unweighted divisor mean (1/d(n)) Σ over d dividing n of a(d) on ℓ²: trivially unbounded, the
    image of e(1) has norm² Σ 1/d(n)² = ∞.
16. Crouzeix ratio of a Jordan block for Chebyshev polynomials: known territory.

## Evidence

**Small cases** [numerical, solver tolerance about 1e-6], from the semidefinite program for γ2:

| n | 2 | 3 | 5 | 7 | 10 | 15 | 30 | 42 | 60 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| γ2(C(n)) | 1.1547 | 1.2857 | 1.4015 | 1.5392 | 1.5772 | 1.7928 | 2.0342 | 2.2020 | 2.3172 | 2.5393 |

Between n = 10 and n = 100 this fits 0.42 · log n well, which is what the true rate looks like at
this size and is misleading. Runs for n = 150 and 210, and for the divisibility and triangular
matrices, did not finish in the pass.

Reproduce (needs numpy and cvxpy):
`python search/prospects/2026-11-29-ndesmo-coprime-schur-multiplier/gamma2.py coprime 10 30 100`.

**Upper bound** [own argument, unreviewed]. Index coordinates by squarefree d ≤ n and put
x(i)(d) = 1 if d divides i, y(j)(d) = μ(d) if d divides j, zero otherwise. Then
⟨x(i), y(j)⟩ = Σ of μ(d) over d dividing gcd(i,j), which is 1 if gcd(i,j) = 1 and 0 otherwise, and
‖x(i)‖² = ‖y(i)‖² = 2^ω(i). So γ2(C(n)) ≤ max over i ≤ n of 2^ω(i) = 2^((1+o(1)) log n / log log n)
[standard: maximal order of ω, Hardy–Wright ch. 22].

**Lower bound** [own argument, unreviewed, on standard facts not re-checked against a text].
Take the first m primes and all products of k distinct ones. The submatrix of C(n) on these
numbers is the disjointness (Kneser) matrix K(m,k) on k-subsets of an m-set, as soon as n is at
least the m-th prime to the power k. γ2 does not increase on submatrices, and
γ2(A) ≥ (trace norm of A)/N for an N × N matrix [standard: Linial–Shraibman; Lee–Shraibman
survey]. The eigenvalues of K(m,k) are ±C(m−k−i, k−i) with multiplicity C(m,i) − C(m,i−1),
i = 0..k [standard: Godsil–Royle, Thm 9.4.3]. Using C(m,k)·C(k,i) = C(m,i)·C(m−i,k−i), each term
of (trace norm)/N is at least C(k,i)·(1 − k/(m−k))^(k+1), so

γ2(C(n)) ≥ 2^k · (1 − k/(m−k))^(k+1).

With m = k^a for a fixed a > 1 this is 2^(k(1−o(1))), and the size condition k · log p(m) ≤ log n
allows k = (1 − o(1)) log n / (a log log n). Letting a → 1 gives the lower bound
2^((1−o(1)) log n / log log n), matching the upper bound.

The eigenvalue formula was checked numerically for K(7,3) and the bound evaluated exactly for k up
to 40: `python search/prospects/2026-11-29-ndesmo-coprime-schur-multiplier/bounds.py`. The
convergence is slow: at k = 40 the best ratio log(bound) · log log n / log n is 0.47, against the
limit ln 2 = 0.69. [numerical]

## Verdict

`dead`: the question as dreamed is false, and the corrected statement is settled on the
logarithmic scale by a short argument from standard tools (coprimality is set disjointness of
prime supports). Nothing is left that needs an explorer, so no proposal. The argument above is
unreviewed and is not a result of the project; it is recorded so the question is not dreamed again.
In my opinion it is a pleasant exercise, not more.

Left over, not probed:
- The divisibility matrix [i divides j]. The same ideas give only
  0.14 ≤ log γ2 · log log n / log n ≤ 0.35 asymptotically (lower: tensor powers of the 2 × 2
  inclusion matrix, γ2 = 2/√3 each, on divisors of a primorial; upper: columns Σ of e(d) over d
  dividing j, norm √d(j)) [own argument, sketch only]. The constant is not determined.
- Whether γ2(C(n)) / max over i ≤ n of 2^ω(i) tends to 0, and at what rate.
