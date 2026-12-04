# NOTES: loophole map row A2, "Isolation: fields decay at infinity" (radiation)

Owner-proposed problem #312, row A2, sub-issue #316. Slug `electrostatic-momentum-a2`. Unit for
row A2 (notes), 2026-12-03. Base notes (notation T_ij, L, I; the reference device): PR #314,
`notes/electrostatic-momentum.md` (not yet merged when this was written).

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical ± err],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

**Nothing here is new physics.** That a radiating body feels a recoil of at most (radiated power)/c
is classical. What this file adds is the exact statement with every hypothesis visible, and the
number it gives for the reference device. Novelty is at most: *classical result; a Lean proof of
EM-A2.4 (|Tv| ≤ u|v|), of EM-A2.6 over ℝ³ (|S| ≤ cu) or of EM-A2.10 (|⟨F⟩| ≤ P_rad/c) was not
found in the works searched (2026-12-04)*; Lean proofs of related statements do exist (Search
scope, below).

## Statement

### Significance (row A2 of #312)

The base Corollary of #312 (no static self-force) assumes |E| = o(|x|⁻¹): the fields die off fast
enough that no momentum leaves through a large sphere. Row A2 drops this. The question is how much
force an isolated device can get from fields that do reach infinity, the main case being
electromagnetic radiation it emits. Answer, under the hypotheses below: at most P_rad/c on time
average, where P_rad ≤ P_in is the power it radiates. For the reference device this is ≈ 3.34 μN,
about 300 times below the 1 mN threshold of #312. **Row A2 would be closed as a loophole for
≥ 1 mN (pending review)**: this is conditional on [own argument, unreviewed] EM-A2.10 and EM-A2.14,
and holds only under the hypotheses stated (isolation, flat-space Maxwell, internal non-EM forces
summing to zero, periodic steady state, (H-rad), energy conservation (E1)–(E4)), each of which
another row of the map relaxes; see "What this row does not cover". It bounds the electromagnetic
force only (Theorem A2.9).

### Setting

- SI units. ε₀, μ₀ > 0, c := (ε₀μ₀)^(−1/2). ℝ³ with the Euclidean dot product; B_R := {|x| < R},
  ∂B_R the sphere, n(x) := x/|x| the outward unit normal, dS surface measure.
- **Fields.** E, B ∈ C¹(ℝ³ × ℝ, ℝ³). **Sources** ρ ∈ C(ℝ³ × ℝ), J ∈ C(ℝ³ × ℝ, ℝ³), and the
  vacuum (microscopic) Maxwell equations hold everywhere:
  ∇·E = ρ/ε₀, ∇·B = 0, ∇×E = −∂_t B, ∇×B = μ₀J + μ₀ε₀ ∂_t E.
- **Device (isolation of matter).** There is R₀ > 0 with ρ(·, t) = 0 and J(·, t) = 0 outside B_{R₀}
  for all t: nothing is expelled, and no matter outside B_{R₀} is there to push on. **No decay of
  E, B is assumed**: this is the change that defines row A2.
- **Force on matter.** f := ρE + J×B (Lorentz force density) and F(t) := ∫_{ℝ³} f(x, t) dx
  = ∫_{B_R} f dx for any R ≥ R₀. This is the total electromagnetic force on the device; the
  device's non-electromagnetic internal forces are assumed to cancel in the sum (they are a stress
  divergence; relaxing this is row A4).
- **Field quantities** (same sign convention as the base notes: force on matter inside = ∮ T n):
  - T_ij := ε₀(E_iE_j − ½δ_ij|E|²) + μ₀⁻¹(B_iB_j − ½δ_ij|B|²) (Maxwell stress; at B = 0 this is the
    base notes' T for L = ε₀I);
  - u := ½ε₀|E|² + (2μ₀)⁻¹|B|² (energy density);
  - g := ε₀ E×B (momentum density); S := μ₀⁻¹ E×B = c² g (Poynting vector);
  - G_R(t) := ∫_{B_R} g dx (field momentum in B_R); U_R(t) := ∫_{B_R} u dx (field energy in B_R).
- **Time averages.** ⟨h⟩ := (1/τ)∫₀^τ h(t) dt. "Periodic steady state" means E, B, ρ, J are all
  τ-periodic in t for some τ > 0.

Sign conventions: Wikipedia's σ_ij (quoted below) equals our T_ij; Tong's σ_ij (base notes) is −T_ij.
In the relativistic stress-energy tensor the spatial block is −T (Wikipedia: "appear, negated").

### Theorem A2.1 (momentum budget with fields reaching infinity)

Assume the Setting. Then:

1. **Local law.** ∂_j T_ij − ∂_t g_i = f_i on ℝ³ × ℝ.
2. **Ball.** For every R > R₀ and every t,

   F(t) = ∮_{∂B_R} T(x, t) n(x) dS − (d/dt) G_R(t).

   The extra term, relative to the base Corollary, is the momentum flux ∮_{∂B_R} T n dS through a
   sphere outside the device, together with the change of field momentum inside it.

**Proof of 1** [standard: Tong, *Electromagnetism*, ch. 5 PDF, §5.6.1, eqs (5.46)–(5.48), p. 129,
quoted in Literature below (Tong's σ_ij = −T_ij, Tong's P = g); corroborated by Wikipedia, quoted
below] + [own argument, unreviewed, elementary: the derivation, written out].
Product rule: ∂_j(E_iE_j) − ½∂_i|E|² = (∇·E)E_i + ((E·∇)E − ∇½|E|²)_i = (∇·E)E_i − (E×(∇×E))_i, and
the same for B. With the Maxwell equations,
ε₀[(∇·E)E − E×(∇×E)] = ρE + ε₀ E×∂_tB, and
μ₀⁻¹[(∇·B)B − B×(∇×B)] = −B×J − ε₀ B×∂_tE = J×B + ε₀ ∂_tE×B.
Summing, ∂_jT_ij = f_i + ε₀(∂_tE×B + E×∂_tB)_i = f_i + ∂_t g_i. ∎

**Proof of 2** [own argument, unreviewed, elementary]. Fix t. Integrate part 1 over B_R. The
divergence theorem on the ball (vector field x ↦ (T_i1, T_i2, T_i3), C¹ on a neighbourhood of the
closed ball) gives ∫_{B_R} ∂_jT_ij = ∮_{∂B_R} T_ij n_j dS. Since g is C¹ in (x, t), differentiation
under the integral over the compact closed ball gives ∫_{B_R} ∂_t g = (d/dt)G_R. Finally
∫_{B_R} f = F(t) because f = 0 outside B_{R₀}. ∎ (For Lean, the same holds for cubes Q_R ⊃ B_{R₀}
using Mathlib's box divergence theorem, as in the base notes; only the ball version is used below.)

### Corollary A2.2 (static case: the extra term is the stress flux at infinity)

Assume the Setting with E, B independent of t. Then for every R > R₀,

  F = ∮_{∂B_R} T n dS, hence F = lim_{R→∞} ∮_{∂B_R} T n dS (a constant sequence).

Moreover (with Lemma A2.4.1, |Tn| ≤ u):
- (a) if |E|, |B| = o(|x|⁻¹), then F = 0 (this recovers the base Corollary for Maxwell, now with B);
- (b) **a static device with F ≠ 0 has infinite field energy:** ∮_{∂B_R} u dS ≥ |F| for every
  R > R₀, so ∫_{R₀<|x|<R} u dx ≥ |F|(R − R₀) → ∞.

Labels: the identity [own argument, unreviewed, elementary] (Theorem A2.1.2 with d/dt G_R = 0);
(a), (b) [own argument, unreviewed, elementary]. Proof of (a): |F| ≤ ∮|Tn| ≤ ∮ u ≤ 4πR² sup_{∂B_R} u,
and R² sup_{∂B_R} u → 0. Proof of (b): |F| = |∮ Tn| ≤ ∮ |Tn| ≤ ∮ u; integrate in the radius
(coarea in spherical coordinates). ∎ Reading: in the static case the only way out of the base
Corollary is a field whose energy grows without bound with the radius, which no device with a
finite energy store can set up. So for a device the live case of row A2 is time-dependent fields,
i.e. radiation.

### Lemma A2.4 (pointwise algebra of the Maxwell stress)

Let E, B ∈ ℝ³ (one point, one time), T, u, g, S as in the Setting. Then:

1. **Operator bound.** |T v| ≤ u |v| for every v ∈ ℝ³, with equality for every v ⊥ E, v ⊥ B (such
   v ≠ 0 exist in ℝ³), where T v = −u v. So ‖T‖_op = u exactly.
2. **Eigenvalues.** As a multiset, the eigenvalues of T are {−u, +√(u² − |S|²/c²),
   −√(u² − |S|²/c²)}. When E × B ≠ 0, the eigenvalue −u belongs to the line (span{E, B})^⊥ =
   ℝ(E × B) and the two eigenvalues ±√(u² − |S|²/c²) belong to the plane span{E, B}. When
   E × B = 0 (E, B parallel, or one of them 0), S = 0 and the multiset is {u, −u, −u}; span{E, B}
   is then a line or {0}, so the description by planes does not apply. In particular **the eigenvalues are
   ±u, i.e. {u, −u, −u}, iff E × B = 0**, and for a null field (|E| = c|B|, E ⊥ B) they are
   {−u, 0, 0}. (So "the eigenvalues of the Maxwell stress are ±u" is true only when S = 0; what is
   true in general is ‖T‖_op = u.)
3. **Energy flux bound.** |S| ≤ c u, and so |g| = |S|/c² ≤ u/c; equality iff |E| = c|B| and E ⊥ B.
4. **Outgoing null field.** If E·n = 0 and B·n = 0 for a unit vector n, then T n = −u n. If moreover
   |E| = c|B|, E ⊥ B and S·n ≥ 0, then S = c u n and S·n = c u, so

   T n = −(S·n / c) n,

   i.e. the momentum carried out through a surface element with normal n is (energy carried out)/c,
   directed along n. The hypotheses hold when E = c B × n and B·n = 0 (then B = c⁻¹ n × E).

Labels: 1, 4 [own argument, unreviewed, elementary]; 2 [standard: classical, source not fetched] +
[own argument, unreviewed, elementary: derivation written out], corroborated by Wikipedia's
eigenvalue formula (quoted below; Wikipedia is not counted as a standard source); 3 [standard:
classical, source not fetched] + [own argument, unreviewed, elementary: derivation written out].
The Lean target below is 1, 3 and 4.

**Proofs.** Put B′ := cB, so μ₀⁻¹ = ε₀c² gives μ₀⁻¹ B_iB_j = ε₀ B′_iB′_j and u = ½ε₀ s with
s := |E|² + |B′|². Then T v = ε₀ (a E + b B′ − ½ s v), a := E·v, b := B′·v.

1. Write M v := aE + bB′. Then |T v|²/ε₀² = |Mv|² − s(Mv·v) + ¼s²|v|², and Mv·v = a² + b², so it
   suffices that |Mv|² ≤ s(a² + b²). With p := E·B′:
   s(a² + b²) − |Mv|² = a²|B′|² + b²|E|² − 2abp ≥ a²|B′|² + b²|E|² − 2|a||b||E||B′|
   = (|a||B′| − |b||E|)² ≥ 0, by Cauchy–Schwarz |p| ≤ |E||B′|. Hence |Tv| ≤ ½ε₀ s|v| = u|v|. For
   v ⊥ E, B: a = b = 0 and T v = −u v. ∎
2. M = E⊗E + B′⊗B′ is symmetric positive semidefinite with range in span{E, B′}, so it has an
   eigenvector w ⊥ E, B′ with eigenvalue 0, and the other two eigenvalues λ₁, λ₂ have
   λ₁ + λ₂ = tr M = s and λ₁λ₂ = (sum of 2×2 principal minors of M) = |E|²|B′|² − p² = |E×B′|²
   (Lagrange's identity). T = ε₀(M − ½s Id) has eigenvalues −½ε₀s = −u (on w) and ε₀(λ_k − ½s)
   = ±½ε₀(λ₁ − λ₂) = ±½ε₀√(s² − 4|E×B′|²) = ±√(u² − ε₀²|E×B′|²), and ε₀|E×B′| = ε₀c|E×B| = |S|/c.
   Wikipedia's ±√((½ε₀|E|² − (2μ₀)⁻¹|B|²)² + (ε₀/μ₀)(E·B)²) is the same number (expand and use
   Lagrange's identity). ∎
3. |S| = μ₀⁻¹|E×B| ≤ μ₀⁻¹|E||B| = ε₀c|E||B′| ≤ ε₀c·½(|E|² + |B′|²) = c u (AM–GM); equality iff
   |E×B| = |E||B| (E ⊥ B) and |E| = |B′|. And |g| = |S|/c² ≤ u/c. ∎
4. T n = ε₀(E·n)E + μ₀⁻¹(B·n)B − u n = −u n. With E, B ⊥ n and E ⊥ B, E × B is orthogonal to
   E, B (and parallel to n, since a vector ⊥ to both E and B lies along n when E, B, n are
   pairwise orthogonal and E, B ≠ 0; if E = 0 or B = 0 then |E| = c|B| forces both 0, S = 0, u = 0),
   so E×B = ±|E||B| n and S·n = ±μ₀⁻¹|E||B|. With |E| = c|B|: μ₀⁻¹|E||B| = ε₀c|E|² and u = ε₀|E|²,
   so S·n ≥ 0 gives S = c u n. If E = cB×n with B·n = 0: E·n = 0, |E| = c|B|, E·B = 0, and
   E×B = c(B×n)×B = c(|B|²n − (B·n)B) = c|B|²n, so S·n ≥ 0. ∎

### Theorem A2.3 (time average: the field-momentum term drops out)

Assume the Setting and R > R₀. Then for every τ > 0,

  ⟨F⟩ = ⟨∮_{∂B_R} T n dS⟩ − (G_R(τ) − G_R(0))/τ,

and |G_R(t)| ≤ U_R(t)/c. Hence:
- in a **periodic steady state**, ⟨F⟩ = ⟨∮_{∂B_R} T n dS⟩ for every R > R₀;
- if the field energy in B_R is bounded, sup_t U_R(t) ≤ U̅, then
  |⟨F⟩ − ⟨∮_{∂B_R} T n dS⟩| ≤ 2U̅/(cτ) → 0 as τ → ∞.

Labels: [own argument, unreviewed, elementary]. Proof: integrate Theorem A2.1.2 over [0, τ];
|G_R| ≤ ∫|g| ≤ ∫u/c by Lemma A2.4.3. ∎ (Transient impulses are allowed: over any interval the
impulse not accounted for by the flux is at most (U_R(0) + U_R(τ))/c, the stored field energy / c.)

### Poynting's theorem and the radiated power

**Lemma A2.5** [standard: Tong, *Electromagnetism*, ch. 5 PDF, §5.6.1, eq. (5.45), p. 128, quoted
in Literature below] + [own argument, unreviewed, elementary: derivation written out]. In the
Setting, ∂_t u + ∇·S = −J·E. Proof: ∂_t u = ε₀E·∂_tE + μ₀⁻¹B·∂_tB
= E·(μ₀⁻¹∇×B − J) − μ₀⁻¹B·(∇×E), and ∇·(E×B) = B·(∇×E) − E·(∇×B). ∎

Consequence: in a periodic steady state, the radiated power

  P_rad := ⟨∮_{∂B_R} S·n dS⟩ = ⟨−∫_{B_{R₀}} J·E dx⟩

does not depend on R > R₀ (integrate Lemma A2.5 over B_R and over [0, τ]; ⟨dU_R/dt⟩ = 0 by
periodicity) [own argument, unreviewed, elementary]. It is the time-averaged power the matter hands
to the field.

### Theorem A2.6 (radiation thrust ceiling: |⟨F⟩| ≤ P_rad/c)

Assume the Setting, a periodic steady state, and:

- **(H-rad) asymptotically outgoing radiation.** There are radii R_k → ∞ such that
  δ_k := ⟨∮_{∂B_{R_k}} |T n + u n| dS⟩ → 0 and ε_k := ⟨∮_{∂B_{R_k}} |u − S·n/c| dS⟩ → 0.

Then

  ⟨F⟩ = −(1/c) lim_{k→∞} ⟨∮_{∂B_{R_k}} (S·n) n dS⟩   and   |⟨F⟩| ≤ P_rad / c.

The force is the recoil from the net momentum the radiation carries away.

**Proof** [own argument, unreviewed, elementary]. By Theorem A2.3, ⟨F⟩ = ⟨∮_{∂B_{R_k}} T n⟩ for every
k. Write T n = −u n + (Tn + un) and u = S·n/c + (u − S·n/c). Then
|⟨F⟩ + (1/c)⟨∮ (S·n) n⟩| ≤ δ_k + ε_k → 0, which is the first claim. For the second,
|⟨F⟩| ≤ |⟨∮ u n⟩| + δ_k ≤ ⟨∮ u⟩ + δ_k ≤ ⟨∮ S·n⟩/c + ε_k + δ_k = P_rad/c + ε_k + δ_k (u ≥ 0;
P_rad independent of R by Lemma A2.5). Let k → ∞. ∎

**Proposition A2.7 (a sufficient condition for (H-rad))** [own argument, unreviewed, elementary].
Suppose there are R₁ > R₀, K ≥ 0 and a field E^rad on {|x| ≥ R₁} × ℝ such that, at every (x, t)
with |x| ≥ R₁ and n = x/|x|, with B^rad := c⁻¹ n × E^rad (a definition, not a hypothesis):
E^rad·n = 0, |E^rad| ≤ K/|x|, and |E − E^rad| + c|B − B^rad| ≤ K/|x|².
Then (H-rad) holds for every sequence R_k → ∞, with δ_k, ε_k = O(1/R_k).

Proof: from the definition, B^rad·n = 0 and |cB^rad| = |n × E^rad| = |E^rad| ≤ K/|x| (as
E^rad ⊥ n), and c B^rad × n = (n × E^rad) × n = E^rad − (E^rad·n) n = E^rad. So (E^rad, B^rad)
satisfies the variant hypotheses of Lemma A2.4.4 (E = cB × n, B·n = 0), hence Tn + un and
u − S·n/c vanish for (E^rad, B^rad). Both are quadratic in (E, cB) with coefficients depending
only on ε₀ and n; write Q for either. For a quadratic form, |Q(a + d) − Q(a)| ≤ C(2|a||d| + |d|²)
with C depending only on ε₀. With a = (E^rad, cB^rad), |a| ≤ 2K/R, and d = (E − E^rad, c(B − B^rad)),
|d| ≤ K/R², at |x| = R ≥ R₁ the values for (E, B) are at most C(4K²/R³ + K²/R⁴) ≤ C′K²/R³ in
absolute value, with C′ depending only on ε₀ and R₁ (K²/R⁴ ≤ K²/(R₁R³)). Integrating over a sphere
of area 4πR² gives O(1/R), uniformly in t, so also after time-averaging. ∎ (Fixed 2026-12-04 after
review: the earlier form took B^rad as a second field with E^rad = c B^rad × n, which leaves B^rad·n
and the size of B^rad free; see Review, finding 1.)

The hypothesis is the usual "radiation zone" form: a 1/R transverse outgoing part plus a remainder
decaying like 1/R² (this includes a Coulomb field of net charge, O(1/R²), and static dipole fields).
That bounded periodic sources produce fields of this form is the standard multipole picture, but it
is **not** proved or cited here: it is a hypothesis of Theorem A2.6. (A Lean development of the
leading-order far field of the retarded potential of a localized current, in units with c = 1,
uniformly for retarded time in a compact set, exists in x-oai/ProjectAinos,
`Electrodynamics/Radiation/FarZone.lean`; it was opened but not built or checked by us, and is not
used here. See Search scope.) It also excludes incoming
radiation (e.g. from the laboratory walls): a device that absorbs incoming radiation is pushing on
its surroundings, which isolation rules out.

**Sharpness** [own argument, unreviewed, elementary]. The constant 1/c cannot be lowered by any
argument that uses only the angular distribution of the radiated power: |∫ n dμ| / ∫ dμ is 1 for a
point mass μ on the unit sphere and is at least cos θ for μ supported in a cap of angular radius θ
(θ < π/2). That Maxwell fields satisfying the hypotheses realise near-point-mass distributions is
not proved here (diffraction suggests θ ≳ wavelength / size), so this is not a proof that 1/c is
optimal for fields.

**Strictness** [own argument, unreviewed, elementary]. Assume Proposition A2.7 and, in addition,
that the time average q_R(n) := ⟨R² |E^rad(Rn, ·)|²⟩ converges, as R → ∞, uniformly in n ∈ S², to
a continuous function q. Then |⟨F⟩| < P_rad/c whenever P_rad > 0. Proof: write
p_R(n) := ⟨R² (S·n)(Rn, ·)⟩, so ∮_{∂B_R} ⟨(S·n) n⟩ dS = ∫_{S²} p_R(n) n dΩ and P_rad = ∫_{S²} p_R dΩ.
For the radiation part, |cB^rad| = |E^rad| and E^rad ⊥ B^rad give u^rad = ε₀|E^rad|² and
S^rad·n = c u^rad (Lemma A2.4.4); the quadratic-form estimate in the proof of Proposition A2.7
gives |S·n − S^rad·n| ≤ C″K²/R³, so |p_R(n) − cε₀ q_R(n)| ≤ C″K²/R → 0 and p_R → cε₀ q uniformly.
Hence P_rad = cε₀ ∫ q dΩ and, by Theorem A2.6, ⟨F⟩ = −ε₀ ∫ q n dΩ. Here q ≥ 0 is continuous, and
P_rad > 0 gives q > 0 on a nonempty open set of S², which contains two non-parallel directions, so
|∫ q n dΩ| < ∫ q dΩ (equality in |∫ q n| ≤ ∫ q |n| needs n to be one fixed direction q dΩ-almost
everywhere). So |⟨F⟩| < P_rad/c. ∎ (Replaced 2026-12-04 after review: the earlier hypothesis
"R E^rad converges uniformly to a continuous pattern" fails for outgoing waves, where
R E^rad(Rn, t) ≈ a(n, t − R/c) does not converge at fixed t; see Review, finding 6.)

### Dominant energy condition and other radiation channels

**Lemma A2.8 (DEC ⇒ momentum flux ≤ energy density)** [own argument, unreviewed, elementary]. Units
c = 1, signature (−, +, +, +), an orthonormal frame, T^{μν} a symmetric stress-energy tensor (T^{00}
energy density, T^{0i} momentum density = energy flux, Π_ij := T^{ij} momentum flux). If T satisfies
the dominant energy condition (DEC; Wikipedia, quoted below, writes "−T_ab Y^b" for every
future-pointing causal Y; we raise the first index with η and write the same vector as −T^a_b Y^b,
required to be future-pointing causal), then for every unit spatial n,
|Π n| ≤ T^{00} and |T^{0·}| ≤ T^{00}.

Proof: for Y = (1, ±n) (future null), W := −T^a_b Y^b has W⁰ = T^{00} ∓ T^{0j}n_j and
W^i = T^{i0} ∓ Π_ij n_j (with η = diag(−1, 1, 1, 1), T^a_0 = −T^{a0} and T^a_j = T^{aj}). Future causal
means W⁰ ≥ |W⃗|. So |T^{·0} − Πn| ≤ T^{00} − T^{0j}n_j and |T^{·0} + Πn| ≤ T^{00} + T^{0j}n_j; the
triangle inequality on the difference (resp. sum) gives 2|Πn| ≤ 2T^{00} (resp. 2|T^{0·}| ≤ 2T^{00}). ∎
For Maxwell, Π = −T (our T), and this is Lemma A2.4.1 and 3.

**DEC alone does not give the radiation bound** [own argument, unreviewed, elementary]: a static
field has zero energy flux and, by Lemma A2.4.1, momentum flux up to u. The bound |⟨F⟩| ≤ P/c needs,
in addition, that what crosses the far sphere is outgoing at speed c. The general form of (H-rad)
for any field is: the time-averaged far-field stress-energy is, up to an error whose sphere
integrals tend to 0, an **outgoing null dust** T^{μν} = w k^μ k^ν, k = (1, n), w ≥ 0. Then the
momentum flux through the sphere is Πn = w n and the energy flux is w, and the proof of Theorem A2.6
goes through verbatim: |⟨F⟩| ≤ P/c. Outgoing massive particles of speed v < c carry
|p| = (v/c²)E < E/c per unit energy, so they satisfy the same bound strictly.
[own argument, unreviewed, elementary, conditional on the null-dust (or massive-dust) far-field form.]

**Gravitational waves and neutrinos** [own argument, unreviewed, conditional]: if their far-zone
(effective) stress-energy has the outgoing null-dust form above, each channel obeys
|recoil| ≤ (its power)/c, and the recoils add: |⟨F_total⟩| ≤ Σ_ch P_ch/c. Here F_total is *not* the
F of the Setting (which is the electromagnetic force only): it is F plus, for each
non-electromagnetic channel, its recoil, defined as minus the time-averaged momentum flux of that
channel through the far sphere; P_ch ≥ 0 is the channel's time-averaged outgoing power. This
remark is not used in Theorem A2.9. Neither the far-zone form of the effective gravitational-wave
stress-energy nor that of neutrino fluxes was checked against a source here.

### Theorem A2.9 (the bound for row A2: input power; electromagnetic force only)

Assume Theorem A2.6 (Setting, periodic steady state, (H-rad)) and:

- (E1) the device draws energy from an internal store at time-averaged rate P_in (its "input power";
  for the reference device 1 kW);
- (E2) steady state: every other energy of the device (field energy U_R, kinetic, thermal) is
  periodic, so has zero time-averaged rate of change; no energy enters through ∂B_R;
- (E3) energy conservation: what the store gives up leaves through ∂B_R, split into channels ch
  (electromagnetic radiation, including waste heat as thermal radiation; any other carrier) with
  time-averaged outgoing powers P_ch, Σ_ch P_ch = P_in, the electromagnetic channel being P_rad;
- (E4) P_ch ≥ 0 for every channel other than the electromagnetic one (no channel brings energy in
  on time average). For the electromagnetic channel this is not an extra hypothesis: (H-rad) gives
  P_rad = c·⟨∮_{∂B_{R_k}} S·n/c⟩ ≥ c(⟨∮_{∂B_{R_k}} u⟩ − ε_k) ≥ −c ε_k → 0, so P_rad ≥ 0.

Then P_rad = P_in − Σ_{ch ≠ EM} P_ch ≤ P_in and, for the electromagnetic force F of the Setting,

  **|⟨F⟩| ≤ P_rad / c ≤ P_in / c.**

Theorem A2.9 bounds only F, the electromagnetic force on the device's charges and currents. If
other channels carry momentum away (neutrinos, gravitational waves), the device's total force also
contains their recoil, which the Setting does not define and A2.9 does not bound (see the
conditional remark above).

Labels: [own argument, unreviewed, elementary], conditional on (E1)–(E4) (energy conservation is a
physical assumption, not something proved here) and on (H-rad). Hypothesis checks:
a device fed through a cable is not isolated (the cable is matter outside B_{R₀}); the bound then
covers only the radiation channel, with P_rad ≤ (power delivered).

**Corroboration (encyclopedia and one measured case).** The relation thrust = (emitted power)/c for
a perfectly collimated emitter is the textbook "photon rocket" figure (Wikipedia, quoted below). The
Pioneer 10 analysis (Turyshev et al. 2012, quoted below) is a measured instance of radiation recoil:
it writes the recoil acceleration as a_th = η(Q/mc) with an efficiency factor η, "1 if the beam is
collimated", and finds η_rtg = 0.0104, η_elec = 0.406, i.e. thrust well below Q/c, consistent with
|F| ≤ P/c (the paper does not phrase it as a bound).

### Thrust ceiling for the reference device (iv)

Reference device (#312): mass 1 kg, size 10 cm, input power P_in = 1 kW, at rest in a laboratory.

- F_max = P_in/c = 1000 W / 299 792 458 m s⁻¹ = **3.3356 × 10⁻⁶ N ≈ 3.34 μN**
  [numerical ± 0, exact arithmetic: F_max = 1000/299 792 458 N exactly (c exact by SI definition);
  the decimals shown, 3.3356409519815205e-6 N and 3.34 μN, are roundings of it].
- Ratio to the threshold: 1 mN / F_max = c × 10⁻⁶ = 299.792458 exactly, shown as 299.79
  [numerical ± 0, exact arithmetic]; the ceiling is ≈ 300× below 1 mN. Acceleration of the 1 kg
  device: ≤ 3.34 × 10⁻⁶ m s⁻².
- The size (10 cm) and mass do not enter the bound.
- **Verdict for row A2 (pending review):** row A2 **would be closed as a loophole for ≥ 1 mN**,
  conditional on [own argument, unreviewed] EM-A2.10 and EM-A2.14, under their hypotheses:
  isolation (no matter outside B_{R₀}, nothing expelled, no incoming radiation), Maxwell's
  equations in flat space, internal non-electromagnetic forces summing to zero, periodic steady
  state, (H-rad), and energy conservation (E1)–(E4). Under these, no 1 kW device gets more than
  3.34 μN of time-averaged electromagnetic force from fields that reach infinity (recoil from
  non-electromagnetic channels is not covered; see Theorem A2.9). This is a ceiling, not a claim
  that any device reaches it; 3.34 μN is the ordinary photon-rocket thrust, which needs no new
  physics. "Not excluded" is not "possible".

### What this row does not cover

The ceiling rests on: Maxwell's equations in flat space (row A5 relaxes flat spacetime), no fields
beyond those whose far-field flux is outgoing null or massive dust (row A6: a new field coupling to
the Earth would let momentum go to the Earth, which is not "infinity"), no background that exchanges
momentum (rows A1, A7), internal non-electromagnetic forces summing to zero (row A4), and a
periodic steady state (a bounded-energy, non-periodic version of Theorems A2.6 and A2.9 is not
proved here; row A3 treats transients and hidden momentum; Theorem A2.3 bounds a transient's
unaccounted impulse by stored field energy / c). It also bounds only the electromagnetic force F,
not the recoil of non-electromagnetic radiation channels (Theorem A2.9).

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| EM-A2.1 Theorem A2.1.1, local law ∂_jT_ij − ∂_tg_i = ρE_i + (J×B)_i | [standard: Tong, *Electromagnetism*, ch. 5 PDF, §5.6.1, eqs (5.46)–(5.48), p. 129, quoted in Literature] + [own argument, unreviewed, elementary: derivation written out]; corroborated by Wikipedia "Maxwell stress tensor" | Statement |
| EM-A2.2 Theorem A2.1.2, F(t) = ∮_{∂B_R} T n dS − (d/dt)G_R for R > R₀, no decay assumed | [own argument, unreviewed, elementary] | Statement |
| EM-A2.3 Corollary A2.2: static ⇒ F = lim ∮_{∂B_R} Tn; o(\|x\|⁻¹) decay ⇒ F = 0; F ≠ 0 ⇒ ∫_{R₀<\|x\|<R} u ≥ \|F\|(R − R₀) | [own argument, unreviewed, elementary] | Statement |
| EM-A2.4 Lemma A2.4.1: \|Tv\| ≤ u\|v\|, equality for v ⊥ E, B (‖T‖_op = u) | [own argument, unreviewed, elementary] + [Lean] `ElectrostaticMomentumA2.stress_bound`, `stress_apply_of_perp` (squared form, #322) | Statement |
| EM-A2.5 Lemma A2.4.2: eigenvalues (multiset) −u, ±√(u² − \|S\|²/c²), on ℝ(E×B) and span{E, B} when E×B ≠ 0; equal to {u, −u, −u} iff E×B = 0 | [standard: classical, source not fetched] + [own argument, unreviewed, elementary: derivation written out]; corroborated by Wikipedia "Maxwell stress tensor", §Eigenvalue | Statement |
| EM-A2.6 Lemma A2.4.3: \|S\| ≤ c u, \|g\| ≤ u/c | [standard: classical, source not fetched] + [own argument, unreviewed, elementary: derivation written out] + [Lean] for \|S\| ≤ cu: `ElectrostaticMomentumA2.poynting_bound` (squared form, #322; \|g\| ≤ u/c not formalized) | Statement |
| EM-A2.7 Lemma A2.4.4: E·n = B·n = 0 ⇒ Tn = −un; with \|E\| = c\|B\|, E ⊥ B, S·n ≥ 0 ⇒ S = cun, Tn = −(S·n/c)n | [own argument, unreviewed, elementary] + [Lean] `ElectrostaticMomentumA2.outgoing_null_field`, variant `outgoing_null_field_of_eq_cross` (#322) | Statement |
| EM-A2.8 Theorem A2.3: ⟨F⟩ = ⟨∮Tn⟩ − ΔG_R/τ, \|G_R\| ≤ U_R/c; periodic ⇒ ⟨F⟩ = ⟨∮Tn⟩ | [own argument, unreviewed, elementary] | Statement |
| EM-A2.9 Lemma A2.5 (Poynting) and P_rad independent of R | [standard: Tong, *Electromagnetism*, ch. 5 PDF, §5.6.1, eq. (5.45), p. 128, quoted in Literature] + [own argument, unreviewed, elementary: derivation written out; P_rad independent of R] | Statement |
| EM-A2.10 Theorem A2.6: periodic + (H-rad) ⇒ ⟨F⟩ = −(1/c)lim⟨∮(S·n)n⟩, \|⟨F⟩\| ≤ P_rad/c | [own argument, unreviewed, elementary], conditional on (H-rad) | Statement |
| EM-A2.11 Proposition A2.7: radiation-zone form (E^rad·n = 0, \|E^rad\| ≤ K/\|x\|, B^rad := c⁻¹n×E^rad, remainder ≤ K/\|x\|²) ⇒ (H-rad) | [own argument, unreviewed, elementary]; that real sources have this form is not proved or cited | Statement |
| EM-A2.12 Sharpness: 1/c cannot be lowered by an argument using only the angular distribution of radiated power (realisability by Maxwell fields not proved); strict inequality when P_rad > 0 and ⟨R²\|E^rad(Rn,·)\|²⟩ converges uniformly in n to a continuous density | [own argument, unreviewed, elementary] | Statement |
| EM-A2.13 Lemma A2.8: DEC ⇒ \|Πn\| ≤ T⁰⁰; DEC alone does not give P/c; null-dust far field ⇒ P/c (also massive dust, GW and neutrinos if of that form) | [own argument, unreviewed, elementary], the last parts conditional on the far-field form | Statement |
| EM-A2.14 Theorem A2.9: \|⟨F⟩\| ≤ P_rad/c ≤ P_in/c under (E1)–(E4), F the electromagnetic force only | [own argument, unreviewed, elementary], conditional on energy conservation (E1)–(E4) and (H-rad) | Statement |
| EM-A2.15 Reference device: electromagnetic F ≤ 1000/299792458 N = 3.3356 μN; 1 mN is 299.79× larger; row A2 would be closed for ≥ 1 mN (pending review) | [numerical ± 0, exact arithmetic], conditional on [own argument, unreviewed] EM-A2.10 and EM-A2.14 and their hypotheses | Statement |
| EM-A2.16 Measured radiation recoil: Pioneer 10, a_th = η(Q/mc), η_rtg = 0.0104, η_elec = 0.406 | [preprint: Turyshev et al., arXiv:1204.2507v1, §II, eq. (1)] (read from the v1 HTML, the only arXiv version; abs page: "accepted to Phys. Rev. Letters", journal-ref Phys. Rev. Lett. 108, 241101 (2012); the published text was not compared) | Literature |
| Novelty | classical result; a Lean proof of EM-A2.4 (\|Tv\| ≤ u\|v\|), of EM-A2.6 over ℝ³ (\|S\| ≤ cu) or of EM-A2.10 (\|⟨F⟩\| ≤ P_rad/c) was not found in the works searched (Mathlib, Physlib, GitHub code and repository search; 2026-12-04). Lean proofs of related statements exist (x-oai/ProjectAinos: local momentum law, Poynting's theorem, box balances, and the variant of EM-A2.7; Eriksson repository: integer-vector \|S\| ≤ u) | Search scope |

## Lean target

Pure linear algebra, no analysis: Lemma A2.4 items 1, 3 and 4 (EM-A2.4, EM-A2.6, EM-A2.7). Stated on
`Fin 3 → ℝ` with the dot product `⬝ᵥ` (not Mathlib's sup norm) and Mathlib's cross product `×₃`, all
in squared form so no square roots appear. Parameters: `ε₀ μ₀ c : ℝ` with `0 < ε₀`, `0 < μ₀`,
`0 < c`, `c ^ 2 * ε₀ * μ₀ = 1`. For `E B : Fin 3 → ℝ` define

- `u := ε₀ / 2 * (E ⬝ᵥ E) + 1 / (2 * μ₀) * (B ⬝ᵥ B)`,
- `T v := (ε₀ * (E ⬝ᵥ v)) • E + (μ₀⁻¹ * (B ⬝ᵥ v)) • B - u • v` (this is the matrix T_ij acting
  on v),
- `S := μ₀⁻¹ • (E ×₃ B)`.

Statements:

1. **Stress operator bound** (EM-A2.4): `∀ v, T v ⬝ᵥ T v ≤ u ^ 2 * (v ⬝ᵥ v)`; and
   `E ⬝ᵥ v = 0 → B ⬝ᵥ v = 0 → T v = -u • v` (attainment; a nonzero such v exists, e.g.
   `v = E ×₃ B` when that is nonzero, otherwise any v ⊥ the line of E and B). The bound does not use
   dimension 3 or c (it holds in any real inner product space; c only enters through μ₀⁻¹ = ε₀c²
   in the proof).
2. **Poynting bound** (EM-A2.6): `S ⬝ᵥ S ≤ c ^ 2 * u ^ 2`.
3. **Outgoing null field** (EM-A2.7): for `n` with `n ⬝ᵥ n = 1`,
   `E ⬝ᵥ n = 0 → B ⬝ᵥ n = 0 → T n = -u • n`; and if moreover `E ⬝ᵥ B = 0`,
   `E ⬝ᵥ E = c ^ 2 * (B ⬝ᵥ B)` and `0 ≤ S ⬝ᵥ n`, then `S = (c * u) • n`, hence `S ⬝ᵥ n = c * u` and
   `T n = -((S ⬝ᵥ n) / c) • n`. Variant with the hypothesis `E = c • (B ×₃ n)` and `B ⬝ᵥ n = 0` in
   place of the last three. (Prior Lean work, found 2026-12-04: x-oai/ProjectAinos
   `Electrodynamics/PlaneWave.lean`, `transverse_stress`, proves in units with c = 1, ε₀ = 1 that
   `E · n = 0` and `B = n × E` give energy density |E|², Poynting vector |E|² n and their Maxwell
   stress −T = |E|² n nᵀ, i.e. this variant up to units. Opened, not built by us.)

Proof hints: item 1 is the identity
`u^2 (v⬝v) − Tv⬝Tv = ε₀²[(a²|B′|² + b²|E|² − 2ab p)]` with `a = E⬝v`, `b = c·(B⬝v)`, `p = c·(E⬝B)`,
then `2ab p ≤ 2|a||b||E||B′|` (Cauchy–Schwarz for `⬝ᵥ`) and a square; item 2 uses Lagrange's
identity (Mathlib: `cross_dot_cross` or the `‖a ×₃ b‖² = ‖a‖²‖b‖² − (a ⬝ᵥ b)²` form) and AM–GM;
item 3 uses `(B ×₃ n) ×₃ B = (B ⬝ᵥ B) • n − (B ⬝ᵥ n) • B` (Mathlib's `cross_cross` / BAC-CAB) for the
variant, and for the main form that E ×₃ B is ⊥ E, B (`dot_self_cross`, `dot_cross_self`) hence a
multiple of n when E, B, n are pairwise orthogonal and nonzero.

Optional second target (analysis, later): Theorem A2.1.2 on cubes via Mathlib's box divergence
theorem, as in the base notes' Lean plan, with the time derivative handled by
`hasDerivAt_integral_of_dominated_loc_of_deriv_le`.

## Literature

Quotes other than Tong's were read by fetch subagents on 2026-12-03; formulas are transcriptions of
rendered markup. Tong was re-fetched on 2026-12-04 (below).

- **D. Tong, *Electromagnetism*, University of Cambridge lecture notes, chapter "5. Electromagnetism
  and Relativity", §5.6 "More on Energy and Momentum", §5.6.1 "Energy and Momentum Conservation",
  pp. 127–129, eqs (5.44)–(5.48).** Chapter PDF
  https://davidtong.org/pdfs/teaching/electromagnetism/electro4.pdf (39 pages, PDF creation date
  26 Apr 2026), fetched 2026-12-04; text extracted by us with `pdftotext -layout`. Section and
  equation numbers were checked in the extracted text. The extraction lost minus signs, ∇, ∂ and the
  Greek letters σ, ρ, ε, so the formulas below are reconstructed (marked "reconstructed"); the prose
  is verbatim. (The file https://www.damtp.cam.ac.uk/user/tong/em/em.pdf, linked from
  https://www.damtp.cam.ac.uk/user/tong/em.html, is a different, 126-page "Lent Term, 2015" Part IB
  version whose chapter 5 ends at §5.5 "Epilogue"; it has no §5.6 and was not used.)
  - p. 128, before (5.45), verbatim: "This is the essence of Poynting's theorem that we derived in
    Section 4.4. This follows by taking the time derivative and using the Maxwell equations".
  - (5.45), reconstructed: ∂ℰ/∂t + ∇·S = −E·J with S = (1/μ₀) E × B, ℰ the energy density (5.44)
    ℰ = (ε₀/2)E² + (1/2μ₀)B². Verbatim after it: "In the absence of any external electric current,
    so J = 0, (5.45) tells us that energy in the electromagnetic field is conserved. However, if
    there are electric currents J =6 0 around, then the electric field does work on them, extracting
    energy from the field. That's the meaning of the right-hand side of (5.45)." ("=6" is the
    extraction of ≠.) The last sentence fixes the minus sign. This is our Lemma A2.5.
  - (5.46), reconstructed: P = (1/c²) S = ε₀ E × B, after the verbatim "More precisely, the
    electromagnetic momentum density is". This is our g.
  - p. 128, verbatim: "Momentum is also conserved, and that means that there must be a second
    continuity equation involving the time derivative of P. And there is."
  - p. 129, (5.47), reconstructed: ∂P_i/∂t + ∂_j σ_ij = −(ρE + J × B)_i, after the verbatim "The end
    result is three continuity equations, one for the momentum in each di[ff]erent direction" (the "ff" ligature was lost in extraction).
  - (5.48), reconstructed: σ_ij = ε₀(½δ_ij E² − E_iE_j) + (1/μ₀)(½δ_ij B² − B_iB_j), after the
    verbatim "where σij is the collection of terms in the previous square bracket" (σ lost in
    extraction).
  - Verbatim: "This is known as the Maxwell stress tensor. Note that it is symmetric."
  - Verbatim: "But we recognise the right-hand of (5.47) as the force density on charges and
    currents. If the currents are mobile electrons, then this force will increase their momentum
    and so we expect a corresponding decrease of the momentum in the electromagnetic field." This
    fixes the minus sign in (5.47).
  - Sign check: Tong's σ_ij = −T_ij and P = g, so (5.47) reads −∂_jT_ij + ∂_tg_i = −f_i, which is
    our Theorem A2.1.1. Tong states the local law only (vacuum Maxwell equations with sources, SI
    units); the ball statement is our Theorem A2.1.2.
- **Wikipedia, "Maxwell stress tensor"** (oldid 1376525281, last edited 24 Sep 2026). Corroboration
  only.
  - Lead: σ_ij = ε₀E_iE_j + (1/μ₀)B_iB_j − (½ε₀E² + B²/(2μ₀))δ_ij (= our T_ij); "The elements ij have
    units of force per unit of area (negative pressure)"; "In the relativistic formulation of
    electromagnetism, the nine components of the Maxwell stress tensor appear, negated".
  - Derivation ("applies in the case of a vacuum"): ∇·σ = f + ε₀μ₀ ∂S/∂t, with S = (1/μ₀)E×B. This is
    EM-A2.1 (ε₀μ₀S = g).
  - §Eigenvalue: "The eigenvalues of the Maxwell stress tensor are given by:" λ = −(½ε₀E² + B²/(2μ₀))
    and λ = ±√((½ε₀E² − B²/(2μ₀))² + (ε₀/μ₀)(E·B)²) (square root and brackets lost in the rendering,
    reconstructed by the fetch agent; agrees with EM-A2.5 after Lagrange's identity); "we immediately
    see that λ = −V is one of the eigenvalues" (V = ½(ε₀E² + B²/μ₀)). The page states no operator bound.
- **Wikipedia, "Photon rocket"** (oldid 1383528500, last edited 3 Nov 2026). "The standard textbook
  case of such a rocket is the ideal case where all of the fuel is converted to photons"; "More
  realistic treatments take into account the fact that the beam of photons is not perfectly
  collimated"; §Maximum speed limit: "If the total photon flux can be directed at 100% efficiency to
  generate thrust, the total photon thrust is" T_p = E_p/c. (Stated per total energy, not per unit
  time.)
- **Wikipedia, "Radiation pressure"** (oldid 1385668227, last edited 14 Nov 2026), §Physical origin:
  for B = n×E/c and a charge initially at rest, "which implies that at any time t, the instantaneous
  relation is:" F = P/c; "Integrating this relation with respect to time yields:" p = E/c; "the
  momentum exchanged with matter is always equal to the energy exchanged divided by the factor c."
  §Radiation pressure by emission: "a body that emits radiation of its own (rather than reflected)
  obtains a radiation pressure" P_emitted = I_e/c. "Here, 1/c ≈ 3.34 N/GW."
- **Wikipedia, "Energy condition"** (oldid 1374864845, last edited 14 Sep 2026), §Dominant energy
  condition: "for every future-pointing causal vector field (either timelike or null) Y, the vector
  field −T_ab Y^b must be a future-pointing causal vector." "That is, mass–energy can never be
  observed to be flowing faster than light." The page does not state |T^{ij}n_j| ≤ T^{00}; Lemma
  A2.8 is our own derivation from this definition.
- **S. G. Turyshev, V. T. Toth, G. Kinsella, S.-C. Lee, S. M. Lok, J. Ellis, "Support for the thermal
  origin of the Pioneer anomaly", Phys. Rev. Lett. 108, 241101 (2012), arXiv:1204.2507** (text read
  from the arXiv v1 HTML; PDF not readable by the fetcher). Provenance, checked on the abs page
  https://arxiv.org/abs/1204.2507 on 2026-12-04: v1 (11 Apr 2012, 263 KB) is the only version
  listed; Comments: "5 pages, 4 figures, 3 tables, accepted to Phys. Rev. Letters"; Journal
  reference: "Phys. Rev. Lett. 108, 241101 (2012)"; related DOI 10.1103/PhysRevLett.108.241101. The
  abs page does not say that v1 is the published text, and the published version was not compared,
  so the label is [preprint: arXiv:1204.2507v1].
  - Abstract: "We investigate the possibility that the anomalous acceleration of the Pioneer 10 and
    11 spacecraft is due to the recoil force associated with an anisotropic emission of thermal
    radiation off the vehicles." … "conclude that once the thermal recoil force is properly accounted
    for, no anomalous acceleration remains."
  - §I: "a constant sunward acceleration of unknown origin with magnitude of a_P = (8.74 ± 1.33) ×
    10^-10 m/s^2".
  - §II, before eq. (1): "The thermal power Q emitted in a certain direction is related to the
    acceleration a_th resulting from the corresponding thermal recoil force as a_th = η (Q/mc), where
    m is the mass of the object being accelerated and c is the velocity of light. The dimensionless
    quantity η is an "efficiency factor"; its value is 1 if the beam is collimated in the direction of
    the acceleration." Eq. (1): a_P = η_rtg(Q_rtg/mc) + η_elec(Q_elec/mc).
  - §II: "The thermal recoil force is well fitted by the model equation using η_rtg = 0.0104 and
    η_elec = 0.406"; RTG thermal power "Q_rtg(t0) = 2578.179 W" at t0 = July 1, 1972. No spacecraft
    mass is given in the text read, so no force in newtons is computed here.
  - Use: an observed radiation recoil, of order η·P/c with η < 1. It is not a bound and is not used
    in any proof.
- **Not accessed:** Griffiths, Jackson (radiation zone fields, Poynting's theorem), Landau–Lifshitz
  Vol. 2 (§33 energy-momentum tensor of the field), Hawking–Ellis (DEC consequences), Isaacson
  (gravitational-wave effective stress-energy). These are the natural standard sources for
  EM-A2.5, EM-A2.6, EM-A2.11 and EM-A2.13 (EM-A2.9 now cites Tong (5.45)); until one is quoted,
  EM-A2.5 and EM-A2.6 stay "[standard: classical, source not fetched]" and EM-A2.11, EM-A2.13 stay
  [own argument].

### Search scope for Lean formalizations (2026-12-03, extended 2026-12-04)

- **Mathlib** (local copy `halfline_lt/.lake/packages/mathlib`, commit 31ce06ea of 19 Nov 2026):
  `grep -rliE "poynting|maxwell|stress.?tensor|radiation|energy.?condition"` over `Mathlib/`: no
  files.
- **Physlib** (leanprover-community/physlib, formerly PhysLean), `gh search code` for "Poynting":
  none; "radiation": only cosmology (FLRW radiation-dominated model) and blackbody files;
  "dominant energy": `Physlib/Cosmology/FLRW/EnergyConditions.lean`, the perfect-fluid form
  "`0 ≤ ρ ∧ |p| ≤ ρ c²`", not a stress-tensor or flux statement. The base notes' Physlib search
  (Maxwell equations, no stress tensor) applies too.
- **GitHub** (`gh search code "Poynting" --language lean`, `"dominant energy" --language lean`):
  qatlib (Poynting rescaling for Bateman fields); facebookresearch/atlas-lean (Poynting flux on a
  transmission line, `PhyslibExt/Circuits/DistributedLineEnergy.lean`, not opened);
  nasa-jpl/PropertyKindCalculus (dimension of the Poynting vector);
  lluiseriksson/THE-ERIKSSON-PROGRAMME `FrontierLean/D4DiscreteYangMillsEnergyMomentumStressTensorBridge.lean`
  (opened: integer toy lemmas, e.g. `yang_mills_dominant_energy_condition (E2 B2 S2 : Int)
  (hS : S2 ≤ E2 * B2)`, and a sibling file whose docstring states "4 ‖E × B‖^2 ≤ (‖E‖^2 + ‖B‖^2)^2 ∀
  E, B ∈ Z^3", i.e. |S| ≤ cu in natural units on integer vectors); math-proof/lemma (a DEC lemma for
  the wave-equation T_μν); LoganEvans/litlib4 (DEC as a hypothesis). None states the Maxwell stress
  operator bound |Tv| ≤ u|v| or Tn = −un for null fields, or a radiation-recoil bound.
- **GitHub, 2026-12-04 (after review)**: `gh search code "Maxwell stress" --language lean`,
  `gh search code "stress tensor" --language lean`, `gh search code "Poynting" --language lean`
  (re-run), and `gh search repos` for "Maxwell stress tensor", "Poynting lean", "electromagnetism
  lean4", "radiation recoil" (repository hits: none in Lean; Python, Mathematica, C++ and notebook
  projects only). Files opened with `gh api`:
  - facebookresearch/atlas-lean `PhyslibExt/Circuits/DistributedLineEnergy.lean` (931 lines; found
    on 2026-12-03 but not opened then): energy balance for the telegrapher equations on a line
    segment [0, ℓ] (`energyDensity`, `powerFlux`, `lineEnergy`, e.g.
    `lineEnergy_sub_eq_integral_endpointFlux_sub_dissipation`, and
    `travelingWave_powerFlux_eq_speed_mul_energyDensity`). One-dimensional circuit model; no 3D
    fields, no stress tensor, no momentum.
  - danielsimonjr/Universal-Physics-Tensor `lean/MagneticPressure.lean`: isotropic magnetic pressure
    p_B = B²/(2μ₀) and dimensional analysis; no stress-tensor bound.
  - **x-oai/ProjectAinos** (repository description "Final answer to Hilbert's sixth problem", last
    pushed 2026-12-04, head 3844e4c6; unrefereed; not built by us; the files listed contain no
    `sorry` or `admit` as text). Units c = 1 with Heaviside–Lorentz fields, Maxwell stress written
    as σ = −T. `Electrodynamics/EnergyMomentum.lean`: `poynting_local` (∂_t u + div S = −E·k, i.e.
    Poynting's theorem, cf. EM-A2.9), `momentum_local` (∂_t S_i + Σ_j ∂_j σ_ij = −(ρE_i + (k×B)_i),
    cf. EM-A2.1), `energy_balance` and `momentum_balance` on coordinate boxes (cf. EM-A2.2 on boxes
    rather than balls). `Electrodynamics/StressTensor.lean`: the covariant stress tensor, symmetric
    and traceless, with T₀₀ = ½(E² + B²). `Electrodynamics/PlaneWave.lean`: `transverse_stress`
    (E·n = 0, B = n × E ⇒ |B| = |E|, u = |E|², S = |E|² n, σ = |E|² n nᵀ; the variant of EM-A2.7).
    `Electrodynamics/Radiation/FarZone.lean`: leading-order far field of retarded potentials of
    localized currents (E = B × n to leading order, remainders O(1/R²), radiated power as the limit
    of the Poynting flux). `Electrodynamics/HilbertStress.lean`: the Hilbert stress tensor. No
    statement of |Tv| ≤ u|v|, of |S| ≤ u over ℝ³, or of a radiation-recoil bound was found in these
    files (declaration lists and docstrings read, plus `gh search code` within the repository for
    "recoil", "dominant", "maxwellStress", "poyntingVector").
  - Other "stress tensor" hits (fluid dynamics in Physlib and its exports; Yang–Mills placeholders;
    the Eriksson 3×3 Frobenius-vs-trace lemma; a superfoil lift contour force in qatlib; an
    asymmetric Cauchy stress; agent-memory dumps) are not Maxwell-stress statements; skimmed by
    keyword, not read in full.
- **Not searched:** arXiv for Lean + radiation; Lean Zulip; AI-result trackers (not applicable: a
  classical result with no novelty claim).
- **Verdict (2026-12-04):** classical; a Lean proof of EM-A2.4 (|Tv| ≤ u|v|), of EM-A2.6 over ℝ³
  (|S| ≤ cu) or of EM-A2.10 (|⟨F⟩| ≤ P_rad/c) was not found in the works searched (Mathlib,
  Physlib, GitHub code and repository search above). Lean proofs of related statements exist: in
  x-oai/ProjectAinos (c = 1) the local momentum law (cf. EM-A2.1), Poynting's theorem (cf.
  EM-A2.9), box balances (cf. EM-A2.2), and the variant of EM-A2.7; in the Eriksson repository an
  integer-vector |S| ≤ u. So no novelty is claimed for EM-A2.1, EM-A2.7 or EM-A2.9 in Lean.

## Review

### Independent review of sha ff7f2c17 (PR #323), 13 findings; responses 2026-12-04

1. **Prop A2.7 leaves B^rad·n and |B^rad| free (blocker).** Fixed. B^rad := c⁻¹ n × E^rad is now a
   definition; B^rad·n = 0, |cB^rad| = |E^rad| ≤ K/|x| and E^rad = cB^rad × n follow, so the variant
   of Lemma A2.4.4 applies. Proof rewritten; the constant now depends on ε₀ and R₁.
2. **Sharpness overclaims (blocker).** Fixed. It now says 1/c cannot be lowered by any argument
   that uses only the angular distribution of the radiated power, and that realising
   near-point-mass distributions with Maxwell fields is not proved here.
3. **"Row A2 is closed" for unreviewed arguments (blocker).** Fixed. Significance, Verdict, claims
   ledger EM-A2.15 and LEDGER now say "would be closed for ≥ 1 mN (pending review), conditional on
   [own argument, unreviewed] EM-A2.10 and EM-A2.14", with the hypotheses listed.
4. **"periodic or bounded-energy steady state" (blocker).** Fixed. It now says "periodic steady
   state (a bounded-energy, non-periodic version of Theorems A2.6 and A2.9 is not proved here)".
5. **LEDGER result line omits hypotheses.** Fixed. The LEDGER line now lists isolation (no matter
   outside B_{R₀}, nothing expelled, no incoming radiation), flat-space Maxwell, internal non-EM
   forces summing to zero, periodic steady state, (H-rad) and (E1)–(E4), and points to the notes.
6. **Strictness hypothesis fails for outgoing waves.** Fixed. The hypothesis is now that
   ⟨R²|E^rad(Rn,·)|²⟩ converges uniformly in n to a continuous density q. The strictness argument
   is written out under it: p_R → cε₀q uniformly, P_rad = cε₀∫q, ⟨F⟩ = −ε₀∫q n, and strict
   inequality for continuous q ≢ 0.
7. **Σ P_ch = P_in needs P_ch ≥ 0, and multi-channel force undefined.** Fixed, by restricting
   Theorem A2.9 to the electromagnetic force F of the Setting. New hypothesis (E4): P_ch ≥ 0 for
   non-EM channels. P_rad ≥ 0 is derived from (H-rad). The multi-channel remark now defines F_total
   and says it is conditional and not used in A2.9. The Verdict and "What this row does not cover"
   say that non-EM recoil is not covered.
8. **Tong citation not quoted in this file.** Fixed. Tong's chapter PDF was fetched and text
   extracted on 2026-12-04. §5.6.1 "Energy and Momentum Conservation", eqs (5.47)–(5.48) on p. 129,
   is confirmed and quoted in Literature, with formulas reconstructed where extraction lost
   symbols. The citation now names the chapter PDF and pages and adds (5.46). Tong's (5.45),
   Poynting's theorem on p. 128, is also quoted and now cited for Lemma A2.5. The em.pdf linked
   from em.html is a 2015 Part IB version without §5.6; this is recorded.
9. **Pioneer provenance; "the accepted version" unsupported.** Fixed. Checked the abs page: only v1
   is listed, Comments say "accepted to Phys. Rev. Letters", and the journal-ref is PRL 108, 241101
   (2012). "The accepted version" was dropped. Because the published text was not compared, the
   label was downgraded to [preprint: arXiv:1204.2507v1, §II, eq. (1)]. LEDGER gives the same
   provenance.
10. **Lean-novelty scope inconsistent; search too narrow; atlas-lean file not opened.** Fixed. Ran
    code searches for "Maxwell stress", "stress tensor" and "Poynting" (Lean) and repository
    searches. Opened atlas-lean `DistributedLineEnergy.lean` (a 1D telegrapher-equation energy
    balance, unrelated). Found x-oai/ProjectAinos, which has Lean proofs of the local momentum law,
    Poynting's theorem, box balances and the variant of EM-A2.7 (c = 1). The scope is therefore
    narrowed to "EM-A2.4, EM-A2.6 over ℝ³, EM-A2.10 not found (2026-12-04)", stated identically in
    the Statement intro, claims ledger, Search-scope verdict and LEDGER.
11. **Lemma A2.4.2 wrong when E ∥ B.** Fixed. Eigenvalues are now stated as a multiset. The
    line/plane description is given only when E × B ≠ 0, and the E × B = 0 case is stated
    separately.
12. **DEC quote index.** Fixed. Lemma A2.8 now quotes Wikipedia's "−T_ab Y^b" and says we raised the
    first index to write −T^a_b Y^b.
13. **Label grammar.** Fixed. `[numerical: exact arithmetic]` became `[numerical ± 0, exact
    arithmetic]`, with the rounding of the displayed decimals stated. Lemma A2.4.2 and A2.4.3
    (EM-A2.5, EM-A2.6) are now "[standard: classical, source not fetched] + [own argument,
    unreviewed, elementary: derivation written out]". Poynting's theorem (EM-A2.9) now cites
    Tong (5.45), which was fetched. Other [own argument] labels are kept because they are statements
    in our exact form (e.g. with (H-rad)) that no fetched source contains.

### Review of b304855f (and its merge aedaab52)

1. **Theorem A2.9, (E4): missing factor c.** Fixed. The step now reads P_rad = c·⟨∮ S·n/c⟩ ≥
   c(⟨∮ u⟩ − ε_k) ≥ −c ε_k → 0, so both sides are powers. The conclusion P_rad ≥ 0 is unchanged.

## Log

- 2026-12-03: Row A2 unit (#316), branch `agent/ndesmo/electrostatic-momentum-a2-radiation`. Wrote
  the modified statement (no decay, radiating fields), the momentum budget on balls with the
  field-momentum term (A2.1), the static case (flux at infinity; F ≠ 0 forces infinite field
  energy), the pointwise algebra of the Maxwell stress (‖T‖_op = u; eigenvalues −u, ±√(u² − |S|²/c²),
  correcting "eigenvalues ±u", which holds only when E×B = 0; |S| ≤ cu; Tn = −(S·n/c)n for outgoing
  null fields), the time average, the radiation ceiling |⟨F⟩| ≤ P_rad/c under (H-rad) with a
  sufficient radiation-zone condition, the DEC lemma (and why DEC alone is not enough), and the
  input-power bound |⟨F⟩| ≤ P_in/c. Reference device: ≤ 3.34 μN, about 300× below 1 mN; row closed for
  ≥ 1 mN under the stated hypotheses. Sources fetched: Wikipedia (Maxwell stress tensor, Photon
  rocket, Radiation pressure, Energy condition), Turyshev et al. 2012 (Pioneer). Lean search:
  Mathlib, Physlib, GitHub; nothing matching.
- 2026-12-04: Answered the 13-finding review of sha ff7f2c17 (see Review). Fixed Proposition A2.7
  (B^rad := c⁻¹ n × E^rad). Weakened Sharpness and the row-A2 verdict to "would be closed for
  ≥ 1 mN (pending review), conditional on EM-A2.10/EM-A2.14". Replaced the strictness hypothesis
  with uniform convergence of ⟨R²|E^rad|²⟩. Restricted Theorem A2.9 to the EM force and added (E4)
  P_ch ≥ 0. Restricted "What this row does not cover" to periodic steady states. Corrected the
  Lemma A2.4.2 wording for E ∥ B. Fetched and quoted Tong §5.6.1 (eqs (5.45)–(5.48), chapter PDF),
  and Lemma A2.5 now cites it. Checked the arXiv abs page for Pioneer (label downgraded to
  [preprint]). Extended the Lean search ("Maxwell stress", "stress tensor", repository search). It
  found x-oai/ProjectAinos with Lean proofs of the local momentum law, Poynting's theorem and the
  variant of EM-A2.7, so the novelty scope was narrowed to EM-A2.4, EM-A2.6 (ℝ³) and EM-A2.10.
  Fixed the label grammar. Changes were made in the notes and LEDGER.
- 2026-12-04: Answered the 1-finding review of b304855f/aedaab52: restored the missing factor c
  in (E4) of Theorem A2.9 (see Review).
- 2026-12-04 (formalizer, #322): the Lean target is proved in
  `halfline_lt/Proofs/ElectrostaticMomentumA2.lean`, exactly as stated in "Lean target": item 1
  `stress_bound`, `stress_apply_of_perp`; item 2 `poynting_bound`; item 3 `outgoing_null_field` and
  the variant `outgoing_null_field_of_eq_cross` (from `B ⬝ᵥ n = 0`, `E = c • (B ×₃ n)` it derives
  `E ⬝ᵥ n = 0` and the other three hypotheses). Standard axioms only. EM-A2.4, EM-A2.6 (the
  |S| ≤ cu part) and EM-A2.7 are now labelled [Lean]. Side remark: the bound in item 1 holds
  without the relation c²ε₀μ₀ = 1 (the proof uses only ε₀, μ₀ > 0).
