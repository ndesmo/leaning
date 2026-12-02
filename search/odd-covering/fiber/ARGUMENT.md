# Fiber / product capacity lemmas for odd coverings (Erdős #7)

Status: [own argument, unreviewed]. The certificates these lemmas justify were checked by an
independent script (`check.py`). The lemma was also tested against exact brute force: LB(M) ≤ u(M)
for every odd M < 300 and for M = 315, with 0 violations. That test is evidence that the lemma and
code are sound. It is not a proof.

## Definitions

For an integer M ≥ 1, a *choice* is a residue class a_d mod d for every divisor d > 1 of M. Each
class is a subset of ℤ/M. Write

  u(M) = min over choices of #{x ∈ ℤ/M : x ≢ a_d (mod d) for every d | M, d > 1}.

* u(1) = 1. ℤ/1 has one point and there are no classes.
* Using a class never increases the uncovered count. So "each divisor at most once" and "each
  divisor exactly once" give the same minimum.
* **Fact 0.** A covering of ℤ by classes with distinct moduli > 1 whose lcm divides L exists iff
  u(L) = 0. (A covering with lcm dividing L is the same thing as covering ℤ/L by classes whose
  moduli are distinct divisors > 1 of L.) Hence u(L) ≥ 1 rules out every covering whose lcm divides
  L, and so every divisor of L as an lcm too. An odd covering with distinct moduli exists iff
  u(L) = 0 for some odd L.
* Necessary condition: u(L) = 0 implies Σ_{d|L,d>1} 1/d ≥ 1, i.e. σ(L) ≥ 2L. So for odd L the only
  candidates are the odd abundant numbers (no odd perfect numbers exist below 10^7, the range used
  here; this does not matter anyway, because the scripts test σ(L) ≥ 2L directly).

For X ≥ 1 and an integer s ≥ 0 put  F_X(s) = Σ_{x | X, x > 1} min(s, X/x).

## Lemma C (counting)

u(M) ≥ M − Σ_{d|M,d>1} M/d.  *Proof:* a class mod d has M/d points in ℤ/M. ∎

## Lemma P (product capacity)

Let M = A·N with gcd(A, N) = 1, A > 1, N > 1. Then

  u(M) ≥ min { s·t − F_A(s)·F_N(t) : s, t integers, u(A) ≤ s ≤ A, u(N) ≤ t ≤ N },

and the same holds with u(A), u(N) replaced by any lower bounds sA ≤ u(A), sN ≤ u(N), because that
only enlarges the range of the min.

*Proof.* By CRT, ℤ/M ≅ ℤ/A × ℤ/N. Every divisor d > 1 of M is uniquely d = a·n with a | A, n | N,
and (a, n) ≠ (1, 1). Fix a choice. Under the CRT map the class r mod an becomes
B × C, with B = (r mod a) ⊆ ℤ/A and C = (r mod n) ⊆ ℤ/N. Here B = ℤ/A if a = 1 and C = ℤ/N if n = 1.

* *Pure-A classes* (n = 1, a > 1) are B × ℤ/N. Let V ⊆ ℤ/A be the set left uncovered by their
  B-parts. These B-parts form a choice for A (one class per divisor a > 1 of A), so s := |V| ≥ u(A).
  Also s ≤ A.
* *Pure-N classes* (a = 1, n > 1) are ℤ/A × C. Let U ⊆ ℤ/N be the set left uncovered by them.
  Likewise t := |U| ≥ u(N) and t ≤ N.
* A point (x, y) avoids every pure class iff x ∈ V and y ∈ U. So V × U, which has s·t points, can be
  covered only by *mixed* classes (a > 1, n > 1).
* A mixed class B × C meets V × U in (V∩B) × (U∩C). That set has at most
  min(s, A/a) · min(t, N/n) points.
* There is one mixed class for each pair (a, n) with a > 1 and n > 1. So the number of uncovered
  points is at least

  s·t − Σ_{a>1} Σ_{n>1} min(s, A/a)·min(t, N/n) = s·t − F_A(s)·F_N(t).

Taking the minimum over the admissible (s, t) proves the lemma. ∎

**Edge cases.**
* A = 1 or N = 1 is not allowed. With A = 1 there are no pure-A classes, V would be the one point
  of ℤ/1, and F_1 ≡ 0, so the bound would wrongly ignore the n-classes.
* gcd(A, N) = 1 is essential for the CRT product structure.
* Nothing uses oddness. The lemma holds for all M. As a check, the code gives LB = 0 for the
  coverable even moduli 12, 24, 36, …, 360.

**Special case (the one-prime fiber lemma of the brief).** Take A = p prime with p ∤ N. Then
u(p) = p − 1, F_p(s) = min(s, 1), and the bound is (p−1)t − F_N(t), i.e. p·t − Σ_{n|N} min(t, N/n)
(the n = 1 term is the modulus p itself, covering a whole fiber). For A = p^k the min(s, A/a) caps
make Lemma P at least as strong as the plain "mass p^{k−j} per fiber" generalisation. The prototype
`search.py` implemented that weaker version and produced the same survivor sets up to 10^6.

**Computing the min exactly (used by the search and the checker).**
* F_A is concave and piecewise linear in s, with integer breakpoints A/a, and F_N(t) ≥ 0.
* So for fixed t the map s ↦ s·t − F_A(s)·F_N(t) is convex and piecewise linear, with breakpoints
  in {A/a}. Its minimum over integer s ∈ [sA, A] is attained in the set
  S = {sA, A} ∪ {A/a : A/a ≥ sA}. This set S does not depend on t.
* Hence min_{s,t} = min_{s∈S} min_t, and by the same argument min_t is attained in
  T = {sN, N} ∪ {N/n : N/n ≥ sN}. So the min over the rectangle equals the min over S × T.
* The checker uses this for big grids. For grids with ≤ 2·10^5 points it evaluates every (s, t).

**Exclusion form.** F_X(s)/s = Σ min(1, (X/x)/s) is non-increasing in s. So the bound is positive
for all admissible (s, t) iff (F_A(sA)/sA)·(F_N(sN)/sN) < 1. If that product is ≥ 1, the bound gives
nothing (take s = sA, t = sN). For L = A·N: if (F_A(sA)/sA)·(F_N(sN)/sN) < 1, then u(L) ≥ 1, so L is
excluded.

## Recursion

LB(1) = 1. For M > 1, LB(M) is the maximum of:
* Lemma C;
* Lemma P over every unitary splitting M = A·N (A, N > 1), with LB(A) and LB(N) plugged in;
* optionally an exact brute-force base value.

Every LB(M) is a proven lower bound for u(M), by induction on M. L is excluded iff LB(L) ≥ 1.

## Relation to the brief's exact reformulation (k = 1)

For L = pM the brief asks for U ⊆ ℤ/M plus a partition of the divisors of M into p groups, each
covering U. Lemma P with A = p only uses the "mass" consequence of that, capped by min(|U|, M/m).
It does not use that every group must cover the *same* U, or how the classes in a group overlap.
A sharper but more expensive variant is to replace min(s, A/a) by
max_b |V ∩ (b mod a)| and bound Φ*_A(s) = max_{|V|=s} Σ_{a>1} max_b |V ∩ (b mod a)|. For example
Φ* ≈ s + 2 rather than F ≈ 2s + 1 for A = q1·q2 and small s. Φ* is subadditive, but F(s)/s-type
monotonicity is not automatic. This variant was not implemented (see SUMMARY.md "next steps").
