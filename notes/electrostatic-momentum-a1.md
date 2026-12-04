# NOTES: loophole map row A1, "Physics the same at every point (no explicit position dependence)"

Owner-proposed problem #312, row A1, sub-issue #315. Slug `electrostatic-momentum-a1`. Unit for
row A1 (notes), 2026-12-03. Base notes (notation T_ij, L, I, ρ; Theorem 1; the reference device):
PR #314, `notes/electrostatic-momentum.md` (not yet merged when this was written). Sibling row A2:
PR #323, `notes/electrostatic-momentum-a2.md`.

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical: …],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

**Nothing here is new physics.** That a Lagrangian with explicit position dependence exchanges
momentum with whatever sets that dependence, and that a position-dependent "constant" pushes on a
body whose mass-energy depends on it, are classical (Noether; Dicke, as reported by Uzan, quoted
below). What this file adds is the exact identity with every hypothesis visible, the converse in
the base setting, and the transfer of one quoted experimental bound to a thrust ceiling for the
reference device. Novelty is at most: *classical result; a Lean proof of the identity with the
explicit term was not found in the works searched* (Search scope, below). A Lean proof of the
translation-invariant direction for general first-order Lagrangians exists (PDEAtlas, unrefereed;
see Literature).

## Statement

### Significance (row A1 of #312)

Base Theorem 1 of #312 says the force on the charges in a box equals the stress flux through its
surface. Its proof uses, silently, that the Lagrangian L(I) depends on position only through the
field. Row A1 drops this: the "physics" (here the function L) may change from point to point,
because of a background that is prescribed, not dynamical. The extra term in the budget is exactly
∫ ∂L/∂x_i (Theorem A1.1), and it vanishes for every field configuration iff L has no explicit
x_i dependence (Theorem A1.3). Physically, this is momentum exchanged with the background. For an
isolated device, the background must be one that experiment has not seen: a spatial gradient of a
"constant" of nature. Equivalence-principle torsion balances bound exactly such gradients
(Proposition A1.6, Bounds), and for the reference device and a gradient of α, under assumptions
(Δf) and (S) (Thrust ceiling), the thrust they allow is ≤ 1.8 × 10⁻¹¹ N even under the most generous
assumption on the device's internal energy, about 6 × 10⁷ times below the 1 mN threshold. **Row A1 is closed as a loophole for ≥ 1 mN within the model class stated in
"Verdict"; for backgrounds outside it, no bound was found in the works searched.**

### Setting (base setting of #312 with explicit position dependence)

- Coordinates, summation and notation as in the base notes: ℝ³, Euclidean dot product, sum over
  repeated j, k ∈ {1, 2, 3}; δ_ij the Kronecker delta.
- **Ω ⊂ ℝ³ open. L : [0, ∞) × Ω → ℝ**, (s, x) ↦ L(s, x). Write L_s := ∂L/∂s and
  L_{x_i} := ∂L/∂x_i, the **explicit** partial derivative: the derivative of L in its second
  argument, with s held fixed. Hypothesis (L): L is the restriction of a C² function on an open
  set U ⊂ ℝ × ℝ³ containing [0, ∞) × Ω (for example, L extends to C²(ℝ × Ω)); only values with
  s ≥ 0 are used. This is taken as a hypothesis: with explicit x-dependence, a C² function on
  [0, ∞) × Ω need not extend this way by a Taylor polynomial in s, since the term ½L_ss(0, x)s² need
  not be C² in x. What the proofs actually use: L ∈ C¹ and L_s ∈ C¹ jointly in (s, x) near
  [0, ∞) × Ω.
- **Field.** Φ ∈ C²(Ω), E := −∇Φ ∈ C¹(Ω, ℝ³), I(x) := ½|E(x)|².
- **Explicit-derivative notation along the field.** For a function g(s, x), write
  g|(x) := g(I(x), x). So L|(x) = L(I(x), x), L_s|(x) = L_s(I(x), x), and
  L_{x_i}|(x) = (∂L/∂x_i)(I(x), x) is the explicit derivative **evaluated at** (I(x), x). It is
  not the total derivative ∂_i[L(I(x), x)], which also contains L_s| ∂_i I.
- **Charge density** ρ := ∂_j(L_s| E_j) (Gauss's law with D := L_s(I, x) E; this defines ρ).
- **Stress tensor** T_ij := L_s| E_i E_j − δ_ij L|.
- Base setting = the case L(s, x) = L(s) (no explicit x), where everything reduces verbatim to the
  base notes.
- **Example (background medium).** L(s, x) = ε(x) s with ε ∈ C²(Ω), ε > 0: a linear dielectric
  with prescribed permittivity, D = εE, T_ij = ε(E_iE_j − ½δ_ij|E|²), L_{x_i}| = ½|E|² ∂_iε.
  More generally L(s, x) = L̃(s, λ(x)) with λ(x) ∈ ℝ^K a list of position-dependent "constants"
  (a coupling, a mass ratio, a permittivity), L_{x_i}| = Σ_k (∂L̃/∂λ_k)| ∂_iλ_k.
- **Background vs. dynamical field (row A1 vs. row A6).** In row A1 the function L(·, x), or λ(x),
  is **prescribed**: it is not varied, has no field equation and no stress tensor of its own, and it
  is not sourced by the device or the Earth. A new field with its own dynamics that couples the
  device to the Earth is row A6. The bounds used below are for a gradient **fixed in space**,
  which is the A1 case; bounds on forces toward the Earth belong to A6.

### Theorem A1.1 (momentum budget with explicit position dependence)

Assume the Setting.

1. **Pointwise.** For every x ∈ Ω and i ∈ {1, 2, 3}:

   ∂_j T_ij(x) = ρ(x) E_i(x) − L_{x_i}(I(x), x).

2. **Boxes.** For every closed box V = Π_k [a_k, b_k] ⊂ Ω (notation of base Theorem 1.2) and every i:

   ∫_V ρ E_i dx = Σ_k ( ∫_{F_k} T_ik(y↑) dy − ∫_{F_k} T_ik(y↓) dy ) + ∫_V L_{x_i}(I(x), x) dx,

   i.e. (force on the charges in V) = (stress flux ∮_{∂V} T n dS) + ∫_V ∂L/∂x_i|explicit. Read as a
   momentum budget for the region V: the charges receive the flux through ∂V **plus** ∫_V L_{x_i}
   from the background. Equivalently, the flux balance ∮ T n = ∫ ρE_i − ∫ L_{x_i} gains the term
   −∫_V ∂L/∂x_i expected in #312.

**Proof of 1** [own argument, unreviewed, elementary; the base EM1′ computation plus the chain
rule]. Put ℓ(x) := L_s(I(x), x). The map x ↦ (I(x), x) is C¹ (E ∈ C¹), and L_s, L are C¹ jointly,
so ℓ and L| are C¹ by the chain rule, and T_ij ∈ C¹(Ω). Product rule:

  ∂_j(ℓ E_i E_j) = ∂_j(ℓ E_j) E_i + ℓ E_j ∂_j E_i = ρ E_i + ℓ E_j ∂_j E_i.

Chain rule for L| = L ∘ (I, id): ∂_i[L(I(x), x)] = L_s(I(x), x) ∂_i I + L_{x_i}(I(x), x)
= ℓ E_j ∂_i E_j + L_{x_i}|. Since Φ ∈ C², ∂_j E_i = ∂_i E_j (Schwarz). Hence

  ∂_j T_ij = ρE_i + ℓ E_j ∂_j E_i − ℓ E_j ∂_i E_j − L_{x_i}| = ρE_i − L_{x_i}|. ∎

**Proof of 2** [own argument, unreviewed, elementary]. Divergence theorem on the box V for the C¹
vector field x ↦ (T_i1, T_i2, T_i3), exactly as in the base proof of Theorem 1.2; its divergence
ρE_i − L_{x_i}| is continuous on the compact V, hence integrable. Move ∫_V L_{x_i}| to the other
side. ∎

**Hypotheses actually used.** L and L_s differentiable along (I(x), x) with continuous results
(joint C¹; L ∈ C² gives it); Φ ∈ C² (curl-free E with symmetric derivative). The explicit derivative
is the partial in x at fixed s = I(x); at no point is L_{x_i} evaluated anywhere except at
(I(x), x).

### Corollary A1.2 (whole space: the net force on the charges is what the background gives)

Assume the Setting with Ω = ℝ³, and:

- (C1) ρ = 0 outside [−R₀, R₀]³ for some R₀ > 0;
- (C2′) L(0, x) = 0 for all x (removable, see Remark);
- (C3′) there are δ > 0, K ≥ 0 with |L_s(s, x)| ≤ K for all s ∈ [0, δ] and all x ∈ ℝ³ (uniform in x);
- (C4) |x| |E(x)| → 0 as |x| → ∞;
- (C5) x ↦ L_{x_i}(I(x), x) is Lebesgue integrable on ℝ³.

Then ∫_{ℝ³} ρ E_i dx = ∫_{ℝ³} L_{x_i}(I(x), x) dx.

In particular, with no explicit dependence this is the base Corollary (∫ρE = 0), and in general the
net force on the device's charges equals the total momentum per unit time handed over by the
background, which is not zero in general (Example below).

**Proof** [own argument, unreviewed, elementary; the base Corollary's proof with K uniform in x].
Let Q_R := [−R, R]³, R ≥ R₀. By (C1), ∫_{Q_R} ρE_i = ∫_{ℝ³} ρE_i. Given η > 0, by (C4) take R with
|E(x)| ≤ η/|x| ≤ η/R on ∂Q_R (|x| ≥ R there) and η²/(2R²) ≤ δ. On ∂Q_R, I ≤ δ, so by (C2′) and the
mean value theorem in s, |L(I, x)| = |L(I, x) − L(0, x)| ≤ K I, and
|T_ik| ≤ K|E|² + K|E|²/2 ≤ (3/2)K η²/R². The six faces have total area 24R², so the flux term of
Theorem A1.1.2 is at most 36Kη² in absolute value. Hence
|∫ρE_i − ∫_{Q_R} L_{x_i}|| ≤ 36Kη² for all large R; let R → ∞ (dominated convergence, (C5)), then
η → 0. ∎

**Remark (a position-dependent vacuum term exerts nothing)** [own argument, unreviewed, elementary].
If Λ(x) := L(0, x) ≠ 0, replace L by L̂(s, x) := L(s, x) − Λ(x). Then L̂_s = L_s, so ρ is unchanged;
T̂_ij = T_ij + δ_ijΛ and L̂_{x_i} = L_{x_i} − ∂_iΛ, and Theorem A1.1.1 holds for both, consistently.
So the conclusion of Corollary A1.2 becomes ∫ρE_i = ∫ (L_{x_i}| − ∂_iΛ) (with (C5) for this
integrand): a background energy density Λ(x) present without any field pushes on no charge.

**Example (dielectric background)** [own argument, unreviewed, elementary]. L = ε(x)s:
∫ρE_i = ∫ ½|E|² ∂_iε dx, under (C1), (C4), (C5) (here (C2′) holds and (C3′) holds if ε is bounded).
A charged body near a prescribed dielectric gets a net force, balanced by momentum the dielectric
background takes up. **Textbook check (2026-12-04).** Pointwise, Theorem A1.1.1 gives
∂_jT_ij = ρE_i − ½|E|²∂_iε, which is the Korteweg–Helmholtz force density for an incompressible,
electrically linear dielectric with D = εE, F = ρ_f E − ½E²∇ε [standard: J. R. Melcher,
*Continuum Electromechanics* (MIT Press, 1981), §3.7, eq. (3.7.22), quoted in Literature], and our
T_ij = ε(E_iE_j − ½δ_ij|E|²) is his stress tensor T_ij = E_iD_j − δ_ijW′ with W′ = εE²/2 (§3.11,
eq. (3.11.2)). So the momentum the background takes up is −∫½|E|²∇ε, the textbook force on the
dielectric. Melcher derives (3.7.22) for an incompressible medium (the force density is then fixed
only up to the gradient of a pressure, which he notes "will give rise to the same incompressible
deformations"); for a
compressible one he adds the electrostriction term ∇[½ρ(∂ε/∂ρ)E²] (eq. (3.7.24)). Row A1's
background is prescribed and does not deform, so (3.7.22) is the matching form.

### Theorem A1.3 (converse: Noether in the base setting)

Assume the Setting and fix i. The following are equivalent:

- (a) L_{x_i}(s, x) = 0 for all s ≥ 0, x ∈ Ω (no explicit x_i dependence);
- (b) for every Φ ∈ C²(Ω), ∂_j T_ij = ρ E_i on Ω (base Theorem 1.1 holds for direction i);
- (c) for every Φ ∈ C²(Ω) and every closed box V ⊂ Ω, ∫_V ρE_i = ∮_{∂V} T_ij n_j dS (the budget
  closes for direction i, base Theorem 1.2).

If moreover Ω contains the segment {x + t e_i : t ∈ [0, τ]}, (a) gives L(s, x + τe_i) = L(s, x):
(a) is invariance under translations along e_i, locally.

**Proof** [own argument, unreviewed, elementary]. (a) ⇒ (b): Theorem A1.1.1. (b) ⇒ (c): base
Theorem 1.2 (divergence theorem on boxes). (c) ⇒ (a): fix s ≥ 0 and x₀ ∈ Ω. Take a vector e with
½|e|² = s and Φ(y) := −e·y, so E ≡ e and I ≡ s on Ω. By Theorem A1.1.2 and (c),
∫_V L_{x_i}(s, y) dy = 0 for every box V ⊂ Ω. Taking cubes V shrinking to x₀ (inside Ω, which is
open), continuity of y ↦ L_{x_i}(s, y) gives L_{x_i}(s, x₀) = 0. The translation statement is the
fundamental theorem of calculus along the segment. ∎

So, in the base setting, **the momentum budget closes in direction i for all field configurations
exactly when the physics has no explicit x_i dependence**, and the defect for a given configuration
is ∫_V L_{x_i}| (Theorem A1.1.2). Nothing weaker than (a) suffices for all configurations: constant
fields already detect any explicit dependence.

### Proposition A1.4 (the same identity for any first-order field theory)

Let U ⊂ ℝⁿ be open (n = 4 with x⁰ = time, or n = 3 for static fields), φ = (φ_1, …, φ_m) ∈
C²(U, ℝᵐ), and L = L(p, z, x) a C² function of (p, z, x) ∈ ℝ^{m×n} × ℝᵐ × U, evaluated at
p = ∂φ(x), z = φ(x). Put π^μ_a(x) := ∂L/∂p_{aμ}| and the canonical tensor
Θ^μ_ν := π^μ_a ∂_νφ_a − δ^μ_ν L| (no metric is used; indices are labels). If φ satisfies the
Euler–Lagrange equations ∂_μ π^μ_a = ∂L/∂z_a| on U, then for each ν

  ∂_μ Θ^μ_ν = −(∂L/∂x^ν)| (the explicit derivative at (∂φ(x), φ(x), x)).

**Proof** [own argument, unreviewed, elementary]. ∂_μ(π^μ_a ∂_νφ_a) = (∂L/∂z_a)| ∂_νφ_a +
π^μ_a ∂_μ∂_νφ_a by the Euler–Lagrange equations, and by the chain rule
∂_ν[L|] = (∂L/∂z_a)| ∂_νφ_a + π^μ_a ∂_ν∂_μφ_a + (∂L/∂x^ν)|. Subtract and use ∂_μ∂_ν = ∂_ν∂_μ. ∎

The translation-invariant direction (∂L/∂x^ν ≡ 0 ⇒ ∂_μΘ^μ_ν = 0) is the textbook Noether statement
[standard: Tong, *Quantum Field Theory*, §1.3.2, eqs (1.41)–(1.42), quoted below; Tong's §1.1
explicitly excludes explicit x-dependence] and is formalized for general first-order Lagrangians in the
PDEAtlas Lean library (`divergence_energyMomentum_of_translation`, unrefereed; Literature).

**Consistency with Theorem A1.1** [own argument, unreviewed, elementary]. Static electrostatics with
an external charge density ρ ∈ C²(Ω) (so that L_tot is C², as Proposition A1.4 assumes; EM-A1.1
itself needs no regularity of ρ beyond its definition) is the case n = 3, m = 1, φ = Φ,
L_tot(p, z, x) = L(½|p|², x) − ρ(x) z.
Then π^j = L_s| ∂_jΦ = −L_s| E_j, the Euler–Lagrange equation is ∂_j(L_s|E_j) = ρ (the definition of
ρ), Θ^j_i = T_ij + δ_ij ρΦ, and the explicit derivative is L_{x_i}| − Φ ∂_iρ. Proposition A1.4 gives
∂_jT_ij + ∂_i(ρΦ) = −L_{x_i}| + Φ∂_iρ, i.e. ∂_jT_ij = ρE_i − L_{x_i}|, which is Theorem A1.1.1. So
the base term ρE_i is itself "momentum exchanged with a prescribed background", the external
charges, and row A1 adds a second background.

### Proposition A1.5 (a body whose mass depends on position)

Let m ∈ C¹(ℝ³), m > 0, c > 0, and consider a point body with Lagrangian
L(x, v) = −m(x) c² √(1 − |v|²/c²), |v| < c. Its momentum p := ∂L/∂v = γ m(x) v, γ := (1 − |v|²/c²)^(−1/2),
obeys, along any C² solution of the Euler–Lagrange equations,

  dp/dt = ∂L/∂x = −c² ∇m(x)/γ;   at v = 0:  dp/dt = −∇(m c²)(x).

If m(x) = m̃(λ(x)) with λ ∈ C¹(ℝ³, ℝ^K) (position-dependent constants), then at v = 0
dp/dt = −c² m Σ_k f_k ∇λ_k with f_k := ∂ ln m̃/∂λ_k (the "sensitivity").

**Proof** [own argument, unreviewed, elementary]. ∂L/∂v = m c² γ v/c² = γmv;
∂L/∂x = −c²√(1 − |v|²/c²) ∇m = −c²∇m/γ; Euler–Lagrange: d/dt(∂L/∂v) = ∂L/∂x. Chain rule for
the last line. ∎ This is the point-body form of Theorem A1.1/A1.4: momentum is not conserved, and
its rate of change is the explicit derivative. It agrees with Uzan's eqs (11), (13), (14) (quoted below) in
the slow-velocity limit, a_A = −c² Σ_i f_{A,i} ∇α_i [paper: Uzan, Living Rev. Relativ. 14, 2 (2011),
§2.2.2, eqs (11), (13), (14)].

### Proposition A1.6 (the force that switches with the device's state, in the lab)

**Model (P).** (P1) The background is a set of constants λ(x) ∈ ℝ^K, static, C¹, with gradients ∇λ_k
that are constant over the Earth–lab–device system (a uniform gradient, fixed in space). (P2) Every
body A (the device, the Earth, a test mass) at rest moves as a point body of Proposition A1.5 with
m_A c² := its total energy, a function of λ; f_{A,k} := ∂ ln m_A/∂λ_k. (P3) The lab is attached to
the Earth, which falls freely under the background (and its ordinary gravity) with acceleration
a_E = −c² Σ_k f_{E,k} ∇λ_k + (ordinary gravity); the lab frame is the Earth's frame.

**Claim** [own argument, unreviewed, elementary, conditional on (P)]. The anomalous force on the
device measured in the lab (on a balance holding it at rest) is

  F_anom = m_dev c² Σ_k (f_{E,k} − f_{dev,k}) ∇λ_k = −Σ_k (∂(m_dev c²)/∂λ_k − m_dev c² f_{E,k}) ∇λ_k.

If switching the device on changes its total energy by ΔE (a function of λ: m_dev c² → m_dev c² + ΔE),
the part of the force that switches is

  δF = −Σ_k ( ∂ΔE/∂λ_k − ΔE f_{E,k} ) ∇λ_k,   |δF| ≤ ΔE · Σ_k |s_k − f_{E,k}| |∇λ_k|,

with s_k := ∂ ln ΔE/∂λ_k (for ΔE > 0). Consequences:

1. **Only stored energy counts.** In model (P) the force depends on the device's state only through
   ΔE, its change of total energy, never through the power flowing through it. A steady 1 kW flow
   at fixed stored energy gives δF = 0. ΔE is bounded by the energy put in and not yet left:
   ΔE ≤ P_in t after the device has run for a time t (the store itself is present in both states).
   Corrections from internal momentum flow (velocity-dependent terms, hidden momentum) are row A3.
2. **Universal couplings give nothing.** If every kind of energy has the same sensitivity
   (s_k = f_{dev,k} = f_{E,k} for all k), then F_anom = δF = 0: the device and the lab fall together,
   as in a uniform gravitational field. Only a background that couples **differently** to the
   device's switched energy and to the Earth can push the device relative to the lab. That
   difference is what equivalence-principle experiments measure.
3. **The rest-mass part is static.** The off-state part m_dev c² Σ(f_E − f_dev)·∇λ is present
   whether or not the device is powered; it is a fixed anomalous weight, not a thrust.

**Proof.** Proposition A1.5 at v = 0 gives the device's acceleration from the background as
a_dev = −c² Σ f_{dev,k}∇λ_k; with a_E from (P3) (ordinary gravity cancels in the difference and
is the ordinary weight), the background part of the apparent force on the device in the frame of
the Earth is m_dev(a_dev − a_E) = m_dev c² Σ_k (f_{E,k} − f_{dev,k})∇λ_k, which is the formula
(the force the device exerts on the balance; the support supplies its negative), using
c² m_dev f_{dev,k} = ∂(m_dev c²)/∂λ_k. Replace m_dev c² by m_dev c² + ΔE and subtract. ∎ (The
ordinary weight of ΔE, (ΔE/c²)g, is ≈ 9.4 × 10⁻⁹ N for ΔE = 86.4 MJ: ordinary physics, not a
thrust; included for scale.)

### Transfer of an equivalence-principle bound (single background)

**Lemma A1.7** [own argument, unreviewed, elementary, conditional on (P) with K = 1]. Two test bodies
A, B side by side in the same uniform background gradient have differential acceleration
a_A − a_B = −c² (f_A − f_B) ∇λ. So an experimental bound |a_A − a_B| ≤ Δa_max for all directions of
∇λ fixed in space gives

  |∇λ| ≤ Δa_max / (c² |f_A − f_B|),

and with Proposition A1.6, for the device:

  |δF| ≤ ΔE |s − f_E| Δa_max / (c² |f_A − f_B|).   (★)

Writing κ := |s − f_E| / |f_A − f_B| (the device's sensitivity relative to the tested contrast),
|δF| ≤ κ (ΔE/c²) Δa_max. With ΔE ≤ m_dev c² (the device's entire rest energy, which no state change
can exceed), |δF| ≤ κ m_dev Δa_max, for any internal mechanism.

## Bounds (iii)

### The bound used: Eöt-Wash rotating torsion balance, space-fixed directions

[paper: S. Schlamminger, K.-Y. Choi, T. A. Wagner, J. H. Gundlach, E. G. Adelberger, "Test of the
equivalence principle using a rotating torsion balance", Phys. Rev. Lett. 100, 041101 (2008),
arXiv:0712.0607v1, abstract and body p. 4 (the sentence after the galactic-centre fit); test bodies
p. 1]. Verbatim (arXiv v1 abstract):

> "We used a continuously rotating torsion balance instrument to measure the acceleration difference
> of beryllium and titanium test bodies towards sources at a variety of distances. Our result
> Delta a=(0.6+/-3.1)x10^-15 m/s^2 improves limits on equivalence-principle violations with ranges
> from 1 m to infinity by an order of magnitude. The Eoetvoes parameter is eta=(0.3+/-1.8)x10^-13. By
> analyzing our data for accelerations towards the center of the Milky Way we find equal attractions
> of Be and Ti towards galactic dark matter, yielding eta=(-4 +/- 7)x10^-5. Space-fixed differential
> accelerations in any direction are limited to less than 8.8x10^-15 m/s^2 with 95% confidence."

**Use.** Δa_max := 8.8 × 10⁻¹⁵ m s⁻² (95% confidence), A = Be, B = Ti, for a differential
acceleration fixed in space, which is what a uniform, static, non-dynamical background gradient
(row A1) produces. The 3.1 × 10⁻¹⁵ m s⁻² result is for sources at given distances (the Earth, local
masses: row A6). **Assumptions of the transfer:** model (P); a single background constant (K = 1);
the gradient uniform over the Earth's orbit for the duration of the data (75 days).

**What the body says (read 2026-12-04, arXiv:0712.0607v1, all four pages; quoted in Literature).**
The balance measures **horizontal** differential accelerations only ("The torsion balance compares
the horizontal accelerations of test bodies made from two different materials"), reduced to North
and West components. Signals fixed on the sky are separated by their solar or sidereal modulation,
"∆aN= cos θ − ∆a cos (φ − φ0) − ∆a˜ sin (φ − φ0) +oN , ∆aW= cos θ ∆a sin (φ − φ0) − ∆a˜ cos (φ −
φ0) +oW , with θ and φ being the altitude and azimuth of the astronomical source, ∆a the differential
acceleration towards the source and ∆a˜ its quadrature component; oN and oW are possible instrument
offsets" (as extracted from the PDF; the placement of cos θ is as the extraction gives it). The
sentence carrying the bound is: "With 95% confidence we constrain space-fixed differential
accelerations in any direction to be smaller than ∆a = 8.8 × 10−15 m/s2."
The text does **not** show how that number was obtained from the fit, and says nothing about a
vertical component. Test bodies: "four beryllium and four titanium test masses in a horizontal dipole
configuration", "B/μ is 0.99868 for Be and 1.001077 for Ti", "The Ti test bodies are hollow to
match the external shape and mass of the 4.84 g Be test bodies to within 50 μg". Neither this paper
nor Wagner et al. (2012) names an alloy, isotopic composition or purity; Wagner et al. Table 1
gives B/μ = 0.99865 (Be), 1.00107 (Ti) and dilaton charges for the materials (used in EM-A1.8), and
their Table 3 repeats the lab-fixed, solar and galactic Be–Ti results but not the 8.8 × 10⁻¹⁵ bound.

**Reading of "any direction"** [own argument, unreviewed, elementary]. A space-fixed vector a has,
in the lab, a horizontal part that rotates at the sidereal frequency (the component perpendicular to
the Earth's axis) plus a constant northward horizontal part a_∥ cos φ_lat from the component a_∥
along the axis (φ_lat = 47.7° N, Wagner et al.: "in Seattle, Washington at a latitude of 47.7N").
A local-vertical component is not measured, but for a vector fixed on the sky it is a combination
of the same two components, so the horizontal data constrain all of a. The axis-parallel part has no
sidereal modulation and so is indistinguishable in time from a lab-fixed northward signal; the
paper's fit includes free offsets o_N, o_W, so whether the quoted 8.8 × 10⁻¹⁵ covers it through the
lab-fixed result a_N = (0.6 ± 3.1) × 10⁻¹⁵ m s⁻² or otherwise is **not stated** in the text read. We
use the bound as the paper states it ("in any direction"), with this caveat.

### Sensitivity contrast for a gradient of α (the fine-structure constant)

**Values A1.8** [paper: Damour–Donoghue, PRD 82, 084033 (2010), arXiv:1007.2792v2, §6 eq. (65),
§7.1 eqs (72), (76), §7.3 eq. (88) and Table 1] + [paper: Wagner et al., CQG 29, 184002 (2012),
arXiv:1207.2442v1, Table 1]. Take λ = ln α (the other constants of Nature fixed). Damour and Donoghue
define the electromagnetic part of the dilaton charge of an atom A by eq. (65),
α_A(d_e) = d_e (α/m_A) ∂m_A/∂α, and write it as d_e Q_e (eqs (69), (72), (76)); with their
α(φ) = (1 + d_e φ)α (eq. (16)) this means Q_e = ∂ ln m_A/∂ ln α, which is exactly our
f = ∂ ln m/∂ ln α for λ = ln α [own argument, unreviewed, elementary: reading of eqs (16), (65),
(69), (72)]. Their eq. (76), Q_e = F_A[−1.4 + 8.2 Z/A + 7.7 Z(Z−1)/A^{4/3}] × 10⁻⁴, includes the
electromagnetic self-energies of proton and neutron (eq. (67), after Gasser–Leutwyler) and the
nuclear Coulomb energy (eq. (68), a_c = 0.717 MeV). Values:

| Material | Q_e, eq. (76) (Wagner et al., Table 1) | Q′_e, eq. (88) (Damour–Donoghue, Table 1) |
|---|---|---|
| Be | 0.00072 | 0.494 × 10⁻³ |
| Ti | 0.00228 | 2.04 × 10⁻³ |
| Ti − Be | 1.56 × 10⁻³ | 1.55 × 10⁻³ ("Q_TiBe = (7.11, 1.55) × 10⁻³", §8.2) |

Q′_e = 7.7 × 10⁻⁴ Z(Z−1)/A^{4/3} (eq. (88)) drops composition-independent pieces (moved into d*_g,
eq. (86)) and sets Z/A = 1/2; the differences agree. Recomputing eq. (76) with F_A = 1 and natural
atomic weights 9.012 (Be) and 47.87 (Ti) gives 7.17 × 10⁻⁴ and 2.283 × 10⁻³ [numerical: exact
arithmetic], matching Wagner et al. Damour–Donoghue call these "approximate" charges and give no
error bar; their Table 1 uses natural isotopic composition, not a specific alloy.

So **|f_Ti − f_Be| ≈ 1.55 × 10⁻³** for λ = ln α (cited), and the **working assumption (Δf):
|f_Be − f_Ti| ≥ 1.0 × 10⁻³** is kept unchanged as a margin of about 1.5 below the cited value for
the unquantified error of these approximate charges and for the unknown alloying of the test bodies.
All downstream numbers (EM-A1.10, EM-A1.11) use (Δf) and are unchanged.

**Cross-check: the earlier estimate from the semi-empirical mass formula** [numerical: estimate from
the SEMF Coulomb term; error not quantified]. The Coulomb term a_C Z(Z−1)/A^{1/3} (Wikipedia, quoted below)
has a_C = (3/5)ħcα/r₀ ∝ α at fixed nuclear radius parameter r₀, so its contribution to
f = ∂ ln m/∂ ln α is E_C/(mc²). With a_C = 0.711 MeV (Wikipedia table, "Least-squares fit (2)" and
Rohlf columns), mc² ≈ A × 931.494 MeV (mass number times the atomic mass unit; error < 1%):

| Nucleus | Z(Z−1) | A^{1/3} | E_C (MeV) | f ≈ E_C/(mc²) |
|---|---|---|---|---|
| ⁹Be (Z = 4, A = 9) | 12 | 2.0801 | 4.102 | 4.89 × 10⁻⁴ |
| ⁴⁸Ti (Z = 22, A = 48) | 462 | 3.6342 | 90.39 | 2.02 × 10⁻³ |

Contrast |f_Ti − f_Be| ≈ 1.54 × 10⁻³ (1.28 × 10⁻³ with Evans's a_C = 0.595 MeV). This estimate
neglected the electromagnetic self-energies of the nucleons, atomic electrons, other Ti isotopes and
alloying, and any α-dependence of r₀; Damour–Donoghue's eq. (76) includes the nucleon self-energies,
and its Be–Ti difference (1.56 × 10⁻³) agrees with the estimate to about 1%. The estimate is kept
only as a cross-check; EM-A1.8 now rests on the cited values. (Uzan, quoted below, states that the
sensitivities are "a priori composition-dependent" but the section read gives no numbers.)

**Consequence** [numerical: exact arithmetic, conditional on Lemma A1.7 and (Δf)]:
|∇ ln α| ≤ 8.8 × 10⁻¹⁵ / (8.98755 × 10¹⁶ × 1.0 × 10⁻³) m⁻¹ = **9.79 × 10⁻²⁹ m⁻¹** (component of a
uniform, static, space-fixed gradient), with c² = 8.987551787 × 10¹⁶ m² s⁻² (c exact by SI definition).

### Other observations of position dependence (context; not used for the ceiling)

- **Quasar absorption spectra: a reported dipole, not a bound.** [paper: J. A. King et al.,
  "Spatial variation in the fine-structure constant -- new results from VLT/UVES", MNRAS 422, 3370
  (2012), arXiv:1202.4758, abstract]: "an apparent variation of alpha across the sky emerges which is
  well represented by an angular dipole model pointing in the direction RA=(17.3 +/- 1.0) hr, dec. =
  (-61 +/- 10) deg, with amplitude (0.97 +0.22/-0.20) x 10^(-5). The dipole model is required at the
  4.1 sigma statistical significance level over a simple monopole model"; "Assuming a dipole-only
  (i.e. no-monopole) model whose amplitude grows proportionally with `lookback-time distance' (r=ct,
  where t is the lookback time), the amplitude is (1.1 +/- 0.2) x 10^(-6) GLyr^(-1) and the model is
  significant at the 4.2 sigma confidence level". Converted [numerical: exact arithmetic,
  1 GLyr = 9.4607 × 10²⁴ m]: 1.1 × 10⁻⁶ GLyr⁻¹ = 1.16 × 10⁻³¹ m⁻¹, about 840 times **below** the
  torsion-balance bound above; the laboratory experiment used here does not test the dipole, and the
  dipole (if real and if its r = ct form extends to the solar system, neither of which is
  established) would give a thrust far below the ceiling below. Later work: [paper: M. R. Wilczynska
  et al., Science Advances 6, eaay9672 (2020), arXiv:2003.07627, abstract]: "a new limit on possible
  spatial variation of da/a is marginally preferred over a no-variation model at the 3.7 sigma level."
  Neither paper's body was read.
- **Atomic clocks: drift of α.** [paper: R. Lange et al., "Improved limits for violations of local
  position invariance from atomic clock comparisons", PRL 126, 011102 (2021), arXiv:2010.06620v2,
  abstract]: "We improve by factors of about 20 and 2 the limits for fractional temporal variations of
  the fine structure constant α to 1.0(1.1)×10^{-18}/yr and of the proton-to-electron mass ratio μ to
  -8(36)×10^{-18}/yr. Using the annual variation of the Sun's gravitational potential at Earth Φ, we
  improve limits for a potential coupling of both constants to gravity, (c²/α)(dα/dΦ)=14(11)×10^{-9}
  and (c²/μ)(dμ/dΦ)=7(45)×10^{-8}." **Transfer** [own argument, unreviewed, elementary]: a static
  gradient seen by a lab moving with velocity v relative to the background's rest frame gives
  α̇/α = v·∇ ln α, so the drift bound limits only the component of ∇ ln α along a steady v, and
  needs the background's rest frame, which row A1 leaves unspecified; |v·∇ ln α| ≲ 3.2 × 10⁻¹⁸ yr⁻¹
  = 1.0 × 10⁻²⁵ s⁻¹ (central value + 2σ, our construction). Not used for the ceiling.
  Berengut–Flambaum (EPL 97, 20006 (2012), arXiv:1008.3957, abstract only) propose exactly this use
  of terrestrial clocks to test the quasar dipole; their numbers were not read.
- **MICROSCOPE.** [paper: P. Touboul et al., PRL 129, 121102 (2022), arXiv:2209.15487v1, abstract]:
  "We found no violation of the WEP, with the Eötvös parameter of the Titanium and Platinum pair
  constrained to η(Ti, Pt) = [-1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10^{-15} at 1σ in statistical
  errors." This tests accelerations toward the **Earth** ("as they orbited the Earth", abstract),
  i.e. row A6, not a space-fixed background; whether MICROSCOPE data bound a space-fixed
  differential acceleration was not checked (body not read).
- **Standard-Model Extension (SME).** Constant SME coefficients do **not** break translation
  invariance: [paper: D. Colladay, V. A. Kostelecký, PRD 58, 116002 (1998), arXiv:hep-ph/9809521v1,
  §I] "Also, energy and momentum are conserved as usual," "provided the tensor expectation values in
  the fundamental theory are spacetime-position independent." So the constant-coefficient bounds of
  the data tables (e.g. a_μ, b_μ, k_F) constrain a vacuum with a preferred frame and conserved
  momentum, which is row A7, not row A1. Position-dependent couplings do break translations:
  [paper: V. A. Kostelecký, R. Lehnert, M. J. Perry, PRD 68, 123511 (2003), arXiv:astro-ph/0212003v1,
  abstract (first sentence) and the unnumbered opening text of the body (the other two; the arXiv
  HTML has no numbered sections)] "Spacetime-varying coupling constants can be associated with violations of local Lorentz
  invariance and CPT symmetry." … "translation invariance is broken in a theory with
  spacetime-varying couplings" … "If ξ varies smoothly, ∂μξ has a piece that behaves in a local
  inertial frame as a coefficient kμ for Lorentz and CPT violation." The data tables [V. A.
  Kostelecký, N. Russell, arXiv:0801.0287v19, 5 Feb 2026, "January 2026 update"] incorporate
  "translation, and gravitational-gauge violations [4]" (§I) and note that some terms "represent …
  effects dependent on spacetime position" (§IV.4), but **no table bounding a translation-violating
  (position-dependent) coefficient was found in the parts read** (Introduction, §§II–III, §IV up to
  Table P82; the data tables D6–D57 and the gravity-sector Table S5 were not read verbatim). The
  gravity-sector coefficients ā_μ (Table S5) produce composition-dependent gravitational effects
  bounded by the same kind of experiments as above; they are constant coefficients (row A6/A7), not
  used here.

## Thrust ceiling for the reference device (iv)

Reference device (#312): mass m_dev = 1 kg, size 10 cm, input power P_in = 1 kW, at rest in a
laboratory on Earth. Inputs: Δa_max = 8.8 × 10⁻¹⁵ m s⁻² (Schlamminger et al. 2008, 95%);
|f_Be − f_Ti| ≥ 1.0 × 10⁻³ (assumption (Δf), λ = ln α); |s − f_E| ≤ 2 (assumption (S): the
switched energy has α-sensitivity of order that of electromagnetic or atomic binding energy,
∂ ln E/∂ ln α ∈ [−1, 2] say, while f_E ~ 10⁻³; this is an assumption, not derived);
c² = 8.987551787 × 10¹⁶ m² s⁻²; model (P), single background ln α.

[numerical: exact arithmetic, conditional on EM-A1.8, EM-A1.10 and the assumptions listed]

- **Most generous: ΔE = m_dev c² = 8.99 × 10¹⁶ J** (the whole rest energy switches, which no device
  does): |δF| ≤ |s − f_E| m_dev Δa_max / |f_Be − f_Ti| = 2 × 1 kg × 8.8 × 10⁻¹⁵ m s⁻² / 1.0 × 10⁻³
  = **1.76 × 10⁻¹¹ N**. Ratio to 1 mN: 1 × 10⁻³ / 1.76 × 10⁻¹¹ = 5.7 × 10⁷.
- **One day of 1 kW stored inside: ΔE = 1000 W × 86 400 s = 8.64 × 10⁷ J**:
  |δF| ≤ 2 × 8.64 × 10⁷ J × 9.79 × 10⁻²⁹ m⁻¹ = **1.69 × 10⁻²⁰ N**.
- Per unit running time t: |δF| ≤ 2 × P_in × t × 9.79 × 10⁻²⁹ m⁻¹ = 1.96 × 10⁻²⁵ N s⁻¹ × t; 1 mN would
  need t ≥ 5.1 × 10²¹ s (≈ 1.6 × 10¹⁴ years) of stored input.
- Size (10 cm) enters only through (P1) (uniform gradient over the device); mass enters only through
  the bound ΔE ≤ m_dev c².

**General single-background criterion** [own argument, unreviewed, elementary, conditional on (P)
and the quoted bound]: for any single background constant λ, the ceiling for the reference device,
even with ΔE = m_dev c², is |δF| ≤ κ × 8.8 × 10⁻¹⁵ N with κ = |s_λ − f_{E,λ}|/|f_{Be,λ} − f_{Ti,λ}|.
It is below 1 mN whenever κ < 1.14 × 10¹¹, i.e. whenever Be and Ti differ in their sensitivity to λ
by more than 8.8 × 10⁻¹² of the switched energy's sensitivity relative to the Earth's
(with ΔE = 1 kW × 1 day instead: whenever κ < 1.18 × 10²⁰).

### Verdict for row A1

- **Closed as a loophole for ≥ 1 mN** within model class (P) with a single static background
  constant whose gradient is uniform and fixed in space and to which Be and Ti respond with
  sensitivities differing by more than 8.8 × 10⁻¹² |s − f_E| (for a gradient of α under assumptions
  (Δf), (S): ceiling 1.76 × 10⁻¹¹ N with the whole rest energy switching; 1.69 × 10⁻²⁰ N for one day
  of 1 kW stored). This is a ceiling from the quoted bound, not a claim that any force exists.
- **No bound found in the works searched** for: backgrounds that Be and Ti feel (nearly) equally
  but the device's switched energy does not (κ ≥ 1.14 × 10¹¹, e.g. a background coupling only to
  one form of stored energy), several backgrounds whose effects on Be–Ti cancel, and backgrounds that
  are not uniform over the Earth's orbit or not static (time-dependent: overlap with A6 and with
  ultralight-field searches, not searched here). "Not excluded by the experiments found" is not
  "possible": these are gaps in the search, not evidence of a force.
- Universal backgrounds (all energy alike) give zero lab force in model (P) (Proposition A1.6.2),
  whatever their size.

### Hypotheses this row rests on

Model (P) (point bodies, total energy as mass, static uniform gradient); the bound is used as its
source states it ("in any direction"), though the text read does not show how the axis-parallel
component is handled (Bounds); (Δf) is an assumption with margin below the cited Damour–Donoghue
value; (S) is an assumption. Internal momentum flow of the powered device (hidden momentum) is row A3;
dynamical new fields sourced by the Earth are row A6; a preferred frame of a translation-invariant
vacuum is row A7.

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| EM-A1.1 Theorem A1.1.1: ∂_jT_ij = ρE_i − L_{x_i}(I(x), x) for L(I, x) | [own argument, unreviewed, elementary] | Statement |
| EM-A1.2 Theorem A1.1.2: ∫_V ρE_i = ∮_{∂V} T n + ∫_V L_{x_i}(I(x), x) on boxes | [own argument, unreviewed, elementary] | Statement |
| EM-A1.3 Corollary A1.2: under (C1), (C2′), (C3′), (C4), (C5), ∫_{ℝ³} ρE_i = ∫_{ℝ³} L_{x_i}(I(x), x); L(0, x) removable; dielectric example (agrees with the textbook Korteweg–Helmholtz force density) | [own argument, unreviewed, elementary]; dielectric example agrees with [standard: Melcher, *Continuum Electromechanics* (1981), §3.7, eq. (3.7.22); §3.11, eq. (3.11.2)] | Statement |
| EM-A1.4 Theorem A1.3: budget closes in direction i for all Φ ⟺ L_{x_i} ≡ 0 (⟺ local translation invariance along e_i) | [own argument, unreviewed, elementary] | Statement |
| EM-A1.5 Proposition A1.4: ∂_μΘ^μ_ν = −(∂L/∂x^ν)\|explicit on Euler–Lagrange solutions; recovers EM-A1.1 with an external charge | [own argument, unreviewed, elementary]; invariant direction [standard: Tong, *Quantum Field Theory*, §1.3.2, eqs (1.41)–(1.42)] and in Lean in PDEAtlas (unrefereed) | Statement |
| EM-A1.6 Proposition A1.5: point body with mass m(x): dp/dt = −c²∇m/γ, at rest −∇(mc²) | [own argument, unreviewed, elementary]; agrees with [paper: Uzan, Living Rev. Relativ. 14, 2 (2011), §2.2.2, eqs (11), (13), (14)] | Statement |
| EM-A1.7 Proposition A1.6: lab-frame switchable force δF = −Σ(∂ΔE/∂λ_k − ΔE f_{E,k})∇λ_k; depends on stored ΔE, not power flow; universal coupling ⇒ 0 | [own argument, unreviewed, elementary], conditional on model (P) | Statement |
| EM-A1.8 Values A1.8: f = ∂ ln m/∂ ln α is Damour–Donoghue's Q_e; f_Be ≈ 4.9 × 10⁻⁴ (Q′_e; Q_e = 7.2 × 10⁻⁴), f_Ti ≈ 2.0 × 10⁻³ (Q′_e; Q_e = 2.28 × 10⁻³), \|f_Ti − f_Be\| ≈ 1.55 × 10⁻³; assumption (Δf) \|f_Be − f_Ti\| ≥ 1.0 × 10⁻³ kept as a margin; SEMF estimate (contrast 1.54 × 10⁻³) agrees | [paper: Damour–Donoghue, PRD 82, 084033 (2010), arXiv:1007.2792v2, §6 eq. (65), §7.1 eqs (72), (76), §7.3 eq. (88), Table 1] + [paper: Wagner et al., CQG 29, 184002 (2012), arXiv:1207.2442v1, Table 1] + [own argument, unreviewed, elementary: Q_e = ∂ ln m_A/∂ ln α from eqs (16), (65), (69), (72)]; cross-check [numerical: SEMF Coulomb term, a_C = 0.711 MeV from Wikipedia; error not quantified] | Bounds |
| EM-A1.9 Space-fixed Be–Ti differential acceleration < 8.8 × 10⁻¹⁵ m s⁻² (95%) "in any direction" (as stated; the text does not show how the component along the Earth's axis is treated); horizontal measurement; test bodies 4 Be + 4 hollow Ti, alloy not stated | [paper: Schlamminger et al., PRL 100, 041101 (2008), arXiv:0712.0607v1, abstract and body p. 4; test bodies p. 1] | Bounds |
| EM-A1.10 Lemma A1.7 transfer: \|∇ ln α\| ≤ 9.79 × 10⁻²⁹ m⁻¹; \|δF\| ≤ κ(ΔE/c²)Δa_max | [own argument, unreviewed, elementary] + [numerical: exact arithmetic], conditional on model (P), EM-A1.8, EM-A1.9 | Bounds |
| EM-A1.11 Reference device: \|δF\| ≤ 1.76 × 10⁻¹¹ N (ΔE = m c²), ≤ 1.69 × 10⁻²⁰ N (1 kW × 1 day); 1 mN is 5.7 × 10⁷ × larger; closed for ≥ 1 mN within model class (P) (single static uniform background to which Be and Ti respond with contrast κ < 1.14 × 10¹¹; numbers for ∇ln α under (Δf), (S)) | [numerical: exact arithmetic], conditional on EM-A1.7, EM-A1.10 and assumptions (Δf), (S) | Thrust ceiling |
| EM-A1.12 Context: quasar dipole (1.1 ± 0.2) × 10⁻⁶ GLyr⁻¹ = 1.16 × 10⁻³¹ m⁻¹ (a reported signal, 4.2σ); clock drift α̇/α = 1.0(1.1) × 10⁻¹⁸/yr; MICROSCOPE η(Ti, Pt) (Earth-directed, row A6) | [paper: King et al., MNRAS 422, 3370 (2012), abstract] + [numerical: exact arithmetic, 1 GLyr = 9.4607 × 10²⁴ m, for the conversion to m⁻¹]; [paper: Lange et al., PRL 126, 011102 (2021), abstract]; [paper: Touboul et al., PRL 129, 121102 (2022), abstract] | Bounds |
| EM-A1.13 Constant SME coefficients conserve energy–momentum (row A7, not A1); varying couplings break translations | [paper: Colladay–Kostelecký, PRD 58, 116002 (1998), §I]; [paper: Kostelecký–Lehnert–Perry, PRD 68, 123511 (2003), arXiv:astro-ph/0212003v1, abstract and unnumbered opening text of the body (no section or theorem numbers in the arXiv HTML; located 2026-12-04)] | Bounds |
| Novelty | classical result; a Lean proof of EM-A1.1–EM-A1.4 was not found in the works searched (2026-12-03); the invariant direction of EM-A1.5 is in Lean in PDEAtlas (unrefereed) | Search scope |

## Lean target

Pure calculus, an extension of the base notes' EM1′ target: Theorem A1.1.1 (EM-A1.1) and the
converse of Theorem A1.3 in a pointwise form: (b) restricted to affine Φ ⇒ (a) (EM-A1.4). Suggested statement on
`Fin 3 → ℝ` (names indicative; same conventions as the base Lean plan):

- Data: `L : ℝ → (Fin 3 → ℝ) → ℝ` with `ContDiff ℝ 2 (fun p : ℝ × (Fin 3 → ℝ) ↦ L p.1 p.2)`;
  `Φ : (Fin 3 → ℝ) → ℝ` with `ContDiff ℝ 2 Φ` (or `ContDiffOn` on an open `Ω`). **Extra hypothesis
  of this version:** it takes Ω = ℝ³ and L of class C² on all of ℝ × ℝ³, which is stronger than
  hypothesis (L) (C² on an open set containing [0, ∞) × Ω). A version faithful to (L) uses
  `ContDiffOn ℝ 2` on an open `U ⊆ ℝ × (Fin 3 → ℝ)` with `Set.Ici 0 ×ˢ Ω ⊆ U`.
- Definitions: `E x i := -fderiv ℝ Φ x (Pi.single i 1)`; `I x := (1/2) * ∑ k, (E x k)^2`;
  `Ls s y := deriv (fun t ↦ L t y) s`; `ℓ x := Ls (I x) x`;
  `ρ x := ∑ j, fderiv ℝ (fun y ↦ ℓ y * E y j) x (Pi.single j 1)`;
  `T i j x := ℓ x * E x i * E x j - (if i = j then L (I x) x else 0)`;
  `Lx i s y := fderiv ℝ (fun z ↦ L s z) y (Pi.single i 1)` (the explicit derivative).
- **Theorem (EM-A1.1):** `∀ x i, ∑ j, fderiv ℝ (T i j) x (Pi.single j 1) = ρ x * E x i - Lx i (I x) x`.
- **Converse (EM-A1.4, pointwise form, (b) for affine Φ ⇒ (a)):** if for every affine `Φ`
  (equivalently, for every constant `E`) the identity `∑ j, ∂_j T i j = ρ * E i` holds at every
  point, then `∀ s ≥ 0, ∀ y, Lx i s y = 0`. (Proof: with `E ≡ e` and `|e|²/2 = s`, the theorem gives
  divergence `= ρ y * e i - Lx i s y`, where in general `ρ y = ∑ j, e j * ∂_{y_j} Ls s y ≠ 0`; the
  hypothesis says the divergence equals `ρ y * e i`, so `Lx i s y = 0`.)

Optional: Theorem A1.1.2 on boxes via Mathlib's box divergence theorem, as in the base Lean plan
(the extra volume term is a continuous function on a compact box).

## Literature

Quotes were read on 2026-12-03. The `web-fetch` subagents could not reach arxiv.org,
damtp.cam.ac.uk or wikipedia.org on that day ("Unable to verify if domain … is safe to fetch"),
except one that read the arXiv HTML of the three SME papers. The other texts were therefore
downloaded directly (arXiv export API for abstracts; PDF + `pdftotext` for Uzan and Tong; MediaWiki
raw text for Wikipedia) into a scratch directory outside the repository and read by us. Formulas in
PDF extractions lost Greek letters and operators; those are reconstructed and marked.

- **D. Tong, *Quantum Field Theory*, Cambridge lecture notes (Michaelmas 2006–2007), ch. 1
  "Classical Field Theory", §1.3.2 "An Example: Translations and the Energy-Momentum Tensor", p. 14**
  (https://www.damtp.cam.ac.uk/user/tong/qft/one.pdf). "Also we will not consider Lagrangians
  with explicit dependence on x^μ; all such dependence only comes through φ and its derivatives."
  §1.3.2: "Recall that in classical particle mechanics, invariance under spatial translations gives
  rise to the conservation of momentum, while invariance under time translations is responsible for
  the conservation of energy." … "Since the change in the Lagrangian is a total derivative, we may
  invoke Noether's theorem which gives us four conserved currents (j^μ)_ν, one for each of the
  translations ε^ν with ν = 0, 1, 2, 3," followed by eq. (1.41), (j^μ)_ν = ∂L/∂(∂_μφ_a) ∂_νφ_a
  − δ^μ_ν L ≡ T^μ_ν, then "T^μ_ν is called the energy-momentum tensor. It satisfies" ∂_μT^μ_ν = 0
  (1.42). (Greek letters and the equations are reconstructed from flattened PDF text; the prose is
  verbatim.) The first quote is from §1.1 "The Dynamics of Fields". Use: the invariant direction of EM-A1.5; Tong's exclusion of explicit x is the
  hypothesis row A1 drops.
- **J.-P. Uzan, "Varying constants, gravitation and cosmology", Living Rev. Relativ. 14, 2 (2011),
  arXiv:1009.5514v1, §2.2.2 "Varying constants and the universality of free fall", p. 17.**
  "Dicke [151] realized that they are actually not independent and that if the coupling constants are
  spatially dependent then this will induce a violation of the universality of free fall." … "Thus
  the mass of any body is a complicated function of all the constants, m[α_i]." Eq. (11):
  S_matter = −∫ m_A[α_j] c √(−g_μν(x) v^μ v^ν) dt; eq. (13): "a = g_N + δa_A,
  δa_A = −c² Σ_i f_{A,i} (∇α_i + α̇_i v_A/c²)", "so that in the slow velocity (and slow variation)
  limit it reduces to δa_A = −c² Σ_i f_{A,i} ∇α_i", eq. (14): "f_{A,i} ≡ ∂ ln m_A/∂α_i". "the
  α_i-dependencies are a priori composition-dependent. As a consequence, any variation of the
  fundamental constants will entail a violation of the universality of free fall: the total mass of
  the body being space dependent, an anomalous force appears if energy is to be conserved."
  (Equations reconstructed from flattened text.)
- **Wikipedia, "Semi-empirical mass formula"** (revision 1383527853, 3 Nov 2026), §Coulomb term:
  "The term a_C Z(Z−1)/A^{1/3} or a_C Z²/A^{1/3} is known as the Coulomb or electrostatic term.";
  "a_C = (3/5) ħcα/r₀ = (3/5)(R_P/r₀) α m_p c²"; "This gives a_C an approximate theoretical value of
  0.691 MeV, not far from the measured value." Table §Calculating coefficients, row a_C: 0.714
  (Least-squares fit (1)), 0.711 (Least-squares fit (2), Alonso–Finn), 0.711 (Rohlf), 0.595 (Evans),
  MeV. Encyclopedia, used only for the SEMF cross-check in EM-A1.8.
- **S. Schlamminger, K.-Y. Choi, T. A. Wagner, J. H. Gundlach, E. G. Adelberger, PRL 100, 041101
  (2008), arXiv:0712.0607v1** (https://arxiv.org/pdf/0712.0607; full text, 4 pp., read 2026-12-04).
  p. 1: "The torsion balance compares the horizontal accelerations of test bodies made from two
  different materials." "It carries four beryllium and four titanium test masses in a horizontal
  dipole configuration. These two materials were chosen primarily to maximize the difference in
  baryon number (B/µ is 0.99868 for Be and 1.001077 for Ti), and secondly for experimental reasons,
  such as densities, magnetic properties and machinability. The Ti test bodies are hollow to match
  the external shape and mass of the 4.84 g Be test bodies to within 50 µg." p. 3: "After
  correcting for systematic effects (Table I), the data were reduced to material-dependent
  differential acceleration components along North and West directions." p. 4: "Equivalence-principle
  violating interactions associated with an astronomical source are additionally modulated by a
  solar or sidereal frequency:" followed by the fit formula and "oN and oW are possible instrument
  offsets" (quoted in Bounds); "With 95% confidence we constrain space-fixed differential
  accelerations in any direction to be smaller than ∆a = 8.8 × 10−15 m/s2." Searched for, and not
  found in the text: "vertical" in the sense of a measured component (the word occurs only for the
  turntable axis and tilt), "alloy", "purity", any derivation of the 8.8 × 10⁻¹⁵ number. Label for
  EM-A1.9: [paper: …, abstract and body p. 4; test bodies p. 1].
- **T. A. Wagner, S. Schlamminger, J. H. Gundlach, E. G. Adelberger, "Torsion-balance tests of the
  weak equivalence principle", CQG 29, 184002 (2012), arXiv:1207.2442v1** (https://arxiv.org/pdf/1207.2442;
  full text, 17 pp., read 2026-12-04). Table 1 caption: "Charge-to-mass ratios of selected test body
  materials. Z, N and B are the atomic, neutron and baryon numbers, respectively. Qm̂ and Qe are the
  dilaton charge-to-mass ratios associated with the average light quark mass and the electrostatic
  field strength, respectively [6]" ([6] = Damour–Donoghue); rows (Be, Ti, Al, Pt): "B/µ 0.99865
  1.00107 1.00068 1.00015", "Qe 0.00072 0.00228 0.00174 0.00428". On materials: "The test-body
  materials were selected for their scientific impact and for practical concerns such as mechanical
  stability and freedom from magnetic impurities." Site: "in Seattle, Washington at a latitude of
  47.7N". Table 3 gives the lab-fixed (aN, aW), solar and galactic-centre Be–Ti results; the
  space-fixed 8.8 × 10⁻¹⁵ bound is not restated, and no analysis of a general space-fixed direction
  or of a vertical component was found.
- **T. Damour, J. F. Donoghue, "Equivalence principle violations and couplings of a light dilaton",
  PRD 82, 084033 (2010), arXiv:1007.2792v2** (https://arxiv.org/pdf/1007.2792; read 2026-12-04:
  §§2–3 opening, §6, §7.1, §7.3, §8.2 and Table 1). §3, eq. (16): "α(φ) = (1 + deκφ)α = (1 + deϕ)α";
  eq. (13): "αA = ∂ ln[κmA(ϕ)]/∂ϕ"; §6: "In this section, we review the electromagnetic coupling,
  which is contained in the Lagrangian, i.e. the contribution αA(de) = de (α/mA) ∂mA/∂α (65)"; "The
  electromagnetic binding is known from the semi-empirical mass formula E1 = ac Z(Z − 1)/A^{1/3} (68)
  with ac = 0.717 MeV. These combine to yield αA(de) = deFA[−1.4 + 8.2 Z/A + 7.7 Z(Z − 1)/A^{4/3}] ×
  10−4 (69)"; §7.1, eq. (72) "δαA = [(dm̂ − dg)Qm̂ + (dδm − dg)Qδm + (dme − dg)Qme + deQe]A" "where
  Qka can be thought of as the 'dilaton charge' coupled to the parameter ka", eq. (76) Qe as in (69)
  without de; §7.3, eq. (88) "Q′e = +7.7 × 10−4 Z(Z − 1)/A^{4/3}"; Table 1 caption "Approximate
  EP-violating 'dilaton charges' for a sample of materials. These charges are averaged over the
  (isotopic or chemical, for SiO2) composition."; rows "Be 9 4 17.40 ×10−3 0.494 ×10−3", "Ti 47.9 22
  10.28 ×10−3 2.04 ×10−3" (columns A, Z, −Q′m̂, Q′e); §8.2: "the current best Eotwash comparison
  concerned Be and Ti, i.e. (using Table 1) the 'charge' vector QTiBe = (7.11, 1.55) × 10−3".
  (Equations from the UTF-8 PDF extraction; fraction layout reconstructed.) Use: EM-A1.8.
- **J. R. Melcher, *Continuum Electromechanics* (MIT Press, Cambridge MA, 1981), ch. 3**, MIT
  OpenCourseWare RES.6-001 (Spring 2009), chapter 3 PDF (https://ocw.mit.edu/courses/res-6-001-continuum-electromechanics-spring-2009/880913e53f7d61325f5a46866ccab728_chap03_100.pdf;
  read 2026-12-04, equations checked on the rendered page). §3.7 "Electric Korteweg-Helmholtz Force
  Density", p. 3.12: "Incompressible and Electrically Linear: For an incompressible material having
  the constitutive law D = ε₀(1 + χe)E ≡ εE (20) the susceptibility χe is conserved by a volume of
  fixed identity." … "it follows that the force density of Eq. 19 specializes to F = ρfE − ½E²∇ε
  (22)"; and, for susceptibility depending on mass density, "F = ρfE − ½E²∇ε + ∇[½ρ(∂ε/∂ρ)E²] (24)
  Because the last term is associated with volumetric changes in the material, it is called the
  electrostriction force density." Same page: "Two force densities differing by the gradient of a
  scalar pressure will give rise to the same incompressible deformations." §3.11, p. 3.19:
  "T_ij = E_iD_j − δ_ijW′ (2) where, in the case of a linearly polarized dielectric, the coenergy
  density W′ is simply εE²/2." Use: the dielectric example of EM-A1.3. (Landau–Lifshitz, Jackson,
  Griffiths and Zangwill were not accessed: not freely available.)
- **King et al. 2012; Wilczynska et al. 2020; Lange et al. 2021; Touboul et al. 2022;
  Berengut–Flambaum 2012**: abstracts only (arXiv API, 2026-12-03), quoted in Bounds. Bodies not
  read.
- **Colladay–Kostelecký 1998; Kostelecký–Lehnert–Perry 2003; Kostelecký–Russell data tables
  arXiv:0801.0287v19**: read in arXiv HTML by a fetch subagent (KLP in full; Colladay–Kostelecký
  through the start of §III; the data tables through §IV Table P82), quoted in Bounds.
- **Evans, *Partial Differential Equations*, §8.6.2** (cited by PDEAtlas for the energy–momentum
  identity): not accessed.
- **Not accessed:** Dicke's original papers, the full MICROSCOPE paper, Landau–Lifshitz (and
  Jackson, Griffiths, Zangwill) on the dielectric force (Melcher used instead), ultralight-field
  (oscillating background) searches.
- **Search scope for the citation unit (2026-12-04, issue #326).** PDFs of arXiv:0712.0607v1,
  arXiv:1207.2442v1 and arXiv:1007.2792v2 downloaded from arxiv.org/pdf and read in full text
  (pdftotext); Melcher ch. 3 downloaded from MIT OpenCourseWare (found by a web search for the
  Korteweg–Helmholtz force density) and its eqs (3.7.22) and (3.11.2) checked on the rendered page.
  Nothing else was searched in this unit; no novelty claim depends on it.

### Search scope for Lean formalizations (2026-12-03)

- **Mathlib** (local copy, commit 31ce06ea of 19 Nov 2026): `grep -rliE
  "energy.?momentum|stress.?tensor|euler.?lagrange"` over `Mathlib/`: no files ("noether" matches
  only Noetherian rings).
- **Physlib** (leanprover-community/physlib), `gh search code`: "energy-momentum tensor": only
  `docs/references.bib`; "explicit dependence": none; "stress tensor": fluid-dynamics files only;
  "Noether": `Physlib/ClassicalMechanics/Lagrangian/API-map.md` lists Noether's theorem for
  autonomous Lagrangian systems and the conservation of momentum as "[TODO]";
  `PhyslibAlpha/ClassicalMechanics/MomentMap/Basic.lean` proves Souriau's Noether theorem for affine
  symplectic actions (Hamiltonian flows), not a field-theory stress tensor.
- **GitHub** (`gh search code "Noether current" --language lean`, `"canonical stress tensor"`,
  `"energy momentum tensor"`): **lean-dojo/PDEAtlas** (Apache-2.0, pushed 2026-12-02, unrefereed),
  `PDE/CalculusOfVariations/Noether/EnergyMomentum.lean` and `Translation.lean`: defines
  `energyMomentumTensor` (convention "L δᵢⱼ − Σₖ L_{Pₖᵢ} ∂ⱼuₖ", i.e. −Θ) for L(P, z, x) and proves
  `divergence_energyMomentum_of_translation` (if L is invariant under small translations in
  coordinate j, column j is divergence-free at an Euler–Lagrange point; hypotheses `ContDiffAt ℝ 2`)
  and `divergence_energyMomentum` (L independent of x). This is the invariant direction of EM-A1.5
  in Lean. The files read do not state the identity with the explicit term (div = ∓∂L/∂x) for
  non-invariant L, nor anything electrostatic. Also: gustavdelius/integrable_defects,
  lilalittle/asymmetric-tensor (not opened).
- **Not searched:** Lean Zulip, arXiv for Lean + Noether, AI-result trackers (not applicable:
  classical, no novelty claim).
- **Verdict:** classical; a Lean proof of EM-A1.1–EM-A1.4 (the identity with the explicit term, and
  the electrostatic converse) was not found in the works searched (Mathlib, Physlib, GitHub code
  search above, 2026-12-03). The translation-invariant direction for general first-order Lagrangians
  is in Lean in PDEAtlas (unrefereed).

## Still open

- The bodies of Schlamminger et al. (2008) and Wagner et al. (2012) do not show how the 95%
  "any direction" bound treats the component along the Earth's axis (no sidereal modulation), and
  name no alloy or purity for the test bodies. A later Eöt-Wash paper with the full space-fixed
  analysis, if one exists, was not searched for.
- (Δf) is now below the cited Damour–Donoghue contrast 1.55 × 10⁻³ by a factor of about 1.5; those
  charges are approximate, with no error bar given. (S) is an assumption.
- Several backgrounds, or a background coupling to a form of energy that Be and Ti hold equally:
  no bound found in the works searched.
- Non-uniform or time-dependent backgrounds (oscillating "constants"): not treated; overlaps A6.
- Model (P) treats bodies as point masses with mass = total energy/c²; the field-level identity
  (EM-A1.1–A1.5) does not need it, the ceiling does.
- Whether constant-coefficient SME bounds say anything for row A7 is for that row.

## Review

**2026-12-04, reviewer's review of PR #329** (nine findings; each fixed or rebutted):

1. BLOCKER, LEDGER headline dropped the κ and (Δf), (S) conditions. Fixed: LEDGER result summary,
   EM-A1.11 (notes ledger and LEDGER) and the first Log entry now say "single static uniform
   background to which Be and Ti respond with contrast κ < 1.14 × 10¹¹; numbers for ∇ln α under
   (Δf), (S)". Significance refers to the Verdict, which already carried both conditions.
2. Lean-target converse sketch said ρ = 0 for constant E. Fixed (checked: with E ≡ e,
   ρ = Σ_j e_j ∂_{x_j}[L_s(|e|²/2, x)], nonzero when L depends on x): the divergence is
   ρe_i − L_{x_i}; the hypothesis says it equals ρe_i, so L_{x_i} = 0.
3. Converse mislabelled "(c) ⇒ (a)"; Lean data assume C² on ℝ × ℝ³. Fixed: relabelled "(b)
   restricted to affine Φ ⇒ (a)"; the Lean target now states that Ω = ℝ³ and L ∈ C²(ℝ × ℝ³) is an
   extra hypothesis of that version and gives the `ContDiffOn` form faithful to (L), for #325.
4. Hypothesis (L) relied on a Taylor extension in s that need not be C² in x. Fixed: (L) is now
   "C² on an open set containing [0, ∞) × Ω", taken as a hypothesis. Downstream checked: the
   proofs use only joint C¹ of L, L_s near the points (I(x), x) with s ≥ 0 (Theorem A1.1, Corollary
   A1.2 on s ∈ [0, δ], Theorem A1.3 with s ≥ 0); none used the extension argument.
5. Sign in the proof of Proposition A1.6. Fixed (checked: a_E − a_dev = c²Σ(f_dev − f_E)∇λ): the
   formula is the apparent force on the device in the Earth frame, m_dev(a_dev − a_E); the support
   supplies its negative. The stated formula and all consequences are unchanged.
6. Significance's 1.8 × 10⁻¹¹ N lacked its conditions. Fixed: "for the reference device and a
   gradient of α, under assumptions (Δf) and (S)".
7. Verdict's universal-background bullet. Fixed: "in model (P)".
8. Consistency check needs L_tot ∈ C². Fixed: stated for ρ ∈ C²(Ω).
9. Labels. Fixed: EM-A1.12 gains [numerical: exact arithmetic, 1 GLyr = 9.4607 × 10²⁴ m]
   (rechecked: 1.1 × 10⁻⁶ / 9.4607 × 10²⁴ = 1.163 × 10⁻³¹ m⁻¹; ratio to 9.79 × 10⁻²⁹ is 842);
   Tong narrowed to eqs (1.41)–(1.42); Uzan narrowed to eqs (11), (13), (14); Kostelecký–Lehnert–Perry
   locator found in the arXiv HTML (2026-12-04): first quote from the abstract, the other two from
   the unnumbered opening text of the body (the HTML has no numbered sections or theorems). Changed
   in the notes (text and claims ledger) and LEDGER.

## Log

- 2026-12-03: Row A1 unit (#315), branch `agent/ndesmo/electrostatic-momentum-a1-background`. Wrote
  the modified statement (L(I, x), prescribed background), the identity ∂_jT_ij = ρE_i − ∂L/∂x_i|
  with box and whole-space forms, the electrostatic converse (budget closes for all fields iff no
  explicit x_i dependence), the general first-order field-theory identity (consistent with the base
  theorem by treating the external charge as a background), the point-body form and the lab-frame
  switchable force (depends on stored energy, not power; zero for universal couplings). Bound:
  Eöt-Wash space-fixed Be–Ti differential acceleration < 8.8 × 10⁻¹⁵ m s⁻² (95%), transferred to
  |∇ ln α| ≤ 9.79 × 10⁻²⁹ m⁻¹ with an SEMF sensitivity estimate; reference device ≤ 1.76 × 10⁻¹¹ N
  (whole rest energy switching) or ≤ 1.69 × 10⁻²⁰ N (1 kW for a day); closed for ≥ 1 mN within
  model class (P) (single static uniform background with Be–Ti contrast κ < 1.14 × 10¹¹; α numbers
  under (Δf), (S); qualifier added 2026-12-04 after review), no bound found outside it. Context: quasar dipole, clock drift, MICROSCOPE, SME
  (constant coefficients conserve momentum: row A7). Fetch subagents were blocked from arxiv.org,
  damtp and wikipedia except for the SME papers; abstracts and two PDFs were read directly. Lean
  search: Mathlib, Physlib, GitHub; PDEAtlas has the invariant Noether direction in Lean.
- 2026-12-03: Filed #325 (Lean: EM-A1.1, EM-A1.4) and #326 (citations) under #312; follow-ups #327 (other backgrounds) and #328 (/literature fetch fallback).
- 2026-12-04: Answered the reviewer's review of PR #329 (nine findings, all fixed; Review): headline
  qualifiers (κ, (Δf), (S)) restored in LEDGER and Significance; hypothesis (L) now C² on an open set
  containing [0, ∞) × Ω; sign wording in the proof of Proposition A1.6; Lean-target converse
  relabelled and its ρ ≠ 0 corrected, extra hypothesis of the Lean version stated; label locators
  narrowed (Tong, Uzan) or located (Kostelecký–Lehnert–Perry); EM-A1.12 arithmetic label added.
- 2026-12-04: Citation unit (#326), branch `agent/ndesmo/electrostatic-momentum-a1-citations`.
  Read the full texts of Schlamminger et al. (2008) and Wagner et al. (2012): the balance measures
  horizontal (North, West) components; sky-fixed signals are fitted with solar or sidereal
  modulation and free instrument offsets; the 8.8 × 10⁻¹⁵ m s⁻² "any direction" bound is stated but
  not derived in the text, and its treatment of the axis-parallel component is not shown; test
  bodies 4 Be + 4 hollow Ti, no alloy named. EM-A1.9 label now cites abstract and body p. 4 (test
  bodies p. 1), with that caveat in the claim. EM-A1.8 now rests on Damour–Donoghue (2010), whose
  Q_e = ∂ ln m_A/∂ ln α gives Be 0.494 × 10⁻³, Ti 2.04 × 10⁻³ (Table 1; contrast 1.55 × 10⁻³), and
  Wagner et al. Table 1 (Q_e = 0.00072, 0.00228); the SEMF estimate (contrast 1.54 × 10⁻³) agrees
  and is kept as a cross-check. (Δf) ≥ 1.0 × 10⁻³ kept as a margin, so no downstream number changed.
  EM-A1.3: the dielectric example checked against Melcher, *Continuum Electromechanics*, eqs
  (3.7.22) and (3.11.2) (Korteweg–Helmholtz force density F = ρ_fE − ½E²∇ε; stress tensor
  E_iD_j − δ_ijW′). Labels changed in the notes ledger and LEDGER; no docs page exists yet.
