# Distortion method: the exact inequality chain used by the certificates

Sources (PDFs and text in `papers/`, fetched 2026-11-30):
- [BBMST-sf] Balister, Bollobás, Morris, Sahasrabudhe, Tiba, *The Erdős–Selfridge problem with square-free moduli*, arXiv:1901.11465.
- [DLLY] Dai, Li, Li, Yi, *On the moduli of distinct covering systems*, arXiv:2611.15110v1 (11 Nov 2026).

The certificates use DLLY's form of the method (its Section 2), which is the BBMST
distortion sieve ([BBMST-sf] eq. (3), Theorem 3.1) together with DLLY's "scalar convex
comparison" (Theorem 2.6).

## 1. Quoted statements (verbatim, from the pdftotext of the arXiv PDFs)

**BBMST-sf, Theorem 3.1** (context only). "Let A be a collection of hyperplanes in
Q = S1 × · · · × Sn, no two of which are parallel. If
Σ_{k=a+1}^{n} min( M_k^(1), M_k^(2) / (4δk(1 − δk)) ) < 1, (8)
then A does not cover Q." Here M_k^(1) = E_{k−1}[α_k(x)] and M_k^(2) = E_{k−1}[α_k(x)^2].

**DLLY, distortion (2)** is the BBMST measure: for (x,y) ∈ Bj,
µj(x,y) = max{0, (αj(x) − δj)/(αj(x)(1 − δj))} · µ̃j−1(x,y), and for (x,y) ∉ Bj,
µj(x,y) = min{1/(1 − αj(x)), 1/(1 − δj)} · µ̃j−1(x,y), with 0 ≤ δj ≤ 1/2, cj = 1/(1 − δj).

**DLLY, Lemma 2.1.** "For every x ∈ Xj−1, Σ_y µj(x, y) = µj−1(x). (3) Moreover,
µj(Bj) = cj Eµj−1 (αj − δj)+, (4) and µj(x, y) ≤ cj µ̃j−1(x, y). (5) Consequently,
conditional on x with µj−1(x) > 0, a prescribed residue class modulo qj^e, with 1 ≤ e ≤ bj,
in the new coordinate has conditional probability at most cj qj^−e."

**DLLY, Corollary 2.2.** "Let µ = µs. For every j one has µ(Bj) = µj(Bj). Consequently, if
Σ_{j=1}^{s} µj(Bj) < 1, (6) then the original family of residue classes does not form a covering system."

**DLLY, Theorem 2.6** (setting quoted just before it): "Let µ be a probability measure on X.
Assume that, conditional on any values of the preceding coordinates having positive
µ-probability, each residue class modulo q^e in the q-coordinate has probability at most
γq/q^e, where 1 ≤ e ≤ aq and 1 ≤ γq ≤ q. Let the independent nonnegative integer-valued
variables Tq satisfy P(Tq ≥ e) = γq/q^e (e ≥ 1), (10) and put R = Π_{q∈P} q^{Tq}."
"Theorem 2.6. For j = 1, . . . , r, let Cj = {x ∈ X : xq ≡ aj,q (mod q^{ej,q}) for every q ∈ P},
mj = Π_q q^{ej,q}, where aj,q ∈ Z and ej,q ∈ {0, . . . , aq}. [...] For bj ≥ 0 and every
increasing convex function Φ, Eµ Φ(Σ_j bj 1{x∈Cj}) ≤ EΦ(Σ_j bj 1{mj|R}). (11)"

**DLLY, (12) and the stage bound.** "By distinctness, each pair (m, e) occurs at most once, so
Σ_{mp^e∈D} p^−e 1{m|R} ≤ Σ_{m|R} Σ_{e≥1} p^−e = τ(R)/(p − 1). (12)
Applying Theorem 2.6 with Φ(t) = (t − δp)+ and using (4), we obtain
Lp = µp(Bp) = cp Eµp−(αp − δp)+ ≤ cp E( Σ_{mp^e∈D} p^−e 1{m|R} − δp )+ ≤ cp E( τ(R)/(p − 1) − δp )+."

**DLLY, Lemma 2.8, (20).** "If EXj < ∞ and 0 ≤ a ≤ H, then
E(Xj − a)+ ≤ EXj − a + Σ_{1≤u≤H, u<a} (a − u) qj(u)", where qj(u) = P(Yj = u) and Yj is the
product in which every multiplier Dj > d* is replaced by 1 (so 1 ≤ Yj ≤ Xj); the recursion (19)
"qj(u) = Σ_{1≤d≤d*, d|u} πj(d) qj−1(u/d) + 1{u=1} ρj".

**DLLY, (14).** "EDq = 1 + γq/(q − 1), EDq^2 = 1 + γq (3q − 1)/(q − 1)^2,
EDq^3 = 1 + γq (7q^2 − 2q + 1)/(q − 1)^3", from "EDq^r = 1 + Σ_{e≥1} ((e + 1)^r − e^r) P(Tq ≥ e)".

**DLLY, (16).** "For x ≥ 0 and a > 0, (x − a)+ ≤ 4x^3/(27a^2)."

**DLLY, Lemma 2.10.** "Suppose the computation has been carried through the J-th prime and set
b = J − 1. Let Rj ≥ 0 be the third-moment bound before pj, with Rj+1 ≤ Rj (1 + β/(pj − 1)) for
j > J and β ≥ 3. Let C ≥ 0 and let the stage contributions satisfy 0 ≤ Lj ≤ CRj/(pj − 1)^3. If
log b ≥ ℓ > (β − 3)/2, then Σ_{j>J} Lj ≤ CR_{J+1} / (b^2 ℓ^2 (2ℓ − β + 3)). (26)"
(Its proof uses Rosser's pj > j log j.)

**DLLY, Lemma 2.12.** "Assume that an odd distinct covering system satisfies 5 ∤ Q and put
h = max{1, v3(Q)}. After the classes whose moduli are powers of 3 have been removed, the
remaining classes cover a product probability space in which every residue class modulo 3^e,
for 1 ≤ e ≤ h, has probability at most 2/3^e. Every other prime coordinate that can occur is
indexed by a prime at least 7." Proof uses u(P) ≤ Σ_{e=1}^{h} 3^−e < 1/2 (28) and
u(C | S) ≤ u(C)/u(S) (29).

**DLLY, Corollary 2.13.** "[...] Starting with µ0, process the remaining prime coordinates p ≥ 7
by uniform extension and distortion, with 0 ≤ δp ≤ 1/2 and cp = (1 − δp)^−1. Then Theorem 2.6
applies with γ3 = 2, γp = cp (p ≥ 7). The remaining classes cannot cover S [...] if
Σ_{p≥7} cp Eµp−(αp − δp)+ < 1."

## 2. The chain used for a family F = (excluded primes E, exponent caps)

Family: odd distinct coverings with q ∤ Q for q ∈ E, and v_p(Q) ≤ cap_p for capped p.
Suppose one exists.

1. *(Lemma 2.12/Cor 2.13 without "5 ∤ Q"; own adaptation, unreviewed but routine.)* The
   hypothesis 5 ∤ Q in Lemma 2.12 is used only in its last sentence. Removing the classes with
   modulus 3^e (at most one per e) and conditioning the uniform measure on the complement S
   gives a measure µ0 on Z/3^h in which every class mod 3^e has probability
   ≤ γ3/3^e with γ3 = 1/(1 − Σ_{e≤h} 3^−e): γ3 = 2 for unbounded h, γ3 = 9/5 if v3(Q) ≤ 2.
   All other primes are processed by distortion in increasing order (excluded primes absent),
   each class being assigned to the largest prime of its modulus (a class 3^a m, m > 1, is
   assigned to the largest prime of m). Corollary 2.13's argument then gives: no covering if
   Σ_p L_p < 1, L_p = c_p E(α_p − δ_p)+.
2. *(Theorem 2.6 with capped exponents; own adaptation.)* For a capped prime q (v_q(Q) ≤ h_q)
   we use T_q with P(T_q ≥ e) = γ_q/q^e for 1 ≤ e ≤ h_q and T_q ≤ h_q. The proof of Thm 2.6 only
   uses P(T_q ≥ e_{j,q}) ≥ (conditional class probability) for e_{j,q} ≤ a_q and nestedness of the
   indicators 1{T_q ≥ e}, both of which hold. In (12) the inner sum is then over 1 ≤ e ≤ h_p,
   giving w_p = Σ_{e=1}^{h_p} p^−e in place of 1/(p − 1). So
   L_p ≤ c_p E(w_p X − δ_p)+ = c_p w_p E(X − δ_p/w_p)+, X = τ(R) = Π_{q<p processed} D_q.
3. *(Primes not dividing Q; own remark.)* We include every non-excluded prime, whether or not it
   divides Q, and use the caps as upper bounds on v_p(Q). This only enlarges the bounds: for
   p ∤ Q the true L_p = 0, and adding an independent multiplier D_p ≥ 1 or raising a cap
   increases X pointwise under the obvious coupling, while t ↦ (t − a)+ is increasing.
4. For processed p ≤ P1: Lemma 2.8 (20) with the truncated product Y (d* given in the
   family file), a = δ_p/w_p ≤ H.
5. For P1 < p ≤ 10^7 (constant δ_mid): *(own elementary inequality, generalising (16))*
   for x ≥ 0, a > 0, k ≥ 2: (x − a)+ ≤ x^k (k − 1)^{k−1} / (k^k a^{k−1}) (maximise
   (x − a)/x^k at x = ka/(k − 1)). So L_p ≤ c (p − 1)^{-1} min_k E X^k (k−1)^{k−1}/(k^k a^{k−1}),
   a = δ_mid (p − 1). Moments are multiplicative over independent D_q, with
   E D^k = 1 + Σ_e ((e + 1)^k − e^k) P(T ≥ e) (DLLY's formula above (14)).
6. For p > 10^7 (δ_p = 1/2, c_p = 2): (16) gives L_p ≤ (32/27) E X^3/(p − 1)^3; the third-moment
   multiplier 1 + 2(7p^2 − 2p + 1)/(p − 1)^3 ≤ 1 + 15/(p − 1) for p ≥ 26; Lemma 2.10 with
   J = π(10^7) = 664579, b = 664578, β = 15, ℓ = 13 (log b > 13 as in DLLY Prop 4.1:
   e < 11/4 and 11^13 < 664578 · 4^13).
7. Sum of 4–6 < 1 contradicts step 1.

All arithmetic in `cert_gen.py` (scale 2^64) and in the independent `verify.py` (scale 10^30)
is integer arithmetic with every rounding directed upward; the only subtraction (− a in (20))
is done in exact rationals.
