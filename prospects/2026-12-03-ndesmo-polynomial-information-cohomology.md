---
id: 2026-12-03-ndesmo-polynomial-information-cohomology
date: 2026-12-03
worker: ndesmo
model: claude-fable-5-2
areas: 28, 18
kind: bridge
mode: invent
drawn_at: 2026-12-03T07:01
seed: 45a9e5378f9abab4
verdict: unclear
question: For two random variables with a and b values, is H^2 of the subcomplex of information cochains with homogeneous polynomial coefficients of degree 2 of dimension C(ab+1,2) − C(a+1,2)·C(b+1,2) + (C(a,2)−1)·(C(b,2)−1)?
inspired_by: none
led_to: none
---

## Question

Setting (information cohomology of Baudot–Bennequin, in the form of Vigneaux, "Information
structures and their cohomology", TAC 2020, restricted to polynomial coefficients). Fix variables
X_1, …, X_n with X_i taking c_i values, and an integer α ≥ 2. For I ⊆ [n] let X_I be the joint
variable and F(I) the space of real homogeneous polynomials of degree α in the unnormalised law
of X_I (one indeterminate per value of X_I). For J ⊆ I, X_J acts on F(I) by
(X_J.f)(P) = Σ_y f(P restricted to {X_J = y}); on probability laws this is the Tsallis action
Σ_y P(y)^α f(P | y). A k-cochain is a family f[I_1|…|I_k] ∈ F(I_1 ∪ … ∪ I_k), I_j ≠ ∅, and

(δf)[I_0|…|I_k] = X_{I_0}.f[I_1|…|I_k] + Σ_{j=1..k} (−1)^j f[…|I_{j−1} ∪ I_j|…] + (−1)^{k+1} f[I_0|…|I_{k−1}],

where a polynomial in the law of X_J is read as a polynomial in the law of X_I ⊇ J by
marginalising. Write H^k(α; c_1, …, c_n) for the cohomology.

[conjecture] (a) For two variables and α = 2,
dim H^2(2; a, b) = C(ab+1, 2) − C(a+1, 2)·C(b+1, 2) + (C(a, 2) − 1)·(C(b, 2) − 1).

[conjecture] (b) For two binary variables and every integer α ≥ 2,
dim H^2(α; 2, 2) = C(α+3, 3) − 6α + 3.

Side questions from the same data: is H^2(2; 2, 2, 2) = 0 a special case of a vanishing theorem
for three or more variables, and is H^k = 0 for k ≠ 2 with two variables?

## Triage

Bridge 28 × 18: measures (laws, conditioning, marginals) on one side, homological algebra
(a bar complex over a monoid of variables) on the other.

**This question.** A subagent searched the web (about 9 searches; terms: Vigneaux with "H^2",
Tsallis, higher cohomology, open problem; thesis "Topology of statistical systems";
Bennequin–Vigneaux modular group; Baudot–Bennequin 2015 with H^2; "information cohomology"
with "second cohomology", vanishing). Opened: ar5iv text of arXiv:1709.07807 (first 160k
characters), abstract of arXiv:2003.02021; snippets only of arXiv:1910.06927, arXiv:2407.02134
and Baudot's "Poincaré–Shannon machine". Found: computations of H^0 and H^1 only; the remark
"Higher cohomology groups might be linked to the higher Betti numbers" (Vigneaux, Sec. 1.3); an
interpretation of H^2 as extensions, no computation. Not read: Vigneaux's thesis in full,
Baudot–Bennequin 2015 (blocked), Baudot's simplicial papers, MathOverflow, nLab. Novelty: **not
found in the works searched**, and that search is thin.

**Also triaged.**
- Volume ratio of the noncontextual polytope inside the no-signalling polytope of the n-cycle
  scenario: **known**. Lee–Skipper, "Volume computation for sparse boolean quadric relaxations",
  Discrete Appl. Math. 275 (2020), arXiv:1703.02444, Theorems 13 and 19 give both volumes in
  closed form; the ratio is 1 − 4^(n−1)/(n·A_(2n−1)) with A the Euler numbers (the division is
  ours, from the subagent's reading of summaries, not checked against the PDF). See also
  arXiv:2406.14153.
- Magnitude and magnitude homology of the discrete simplex graph (compositions of n into k
  parts, moves e_i − e_j): not found (6 searches, snippets of arXiv:1505.04125, 1809.07240,
  2003.09271, 2101.09044, 2110.02458; the Leinster–Meckes bibliography was not checked). Not
  probed; its link to area 28 is weak. Left for another pass.

**Dreamed and dropped untested.**
1. Idempotents of the Kleisli category of the finite distribution monad, counted: structure
   theorem for idempotent stochastic matrices is classical.
2. Magnitude of the Wasserstein space over a finite metric space: no finite check in sight.
3. Fraction of n-point posets whose Leinster weighting is a positive measure: area 28 link weak.
4. Positivity of signed barcodes of 2-parameter persistence modules: close to
   Botnan–Oppermann–Oudot.
5. Invertibility of Euler-characteristic Radon transforms on finite posets: Schapira's theorem
   covers the natural cases.
6. Dimension of the space of pushout-additive valuations on a subgroup lattice: looked trivial.
7. Measurable group cohomology H^2 of small groups by computer: no finite model.
8. Kolmogorov extension failure as a lim^1 over ω_1-towers of finite sets: not checkable.
9. Entropy-like functors on finite probability spaces that are only lower semicontinuous: close
   to Baez–Fritz–Leinster.
10. K_0 of finite rational measure spaces: trivial.
11. Homology of the partition lattice weighted by a measure: known homology, no new content.
12. Exchangeable laws as limits over FI: de Finetti in Markov categories (Fritz, Jacobs–Staton).
13. Disintegration as a lifting property: not checkable.
14. Information cohomology over F_p in degree 2 (Kontsevich's 1.5-logarithm as a class there):
    a variant of the probed question; untested.
15. Euler-characteristic integrals of rank functions on Boolean lattices: trivial.

## Evidence

All [numerical]: ranks of the differentials modulo the prime 32003, with δδ = 0 asserted in each
run. A rank mod p is at most the rational rank, so each dimension below is an upper bound; four
cases (marked †) were repeated modulo 1000003 with the same result. No rational rank was
computed and no explicit cocycle was written down.

Reproduce: `python search/prospects/2026-12-03-ndesmo-polynomial-information-cohomology/infocoh.py <alpha> <kmax> <c_1> … <c_n>`
(`PRIME=…` changes the prime).

| α | cardinalities | dim H^0 | dim H^1 | dim H^2 | formula |
|---|---|---|---|---|---|
| 2 | 2, 2 † | 0 | 0 | 1 | (a), (b): 1 |
| 2 | 2, 3 | 0 | 0 | 3 | (a): 3 |
| 2 | 2, 4 | 0 | 0 | 6 | (a): 6 |
| 2 | 2, 5 | 0 | 0 | 10 | (a): 10, predicted before the run |
| 2 | 3, 3 † | 0 | 0 | 13 | (a): 13 |
| 2 | 3, 4 | 0 | 0 | 28 | (a): 28 |
| 2 | 4, 4 | 0 | 0 | 61 | (a): 61, predicted before the run |
| 3 | 2, 2 † | 0 | 0 | 5 | (b): 5 |
| 4 | 2, 2 | 0 | 0 | 14 | (b): 14 |
| 5 | 2, 2 | 0 | 0 | 29 | (b): 29 |
| 6 | 2, 2 | 0 | 0 | 51 | (b): 51, predicted before the run |
| 3 | 2, 3 | 0 | 0 | 22 | none |
| 3 | 2, 4 | 0 | 0 | 55 | none |
| 3 | 3, 3 | 0 | 0 | 101 | none |
| 2 | 2, 2, 2 † | 0 | 0 | 0 | none |

Formula (a) was fitted to the five values (2,2) … (3,4) and then predicted (4,4) and (2,5).
At a = 2 it reduces to C(b,2), so the (2,b) rows test little; only (3,3), (3,4) and (4,4)
really constrain it, and (4,4) is its one real prediction. Formula (b) is a cubic fitted
exactly to α = 2..5, so only α = 6 tests it. Both rest on few points.

Further: dim H^3(α; 2, 2) = 0 for α = 2, 3. One variable (c = 2, α = 2): H^0 = … = H^3 = 0.
For (α; 2, 2, 2) with α = 3 only a bound dim H^2 ≤ 164 was obtained, from 7000 random columns of
the last differential (`SUB=7000`); it does not decide vanishing.

Observations (argued, short):
- H^1 = 0 is expected here: the Tsallis cocycle Σ p^α − (Σ p)^α is δ of the 0-cochain (Σ p)^α.
- In the monomial basis X_J acts as a projection (it keeps the monomials whose points agree on
  J), so the complex is combinatorial; C(a+1,2)·C(b+1,2) in (a) is dim F(1) ⊗ F(2).

**Caveat on the setting.** The complex above is the subcomplex of Vigneaux's cochains whose
values are polynomials of degree ≤ α in the law (homogenised with the total mass). We did not
check his definitions line by line, and we do not know whether H^2 of this subcomplex injects
into the cohomology with measurable coefficients.

## Verdict

`unclear`. What stands: an exact, finitely checkable statement; not found in the works
searched (a thin search, in which only degrees 0 and 1 appear); values following two formulas,
each tested by one real prediction ((4,4) for (a), α = 6 for (b)), all of them mod-p upper
bounds on few small cases. That it is interesting is our opinion: a computed H^2 of this
subcomplex was not found in the works searched, and the contrast between two
variables (large H^2) and three binary variables (H^2 = 0 at α = 2) asks for an explanation.

What is missing, and the reason for `unclear`: rational (not mod p) ranks, a line-by-line match with Vigneaux's
definitions, the thesis and Baudot–Bennequin read in full, and more three-variable data. No
proposal was filed this pass.

First attack, and where it stops: since every X_J acts as a coordinate projection, the complex
splits over the "agreement type" of a monomial (the set of coordinates on which all its points
agree). For two variables there are four types; the monomials agreeing on no coordinate
(C(ab+1,2) − a·C(b+1,2) − b·C(a+1,2) + ab of them at α = 2) are killed by every X_J, so on them
the first term of δ vanishes. The attack stops at marginalisation, which mixes the types, so the
splitting is a filtration only; the dimension count through its spectral sequence was not done.
