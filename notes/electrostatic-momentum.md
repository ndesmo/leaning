# NOTES: momentum budget and stress ceiling for nonlinear electrostatics

Owner-proposed problem, issue #312. Slug `electrostatic-momentum`. Unit 1 (notes and literature),
2026-12-03.

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical: …],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

**Nothing here is new mathematics.** Every statement below is classical physics written out with
its hypotheses. Novelty is at most: *standard result; a Lean proof was not found in the works
searched* (Search scope, below).

## Statement

### Significance (2026-12-03, #312)

**Why it matters:** public claims keep appearing that an asymmetric electrostatic device, or
higher-order (nonlinear, Euler–Heisenberg-type) corrections to electrostatics, give thrust with
nothing to push on. A reader who wants to judge such a claim needs the exact statement of what the
field equations allow: the force on the charges inside a surface equals the momentum flux through
that surface, and that flux has a hard ceiling per unit area. A machine-checked statement with
every hypothesis visible is more useful to such a reader than a textbook paraphrase. The interest
is expository: no specialist's open question is answered.

**Significant result:** Theorems 1 and 1b below in Lean with no added hypotheses (on boxes, where
Mathlib has the divergence theorem), plus the zero-self-force Corollary. More special cases of the
Lagrangian do not count.

**Stop when:** the two theorems and the corollary are `[Lean]` and on a page; or park it if the
box divergence theorem in Mathlib turns out not to fit the statement, and say exactly what is
missing. (On 2026-12-03 it fits; see Lean plan.)

### Setting

- Coordinates: ℝ³ with the Euclidean dot product, |v|² = Σ_k v_k². Summation over repeated
  indices j, k ∈ {1, 2, 3}. Uses of n = 3 below: the count "multiplicity 2" in Theorem 1b, the
  area 24R² in the Corollary, and the cross product (∇×E)×E in the remark after the proof of
  Theorem 1 (in ℝⁿ read it as the vector with components E_j(∂_j E_i − ∂_i E_j)). Theorem 1b item 1
  needs n ≥ 2, so that a unit n ⊥ e exists. Theorem 1 holds verbatim in ℝⁿ, n ≥ 1.
- **L.** L : [0, ∞) → ℝ of class C² (one-sided derivatives at 0). Equivalently, for the
  formalizer, L : ℝ → ℝ with `ContDiff ℝ 2 L`: a C² function on [0, ∞) extends to a C² function on
  ℝ (put L(s) := L(0) + L′(0)s + ½L″(0)s² for s < 0), and only values on [0, ∞) are ever used.
- **Field.** Ω ⊂ ℝ³ open, Φ ∈ C²(Ω), E := −∇Φ (so E ∈ C¹(Ω, ℝ³)).
- I := ½|E|² (a C¹ function, I ≥ 0).
- **Charge density** ρ := ∇·(L′(I) E) = ∂_j (L′(I) E_j). This *defines* ρ (Gauss's law with
  D := L′(I) E); no source equation is assumed.
- **Stress tensor** T_ij := L′(I) E_i E_j − δ_ij L(I).
- **Maxwell** is L(I) = ε₀ I, so D = ε₀E, ρ = ε₀ ∇·E, and T_ij = ε₀(E_iE_j − ½δ_ij|E|²).

Sign convention: T here is the *momentum flux into* V counted with the outward normal, so that
force on the charges in V = ∮ T n dS. Tong's σ (below) is −T; Wikipedia's σ is +T (electrostatic
case).

Why D = L′(I)E: for a Lagrangian L(S, P) with S = ½(E² − B²), P = E·B (Sorokin, quoted below), in
electrostatics B = 0 so S = I and D = ∂L/∂E = L_S(I, 0) E. Our L is L(·, 0).

### Theorem 1 (momentum budget)

Assume the Setting.

1. **Pointwise.** For every x ∈ Ω and i: Σ_j ∂_j T_ij(x) = ρ(x) E_i(x).
2. **Boxes.** Let a, b ∈ ℝ³ with a_k ≤ b_k for all k, and V := [a₁, b₁] × [a₂, b₂] × [a₃, b₃]
   with V ⊂ Ω (V is closed, so "closure in Ω" is V ⊂ Ω). For each k let
   F_k := Π_{l≠k} [a_l, b_l] ⊂ ℝ² (coordinates in increasing order of l), and for y ∈ F_k let
   y↑ ∈ ℝ³ (resp. y↓) be y with the k-th coordinate b_k (resp. a_k) inserted. Then for every i:

   ∫_V ρ(x) E_i(x) dx = Σ_k ( ∫_{F_k} T_ik(y↑) dy − ∫_{F_k} T_ik(y↓) dy ),

   with Lebesgue measure on ℝ³ and on ℝ². The right side is ∮_{∂V} T_ij n_j dS with n the outward
   unit normal (n = +e_k on the face x_k = b_k, −e_k on x_k = a_k; edges have zero area).

**Proof of 1** [standard: Tong §5.6.1 for Maxwell] + [own argument, unreviewed, elementary, for
general L]. All functions are C¹ on Ω: E is C¹ because Φ ∈ C²; I = ½Σ E_k² is C¹; L′ is C¹ on
ℝ (extension above), so L′∘I and L∘I are C¹ by the chain rule; products of C¹ functions are C¹.
Then, by the product and chain rules,

  ∂_j T_ij = ∂_j(L′(I) E_j) E_i + L′(I) E_j ∂_j E_i − L′(I) ∂_i I,  and  ∂_i I = E_j ∂_i E_j.

Since E_i = −∂_iΦ with Φ ∈ C², Schwarz's theorem gives ∂_j E_i = −∂_j∂_iΦ = −∂_i∂_jΦ = ∂_i E_j.
So the second and third terms are both L′(I) E_j ∂_i E_j and cancel, leaving
∂_j T_ij = ∂_j(L′(I) E_j) E_i = ρ E_i. ∎

Hypotheses actually used: L′ differentiable with L′∘I differentiable (L ∈ C² gives it), Φ twice
differentiable with symmetric second derivative (Φ ∈ C² gives it). The curl-free condition is
essential: without it the leftover is L′(I) E_j(∂_j E_i − ∂_i E_j) = L′(I) ((∇×E)×E)_i.

**Proof of 2** [own argument, unreviewed, elementary]. Fix i and apply the divergence theorem on
the box V to the vector field x ↦ (T_i1(x), T_i2(x), T_i3(x)). Its hypotheses: it is continuous on
V (T is C¹ on Ω ⊃ V); it is differentiable at every point of the interior of V (Ω is open, so
every point of V is a point where T is differentiable); its divergence Σ_j ∂_j T_ij = ρE_i (part 1)
is continuous on the compact set V, hence integrable on V. The divergence theorem on a box then
gives exactly the face formula. If a_k = b_k for some k, both sides are 0 (Mathlib handles this
case). ∎

### Theorem 1b (stress ceiling)

Assume only: L : [0, ∞) → ℝ differentiable, e ∈ ℝ³, I := ½|e|², and
T := L′(I) e⊗e − L(I) Id (a symmetric 3 × 3 matrix). Put

  c_L(I) := max( |2I L′(I) − L(I)|, |L(I)| ).

1. **Exact maximum.** sup_{|n|=1} |T n| = c_L(I), and the sup is attained: at n = e/|e| if
   |2IL′(I) − L(I)| ≥ |L(I)|, at any unit n ⊥ e otherwise (for e = 0 every unit n gives
   |Tn| = |L(0)| = c_L(0)). More precisely, for e ≠ 0, a unit vector n, and c := n·e/|e|:

   |T n|² = (2I L′(I) − L(I))² c² + L(I)² (1 − c²).

   So c_L(I) is the sharp constant: no smaller number bounds |Tn| over all unit n.
2. **Maxwell.** For L(I) = ε₀ I: 2IL′ − L = ε₀ I and L = ε₀ I, so |T n| = ε₀ I = ½ ε₀ |e|² for
   **every** unit n (not only the maximum). For general L, |Tn| is independent of n iff
   (2IL′ − L)² = L², i.e. I L′(I) = L(I) or I L′(I) = 0. For L ∈ C¹ this holds at every I > 0
   iff L is constant or L = κI (see the Remark below).
3. **Force bound.** Here assume in addition L ∈ C¹ (the Setting's C² suffices). Let S be a compact
   piecewise-flat surface (e.g. ∂V for a box V as in Theorem 1) of total area A, with unit normal
   n, which exists except on edges (a set of area zero) and is constant on each flat piece, and
   let E be continuous on S. Then c_L∘I is continuous on the compact S, so bounded, and Tn is
   continuous on each flat piece, so integrable, and

   | ∫_S T(x) n(x) dS | ≤ ∫_S |T(x) n(x)| dS ≤ A · sup_{x∈S} c_L(I(x)).

   For Maxwell: ≤ ½ ε₀ A sup_S |E|². With Theorem 1 part 2 (S = ∂V, A = 2Σ_{k<l}(b_k−a_k)(b_l−a_l)):
   |∫_V ρ E dx| ≤ A · sup_{∂V} c_L(I). The pointwise constant is sharp (item 1); the integrated bound
   need not be attained (the flux can cancel across S).

Labels: item 1 [own argument, unreviewed, elementary: eigenvalues of a symmetric rank-one
perturbation of a multiple of Id]; the Maxwell value in item 2 [own argument, unreviewed,
elementary] (the textbook statement "the Maxwell stress has eigenvalues ±½ε₀|E|²" was not quoted
from any source fetched, see Literature); item 3 [own argument, unreviewed, elementary]. Note:
|∫ f| ≤ ∫ |f| here is for a vector-valued (ℝ³) Bochner integral with the Euclidean norm.

**Proof of 1.** If e = 0, T = −L(0) Id and |Tn| = |L(0)|. Otherwise let u := e/|e|, write
n = c u + w with w ⊥ u, so |w|² = 1 − c². Since e⊗e n = |e|² c u and |e|² = 2I,
T n = (2I L′(I) − L(I)) c u − L(I) w, and by orthogonality
|Tn|² = (2IL′ − L)² c² + L² (1 − c²). This is a convex combination (weights c², 1 − c² ∈ [0, 1])
of (2IL′ − L)² and L², so it is ≤ c_L(I)², with equality at c = ±1 (n = ±u) for the first value and
at c = 0 (n ⊥ u, which exists in ℝ³) for the second. ∎ In matrix terms: T has eigenvalue
2IL′(I) − L(I) on span(e) and −L(I) on e^⊥ (multiplicity 2), and for a symmetric matrix the
operator norm is the largest |eigenvalue|.

**Proof of 3.** The integrals exist by the continuity noted in the statement (this is where
L ∈ C¹ is used: for L merely differentiable, x ↦ L′(I(x)) need not be bounded or measurable). The
first inequality is the norm bound for integrals; the second is item 1 at each point off the edges
plus ∫_S 1 dS = A. ∎

**Remark (when the ceiling is direction-free)** [own argument, unreviewed, elementary] (EM4′).
Item 2's condition: (2IL′ − L)² = L² ⟺ 4IL′(IL′ − L) = 0 ⟺ IL′(I) = 0 or IL′(I) = L(I).

*Claim.* Let L ∈ C¹([0, ∞)). Then |Tn| is independent of the unit n for every e (equivalently,
the condition holds at every I > 0) iff L is constant or L = κI for some κ ∈ ℝ.

*Proof.* If L ≡ c then L′ ≡ 0; if L = κI then IL′ = L. Conversely, let U := {I > 0 : L′(I) ≠ 0},
open in (0, ∞) since L′ is continuous. On U the condition forces IL′ = L, i.e. (L/I)′ =
(IL′ − L)/I² = 0, so on each component J = (α, β) of U, L = κ_J I with κ_J = L′ ≠ 0 constant on J.
If α > 0 then α ∉ U, so L′(α) = 0, but L′ = κ_J ≠ 0 on J and L′ is continuous at α: a
contradiction. So α = 0, and likewise β = ∞. Hence U = ∅ (L′ ≡ 0 on (0, ∞), so L is constant on
[0, ∞) by continuity) or U = (0, ∞) (L = κI on (0, ∞), hence on [0, ∞) by continuity). ∎

So among C¹ Lagrangians exactly the constant and the linear ones (Maxwell-type, any κ; κ = 0 is
both) have a stress whose magnitude is the same in every direction at every field strength. A
constant L ≡ c gives T = −c Id, |Tn| = |c|, which is physically trivial (ρ = 0) but is not
excluded. For every other C¹ L the ceiling is the maximum c_L(I), attained along E or across it.

### Corollary (no static self-force)

Assume the Setting with Ω = ℝ³, and:

- (C1) ρ has compact support: ρ = 0 outside [−R₀, R₀]³ for some R₀ > 0;
- (C2) L(0) = 0 (removable; see Remark);
- (C3) L is differentiable on [0, δ] with |L′| ≤ K there, for some δ > 0, K ≥ 0. (Used only
  through this; it follows from L′ continuous at 0, hence from L ∈ C¹, hence from L ∈ C².)
- (C4) |E(x)| = o(|x|⁻¹) as |x| → ∞: for every ε > 0 there is r such that |x| ≥ r ⟹ |x||E(x)| ≤ ε.

Then for every such Φ and each i: ∫_{ℝ³} ρ(x) E_i(x) dx = 0 (the integrand is continuous with
compact support, so the integral exists and equals ∫_{[−R₀,R₀]³} ρE_i).

This is a statement **for every Φ satisfying the hypotheses**; it asserts nothing about the
existence of such Φ for a given L or ρ.

**Proof** [own argument, unreviewed, elementary]. For R ≥ R₀ let Q_R := [−R, R]³. By (C1),
∫_{Q_R} ρE_i = ∫_{ℝ³} ρE_i =: P_i, independent of R. By Theorem 1 part 2, P_i = ∮_{∂Q_R} (T n)_i dS,
so by Theorem 1b item 3 (area of ∂Q_R = 6(2R)² = 24R²), |P| ≤ 24R² · sup_{∂Q_R} c_L(I). Let
0 < ε ≤ √(2δ) and take R ≥ max(R₀, r(ε), 1). Points of ∂Q_R have |x| ≥ R, so
|E| ≤ ε/|x| ≤ ε/R and I ≤ ε²/(2R²) ≤ ε²/2 ≤ δ. On [0, δ], by (C2) and the mean value theorem with (C3),
|L(I)| = |L(I) − L(0)| ≤ K I, and |2IL′(I)| ≤ 2KI, so c_L(I) ≤ |2IL′| + |L| ≤ 3KI ≤ 3Kε²/(2R²).
Hence |P| ≤ 24R² · 3Kε²/(2R²) = 36Kε². As ε > 0 is arbitrary, P = 0. ∎

Hypotheses used: Theorem 1's (L ∈ C², Φ ∈ C²(ℝ³)), (C1)–(C4). Decay O(|x|⁻¹) would not suffice for
this argument (it only bounds P). Maxwell with total charge Q ≠ 0 satisfies (C4) when E ~ Q/(4πε₀|x|²).

**Remark (L(0) = 0 is not needed)** [own argument, unreviewed]. Write T = T⁰ − L(0) Id with
T⁰_ij := L′(I)E_iE_j − δ_ij (L(I) − L(0)). Over the closed surface ∂Q_R, ∮ n_i dS = 0 (opposite faces
cancel), so the −L(0) Id part contributes 0, and the proof above applies to T⁰ with
|L(I) − L(0)| ≤ KI. The Lean statement may keep (C2) to match the issue, or drop it.

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| EM1 Theorem 1.1, Maxwell (L = ε₀I) | [standard: Tong, *Electromagnetism*, §5.6.1, eqs (5.47)–(5.48)] (static, J = 0, sign as reconstructed below) | Statement |
| EM1′ Theorem 1.1, general L ∈ C² | [own argument, unreviewed, elementary]; expected to be standard (stress tensor of L(S, P) electrodynamics), but no fetched source writes T_ij or its divergence for general L | Statement |
| EM2 Theorem 1.2 on boxes | [own argument, unreviewed, elementary] from EM1′ and the divergence theorem on a box (Mathlib `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable'`, not yet applied in Lean) | Statement |
| EM3 Theorem 1b.1, sup_n \|Tn\| = max(\|2IL′(I) − L(I)\|, \|L(I)\|), attained | [own argument, unreviewed, elementary] | Statement |
| EM4 Theorem 1b.2, Maxwell \|Tn\| = ½ε₀\|E\|² for every unit n | [own argument, unreviewed, elementary] (special case of EM3) | Statement |
| EM4′ Remark after Theorem 1b: for L ∈ C¹, \|Tn\| independent of n at every I > 0 ⟺ L constant or L = κI | [own argument, unreviewed, elementary] | Statement |
| EM5 Theorem 1b.3, force bound A · sup c_L(I), for L ∈ C¹, E continuous on S | [own argument, unreviewed, elementary] | Statement |
| EM6 Corollary, ∫ρE = 0 under (C1)–(C4) | [own argument, unreviewed, elementary] | Statement |
| EM7 Remark, L(0) = 0 removable | [own argument, unreviewed, elementary] | Statement |
| Novelty | standard result; a Lean proof was not found in the works searched (2026-12-03) | Search scope |

## Literature

All quotes below were read by fetch subagents on 2026-12-03 (or, for Tong, extracted by us from the
fetched PDF). Equations in the quotes are transcriptions of flattened text.

### Maxwell stress tensor and the force identity

- **D. Tong, *Electromagnetism*, University of Cambridge lecture notes, §5.6.1 "Energy and
  Momentum Conservation", pp. 128–129, eqs (5.46)–(5.48).** Chapter PDF
  https://davidtong.org/pdfs/teaching/electromagnetism/electro4.pdf (chapter "5. Electromagnetism
  and Relativity"; linked from https://davidtong.org/teaching/electromagnetism/). Text extracted
  from the fetched PDF with `pdftotext`. The font encoding lost minus signs and the Greek letters
  σ, ρ, ε, so the symbols below are reconstructed; the prose is verbatim.
  - Verbatim: "Momentum is also conserved, and that means that there must be a second continuity
    equation involving the time derivative of P."
  - (5.47), reconstructed: ∂P_i/∂t + ∂_j σ_ij = −(ρE + J × B)_i.
  - Verbatim: "where σij is the collection of terms in the previous square bracket"
  - (5.48), reconstructed: σ_ij = ε₀(½δ_ij E² − E_iE_j) + (1/μ₀)(½δ_ij B² − B_iB_j).
  - Verbatim: "This is known as the Maxwell stress tensor. Note that it is symmetric."
  - Verbatim: "But we recognise the right-hand of (5.47) as the force density on charges and
    currents. If the currents are mobile electrons, then this force will increase their momentum
    and so we expect a corresponding decrease of the momentum in the electromagnetic field."
  - Sign check: that sentence fixes the minus sign in (5.47). In statics (∂_t P = 0, J = 0, B = 0)
    it reads ∂_j(−σ_ij) = ρE_i with −σ_ij = ε₀(E_iE_j − ½δ_ij E²) = our T_ij. This is EM1 for
    Maxwell. Hypotheses: vacuum Maxwell equations, SI units; the derivation uses ∇·E = ρ/ε₀ and
    (in statics) ∇ × E = 0, the same two facts our proof uses.
  - Tong gives the local law only; the integrated box statement is our EM2.
- **Wikipedia, "Maxwell stress tensor"** (revision oldid 1376525281, 24 Sep 2026), corroboration
  only, not a textbook. Verbatim: "In this case the magnetic field vanishes, i.e. B=0, and we obtain
  the electrostatic Maxwell stress tensor." followed by "σ=ε0E⊗E−12ε0(E⋅E)I" [i.e.
  ε₀E⊗E − ½ε₀(E·E)I, our T for Maxwell]; and "∇⋅σ=f+ε0μ0∂S/∂t" with "f=ρE+J×B"; "The derivation
  follows Griffiths [2] and applies in the case of a vacuum." It gives no integral (surface) form and
  no section numbers for Griffiths or Jackson.
- **Not accessed:** Griffiths, *Introduction to Electrodynamics*, §8.2; Jackson, *Classical
  Electrodynamics*, §6.7; Landau–Lifshitz Vols 2 and 8 (no open copy tried); Feynman Lectures
  Vol. II ch. 27 (feynmanlectures.caltech.edu returned 403). These are the usual textbook
  references for EM1–EM2 (Maxwell) but nothing is quoted from them here.

### Nonlinear electrodynamics, general L

- **D. P. Sorokin, "Introductory Notes on Non-linear Electrodynamics and its Applications",
  arXiv:2112.12118 (v3, 28 Jul 2022), Fortschr. Phys. (DOI 10.1002/prop.202200092)**, read on
  ar5iv. Natural units, ε₀ = 1 (footnote 1).
  - §3.2, verbatim: "The most general Lorentz-invariant action for non-linear electrodynamics in
    D=4, which usually does not include derivatives of F_{mu nu} to avoid ghosts, is a functional of
    two independent Lorentz invariants, a scalar and a pseudo-scalar quadratic in F_{mu nu}"
  - (3.4): S = −¼F_{μν}F^{μν} = ½(E² − B²), P = −¼F_{μν}F̃^{μν} = E·B; (3.5) "So the generic NED
    action is I_NED = ∫d⁴x L(S,P)."
  - §3.2, verbatim: "Usually, one assumes that L(S,P) is an analytic function at S=P=0 and that in
    the limit of weak electromagnetic fields the action reduces to that of the Maxwell theory."
  - Below (4.2), verbatim: "where D = ∂L/∂E is the electric displacement vector field playing the
    role of the canonical momentum conjugate to the three-vector gauge potential A."
  - (6.2) with sources: ∇_μ(−2∂L/∂F_{μν}) = j_e^ν.
  - Born–Infeld (4.1): L_BI = T − √(T² + (T/2)F_{μν}F^{μν} − (1/16)(F_{μν}F̃^{μν})²), "where T is the
    coupling parameter of the dimension of energy density". Euler–Heisenberg weak-field form (3.2):
    ½(E² − B²) + (2ħ³α²/(45 μ₀² m_e⁴ c⁵))((E² − B²)² + 7(E·B)²) + … (unit factors as printed are
    inconsistent between the two lines of (3.2); noted by the fetch agent).
  - **Does not contain** a general energy-momentum tensor or stress T_ij for L(S, P), nor its
    conservation law; the only explicit T^{μν} is ModMax's (5.3), which uses conformal invariance.
  - Use here: justifies the setting (L depends on I = S at B = 0, D = L′(I)E, ρ = ∇·D) and the
    examples. Born–Infeld (electrostatic): L(I) = T(1 − √(1 − 2I/T)); Euler–Heisenberg:
    L(I) = I + c I² + … (Sorokin's units).
- **E. Ayón-Beato, A. García, Phys. Rev. Lett. 80 (1998) 5056, arXiv:gr-qc/9911046**, read on ar5iv:
  action (5) "where R is scalar curvature, and L is a function of F ≡ (1/4)F_{μν}F^{μν}"; Einstein
  equations in the P-framework (9) G_μ^ν = 2(H_P P_{μλ}P^{νλ} − δ_μ^ν(2PH_P − H)). No explicit T_{μν}
  for L(F), no conservation law with sources. Not used.
- **G. W. Gibbons, D. A. Rasheed, Nucl. Phys. B 454 (1995) 185, arXiv:hep-th/9506035**, read on ar5iv
  (first half verbatim): (2.8) √(−g) T_{μν} = −2 ∂/∂g^{μν}(√(−g) L), "where the partial derivative
  with respect to g_{μν} is taken with F_{μν} held fixed." No explicit components or conservation
  law. Not used beyond noting that T is the Hilbert stress tensor of L.
- **M. K.-H. Kiessling, "Electromagnetic field theory without divergence problems 1. The Born
  legacy", J. Stat. Phys. 116 (2004) 1057, arXiv:math-ph/0306076**, read on ar5iv (mostly
  verbatim). Electrostatic Born–Infeld field equations (97)–(103), e.g. (99) **E** = **D**/√(1 + β⁴|**D**|²)
  and (98) ∇·**D** = 4π Σ z_k δ_{s_k}; field momentum only as the integral (78)
  P_field = (α/4π)∫ **D** × **B** d³s. No stress tensor or local momentum balance. Not used.
- **Not accessed:** Born–Infeld, Proc. Roy. Soc. A 144 (1934) 425 (royalsocietypublishing.org
  returned 403); Plebański, *Lectures on Non-linear Electrodynamics* (1970) (not tried).
- **Verdict on sources for general L.** The general-L identity EM1′ is the standard Noether/Hilbert
  stress-tensor computation specialised to electrostatics, but none of the sources fetched writes
  it. It is therefore labelled [own argument, unreviewed]; the proof above is four lines and
  self-contained. A later unit may replace the label by [standard: …] if a source with the explicit
  T_ij is read (Plebański 1970 and Born–Infeld 1934 §§ on the energy-impulse tensor are the
  candidates).

### Search for existing Lean formalizations (2026-12-03)

- **Mathlib** (local copy under `halfline_lt/.lake/packages/mathlib`, commit 31ce06ea of
  19 Nov 2026, toolchain `leanprover/lean4:v4.37.0-rc1`; and mathlib4 master read on GitHub the same
  day). `Mathlib/MeasureTheory/Integral/DivergenceTheorem.lean` has the divergence theorem **on
  boxes only** (plus intervals and rectangles in ℝ × ℝ). The name in the issue brief,
  `integral_divergence_of_hasFDerivWithinAt_off_countable`, exists only as a **private** auxiliary
  lemma (`..._aux₁`); the public statements are:
  In both theorems below `a b : Fin (n + 1) → ℝ` are explicit arguments (from `variable (a b …)`
  at line 246 of the file), coming first: the full form is `… (a b) (hle : a ≤ b) …`.
  - `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable (hle : a ≤ b)
    (f : ℝⁿ⁺¹ → Eⁿ⁺¹) (f' : ℝⁿ⁺¹ → ℝⁿ⁺¹ →L[ℝ] Eⁿ⁺¹) (s : Set ℝⁿ⁺¹) (hs : s.Countable)
    (Hc : ContinuousOn f (Icc a b))
    (Hd : ∀ x ∈ (Set.pi univ fun i => Ioo (a i) (b i)) \ s, HasFDerivAt f (f' x) x)
    (Hi : IntegrableOn (fun x => ∑ i, f' x (e i) i) (Icc a b)) :
    (∫ x in Icc a b, ∑ i, f' x (e i) i) = ∑ i : Fin (n + 1),
      ((∫ x in face i, f (frontFace i x) i) - ∫ x in face i, f (backFace i x) i)`,
    where `ℝⁿ⁺¹ = Fin (n + 1) → ℝ`, `e i = Pi.single i 1`, `face i = Icc (a ∘ Fin.succAbove i)
    (b ∘ Fin.succAbove i)`, `frontFace i = Fin.insertNth i (b i)`, `backFace i = Fin.insertNth i (a i)`.
  - `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable'`: the same for a family
    `f : Fin (n + 1) → ℝⁿ⁺¹ → E`, `f' : Fin (n + 1) → ℝⁿ⁺¹ → ℝⁿ⁺¹ →L[ℝ] E`, hypotheses
    `Hc : ∀ i, ContinuousOn (f i) (Icc a b)`, `Hd : ∀ x ∈ (pi univ fun i => Ioo (a i) (b i)) \ s, ∀ i,
    HasFDerivAt (f i) (f' i x) x`, `Hi : IntegrableOn (fun x => ∑ i, f' i x (e i)) (Icc a b)`,
    conclusion `(∫ x in Icc a b, ∑ i, f' i x (e i)) = ∑ i, ((∫ x in face i, f i (frontFace i x)) -
    ∫ x in face i, f i (backFace i x))`.
  - `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable_of_equiv`: transports to a space
    `F` with `eL : F ≃L[ℝ] ℝⁿ⁺¹` that is order- and measure-preserving.
  - Nothing for balls, spheres, general C¹ domains or surface measure; the file's TODO is
    "Add a version that assumes existence and integrability of partial derivatives."
  - No Maxwell or stress tensor in Mathlib.
- **Physlib** (formerly PhysLean / HepLean; github.com/HEPLean/PhysLean now redirects to
  leanprover-community/physlib), master on 2026-12-03:
  - `Physlib/Electromagnetism/ThreeDimension/MaxwellEquations.lean`: pointwise Maxwell equations
    (`gaussLawElectric`, `gaussLawMagnetic`, `ampereLaw`, `faradayLaw`), stated from an extremum
    condition; module doc: "Integral formulations, boundary conditions, and constitutive laws for
    material media are outside the current scope of this module."
  - `Physlib/Electromagnetism/Dynamics/Hamiltonian.lean`: canonical momentum and Hamiltonian, not a
    stress tensor.
  - `PhyslibAlpha/Electromagnetism/BoxChargeConservation.lean` (2026): `Space.integral_div_box`,
    verbatim `lemma integral_div_box {n : ℕ} (f : Space (n + 1) → EuclideanSpace ℝ (Fin (n + 1)))
    (hf : ContDiff ℝ 1 f) (a b : Fin (n + 1) → ℝ) (hle : a ≤ b) : ∫ x in Icc a b, (∇ ⬝ f) <x> = ∑ i,
    ((∫ y in Icc (a ∘ i.succAbove) (b ∘ i.succAbove), f <i.insertNth (b i) y> i) - ∫ y in Icc (a ∘
    i.succAbove) (b ∘ i.succAbove), f <i.insertNth (a i) y> i)`, used for charge conservation in a
    box. Box-only, charge only; no momentum or stress.
  - `Physlib/FluidDynamics/...`: a Cauchy stress tensor (`StressTensor`, `newtonianStressTensor`)
    for fluids; not electromagnetic.
  - `gh search code "stress tensor" --repo leanprover-community/physlib`: only the fluid files.
- **GitHub, general** (`gh search code "Maxwell stress" --language lean`, `"stressTensor"
  --language lean`; `gh search repos "Maxwell stress tensor lean"`, `"Born-Infeld lean"`):
  danielsimonjr/Universal-Physics-Tensor `lean/MagneticPressure.lean`, whose own docstring says
  "It is not the Maxwell stress tensor" (magnetic pressure, quasistatic); qatlib
  `SuperfoilLift19/.../StressImpulse.lean` (a quantum-pressure stress tensor from a fluid paper);
  lean-yang-mills `stressTensor : Prop` (a placeholder). None states div T = ρE or a surface-force
  identity.
- **arXiv API** (2026-12-03): `"Lean" AND "stress tensor"`: 0 results; `Lean AND "Born-Infeld"`: one
  unrelated 2006 thesis; `PhysLean OR Physlib`: 8 papers (HepLean, Wick's theorem, 2HDM, SU(5),
  Lean4Physics, PhysProver, LeanExplore, Lean Atlas), abstracts only, none on stress tensors.
- **Not accessed:** general web search (Google returned an empty page, DuckDuckGo a bot challenge);
  Lean Zulip; physlib.io docs site; Physlib files not opened (`Charge/`, `Dynamics/Basic.lean`,
  `Lagrangian.lean`, `KineticTerm.lean`, `FieldStrength.lean`, `PointParticle/`), though code search
  for "stress tensor" in the repo found none of them. AI-result announcements and trackers
  (`/literature` Required sources) were not searched: they concern open problems, and this problem
  is a classical result with no claim of novelty. formal-conjectures: not applicable (no conjecture).
- **Verdict:** standard result; a Lean proof of EM1–EM7 (or of the Maxwell special case of div T =
  ρE or the box force identity) was not found in: Mathlib, Physlib, GitHub code/repo search and the
  arXiv queries above, 2026-12-03.

## Lean plan (for the `lean` sub-issue)

Work on `Fin 3 → ℝ` (or `Fin (n + 1) → ℝ`) directly, so Mathlib's box theorem applies with no
transport; write |E|² as `∑ k, E x k ^ 2` (not the sup norm of `Fin 3 → ℝ`). Differentiability
notions do not depend on the norm, so this loses nothing. Alternatively reuse Physlib's
`Space.integral_div_box` (EuclideanSpace target, `ContDiff ℝ 1`), but that adds a dependency.

Suggested statements (names indicative):

1. `div_stress_eq` (EM1′): `L : ℝ → ℝ`, `hL : ContDiff ℝ 2 L`, `Ω : Set (Fin 3 → ℝ)`, `hΩ : IsOpen Ω`,
   `Φ : (Fin 3 → ℝ) → ℝ`, `hΦ : ContDiffOn ℝ 2 Φ Ω`; `E x i := -(fderiv ℝ Φ x (Pi.single i 1))`,
   `I x := (1/2) * ∑ k, E x k ^ 2`, `T x i j := deriv L (I x) * E x i * E x j - if i = j then L (I x)
   else 0`, `ρ x := ∑ j, fderiv ℝ (fun y => deriv L (I y) * E y j) x (Pi.single j 1)`. Conclusion:
   `∀ x ∈ Ω, ∀ i, ∑ j, fderiv ℝ (fun y => T y i j) x (Pi.single j 1) = ρ x * E x i`. Key Mathlib
   input: symmetry of second derivatives (`ContDiffAt.isSymmSndFDerivAt` or the current name), with
   `minSmoothness ℝ 2 ≤ 2`.
2. `box_momentum_budget` (EM2): add `a b : Fin 3 → ℝ`, `hab : a ≤ b`, `hV : Set.Icc a b ⊆ Ω`.
   Conclusion, for each `i`: `∫ x in Icc a b, ρ x * E x i = ∑ k : Fin 3, ((∫ y in Icc (a ∘ k.succAbove)
   (b ∘ k.succAbove), T (k.insertNth (b k) y) i k) - ∫ y in Icc (a ∘ k.succAbove) (b ∘ k.succAbove),
   T (k.insertNth (a k) y) i k)`. Proof: `integral_divergence_of_hasFDerivAt_off_countable'` with
   `n := 2`, `f := fun k x => T x i k`, `f' := fun k x => fderiv ℝ (fun y => T y i k) x`, `s := ∅`;
   `Hc` from continuity on Ω ⊇ Icc a b; `Hd` because every point of the open box is in Ω and Ω is
   open; `Hi` from continuity of the divergence (EM1′) on the compact `Icc a b`
   (`ContinuousOn.integrableOn_compact` / `isCompact_Icc`); then rewrite the integrand with EM1′.
   **Mismatches with the paper statement, all cosmetic:** (i) the space is `Fin 3 → ℝ`, not
   `EuclideanSpace ℝ (Fin 3)`; (ii) faces are parametrised by `Fin 2 → ℝ` via `Fin.insertNth`, with
   `volume` on `Fin 2 → ℝ` (the product Lebesgue measure, which is the surface measure on a flat
   face); (iii) the outward normals appear only as the sign of the two terms; (iv) Mathlib's sum is
   ∑_k ∫ (front − back) of the k-th component, i.e. ∮ T_ik n_k. The box divergence theorem therefore
   **fits** the statement; nothing is missing.
3. `stress_norm_eq` (EM3): for `e : Fin 3 → ℝ` (or `EuclideanSpace ℝ (Fin 3)`, where the Euclidean
   norm is built in) and unit `n`, `‖T n‖ ^ 2 = (2 * I * L' - L I) ^ 2 * c ^ 2 + L I ^ 2 * (1 - c ^ 2)`
   with `c = ⟪n, e⟫ / ‖e‖` (e ≠ 0); hence `‖T n‖ ≤ max |2IL′ − L| |L|` and attainment. Pure algebra,
   no analysis; L need only be a real number pair (L(I), L′(I)). Using `EuclideanSpace` here is
   easier than `Fin 3 → ℝ`, whose default norm is the sup norm.
4. Force bound (EM5) on the box faces: norm of the vector of face integrals ≤ total face area ×
   sup c_L, via `norm_integral_le_of_norm_le_const` per face; the area of face k is
   `∏_{l ≠ k} (b l − a l)` (`Real.volume_Icc_pi_toReal`).
5. Corollary (EM6): growing cubes `a = -R`, `b = R`; needs EM2, EM5 restricted to small I (via
   `|L(I) − L(0)| ≤ K I` from the mean value theorem on [0, δ]) and the estimate
   |P| ≤ 24R²·3K·ε²/(2R²). In reach: no limit theorem is needed, only "for every ε, |P| ≤ 36Kε²".
   (C4) as `∀ ε > 0, ∃ r, ∀ x, r ≤ ‖x‖ → ‖x‖ * ‖E x‖ ≤ ε` with a fixed norm; for `Fin 3 → ℝ` the sup
   norm makes "|x| ≥ R on ∂Q_R" exact, and the Euclidean |E| should be used for E.
   **Mismatch with the paper statement:** measuring x by the sup norm ‖x‖_∞ changes (C4), which
   uses the Euclidean |x|. The two versions are equivalent, since ‖x‖_∞ ≤ |x| ≤ √3‖x‖_∞ and the
   factor √3 is absorbed by "for every ε", but the Lean statement must say which norm it uses.

## Review

Reviewer-loop comment on PR #314 (commit 731ba1e7), answered 2026-12-03:

1. Remark dropped the branch IL′ = 0: constant L also gives a direction-free |Tn| (BLOCKER).
   **Fixed:** the Remark now states and proves "for L ∈ C¹: constant or L = κI", with the
   component argument; Theorem 1b item 2 points to it; new ledger row EM4′ (here and `LEDGER.md`).
2. Item 3 integrated Tn with L only differentiable (FIX). **Fixed:** item 3 now assumes L ∈ C¹,
   S compact piecewise flat, E continuous on S, normal defined off the edges (area zero); the
   proof says where C¹ is used. EM5 row updated.
3. "Nothing below uses n = 3" missed the cross product and n ≥ 2 in Theorem 1b item 1 (MINOR).
   **Fixed** in the Setting.
4. Lean plan's sup-norm (C4) not flagged as a mismatch (MINOR). **Fixed:** flagged, with the
   equivalence ‖x‖_∞ ≤ |x| ≤ √3‖x‖_∞.
5. Transcribed signatures omitted the explicit `a b` (MINOR). **Fixed:** noted before the list,
   checked against line 246 of the local Mathlib file.

## Log

- 2026-12-03: Unit 1 (notes and literature), branch `agent/ndesmo/electrostatic-momentum-notes`.
  Wrote the Significance fields (from #312), exact statements and proofs of Theorem 1 (parts 1, 2),
  Theorem 1b (sharp constant max(|2IL′ − L|, |L|), attained; Maxwell ½ε₀|E|² in every direction)
  and the Corollary with hypotheses (C1)–(C4) and the remark that L(0) = 0 is removable. Sources:
  Tong §5.6.1 (Maxwell, quoted from the PDF text, signs reconstructed), Sorokin (NED setting),
  Ayón-Beato–García, Gibbons–Rasheed, Kiessling (no general T_ij found). Lean search: Mathlib box
  divergence theorem fits; Physlib has a box divergence lemma for charge conservation but no stress
  tensor; nothing found on GitHub or arXiv. Not accessed: Griffiths, Jackson, Landau–Lifshitz,
  Feynman (403), Born–Infeld 1934 (403), general web search.
- 2026-12-03: unit 1 (notes and literature) opened as PR #314.
- 2026-12-03: answered the reviewer's five findings on PR #314 (see Review): Remark corrected to
  "constant or linear" with proof (EM4′), item 3 given C¹ and continuity hypotheses, n = 3 uses,
  sup-norm mismatch and `a b` arguments recorded.
