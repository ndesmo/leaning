# AME(8,4) with F2-linear support (explorer pass, 2026-12-04)

Ququart = 2 bits; psi = sum_{x in C} c_x |x>, C an F2-linear [16,k] code, all c_x != 0.
All arguments here are own, unreviewed.

## Reduction (facts a, b, block form)
For a 4-set A of ququarts write x = (a,b). rho_A(a,a) = sum_{b:(a,b) in C} |c_{a,b}|^2 = 1/256 > 0 forces
pi_A : C -> F2^8 to be onto, so k = 8 + dim C_{A^c} (kernel of pi_A is C_{A^c}). Since the complement of a 4-set is a
4-set, dim C_B = k-8 for every 4-set B. rho_A(a,a') = 0 automatically unless (a-a',0) in C, i.e. a-a' in pi_A(C_A).
pi_A is onto for every A  <=>  no nonzero word of D = C^perp is supported in a 4-set, i.e. D is an additive
(8, 2^{16-k}, >=5) code over the alphabet F2^2 (standard dot product; differs from the trace form by a fixed
GL(2,2) map in each pair, which preserves pair weights).
Block form: for each 4-set A and each coset y + C_A + C_{A^c} of C, the 2^{k-8} x 2^{k-8} matrix
N(a,b) = c_{y+a+b} (a in C_A, b in C_{A^c}) satisfies N N^dag = I/256. rho_A is the direct sum of these blocks.
k=9: 2x2 blocks; k=10: 4x4 blocks (flat amplitudes: complex Hadamard matrices of order 4).

Geometric form used by the search: D = {(h.p_i, h.q_i)_i : h in F2^r}, r = 16-k, with U_i = <p_i,q_i> subspaces of
F2^r; pair-distance >= 5 <=> every hyperplane of F2^r contains at most 3 of the U_i.

## Results
- k < 8: impossible (pi_A onto needs k >= 8).
- k = 8: D would be an additive MDS (8, 2^8, 5) code; MacWilliams forces A_6 = 28(15-18) < 0. `python lp_dual.py 8 5`.
- k = 9: D would be an additive (8, 2^7, 5) code. MacWilliams alone allows 6 integer weight distributions
  (`python wd_enum.py 7`; all have B_1 = B_2 = 0, B_3 in 0..4, B_4 = 70 - 5 B_3), but exhaustive search finds none:
  * `python configs.py 7 8 3`: 8 lines in PG(6,2), U1..U3 a frame of a 6-space (exists since <= 4 triples span 5),
    U4 = <e7, b> normalised. 0 configurations.
  * `python verify_k9.py`: independent graph-form search (D = {(x, phi x)}, x in a hyperplane V of F2^8).
    s=1,2,3 finished with 0 codes; the s=4 branch was stopped by the 10-minute background limit before it finished
    (needs a longer run, e.g. in a numba/C rewrite). Calibration: `python verify_k9_thr.py 4` finds d=4 codes at once.
  Hence: no AME(8,4) state (any nonzero amplitudes) has support equal to an F2-linear (or affine) subspace of dim <= 9.
- k = 10: (8,2^6,5) codes exist (`CAP=3000 python configs.py 6 8 3 --frame --points`, 8 invariant classes
  among the first 3000, `python inv_k10.py bulk/configs_r6_n8_t3_pts.txt`; not a classification).
  Numerical probe only: 8 invariant-class representatives, 3 restarts each, L-BFGS; best residuals
  2.0e-2 (general) and 1.95e-2 (flat). Most flat residuals sit at j/256 (j = 5..9), which suggests structured local minima (one class reached only 6.4e-2).
  The calibration below converges to 1e-17 on smaller cases. Results are in bulk/num_k10_*.txt (`python num_support.py 8 10 bulk/configs_r6_n8_t3_pts.txt <line> 3 [flat]`).
  The Z4-quadratic phase ansatz is excluded for every k (it would give a qubit-stabilizer AME, i.e. a self-dual additive (8,2^8,5) code, which does not exist).

## Calibration (same pipeline, cases where solutions exist)
- AME(4,4), k=5: `python configs.py 3 4 1; python phase_pipeline.py 4 5 bulk/configs_r3_n4_t1.txt` -> exact flat state, deviation 1e-17.
- AME(6,4), k=7: `python configs.py 5 6 2; python phase_pipeline.py 6 7 bulk/configs_r5_n6_t2.txt` -> exact flat state.
- num_support.py finds AME(4,4) k=5 and AME(6,4) k=7, k=8 (flat and general) to residual ~1e-17.
