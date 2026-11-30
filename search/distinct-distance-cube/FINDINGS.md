# Distinct Hamming distances in the cube: findings of pass 1 (issue #170)

N(m) := the least n such that {0,1}^n contains m distinct points whose C(m,2) pairwise Hamming distances
are all distinct. A set is *perfect* if n = C(m,2) and its distances are exactly 1, …, C(m,2)
(the condition on n matters: constant coordinates can be added to any set).
Prior work: such sets are the *rainbow sets* of Brukhim–Bruner–Raz, arXiv:2510.10869, whose
Theorem 5 gives rainbow sets of size (1/√2 − ε)√n in F_2^n [preprint: BBR25, Thm 5; checked
against the PDF on 2026-11-29, notes "Citation check"].

## Claim 1 (parity bound) [own argument, reviewed 2026-11-29]

Let L(m) be the least n ≥ C(m,2) such that some integers a, b ≥ 0 with a + b = m satisfy
ab ≤ ⌈n/2⌉ and C(a,2) + C(b,2) ≤ ⌊n/2⌋. Then N(m) ≥ L(m).

*Proof.* Take m points in {0,1}^n with distinct distances. The points are distinct: for m ≥ 3
because x = y would give d(x,z) = d(y,z) for a third point z, and for m = 2 by definition. So
every distance lies in {1..n}. d(x,y) ≡ |x| + |y| (mod 2), where |x|
is the weight. Let a, b be the numbers of points of even and odd weight. The ab cross pairs have
distinct odd distances in {1..n}, of which there are ⌈n/2⌉; the C(a,2) + C(b,2) other pairs have
distinct even distances in {1..n}, of which there are ⌊n/2⌋. Since the C(m,2) distances are
distinct values in {1..n}, also n ≥ C(m,2). So n satisfies the condition defining L(m), and
n ≥ L(m) (the condition is monotone in n, so "least" is well defined). ∎

Values [numerical: computed from the definition by a one-line script, see notes]: L(m) = 1, 3, 6, 11, 15, 22, 29,
36, 47, 55, 68, 79 for m = 2..13.

## Claim 2 (exact values) N(m) = L(m) for 2 ≤ m ≤ 10 [upper bounds: Lean (m = 6..10); lower bound: own argument (Claim 1), reviewed 2026-11-29; L(m) values numerical]

- Upper bounds: explicit point sets attaining n = L(m).
  - m = 2..5: thermometer codes 1^a 0^{n−a} of Golomb rulers {0,1}, {0,1,3}, {0,1,4,6},
    {0,1,4,9,11} (distances = ruler differences) [numerical: `audit.py` checks m = 4, 5;
    m = 2, 3 by inspection].
  - m = 6..10: m = 6, 7 from `certificates.txt`; m = 8, 9, 10 from `exact/found_8_29.txt`,
    `exact/found_9_36.txt`, `exact/found_10_47.txt`; **[Lean]**:
    `halfline_lt/Proofs/DistinctDistanceCube.lean`, theorems `good_m6n15`, `good_m7n22`,
    `good_m8n29`, `good_m9n36`, `good_m10n47` (by `decide`; the statement `Good m n pts` says: m
    points, each of length n, the C(m,2) Hamming distances pairwise distinct and in 1..n).
  - Independent re-check: `python search/distinct-distance-cube/audit.py` (115 sets, in the files
    listed in `audit.py`) [numerical: certificate checked by an independent script].
- Lower bounds: Claim 1.
- So N = 1, 3, 6, 11, 15, 22, 29, 36, 47 for m = 2..10 [upper bounds: Lean for m = 6..10, numerical or by
  inspection for m = 2..5; lower bound: own argument (Claim 1), reviewed 2026-11-29; L(m) values numerical]. Golomb lengths G = 1, 3, 6, 11, 17, 25, 34, 44, 55 [standard: optimal
  Golomb rulers, OEIS A003022]: the cube beats rulers from m = 6.
- Addendum 2026-11-30 (#235): N(11) = 55 = L(11), by a perfect 11-point set in {0,1}^55
  (`obstruction/found_perfect_11_55_seed3.txt`, set 1) [upper bound and perfection: Lean, `good_m11n55`,
  `perfect_m11n55`; lower bound: pigeonhole, C(11,2) = 55, own argument, reviewed 2026-11-30].

## Claim 3 (a perfect 9-point set) [Lean + one-line counting step]

The m = 9 certificate in `exact/found_9_36.txt` has distances exactly 1..36 (`good_m9n36` gives
36 distinct values in 1..36; `perfect_m9n36` that there are 36 of them and that every value in
1..36 occurs). 24 further labelled
perfect 9-sets (12 distance matrices) are in `design/m9_perfect_bits_all24.txt` [numerical:
checked by an independent script]. Perfect sets can exist only when m = k² or k² + 2
[own argument, unreviewed: n = C(m,2) forces ab = ⌈n/2⌉ with a + b = m, i.e. (a−b)² = m when n is
even and m − 2 when n is odd].

## Claim 4 (asymptotics) N(m) = m²/2 + O(m^1.525) [own argument, reviewed 2026-11-29]

1. *C_M ⊂ Q_{M/2} isometrically (M even; well known, proved here).* For x ∈ Z/M and k = 0..M/2−1 put
   b_k(x) = [(x − k) mod M ∈ {0, …, M/2 − 1}]. Between z − 1 and z, coordinate b_k changes iff
   z ≡ k or z ≡ k + M/2 (mod M), and each residue z is of this form for exactly one k. For
   y = x + t, 0 ≤ t ≤ M/2, the walk x → x+1 → … → x+t flips t coordinates, no coordinate twice
   (that would need both k and k + M/2 among t ≤ M/2 consecutive residues x+1..x+t, which span
   fewer than M/2 + 1 residues). So the Hamming distance is t = |x − y|_M, the circular distance.
2. *Sidon mod M gives distinct distances.* A ⊆ Z/M is Sidon if the ordered differences a − b
   (a ≠ b ∈ A) are distinct residues. If |a − b|_M = |c − d|_M then a − b ≡ ±(c − d), so
   (a,b) = (c,d) or (d,c). Hence N(|A|) ≤ M/2.
3. *Bose (1942)* [standard: Bose 1942, as stated in O'Bryant DS11 entry [6] and Sec. 3.3; original not seen]: for a prime power q and θ primitive in F_{q²}, A = {i : θ^i − θ ∈ F_q} has q
   elements and its sums a + a′ are distinct mod q² − 1 up to order. For q odd this gives
   distinct ordered differences, as step 2 needs: away from (q² − 1)/2 the two notions agree
   (proved in `singer/ARGUMENT.txt`, "Sum form"), and
   a − a′ ≡ (q² − 1)/2 would give θ + s = −(θ + t), s, t ∈ F_q, so 2θ ∈ F_q, impossible
   [own argument, reviewed 2026-11-29; see notes, "Citation check"]. For q odd,
   q² − 1 is even, so N(q) ≤ (q² − 1)/2 = C(q,2) + (q − 1)/2.
   Certificates for q = 3..49 (odd prime powers) in `singer/certs_algebraic.txt`, checked by
   `audit.py`.
4. N is non-decreasing (delete a point). For any m ≥ 3 let q be the least prime ≥ m; by
   Baker–Harman–Pintz [paper: BHP01, Thm 1, "The difference between consecutive primes II",
   Proc. LMS 83 (2001); read from a third-party copy; take x = m + 2m^0.525], q ≤ m + O(m^0.525) for large m. So N(m) ≤ (q² − 1)/2 = m²/2 + O(m^1.525).
   With N(m) ≥ C(m,2): N(m) = (1/2 + o(1)) m². (For the o(1) statement alone q = m + o(m), from
   the prime number theorem, suffices; Baker–Harman–Pintz is only used for the error term.) Equivalently, F_2^n has rainbow sets of size
   (√2 − o(1))√n, which matches the counting bound C(|R|,2) ≤ n; BBR's Theorem 5 has 1/√2.

Remarks: both ingredients are classical and the combination may be folklore; a wider literature
search (2026-11-29, #207; scope in the notes) did not find it. The method gives n ≥ C(m,2) + 1 always (a Sidon set mod M avoids the
difference M/2), so it never attains n = C(m,2).

## Open

- The conjecture N(m) = L(m) for all m; perfect sets for infinitely many m (a perfect set for m = 11, n = 55, was found 2026-11-30: Claim 2 addendum).
- Novelty of the constant 1/2 (Claim 4): not found in a wider search (2026-11-29, #207), but
  zbMATH/MathSciNet and older coding-theory work were not searched (scope in the notes).
- Whether the error term O(m^1.525) can be improved, e.g. to C(m,2) + O(m) for all m.
