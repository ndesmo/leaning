# ω(Q) via the distortion method with arbitrary exponents (pass 3, 2026-11-30)

**Question.** For which k does the DLLY/BBMST distortion certificate exclude every odd distinct
covering whose lcm Q has at most k distinct prime factors, with the exponents arbitrary?

**The bound.** S = (3 = p_1 < … < p_k), δ_i ∈ [0, 1/2], c_i = 1/(1−δ_i). X_i = ∏_{j<i}(1+T_j) with
independent T_j, P(T_j ≥ e) = γ_j p_j^−e for all e ≥ 1, γ_1 = 2, γ_j = c_j. Then
B(S, δ) = Σ_{i≥2} c_i/(p_i−1) · E(X_i − δ_i(p_i−1))_+. If supp(Q) ⊆ S and B < 1, no odd distinct
covering has lcm Q. Exponents are arbitrary because T_q is unbounded (DLLY's remark after Thm 2.6).

**Results** [numerical: certificate checked by an independent script], resting on A3 and A4
[own argument, unreviewed]:
- **R1. ω(Q) ≥ 7.** B({3..17}) = 2379346060993228562427403831/2659278071347311162498750000 ≈ 0.894734
  (δ = 1/4, 1/3, 2/5, 1/2, 1/2 for 5, 7, 11, 13, 17).
- **R2. ω(Q) = 7 ⇒ supp(Q) = {3,…,19}.** B({3..17,23}) ≈ 0.963915, plus A4.
- **R3. ω(Q) = 8 ⇒ supp(Q) ⊇ {3..19}, or supp(Q) ∈ {{3..17,23,29}, {3..17,23,31}}.** Frontier
  certificates: {3..13,19,23,29} 0.98905; {3..13,19,23,31} 0.98135; {3..17,29,31} 0.97541;
  {3..17,23,37} 0.99243.
- **Obstruction.** For {3..19} the best value found is 1.002604 (`params/k7_19_best.json`). Not
  improved by δ up to 1−1/p (1.00255), pure-power removal via DLLY Lemma 2.4 (1.00255), or all
  720 processing orders with 3 first. So this method alone cannot give ω ≥ 8.

**Argument chain.**
- A1: DLLY Cor 2.13 specialised to finite support (Lemma 2.12 removes the 3-power classes, γ_3 = 2).
  [preprint: DLLY arXiv:2611.15110; see `distortion/METHOD.md`]
- A2: arbitrary exponents, since T_q is unbounded.
- A3: primes of S not dividing Q only enlarge the bound. [own argument, unreviewed]
- A4: dominance lemma: if sorted supports start at 3 and q_i ≥ p_i for all i, then
  B(S′, δ) ≤ B(S, δ) (T′_j stochastically smaller; stage cost increasing in X, decreasing in p;
  fewer primes = prefix). 3 | Q from DLLY Thm 1.1. [own argument, unreviewed]
- A5: two exact-rational checkers sharing no code: `gen.py` (convolution, E(X−b)_+ = EX − b +
  Σ_{u<b}(b−u)P(X=u)) and `verify_omega.py` (CDF recursion, E(X−b)_+ = EX − ∫_0^b P(X>s)ds; also
  checks primes odd and sorted, δ ∈ [0,1/2], 1 ≤ γ ≤ p). Totals agree exactly.

**Comparison.** Beats BFF's ω ≥ 5 (and Wu's Lean ω ≥ 5). Below Schroeder's claimed ω ≥ 9
(Zenodo 10.5281/zenodo.22759614, unchecked).

**Reproduce** (from this directory):
```
python gen.py params/k6_plain.json        # 0.8947338327 <1
python gen.py params/k7_23.json           # 0.9639149654 <1
python gen.py params/k7_19_best.json      # 1.0026044579 >=1 (obstruction)
for f in params/k8_1*.json; do python gen.py $f; done
python verify_omega.py params/k6_plain.json params/k7_23.json params/k8_*.json   # all VERIFIED, <5 s
python downset.py 7 0.5        # float: only (3..19) fails, ~1 min
python downset8r.py            # float k=8 frontier excluding {3..19}, ~3 min
python perm19.py               # processing orders for {3..19}, ~3 min
python opt.py; python optB.py; python cd_search.py 7 0.5   # float delta optimisation
```
Float exploration scripts (not rigorous): explore.py, opt.py, optB.py, optC.py, cd_search.py,
downset.py, downset8r.py, perm19.py. Exact outputs land in `bulk/*.cert.json` (gitignored).

## Pass 4 (2026-11-30): density-dependent distortion (DLLY §3.2) breaks {3..19}

Details, the admissibility argument and the scalar-state reduction: `DENSITY.md`.

- **Admissibility.** Per stage, with a fixed fibre cap c the hinge c(α − δ)_+ is the pointwise
  minimum covered mass, so multi-threshold / concave stage maps gain nothing inside the pass-3
  product comparison [own argument, unreviewed]. What *is* admissible is DLLY Lemma 3.2 (preprint):
  fibres with α ≤ a < δ pass the smaller multiplier κ(a) = 1/(1 − a) to the next stage, through
  a backward recursion. On a finite support with all admissible moduli added it collapses to a
  DP over x = τ(R_<p) (finite table for x ≤ 9, affine above) [own argument, unreviewed].
- **Numbers** [numerical: exact rationals, two programs sharing no code]: U({3..19}) =
  0.998418661… < 1 (pass 3: 1.002604), same δ = (1/4, 1/3, 2/5, 1/2, 1/2, 1/2); ϑ never binds.
  {3..17}: 0.893644, {3..17,23}: 0.961410. Still ≥ 1: {3..17,23,29} 1.0124, {3..17,23,31} 1.0047,
  {3..19,23} 1.0860.
- **Consequence**, conditional on DLLY Lemma 3.2, the DENSITY.md §2 reduction and A1–A4 (all
  unreviewed): **ω(Q) ≥ 8** for every odd distinct covering. R3's two exceptional 8-sets remain.
  Still below Schroeder's claimed ω ≥ 9 (unchecked).

Reproduce (from this directory, each < 2 s):
```
python dens.py params/k7_19_density.json            # 0.998418661127924 <1
python dens.py params/k7_19_density.json --plain    # 1.0026044578952191 (= gen.py)
python check_dens.py params/k7_19_density.json params/k6_plain.json params/k7_23.json   # VERIFIED
python opt_dens2.py 3,5,7,11,13,17,19               # float/exact grid search of deltas
python opt_dens2.py 3,5,7,11,13,17,23,31            # 1.0047 (exceptional set still fails)
python sanity_dens.py 30                            # true measure sum <= U on greedy families
```
