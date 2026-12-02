# Density-dependent distortion on a finite prime support (pass 4, 2026-11-30)

Status of everything below: [own argument, unreviewed] unless marked as a quotation of DLLY
(arXiv:2611.15110v1, a preprint we have not refereed). Nothing here is proved in the strict sense.

Setting and notation are those of `SUMMARY.md` (pass 3) and `../distortion/METHOD.md`: support
S = {3 = p_1 < … < p_k}, the 3-power classes removed (γ_3 = 2), every other class assigned to the
largest prime of its modulus, stages p = p_2, …, p_k processed in increasing order by the DLLY
distortion (2) with parameter δ_p ∈ [0, 1/2], c_p = 1/(1 − δ_p).

## 1. Which per-stage distortion maps are admissible?

**1a. For a fixed cap, the hinge is pointwise optimal (so multi-threshold f(α) gains nothing).**
Fix a fibre x with uniform reference ν on the new coordinate and covered set B_x, α = ν(B_x).
Any reweighting that (i) preserves the fibre mass and (ii) gives every point density at most c
relative to ν (this is what the next stages need: DLLY Thm 2.6 asks for class probabilities
≤ γ p^−e for every e up to the true exponent, and at the finest level that is a pointwise density
bound) satisfies

  mass on B_x = 1 − mass off B_x ≥ 1 − c(1 − α), and ≥ 0,

so mass on B_x ≥ (1 − c(1 − α))_+ = c(α − δ)_+ with δ = 1 − 1/c. DLLY's map (2) attains this.
Hence any policy α ↦ f(α) (concave, piecewise-linear, several thresholds) that respects the cap c
has stage cost ≥ c(α − δ)_+ pointwise. If the cap is allowed to depend on α, Theorem 2.6 still
needs one γ_p valid for *every* fibre, so γ_p = sup_α c(α) and the cost is again dominated by the
hinge with c = sup. **Within the scalar product comparison of pass 3, no generalisation of the
stage map is admissible and better.** (Also: a density-dependent law for the comparison variable
T_p, chosen from x_<p, does not plug into the proof of Thm 2.6: that proof conditions on T_>k
and needs x_k independent of T_>k, which fails once the law of T_>k depends on x_k.)

**1b. What is admissible: carry the smaller fibre cap into later stages (DLLY §3.2).**
In a fibre with α ≤ a < δ, DLLY's map (2) actually uses the multiplier κ(a) = 1/(1 − a) < c on
the uncovered part (quoted, DLLY §3.1: "κ_p(a) = (1 − a)^−1 for 0 ≤ a < δ_p, c_p for a ≥ δ_p").
DLLY Lemma 3.2 (quoted): for Φ increasing and directionally convex, A = (A_0,…,A_b) the weight
columns indexed by the exponent of p, S_v = Σ_{e≤v} A_e,
B(A) = Σ_{v=1}^b p^−v (Φ(S_v) − Φ(S_{v−1})), V_ρ(A) = Φ(A_0) + ρB(A), Δ(a) = c − κ(a) and any
fixed 0 ≤ ϑ ≤ 1/c, the function

  F(a, A) = g(a) + V_c(A) − Δ(a) min{B(A), ϑ},  g(a) = c(a − δ)_+,          (32)

is jointly increasing and directionally convex and bounds the current stage contribution plus the
conditional contribution of later stages. DLLY then apply it "recursively over a finite family
of admissible weights … set Φ = 0 after the last prime coordinate and proceed by backward
induction" (quoted). This is exactly a density-dependent policy optimised by a dynamic programme:
the stage cost is still the hinge, but the *next-stage law* of T_p uses κ(α), not c.

Our reading of why (32) is an upper bound (checked line by line against DLLY's proof):
if α_p(x) ≤ a then the cost is g(α) ≤ g(a), every class mod p^e in the new coordinate has
conditional probability ≤ κ(a) p^−e, and the one-coordinate comparison (Lemma 2.5/3.1) gives
conditional future ≤ V_{κ(a)}(A) = V_c(A) − Δ(a)B(A) ≤ V_c(A) − Δ(a) min{B, ϑ}. The cap ϑ ≤ 1/c
is only there to keep F convex in a at a = δ (left slope c²M ≤ c). Directional convexity in A
is DLLY's max-of-two-branches argument. We have not found a gap.

## 2. Reduction of the backward induction to a scalar state (own argument, unreviewed)

By monotonicity of F in every weight we may add every admissible modulus m q^e (q ≥ p, m
supported on primes < q) with weight q^−e (distinctness: each pair (m, e) at most once, as in
DLLY (12)). After the comparison has replaced the coordinates before p by R_<p, the stage-p
weight is a = Σ_{m|R_<p} Σ_{e≥1} p^−e = τ(R_<p)/(p − 1) and, given T_p = v, the later weights are
the full weights for R_<p p^v. By induction the stage-p functional evaluated at full weights
depends only on x = τ(R_<p); write it V_p(x). With W = V_{next} (W = 0 after p_k):

  B(x) = Σ_{v≥1} p^−v (W(x(v+1)) − W(xv)),   a = x/(p − 1),
  V_p(x) = g(a) + W(x) + c_p B(x) − Δ(a) min{B(x), ϑ_p},                       (D)
  U = E V_{p_2}(D_3),  P(D_3 = 1) = 1/3, P(D_3 = d) = 4·3^−d (d ≥ 2)   (γ_3 = 2, Lemma 3.1).

Claim: if U < 1, no odd distinct covering has lcm Q with supp(Q) = S (any exponents).
Exponents: a covering has bounded exponents b; DLLY's truncation T ∧ b gives a bound ≤ U because
B is a sum of nonnegative increments (W increasing) and F is increasing in B (slope c − Δ ≥ 0).
Finite computation: for x ≥ N_p = max_{q ≥ p} δ_q(q − 1) every later stage has a ≥ δ, so Δ = 0
and V_p is affine, V_p(x) = A_p x + C_p; only x < N_p (≤ 9 here) needs a table.
With ϑ = 0 (or Δ ≡ 0), U is exactly the pass-3 bound B(S, δ): checked in exact rationals
(`check_dens.py` with theta 0 equals `gen.py`, 1.0026044578952191 for {3..19}).

## 3. Numbers [numerical: exact rationals, two independent programs]

| support | pass-3 bound (plain) | density bound U (ϑ = 1/c) |
|---|---|---|
| {3..17} | 0.894734 | 0.893644 |
| {3..17, 23} | 0.963915 | 0.961410 |
| **{3..19}** | **1.002604** | **0.998419** |
| {3..19, 23} | ≥ 1 | 1.0860 |
| {3..17, 23, 29} | ≥ 1 | 1.0124 |
| {3..17, 23, 31} | ≥ 1 | 1.0047 |

δ = (1/4, 1/3, 2/5, 1/2, 1/2, 1/2) for 5..19 (a grid search over j/240 in [0, 1/2] finds nothing
better). ϑ never binds: ϑ = 1/(2c) gives the same U, i.e. min{B, ϑ} = B in every state, so U is
the "ideal" bound with next-stage multiplier κ(a).

Exact: U({3..19}) = 881004897188574708854993369659077464836643 /
882400271037897294391745131024934604600000 ≈ 0.998418661127924 (gap to 1 ≈ 0.00158).

**Consequence (conditional on DLLY Lemma 3.2, §2 above, and pass-3 A1–A4, all unreviewed):**
supp(Q) = {3,…,19} is excluded, so with pass-3 R2 every odd distinct covering has ω(Q) ≥ 8.
The two exceptional 8-sets of R3 are not removed.

## 4. Checks

- `dens.py` (generator) and `check_dens.py` (independent: point-law expectations, B recovered as
  (E_c − Φ(S_0))/c, closed-form affine coefficients verified against the recursion, a doubled
  affine cutoff, closed-form geometric tail for D_3; asserts primes odd, sorted, δ ∈ [0, 1/2],
  0 ≤ ϑ ≤ 1/c, B ≥ 0, and E_κ = Φ(S_0) + κB in every κ-fibre) agree exactly.
- `sanity_dens.py`: builds DLLY's measure (2) for greedy near-covering families on
  {3,5,7,11} (exponents ≤ 2,1,1,1) and checks true stage sum ≤ U. Weak (true ≈ 0.15, U ≈ 0.68).
