# Block and measure-valued product lemmas (strengthening Lemma A)

Status: [own argument, unreviewed]. The certificates these lemmas justify were checked by an
independent script (`verify_block.py`, exact rationals). The lemmas were also tested by brute
force on ℤ/L for L ∈ {945, 1575, 2835, 3465, 4725, 10395} (`brute_check.py`, 2,568 inequalities,
0 violations). That test is evidence, not a proof.

## Setting

L = ∏ q^{e_q} is odd. A *choice* is one residue class a_d mod d for every divisor d > 1 of L.
If ℤ/L has a covering by classes with distinct moduli d > 1, d | L, then it has a covering by a
choice: give every unused divisor an arbitrary class. Adding classes keeps a covering a covering,
and the moduli stay distinct. So it suffices to show that no choice covers ℤ/L.

Fix a vector 0 ≤ k_q ≤ e_q. As in Lemma A (`../lp/SUMMARY.md`), put
M_q(j) = (q−1)^{−j} for j ≤ k_q and M_q(j) = (q−1)^{−k_q} q^{−(j−k_q)} for j > k_q (so M_q(0) = 1),
F_q = Σ_{j=1}^{k_q} M_q(j), T_q = Σ_{j=0}^{e_q} M_q(j). For d | L put m(d) = ∏_q M_q(v_q(d)).

Given a choice, Lemma A's splitting rule builds a probability measure μ_q on ℤ/q^{e_q} from the
classes a_{q^j}, 1 ≤ j ≤ k_q. It has two properties, proved in `../lp/SUMMARY.md`:

* (M1) every class mod q^j (any residue) has μ_q-mass at most M_q(j);
* (M2) μ_q(a_{q^j} mod q^j) = 0 for 1 ≤ j ≤ k_q (the *zeroed* classes).

For a set X of primes of L put L_X = ∏_{q∈X} q^{e_q} and μ_X = ⊗_{q∈X} μ_q on
ℤ/L_X ≅ ∏_{q∈X} ℤ/q^{e_q} (CRT). A class mod d, d | L_X, is the product of its images mod
q^{v_q(d)}, so by (M1) its μ_X-mass is at most m(d). Let U_X ⊆ ℤ/L_X be the set of points
avoiding every class a_d with d | L_X, d > 1 (these classes are well defined on ℤ/L_X because
d | L_X). Note μ_X is the marginal of μ_L on the X-coordinates, and the union of the classes a_d,
d | L_X, inside ℤ/L is the preimage of ℤ/L_X ∖ U_X. U_∅ = ℤ/1, a single point, has mass 1.

Finally, for t > 0 put G_X(t) = Σ_{d | L_X, d > 1} min(t, m(d)) and γ_X(t) = G_X(t)/t =
Σ_{d | L_X, d>1} min(1, m(d)/t). γ_X is non-increasing in t.

## Lemma B0 (Lemma A on a block)

For every choice and every nonempty X, μ_X(U_X) ≥ 1 − s_X, where
s_X = ∏_{q∈X} T_q − 1 − Σ_{q∈X} F_q.

*Proof.* The classes a_d, d | L_X, d > 1, cover ℤ/L_X ∖ U_X. The zeroed classes a_{q^j}
(q ∈ X, j ≤ k_q) have mass 0 by (M2). Every other class has mass at most m(d). Hence
1 − μ_X(U_X) ≤ Σ_{d | L_X} m(d) − m(1) − Σ_{q∈X} Σ_{j ≤ k_q} M_q(j) = ∏_{q∈X} T_q − 1 − Σ_{q∈X} F_q.
(The sum Σ_{d | L_X} m(d) factorises as ∏_{q∈X} T_q because m is multiplicative over the
coordinates.) ∎

With X = all primes this is Lemma A: s < 1 gives μ(U_L) > 0, so U_L ≠ ∅.

## Lemma PM (measure-valued product capacity)

Let X = A ⊔ N with A, N nonempty. Fix a choice and numbers ν_A, ν_N > 0 with
μ_A(U_A) ≥ ν_A and μ_N(U_N) ≥ ν_N. Then

  μ_X(U_X) ≥ ν_A ν_N − G_A(ν_A) G_N(ν_N).

*Proof.* By CRT ℤ/L_X = ℤ/L_A × ℤ/L_N and μ_X = μ_A ⊗ μ_N. Every divisor d > 1 of L_X is
uniquely d = a·n with a | L_A, n | L_N, (a, n) ≠ (1, 1), and the class a_d is B × C with
B = (a_d mod a), C = (a_d mod n).
* Pure-A classes (n = 1, a > 1) are B × ℤ/L_N, and their B-parts are exactly the classes a_a of
  the choice restricted to L_A. Likewise for pure-N classes. A point (x, y) avoids every pure
  class iff x ∈ U_A and y ∈ U_N. So U_X = (U_A × U_N) ∖ ⋃_{mixed} (B × C), the union over the
  mixed classes (a > 1 and n > 1).
* Put α = μ_A(U_A) ≥ ν_A and β = μ_N(U_N) ≥ ν_N. A mixed class meets U_A × U_N in
  (U_A ∩ B) × (U_N ∩ C), of μ_X-mass μ_A(U_A ∩ B)·μ_N(U_N ∩ C) ≤ min(α, m(a))·min(β, m(n)), using
  (M1) for the class B mod a (B is an arbitrary class mod a, not necessarily a zeroed one, so only
  (M1) is used) and likewise for C.
* There is exactly one mixed class for each pair (a > 1, n > 1), so by the union bound
  μ_X(U_X) ≥ αβ − Σ_{a>1} Σ_{n>1} min(α, m(a)) min(β, m(n)) = αβ − G_A(α) G_N(β)
  = αβ (1 − γ_A(α) γ_N(β)).
* γ_A, γ_N are non-negative and non-increasing, so γ_A(α)γ_N(β) ≤ γ_A(ν_A)γ_N(ν_N). Let
  D = 1 − γ_A(ν_A)γ_N(ν_N). If D ≥ 0 then 1 − γ_A(α)γ_N(β) ≥ D ≥ 0 and αβ ≥ ν_Aν_N, so
  μ_X(U_X) ≥ ν_Aν_N D = ν_Aν_N − G_A(ν_A)G_N(ν_N). If D < 0 the right-hand side is negative and
  the claim holds trivially. ∎

## Certificates (recursion)

A *certificate* for L is a k-vector and a binary tree whose leaves partition the primes of L. Give
each leaf X the value 1 − s_X and each internal node X = A ⊔ N the value
ν_A ν_N − G_A(ν_A) G_N(ν_N) computed from its children's values. If every node value is > 0,
then ℤ/L has no covering by distinct moduli d > 1 dividing L.

*Proof.* Take a choice. By induction up the tree, using Lemma B0 at the leaves and Lemma PM at
internal nodes (whose hypotheses ν_A, ν_N > 0 hold because every node value is positive),
μ_X(U_X) ≥ value(X) for every node X. At the root, μ_L(U_L) > 0, so U_L ≠ ∅: the choice is not
a covering. The bounds never depend on the choice (only μ does), so this holds for every choice. ∎

Checks of the steps that could go wrong:
* *Zeroed classes.* They are pure prime-power classes, so they only enter the leaf bound (B0),
  where their mass is exactly 0. In G the cap m(q^j) = M_q(j) is used for every j, including
  j ≤ k_q, because a mixed class's component mod q^j need not be a_{q^j}.
* *WLOG all divisors used.* Needed because B0 and PM treat "the" class a_d of each modulus; extra
  classes only shrink U_X, and every bound is an upper bound on covered mass, so nothing breaks.
* *Consistency of measures.* The measure on a node A is the marginal of the global μ_L and is
  built from the same classes a_{q^j}, so the children's bounds refer to the same μ as the parent's.
* *Strict positivity.* Lemma PM needs ν > 0 to divide by it. The verifier asserts every node value
  is > 0, not only the root.

## Lemma B (flat block lemma), a corollary

Partition the primes into blocks B_1, …, B_r, with P_b = ∏_{q∈B_b} T_q and
s_b = P_b − 1 − Σ_{q∈B_b} F_q. If

  ∏_b P_b − 1 − Σ_b (P_b − 1)  <  ∏_b (1 − min(1, s_b)),

there is no covering. *Direct proof.* The union C_b of the pure-B_b classes depends only on the
B_b coordinates, so the C_b are independent under μ and μ(⋃ C_b) = 1 − ∏ (1 − μ(C_b)). Since
μ(C_b) ≤ min(1, s_b) (B0 and μ ≤ 1) and 1 − ∏(1 − x_b) is non-decreasing in each x_b ∈ [0, 1],
μ(⋃ C_b) ≤ 1 − ∏(1 − min(1, s_b)). The classes meeting ≥ 2 blocks have total mass at most
Σ m(d) over such d, which is ∏P_b − 1 − Σ(P_b − 1). If the sum of the two bounds is < 1 the
classes cannot have total mass 1. ∎ (r = 1 is Lemma A.)

Lemma B is implied by the certificate recursion applied to the chain tree
(((B_1, B_2), B_3), …), because G_Y(t) ≤ Σ_{d | L_Y, d>1} m(d) = ∏_{q∈Y}T_q − 1 and the cross
term telescopes: Σ_i (P_1⋯P_{i−1} − 1)(P_i − 1) = ∏P − 1 − Σ(P − 1). It is much weaker in
practice: alone it certifies only 10 of the 33 Lemma-A failures ≤ 10⁸, and not 11,486,475. The
gain comes from the caps min(t, m(d)), which bite for the heavy small moduli 3, 5, 9, 15, ….

## Variants tried (no gain, not used in certificates)

* Multiway splits X = X_1 ⊔ … ⊔ X_r with the bound ∏ν_b·(1 − [∏(1 + γ_b) − 1 − Σγ_b]) (same proof,
  union bound over classes meeting ≥ 2 parts). On the four survivors and on 11,486,475 it gives
  the same value as the binary recursion (`try_multi.py`).
* A fractional splitting rule (the zeroed child gets θ_j/q of its parent's mass instead of 0).
  A random search over θ found no positive certificate for the four survivors (`try_theta.py`).
