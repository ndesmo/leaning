# Phase-free (Fourier / Delsarte / moment) bounds (pass 5, 2026-11-30): dead

1. **Fixed test function** [own argument, short proof]. For any fixed g ≥ 0 with Σg = 1, a
   covering gives 1 ≤ F(g) := Σ_d max_a g(a + dℤ). F is convex and translation-invariant, so
   F(g) ≥ F(uniform) = Σ 1/d. No positive-definite choice of g beats the first moment.
2. **Moment / Bonferroni LP** [numerical, exact rationals, second checker `verify.py`].
   - Constraints: B_j = E C(f, j) with B₁ = σ(N)/N − 1, U_j = Σ 1/lcm(S), and L_j = the same sum
     over pairwise-coprime S.
   - Certificate: a dual polynomial that is ≥ 0 on 1..M.
   - Excludes 945 (degree 4), and 103 of the 391 abundant odd N ≤ 200,000, all with B₁ ≤ 1.0435.
     The first N not excluded is 1575.
   - Higher degree cannot help. A two-point distribution of f (on 1 and m) is an exact witness
     for 1575, 10395, 675675, 11486475, and for N with 27∤N or 25∤N.
3. **Structural results:** none possible. The data depend only on the divisor lattice. The
   residue tree inside each prime, which Lemma A and DLLY exploit, is discarded.

Reproduce: `python moments.py 945 6`; `python survey.py 200000 6`;
`python verify.py bulk/certs_200000_6.json 6`; `python witness.py 11486475`.
