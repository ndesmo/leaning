---
id: 2026-12-04-ndesmo-normal-matrices-finite-field
date: 2026-12-04
worker: ndesmo
model: claude-fable-5-2
areas: 14
kind: single
mode: invent
drawn_at: 2026-12-04T12:11
seed: f4e25907c986e29c
verdict: unclear
question: Is the number of n by n matrices over the field with q elements (q odd) that commute with their transpose a polynomial in q for every n, the same polynomial for q = 1 and q = 3 mod 4?
inspired_by: none
led_to: none
---

## Question

Let q be an odd prime power and N_n(q) the number of *normal* matrices over F_q: the A in
M_n(F_q) with A A^T = A^T A. Writing A = S + K with S symmetric and K skew, A is normal exactly
when [S, K] = 0, so N_n(q) is the number of F_q-points of the variety of commuting pairs
(symmetric, skew): the mixed commuting variety of the symmetric pair (gl_n, so_n).

**[conjecture]** For every n there is a polynomial P_n with integer coefficients such that
N_n(q) = P_n(q) for all odd prime powers q. In particular the count does not depend on q mod 4,
although the type of the form x·x on F_q^n does when n = 2 mod 4.

Known values, with their labels (see Evidence):

- P_2 = q^3 + q^2 − q [proved here by hand, not Lean-checked]
- P_3 = q^6 + q^5 − q^2 [proved here by hand, not Lean-checked]
- P_4 = q^10 + q^9 + q^8 + 2q^7 − 3q^6 − 3q^5 + 2q^4 [numerical: fitted on p = 3, 5, 7, 11, 13]

## Triage

Draw: single area 14 (algebraic geometry), invent mode.

**Search for the question.** Two subagents.
- First (web search, 9 searches, **snippets only, no page opened**). Terms: "number of normal
  matrices over finite fields counting"; "Fulman Guralnick Enumeration of commuting pairs in Lie
  algebras over finite fields symmetric pair"; "commuting pairs symmetric skew-symmetric matrices
  finite field count normal matrices A A^T = A^T A"; "OEIS 33, 145, 385 normal 2 X 2 matrices
  over GF(q)"; "normal matrices over finite field F_q A A^T orthogonal similarity generating
  function"; "commuting variety symmetric pair finite field point count polynomial so_n".
  Nothing stating N_n(q), a generating function or polynomiality. Neighbours seen as snippets:
  Panyushev, arXiv math/0601534 (commuting varieties of symmetric pairs: irreducibility);
  Nadimpalli–Pattanayak, arXiv 2203.05341 (quotients of commuting schemes of symmetric pairs);
  Huang, arXiv 2110.15566 (counts AB = ζBA).
- Second (pages opened). Fulman–Guralnick, arXiv 1611.05499, abstract read: commuting pairs in
  gl_n, unitary and odd-characteristic symplectic Lie algebras ("Feit and Fine derived a
  generating function for the number of ordered pairs of commuting n by n matrices over the
  finite field"); no symmetric/skew pairs. Morrison, "Integer sequences and matrices over finite
  fields", arXiv math/0606056, HTML version: the first 40 of 71 thousand characters read, the
  rest summarised by the tool; the classes counted are all, invertible, by rank, derangements,
  diagonalizable, projections, A^k = I, nilpotent, cyclic, semisimple, separable; "normal" does
  not appear in the part read.
- Not done: MathOverflow and Math.SE, an OEIS search on the n = 3 and n = 4 values, the
  symmetric-pair papers above opened, the formal-conjectures repository, AI-result
  announcements.

Novelty: **not found in the works searched**, with the scope above.

**Trivial or false?** Not trivial for n ≥ 4 as far as five minutes of proof went; n = 2 and 3
are short (below). Not refuted by the data.

**The other two triaged questions** (same first subagent, one search each, snippets only; not
found in the works searched; not computed):
- The number of pairs (A, B) in M_n(F_q) with AB = BA^2 (the relation of the Baumslag–Solitar
  group BS(1,2)). It equals Σ_A q^(dim Hom((V, A^2), (V, A))). Five minutes of proof: for n = 1 it
  is 3q − 2; for n = 2 the matrices with characteristic polynomial x^2 + x + 1 contribute
  differently when q = 1 and q = 2 mod 3, so the count is at best a polynomial on residue
  classes, with moduli 2^k − 1. Expected and routine; dropped as the smaller question.
- The number of pairs in M_n(F_q), not necessarily invertible, with ABA = BAB. Not computed;
  dropped because the invertible case is the well-studied torus-knot character variety and the
  rest looked like bookkeeping.

**Also dreamed, and why dropped.**
1. Number of pairs of commuting symmetric matrices over F_q. Sibling of the chosen question;
   kept as a spare, not computed.
2. Number of A with A^T = A^2. Forces A^4 = A; reduces to counting by eigenvalue type. Routine.
3. Number of triples with ABC = CBA. No idea for a structure; not checkable beyond n = 2 here.
4. Zeta function of the permanent hypersurface per(A) = 0 for n = 4. For n = 3 a hand count
   gives a polynomial; I recall work on matrices with zero permanent over finite fields
   (Budrevich–Guterman, from memory, not checked), so likely partly known.
5. Markoff-type surfaces x^2 + y^2 + z^2 = xyz + k over F_p: a recognised area
   (Bourgain–Gamburd–Sarnak); scout's business.
6. Number of ideals of colength n in F_q[x,y,z]/(xy, yz, zx): motivic Hilbert zeta functions of
   curve singularities are known to be rational (Bejleri–Ranganathan–Vakil, from memory), so
   likely known or routine.
7. Commuting nilpotent pairs: known (Fulman–Guralnick).
8. Number of symmetric nilpotent matrices: known (Brouwer–Gow–Sheekey, from memory).
9. Real zeros of random fewnomial systems: a recognised area; not an invention.
10. Number of A with A A^T = A^2. Close to normal matrices; not computed.
11. Does N_n(q) equal the number of matrices of some rank condition? For n = 2 it equals the
    number of singular 2×2 matrices (q^3 + q^2 − q); for n = 3 it does not (the singular count
    has degree 8). Coincidence, as far as I can see.
12. Normal matrices in characteristic 2, where A = S + K fails. Different problem; not tried.
13. The same count for the Hermitian adjoint over F_{q^2}: pairs of commuting Hermitian
    matrices, which is the unitary Lie algebra case of Fulman–Guralnick up to a twist. Known.

## Evidence

Code in `search/prospects/2026-12-04-ndesmo-normal-matrices-finite-field/`.

**Method (`normal.py`).** N_n(p) = Σ_K p^(d(K)) over skew K, d(K) the dimension of the space of
symmetric S commuting with K. The script enumerates all p^(n(n−1)/2) skew K and finds d(K) by
Gaussian elimination modulo p. Exact integer counts, for primes p only.

**[numerical, exact counts]** `python normal.py 2 3 5 7 11`, `python normal.py 3 3 5 7 11 13`,
`python normal.py 4 3 5 7 11 13` (5.5 minutes), `python normal.py 5 3`:

| n | p | N_n(p) | number of K by d(K) |
|---|---|---|---|
| 2 | 3, 5, 7, 11 | 33, 145, 385, 1441 | d=1: p − 1; d=3: 1 |
| 3 | 3, 5, 7, 11, 13 | 963, 18725, 134407, 1932491, 5197933 | d=2: p^3 − 1; d=6: 1 |
| 4 | 3 | 86913 | d=2: 432; d=4: 296; d=10: 1 |
| 4 | 5 | 12210625 | d=2: 12200; d=4: 3424; d=10: 1 |
| 4 | 7 | 329842177 | d=2: 99960; d=4: 17688; d=10: 1 |
| 4 | 11 | 28542936961 | d=2: 1606880; d=4: 164680; d=10: 1 |
| 4 | 13 | 149388681793 | d=2: 4449432; d=4: 377376; d=10: 1 |
| 5 | 3 | 21520323 | d=3: 55008; d=5: 1620; d=7: 2420; d=15: 1 |

Check of the method: `python normal.py --brute 2 3`, `--brute 2 5`, `--brute 3 3` count over all
matrices directly and give 33, 145, 963.

**n = 4 fit.** The number of K with d = 4 equals p^5 + 3p^3 − 3p^2 − 1 at all five primes (two
of them 1 mod 4, three 3 mod 4). That gives P_4 above, which reproduces the five totals. The
fit has four free coefficients and five data points, so it is tested by one point only.

**n = 2 [proved by hand].** K = k·J with J = [[0,1],[−1,0]]. For k ≠ 0 a symmetric
S = [[a,b],[b,c]] commutes with J exactly when b = 0 and a = c. So N_2 = q^3 + (q − 1)q.

**n = 3 [proved by hand].** A skew K is x → v × x for a vector v. Let v ≠ 0.
- If v·v ≠ 0: S preserves the kernel span(v) and the image v^⊥ of K, and F_q^3 is their
  orthogonal sum. On v^⊥, K restricts to J with J^2 = −(v·v); its commutant is {a + bJ}, whose
  self-adjoint elements are the scalars. So S is one scalar on v and one on v^⊥: q^2 choices.
- If v·v = 0: K^2 x = v(v·x) ≠ 0 and K^3 = 0, so K is a regular nilpotent with commutant
  span(I, K, K^2); the symmetric elements are aI + cK^2: q^2 choices.
Hence N_3 = q^6 + (q^3 − 1)q^2. Isotropic and non-isotropic v contribute equally, which is
why q mod 4 drops out.

**Limits.** Primes only, no q = 9, 25, 27. n = 4 is a fit. For n = 5 there is one data point
(p = 3), which tests nothing; p = 5 needs 5^10 matrices of size 25×15 and did not finish in the
ten minutes it was given.

## Verdict

`unclear`. What stands: an exact statement, two small cases proved, and a third fitted on five
primes with one point to spare. What is missing, and the reason for `unclear`:
- the search: nine snippet-only searches and two papers opened do not cover the symmetric-pair
  literature (Panyushev; Nadimpalli–Pattanayak), MathOverflow or OEIS on the larger values;
- data that could break the conjecture: n = 5 at several primes, n = 6 (the first n = 2 mod 4
  after 2, where the form x·x changes type with q mod 4), and any prime power.
No proposal was filed.

How interesting it is, is my opinion: Feit–Fine-type counts are known for commuting pairs in a
Lie algebra, and the mixed pair (symmetric, skew) seems to be the natural next case; the
independence of q mod 4 would need an explanation.

**How a solution would be checked.** Each P_n for fixed n is a finite statement per prime
(a certificate: the exact count, reproducible by `normal.py`); the n = 2 and n = 3 proofs are
small Lean targets. A general proof would go through `/review`.

**First attack, and where it stops.** Sum over skew K by orbit type under the orthogonal group:
N_n = Σ_types (number of K of the type) · q^(d(type)). For n = 3 there are two nonzero types and
the argument above closes. For n = 4 the data say d takes only the values 2 and 4 on nonzero K,
and that q^5 + 3q^3 − 3q^2 − 1 of them have d = 4. I did not classify the types: skew K in
dimension 4 splits by the factorisation of its characteristic polynomial x^4 + ax^2 + b and by
whether its kernel and its generalised eigenspaces are degenerate for the form, and it is the
degenerate (isotropic) types that a general argument has to control. The attack stops there.
