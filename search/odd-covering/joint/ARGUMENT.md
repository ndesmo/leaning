# Joint core on Z/9 x Z/5 x Z/7 followed by DLLY stages (pass 5) [own argument, unreviewed]

Family F: odd distinct covering, lcm Q, v3(Q) <= 2, v5(Q) <= 1, every other prime and exponent
allowed (7^b with any b). Notation as in `../distortion/METHOD.md` (DLLY arXiv:2611.15110 §2).

## Coordinates and stages

Write x = (x', y, z) with x' in K = Z/9 x Z/5 x Z/7 = Z/315 (x3, x5, and x7 mod 7), y the higher
7-adic digits of x7 (in Z/7^(b-1)), z the coordinates of the primes >= 11. Classes are assigned:

- core: moduli d | 315 (11 classes at most, d > 1);
- stage 7+: moduli d 7^k, d | 45, k >= 2 (its restriction to K is a class mod 7d);
- stage p >= 11: as in DLLY (largest prime of the modulus).

Order: core, 7+, 11, 13, 17, ... The core measure mu is an arbitrary probability measure on K
(chosen after seeing the classes); y is added by uniform extension and DLLY distortion (2) with
delta_7+, c_7+ = 1/(1 - delta_7+); then DLLY stages p >= 11. By Cor 2.2 there is no covering if

  mu(C) + L_7+ + sum_{p>=11} L_p < 1,  C = union of the core classes in K.

## Lemma (what the core must output)

For A = (r_d)_{d | 315} (r_1 arbitrary, i.e. the d = 1 term is always 1) and u >= 0 put

  Y_A(u)(x') = sum_{d | 315} (1 + u [7 | d]) 1{x' = r_d mod d},   N7_A(x') = sum_{7 | d} 1{x' = r_d mod d}.

Let T = T_7+ with P(T >= e) = c_7+/7^e, and pi_u(k) = max_A E_mu (Y_A(u) - k)_+ (integer k >= 1).
Then

  L_7+ <= c_7+ max_A E_mu (N7_A/6 - delta_7+)_+,
  sum_{p>=11} L_p <= sum_u P(T = u) [ t(1) + (t(2) - t(1)) pi_u(1) + sum_{k>=2} D^2 t(k) pi_u(k) ],

where t(v) is the DLLY tail bound (stages p >= 11, any of the chains of METHOD.md steps 4-6)
evaluated with the pre-11 factor equal to the constant v, made linear in the law of that factor
by fixing the moment order per prime. (In the scalar method that factor is D3 D5 D7.)

Proof sketch.
1. (Thm 2.6 for the tail coordinates only.) Keep x' as one unreplaced coordinate and replace
   y, z by the comparison variables T_7+, T_q (q >= 11) coordinate by coordinate from the last,
   exactly as in DLLY's proof; that proof needs only the conditional caps of the replaced
   coordinates given all earlier ones, which distortion provides. Hence for stage p:
   L_p <= c_p E_{x'~mu, T} (sum_j b_j 1{x' in C_j|K} 1{m_j^tail | R} - delta_p)_+.
2. Distinctness as in DLLY (12): for each (core part d', 7-exponent k, tail part m, e) one class;
   the classes with 7 | d' come with multiplicity 1 + T_7+ (k = 1 and 2 <= k <= 1 + T_7+).
3. (Exact max over residues.) For fixed weights, E(Z - delta)_+ = sup_{0<=f<=1} E f (Z - delta),
   and for fixed f the sum over classes separates, so the sup over all residue choices (allowed
   to differ between classes) equals max over a single A of E_mu (W Y_A(u) - delta)_+. So for
   fixed tail values the inner expectation is max_A E_mu psi(Y_A(u)) with psi convex increasing.
4. For integer Y >= 1 and convex increasing psi,
   E psi(Y) = psi(1) + Dpsi(1) E(Y - 1) + sum_{k>=2} D^2 psi(k) E(Y - k)_+, all coefficients >= 0,
   so max_A E_mu psi(Y_A) <= the same expression with pi_u(k). Sum over stages and tail values.
5. Stage 7+: weight sum_{k>=2} 7^-(k-1) = 1/6 per divisor 7d, step 3 again.

So the core outputs, for each adversary core configuration, the numbers mu(C), the 7+ term and
the stop-loss profile pi_u(k) of mu; no caps gamma_3, gamma_5, gamma_7 are needed. The total is
convex in mu (max of linear functions), so min over mu is an LP with lazily generated A.
