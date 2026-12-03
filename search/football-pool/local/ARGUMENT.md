# Inequalities used by the local models [own argument, unreviewed]

Notation: H(n,3) = {0,1,2}^n with Hamming distance; C ⊆ H(n,3) a code with covering radius 1
(every word within distance 1 of a codeword). For a set T of coordinates and a vector f ∈ {0,1,2}^T,
the subcube R(T,f) = {x : x_T = f} is a copy of H(d,3), d = n − |T|, and Hamming distance between
two words of R equals their distance as words of H(d,3) (the fixed coordinates agree).

**Definition.** u_d(a) = min over A ⊆ H(d,3), |A| = a, of the number of words of H(d,3) at distance
≥ 2 from every word of A. It is non-increasing in a (adding a word never uncovers a word).
Any function ℓ_d ≤ u_d may be used in its place.

## Lemma C (subcube lemma)
Let R = R(T,f) have dimension d. The *neighbouring subcubes* of R are the 2|T| subcubes R(T,f')
where f' differs from f in exactly one coordinate. Then

  Σ_{R' neighbouring R} |C ∩ R'| ≥ u_d(|C ∩ R|).

*Proof.* Let U be the set of words of R not within distance 1 of any codeword in C ∩ R; by the
definition of u_d (applied to A = C ∩ R viewed inside H(d,3)), |U| ≥ u_d(|C ∩ R|). Each x ∈ U is
covered by some codeword c ∉ R with d(x,c) ≤ 1. Since c ∉ R, c_T ≠ f, so c differs from x in at
least one coordinate of T; as d(x,c) ≤ 1 it differs in exactly one coordinate t ∈ T and agrees with x
everywhere else. Hence c lies in a neighbouring subcube R' (f' = f except at t) and x is the unique
word of R equal to c off T ("projection" of c). So the map x ↦ (a chosen covering codeword c) is
injective from U into the union of the codewords in the neighbouring subcubes (distinct x have
distinct projections, so distinct c). The neighbouring subcubes are pairwise disjoint. ∎

## Lemma D (multi-scale aggregation)
Fix k and split coordinates into the first k ("inner") and last m = n − k ("outer"). For y ∈ H(m,3)
let a_y = |C ∩ Q_y|, Q_y = {x : x_outer = y}. For a face F of H(m,3) (a subcube: some outer
coordinates free, the rest fixed), S_F = Σ_{y ∈ F} a_y = |C ∩ R_F| where R_F = ∪_{y∈F} Q_y is a
subcube of H(n,3) of dimension k + s (s = number of free outer coordinates). The neighbouring
subcubes of R_F are exactly the R_{F'} with F' obtained from F by changing one fixed coordinate.
By Lemma C, for every face F: Σ_{F'} S_{F'} ≥ u_{k+s}(S_F). Hence

  K_3(n,1) ≥ min { Σ_y a_y : a ∈ Z_{≥0}^{H(m,3)}, a_y ≤ 3^k, all face constraints }.

(Model C = Lemma D using only the faces with s = 0.) Any subset of the face constraints may be
used. ∎

## Lemma B (pair-count identities; standard double counting)
Let A_d = #{(c,c') ∈ C² : d(c,c') = d} and, for a word x, N^d_{ij}(x) = #{(c,c') ∈ C² :
d(x,c) = i, d(x,c') = j, d(c,c') = d}. Then Σ_x N^d_{ij}(x) = A_d · p^d_{ij}, where p^d_{ij} is the
intersection number of the Hamming scheme H(n,3). *Proof.* Count triples (x,c,c'): each ordered pair
at distance d has exactly p^d_{ij} words x with d(x,c)=i, d(x,c')=j. ∎ Also A_0 = |C|,
Σ_d A_d = |C|², and Delsarte's inequalities Σ_d A_d K_k(d) ≥ 0 (Delsarte 1973; standard).
For i,j ≤ 1 the N^d_{ij}(x) are functions of the radius-1 local type (x ∈ C?, n0, n1, n2) of x
(n_j = number of coordinates in which exactly j of the two neighbours of x are codewords):
N^0_{00} = c0, N^1_{01} = N^1_{10} = c0·k, N^0_{11} = k, N^1_{11} = 2 n2, N^2_{11} = k² − k − 2 n2,
with k = n1 + 2 n2 (two codeword neighbours in the same direction are at distance 1, in different
directions at distance 2). Covering means c0 + k ≥ 1.

## Computational inputs
- u_2, u_3, u_4 are computed exactly by CP-SAT (status OPTIMAL for every a): u_2 = [9,4,1,0],
  u_3 = [27,20,13,6,4,0], u_4 = [81−9a] (a=0..9, the perfect code). These are tiny max-coverage
  problems (≤ 81 binaries); trusted solver output, no certificate written.
- u_5: only the trivial ℓ_5(a) = max(0, 243 − 11a) is used in the reported runs (the CP-SAT run in
  `u5_bounds.py` gave nothing better for a ≥ 14 within 30 s per value).
