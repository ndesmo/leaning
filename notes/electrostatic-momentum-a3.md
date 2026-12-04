# NOTES: loophole map row A3, "Static fields" (field momentum, transients, hidden momentum)

Owner-proposed problem #312, row A3, sub-issue #317. Slug `electrostatic-momentum-a3`. Unit for
row A3 (notes), 2026-12-04. Base notes (notation; the reference device):
`notes/electrostatic-momentum.md`. Row A2 (radiation; PR #323, merged to main 2026-12-04 as
c71ec44d): `notes/electrostatic-momentum-a2.md`, cited below as EM-A2.x with the labels it carries
there (list below). Results are by Claude (AI model).

Labels: [Lean], [paper: ref, Thm], [preprint: ref, Thm], [standard: ref], [numerical ± err],
[conjecture], [own argument, unreviewed]. See `.claude/skills/prove/SKILL.md`.

**Nothing here is new physics.** Field momentum, the vanishing of the time average of a
derivative of a periodic quantity, and the centre-of-energy theorem behind "hidden momentum" are
classical. What this file adds is the exact statements with every hypothesis visible, the
transient (non-periodic) bounds, and the numbers they give for the reference device. Novelty is at
most: *classical; a Lean proof of EM-A3.5, EM-A3.7 or EM-A3.9 was not found in the works searched
(2026-12-04)* (Search scope, below).

## Statement

### Significance (row A3 of #312)

The base Corollary of #312 (no static self-force) assumes the fields are static. Row A3 drops this:
time-dependent Maxwell fields, sources in a bounded region. The momentum budget then gains the term
−(d/dt)∫ε₀E×B, the rate of change of field momentum, and in matter the "hidden momentum" that
balances field momentum in static systems. The questions are: (1) can this term give a non-zero
force on average, and (2) how large an impulse can a transient give. Answers, under the hypotheses
below: (1) in a periodic steady state the term averages to zero exactly, so only the momentum flux
through a surrounding sphere remains, which row A2 bounds by P_rad/c; without an
outgoing-radiation hypothesis even the periodic statement fails (Example A3.4); (2) over any
interval the electromagnetic impulse on the charges is minus the change of total field momentum,
bounded by (field energy at the start + field energy at the end)/c, and it is zero when the fields
return to their initial state. With hidden momentum included (centre-of-energy accounting), a
device that starts from a static state has, at any later time t₁, total momentum in a ball B_R
around it (matter, hidden momentum and the field momentum in B_R included) at most (EM energy
outside B_R at t₁)/c; the matter momentum alone is at most (all EM energy at t₁)/c, which includes
the stored field energy. For the reference device: sustained average ≤ 3.34 μN (as
row A2); one-off impulses bounded by stored energy / c (numbers in (iv)).

### Setting

As in row A2 (EM-A2 Setting), restated:

- SI units. ε₀, μ₀ > 0, c := (ε₀μ₀)^(−1/2). ℝ³ with the Euclidean dot product; B_R := {|x| < R};
  n the outward unit normal; dS surface measure.
- **Fields** E, B ∈ C¹(ℝ³ × ℝ, ℝ³); **sources** ρ ∈ C(ℝ³ × ℝ), J ∈ C(ℝ³ × ℝ, ℝ³); vacuum
  (microscopic) Maxwell equations everywhere: ∇·E = ρ/ε₀, ∇·B = 0, ∇×E = −∂_tB,
  ∇×B = μ₀J + μ₀ε₀∂_tE. **No time-independence is assumed**: this is the change that defines row A3.
- **Sources in a bounded region:** there is R₀ > 0 with ρ(·, t) = 0, J(·, t) = 0 outside B_{R₀} for
  all t (nothing expelled).
- f := ρE + J×B (Lorentz force density). For a set V, F_V(t) := ∫_V f(x, t) dx, the electromagnetic
  force on the charges and currents in V; F(t) := F_{ℝ³}(t) = F_{B_R}(t) for R ≥ R₀.
  Non-electromagnetic internal forces are assumed to sum to zero (relaxing this is row A4).
- T_ij := ε₀(E_iE_j − ½δ_ij|E|²) + μ₀⁻¹(B_iB_j − ½δ_ij|B|²) (Maxwell stress; force on matter
  inside = ∮ T n, the sign of the base notes and row A2); u := ½ε₀|E|² + (2μ₀)⁻¹|B|²
  = ½ε₀(|E|² + c²|B|²); g := ε₀E×B; S := μ₀⁻¹E×B = c²g.
- G_V(t) := ∫_V g(x, t) dx, U_V(t) := ∫_V u(x, t) dx; G := G_{ℝ³}, U := U_{ℝ³} when the integrals
  converge.
- ⟨h⟩ := (1/τ)∫₀^τ h(t) dt. "Periodic steady state": E, B, ρ, J all τ-periodic in t, some τ > 0.

Sign conventions as in row A2: Tong's σ_ij = −T_ij; Wikipedia's σ_ij = T_ij.

### Results used from row A2 (not re-proved here)

Every A2 result cited in this file, with the numbering and the label of the A2 notes' claims
ledger and of LEDGER.md (row A2, merged 2026-12-04); the own-argument parts are labelled
"unreviewed" there, and are cited here with that label.

- **EM-A2.1** (Theorem A2.1.1, local law) ∂_jT_ij − ∂_tg_i = f_i on ℝ³ × ℝ. Label: [standard:
  Tong, *Electromagnetism*, ch. 5 PDF, §5.6.1, eqs (5.46)–(5.48), p. 129, quoted in the A2 notes] +
  [own argument, unreviewed, elementary: derivation written out]; corroborated by Wikipedia.
- **EM-A2.2** (Theorem A2.1.2) F(t) = ∮_{∂B_R} T n dS − (d/dt)G_R(t) for R > R₀, no decay assumed.
  Label: [own argument, unreviewed, elementary].
- **EM-A2.3** (Corollary A2.2) static ⇒ F = lim ∮_{∂B_R} Tn; o(|x|⁻¹) decay ⇒ F = 0; and
  **Corollary A2.2(b)**: a static device with F ≠ 0 has ∫_{R₀<|x|<R} u dx ≥ |F|(R − R₀) → ∞
  (infinite field energy). Label: [own argument, unreviewed, elementary].
- **EM-A2.4** (Lemma A2.4.1) |Tv| ≤ u|v| for every v ∈ ℝ³, pointwise. Label: [own argument,
  unreviewed, elementary].
- **EM-A2.6** (Lemma A2.4.3) |S| ≤ cu, |g| ≤ u/c pointwise. Label: [standard: classical, source not
  fetched] + [own argument, unreviewed, elementary: derivation written out]. (Its g-part is
  re-derived below as EM-A3.6.)
- **EM-A2.8** (**Theorem A2.3**) for R > R₀ and τ > 0, ⟨F⟩ = ⟨∮_{∂B_R} T n dS⟩ − (G_R(τ) − G_R(0))/τ
  and |G_R(t)| ≤ U_R(t)/c; periodic ⇒ ⟨F⟩ = ⟨∮_{∂B_R} T n dS⟩. Label: [own argument, unreviewed,
  elementary].
- **EM-A2.9** (Lemma A2.5, Poynting) ∂_tu + ∇·S = −J·E; in a periodic steady state
  P_rad := ⟨∮_{∂B_R} S·n dS⟩ does not depend on R > R₀. Label: [standard: Tong, *Electromagnetism*,
  ch. 5 PDF, §5.6.1, eq. (5.45), p. 128, quoted in the A2 notes] + [own argument, unreviewed,
  elementary: derivation written out; P_rad independent of R].
- **EM-A2.10** (Theorem A2.6) periodic steady state + (H-rad) ⇒ ⟨F⟩ = −(1/c)lim_k⟨∮_{∂B_{R_k}}
  (S·n) n dS⟩ and |⟨F⟩| ≤ P_rad/c. Label: [own argument, unreviewed, elementary], conditional on
  (H-rad).
- **EM-A2.14** (Theorem A2.9) under (H-rad) and the energy-conservation hypotheses (E1)–(E4) of
  the A2 notes (internal store at average rate P_in; steady state, nothing enters through ∂B_R;
  outgoing channel powers sum to P_in; non-EM channels P_ch ≥ 0), |⟨F⟩| ≤ P_rad/c ≤ P_in/c, F the
  electromagnetic force only. Label: [own argument, unreviewed, elementary], conditional on
  (E1)–(E4) and (H-rad).
- **EM-A2.15** reference device: electromagnetic F ≤ 1000/299 792 458 N = 3.3356 μN. Label:
  [numerical ± 0, exact arithmetic], conditional on [own argument, unreviewed] EM-A2.10 and
  EM-A2.14 and their hypotheses.

**(H-rad)**, quoted from the A2 notes (Theorem A2.6): "**(H-rad) asymptotically outgoing
radiation.** There are radii R_k → ∞ such that δ_k := ⟨∮_{∂B_{R_k}} |T n + u n| dS⟩ → 0 and
ε_k := ⟨∮_{∂B_{R_k}} |u − S·n/c| dS⟩ → 0." (It is a hypothesis, stated in a periodic steady state;
the A2 notes give a sufficient condition, Proposition A2.7, and do not prove that real sources
satisfy it. It excludes, in particular, incoming radiation at infinity.)

Row A3 inherits these labels: every A3 claim that uses one of them carries a label no stronger than
the A2 result's. EM-A2.6 written for the field momentum is the pointwise inequality

  |g| = ε₀|E×B| ≤ ε₀|E||B| = (1/c)(√ε₀|E|)(|B|/√μ₀) ≤ (1/(2c))(ε₀|E|² + |B|²/μ₀) = u/c,

using √ε₀ = 1/(c√μ₀) (from c²ε₀μ₀ = 1) and ab ≤ ½(a² + b²). Integrating, **|G_V(t)| ≤ U_V(t)/c**
for every measurable V with U_V(t) < ∞ (EM-A3.6) [own argument, unreviewed, elementary: the
derivation just given].

### Theorem A3.1 (momentum balance with field momentum, on a region V)

Assume the Setting (sources need not lie inside V). Let V ⊂ ℝ³ be an open ball or an open box
(more generally, a bounded open set for which the divergence theorem holds for vector fields C¹ on
a neighbourhood of V̄; bounded open sets with C¹ boundary, balls in particular, qualify by the
Gauss–Green theorem [standard: L. C. Evans, *Partial Differential Equations*, 2nd ed., AMS Graduate
Studies in Mathematics 19 (2010), Appendix C.2, Theorem 1 (Gauss–Green): for U ⊂ ℝⁿ bounded open
with C¹ boundary and u ∈ C¹(Ū), ∫_U u_{x_i} dx = ∫_{∂U} u νⁱ dS; statement as recalled, the book's
text was not re-checked for this unit]; for boxes, Mathlib's box divergence theorem, as in the
base notes). Then for every t,

  F_V(t) = ∮_{∂V} T(x, t) n(x) dS − (d/dt) G_V(t),

and G_V ∈ C¹(ℝ).

Labels: [own argument, unreviewed, elementary] from EM-A2.1. **Proof.** Fix t. Integrate EM-A2.1
over V. The divergence theorem for the C¹ field x ↦ (T_i1, T_i2, T_i3) gives ∫_V ∂_jT_ij = ∮_{∂V}
T_ij n_j. Since E, B ∈ C¹, ∂_tg is continuous on the compact set V̄ × [t − 1, t + 1], so
differentiation under the integral sign gives ∫_V ∂_tg = (d/dt)G_V, and (d/dt)G_V is continuous. ∎
(For balls with V ⊃ B_{R₀} this is EM-A2.2; on boxes the divergence theorem is in Mathlib, as in the
base notes' Lean plan.) Note that F_V is the force on whatever charges are in V at time t; V may
cut through the device.

### Theorem A3.2 (periodic steady state: the field-momentum term averages to zero)

Assume the Setting, a periodic steady state with period τ, and V as in Theorem A3.1. Then

  ⟨F_V⟩ = ⟨∮_{∂V} T n dS⟩.

Labels: [own argument, unreviewed, elementary]. **Proof.** f is continuous and V̄ is compact, so
F_V is continuous; t ↦ ∮_{∂V}Tn is continuous likewise. Integrate Theorem A3.1 over [0, τ]: by the
fundamental theorem of calculus ∫₀^τ (d/dt)G_V = G_V(τ) − G_V(0), and G_V(τ) = G_V(0) because E, B
are τ-periodic. ∎ (For balls containing the device this is EM-A2.8.) The only input beyond the
balance is the lemma "the integral of the derivative of a periodic C¹ function over a period is 0"
(Lean candidate L1).

### Proposition A3.3 ("zero average force except through radiation": derived in this form)

Assume the Setting and a periodic steady state.

1. For every R > R₀, ⟨F⟩ = ⟨∮_{∂B_R} T n dS⟩ (the value does not depend on R).
2. If in addition (H-rad) holds, then |⟨F⟩| ≤ P_rad/c; in particular **P_rad = 0 ⇒ ⟨F⟩ = 0**.
3. Without (H-rad), item 2 is false: Example A3.4 is a periodic (static) steady state with
   P_rad = 0 and ⟨F⟩ ≠ 0.

Labels: 1 [own argument, unreviewed, elementary] (Theorem A3.2 with V = B_R; = EM-A2.8); 2 is
EM-A2.10 [own argument, unreviewed], conditional on (H-rad); 3 [own argument, unreviewed,
elementary]. So the expected statement of #312 row A3 is **derived** (own argument, unreviewed;
item 2 rests on EM-A2.10 of row A2, [own argument, unreviewed, elementary], conditional on (H-rad))
in the form "periodic steady state + asymptotically outgoing radiation ⇒ |⟨F⟩| ≤ P_rad/c, hence
zero when nothing is radiated", and **refuted** without the outgoing-radiation hypothesis (item 3,
[own argument, unreviewed, elementary]). It is not settled until these own arguments pass review.

### Example A3.4 (periodic, nothing radiated, non-zero force: a background field)

Let φ ∈ C_c^∞(ℝ³) be radial (φ(x) = φ(−x) suffices), φ ≥ 0, ∫φ = 1, supported in B_{R₀}; q ≠ 0;
E₀ ∈ ℝ³ a non-zero constant vector. Put ρ := qφ, J := 0, B := 0, E := E_q + E₀ where E_q := −∇Φ_q
and Φ_q := ρ ∗ (4πε₀|x|)⁻¹ is the Coulomb potential (C^∞, since ρ ∈ C_c^∞). Then Maxwell's
equations hold (∇·E_q = ρ/ε₀, ∇·E₀ = 0, both curl-free, B = 0, J = 0, nothing depends on t), the
fields are static, hence τ-periodic for every τ, and P_rad = 0 since S = 0. The force is

  F = ∫ρE_q + ∫ρ E₀ = 0 + qE₀ ≠ 0,

because E_q is odd (E_q(−x) = −E_q(x), as φ is even) and ρ is even, so ∫ρE_q = 0.

Labels: [own argument, unreviewed, elementary]. Consequently (H-rad) fails here (otherwise
EM-A2.10 would give F = 0), consistent with Corollary A2.2(b): this static field with F ≠ 0 has
infinite field energy. Physically E₀ is the field of sources outside every ball, i.e. a background
to push on; the device is then not isolated in the sense of #312. The example shows that "nothing
expelled" and "periodic" are not enough: the hypothesis that the far field is outgoing (H-rad) is
what encodes isolation at infinity in Proposition A3.3.2.

### Theorem A3.5 (transient impulse: minus the change of field momentum)

Assume the Setting on a time interval [t₀, t₁] and:

- **(F) no momentum crosses far spheres during [t₀, t₁]:** (F1) U(t₀) < ∞ and U(t₁) < ∞; (F2)
  there are radii R_k → ∞ with Φ_k := ∫_{t₀}^{t₁} ∮_{∂B_{R_k}} u dS dt → 0.

Define the electromagnetic impulse on the charges I := ∫_{t₀}^{t₁} F(t) dt, the total field
momentum G(t_i) := ∫_{ℝ³} g(x, t_i) dx (absolutely convergent by |g| ≤ u/c and (F1)), and the work
done by the fields' sources on the fields W := −∫_{t₀}^{t₁} ∫_{ℝ³} J·E dx dt (finite: the integrand
is continuous and vanishes outside B̄_{R₀}). Then:

1. **I = −(G(t₁) − G(t₀)).**
2. **U(t₁) = U(t₀) + W** (so W ≥ −U(t₀)).
3. **|I| ≤ (U(t₀) + U(t₁))/c = (2U(t₀) + W)/c.**
4. If G(t₁) = G(t₀), in particular if E(·, t₁) = E(·, t₀) and B(·, t₁) = B(·, t₀), then **I = 0**.
5. If the fields vanish at t₀ (E(·, t₀) = B(·, t₀) = 0), then **|I| ≤ W/c.**

**Sufficient condition for (F).** If there are R₁ ≥ R₀ and K ≥ 0 with |E(x, t)| + c|B(x, t)|
≤ K|x|⁻² for all |x| ≥ R₁ and t ∈ [t₀, t₁] (static Coulomb and dipole tails allowed; no 1/|x|
radiation field reaches large spheres during [t₀, t₁]), then (F) holds for every R_k → ∞, with
Φ_k ≤ 2πε₀K²(t₁ − t₀)R_k⁻².

Labels: [own argument, unreviewed, elementary], from EM-A2.1/A3.1 (balls), EM-A2.4, EM-A2.6 and
EM-A2.9. **Proof.** Take k with R_k > R₀. Theorem A3.1 on V = B_{R_k}, integrated over [t₀, t₁]
(all terms continuous in t):
I = ∫_{t₀}^{t₁} ∮_{∂B_{R_k}} Tn dS dt − (G_{R_k}(t₁) − G_{R_k}(t₀)). By EM-A2.4 the first term is
at most Φ_k in norm, → 0. By (F1) and |g| ≤ u/c, dominated convergence gives G_{R_k}(t_i) → G(t_i).
This is 1. For 2, integrate Poynting (EM-A2.9) over B_{R_k} × [t₀, t₁] (u is C¹; differentiate
under the integral as in A3.1; divergence theorem for S): U_{R_k}(t₁) − U_{R_k}(t₀) = W −
∫∫∮_{∂B_{R_k}} S·n, and |S·n| ≤ cu (EM-A2.6) bounds the flux by cΦ_k → 0; U_{R_k}(t_i) → U(t_i) by
monotone convergence. 3: |G(t)| ≤ ∫|g| ≤ U(t)/c, then 1 and 2. 4 is immediate from 1. 5: G(t₀) = 0
and U(t₀) = 0, so |I| = |G(t₁)| ≤ U(t₁)/c = W/c. Sufficient condition: u = ½ε₀(|E|² + c²|B|²)
≤ ½ε₀(|E| + c|B|)² ≤ ½ε₀K²|x|⁻⁴, so ∮_{∂B_R} u ≤ 4πR²·½ε₀K²R⁻⁴; (F1) follows because u is
continuous and ≤ ½ε₀K²|x|⁻⁴ for |x| ≥ R₁, which is integrable at infinity. ∎

Remarks. (a) Item 3 is the "stored energy / c" bound of the brief; Theorem A2.3 had it with the
flux through a finite sphere kept, (F) removes the flux. (b) Item 4 says a transient impulse is
borrowed from the field: it is returned when the fields return to their initial state. (c) Item 5
gives, over any interval, average EM force |I|/(t₁ − t₀) ≤ W/(c(t₁ − t₀)): the same "energy / c"
rate as row A2, now without periodicity or (H-rad), but with (F) (the emitted radiation is still
inside the large spheres at t₁, and its momentum is part of G(t₁)). (d) Finite propagation speed
should give (F) on any bounded interval when the initial fields are compactly supported [standard:
domain of dependence, source not fetched]; this is not used.

### The centre-of-energy theorem and hidden momentum

Theorems A3.1–A3.5 bound the electromagnetic force on the charges. Whether the device as a whole
moves also depends on the momentum carried by matter, which in static systems with field momentum
includes "hidden momentum". To state this exactly we need a hypothesis about matter.

**Setting (SE), a closed system with a symmetric conserved stress-energy.** On ℝ³ × [t₀, t₁] there
are C¹ functions w (total energy density), s (total energy flux, ℝ³-valued), π (total momentum
density, ℝ³-valued) and Π (total momentum flux, 3×3), describing all matter and fields of the
system, with

- (SE1) ∂_tw + ∇·s = 0 (local energy conservation; nothing outside the system);
- (SE2) ∂_tπ_i + ∂_jΠ_ij = 0 (local momentum conservation);
- (SE3) s = c²π (the 0i-symmetry of a symmetric stress-energy tensor: momentum density = energy
  flux / c²; for the EM field this is S = c²g; for matter it is an assumption about the matter
  model, satisfied by relativistic matter with a symmetric stress-energy tensor);
- (SE4) outside B̄_{R₀} there is only the electromagnetic field: w = u, s = S, π = g, Π = −T there.

P(t) := ∫_{ℝ³} π(x, t) dx when it converges. Write π_nem := π − g (non-electromagnetic momentum
density; zero outside B̄_{R₀} by (SE4)).

### Theorem A3.7 (a static closed system has zero total momentum)

Assume (SE1), (SE3) at a time t (π, s C¹ in x, w C¹ in t), and:

- (St) static energy density at t: ∂_tw(·, t) ≡ 0;
- (D0) s(·, t) ∈ L¹(ℝ³) and liminf_{R→∞} R³ sup_{|x|=R} |s(x, t)| = 0.

Then **P(t) = 0**. If moreover g(·, t) ∈ L¹, then **∫ π_nem(x, t) dx = −G(t)**: the
non-electromagnetic momentum exactly cancels the field momentum.

Labels: [own argument, unreviewed, elementary]; it is the theorem quoted from Griffiths below ("If
the center of energy of a closed system is at rest, then the total momentum is zero" [standard:
Griffiths, Resource Letter EM-1, Am. J. Phys. 80, 7 (2012), Sec. IV]), in the special form we can
prove from (SE1), (SE3), (St), (D0). The proof by Coleman and Van Vleck that Griffiths cites was not
accessed, so its hypotheses were not checked and it is not used.

**Proof.** By (SE1) and (St), ∇·s(·, t) = 0. For each i and R, the divergence theorem on B_R for the
C¹ field x_i s gives ∫_{B_R} s_i = ∫_{B_R} (∇x_i)·s = ∮_{∂B_R} x_i (s·n) − ∫_{B_R} x_i ∇·s
= ∮_{∂B_R} x_i (s·n), whose norm is at most R·4πR²·sup_{∂B_R}|s|. Along a sequence R_k → ∞ realising
the liminf in (D0) this tends to 0, and ∫_{B_{R_k}} s_i → ∫ s_i by dominated convergence (s ∈ L¹).
So ∫ s = 0, and P = ∫ π = c⁻²∫ s = 0 by (SE3). The second claim is P = G + ∫π_nem. ∎

Check of (D0) on the standard static case, **with (SE4)** (which Theorem A3.7 itself does not
assume) [own argument, unreviewed, elementary]: if (SE4) holds and outside a ball B_{R₁}, R₁ ≥ R₀,
|E| ≤ K|x|⁻² (net charge allowed) and |B| ≤ K|x|⁻³ (no magnetic monopoles; dipole field), then
for |x| ≥ R₁, s = S by (SE4) (s is continuous inside, so integrable on B̄_{R₁}), and |s| = |S| ≤ μ₀⁻¹K²|x|⁻⁵, so s ∈ L¹ and R³ sup |s| ≤ μ₀⁻¹K²R⁻² → 0. Consistency with Griffiths' coaxial
cable caveat (quoted below): energy flowing from a battery to a resistor changes w in both, so (St)
fails and the theorem does not apply, as Griffiths says.

### Corollary A3.8 (hidden momentum of a magnetic dipole in an electric field)

For an ideal (point) magnetic dipole m in an external electric field E, **in the conventional
current-loop model** (a tiny current loop, not a pair of magnetic monopoles; charges glued to
nonconductors, not a current in a conducting wire), Griffiths gives the field momentum
p = (1/c²)(E × m) [standard: Griffiths, Resource Letter EM-1, Sec. IV, eq. (43), quoted below].
Griffiths restricts this himself, right after eq. (43): "[This is for a conventional magnetic
dipole--a tiny current loop. If the dipole is made of hypothetical magnetic monopoles, the momentum
is zero (Ref. 52).]", and for a metal wire the induced surface charges leave "no momentum in the
fields (and no hidden momentum to cancel it)" (both quoted below). Outside that model this
Corollary claims nothing. If the whole configuration (dipole, the sources of E, their fields) is a static closed
system satisfying (SE), (St), (D0), Theorem A3.7 gives non-electromagnetic momentum

  ∫ π_nem = −(1/c²)(E × m) = (1/c²)(m × E),

the "hidden momentum" (current-loop model, nonconductors, as above). Labels: the value of p
[standard: Griffiths RL EM-1, eq. (43), current-loop dipole]; the
cancellation [own argument, unreviewed, elementary] via Theorem A3.7, applicable to smooth
approximations of the point dipole; that the point-dipole idealisation is the limit of such smooth
systems is **not proved here**. Griffiths' description of Calkin's model (quoted below: the
charges' relativistic mechanical momenta "add up to a total that exactly cancels the electromagnetic
momentum") is the same statement for one model. Note the sign: with Griffiths' convention the
field momentum is (1/c²)E×m and the hidden momentum (1/c²)m×E.

The mechanism (where the hidden momentum resides) is discussed in the literature; for example Hu
(preprint, quoted below) argues that for an electric dipole in a magnetic field the mechanical
impulse on switching equals minus the field momentum and "hidden momentum does not need to be
invoked". Theorem A3.7 does not depend on the mechanism: it uses only (SE1), (SE3) and decay.

### Theorem A3.9 (device momentum after a transient that starts from a static state)

Assume (SE1)–(SE4) on [t₀, t₁], the hypotheses of Theorem A3.7 at t₀ (so P(t₀) = 0), and

- (D) π(·, t₀), π(·, t₁) ∈ L¹, and there are R_k → ∞ with ∫_{t₀}^{t₁} ∮_{∂B_{R_k}} |Π n| dS dt → 0.

(The flux part of (D) holds whenever (F2) does, since |Πn| = |Tn| ≤ u outside B̄_{R₀} by (SE4) and
EM-A2.4.) Then P(t₁) = 0, and for every R > R₀ the total momentum of everything inside B_R (matter, including
any hidden momentum, and field momentum in B_R), P_R(t₁) := ∫_{B_R} π(x, t₁) dx, satisfies

  **P_R(t₁) = −∫_{|x|>R} g(x, t₁) dx,  |P_R(t₁)| ≤ U^ext_R(t₁)/c,**

where U^ext_R(t) := ∫_{|x|>R} u(x, t) dx is the electromagnetic energy outside B_R at time t
(all of it: radiation emitted during [t₀, t₁] and the static exterior field present from t₀).
Moreover the **matter momentum alone** (non-electromagnetic, hidden momentum included; field
momentum excluded), p_nem(t₁) := ∫_{ℝ³} π_nem(x, t₁) dx = ∫_{B_R} π_nem(x, t₁) dx, satisfies

  **p_nem(t₁) = −G(t₁),  |p_nem(t₁)| ≤ U(t₁)/c = (U_{B_R}(t₁) + U^ext_R(t₁))/c,**

which contains the stored field energy U_{B_R}(t₁) inside B_R.

Labels: [own argument, unreviewed, elementary] (both displays). **Proof.** Integrate (SE2) over
B_{R_k} × [t₀, t₁] (Fubini; divergence theorem for the C¹ rows of Π; differentiation under the
integral for π, as in A3.1): ∫_{B_{R_k}} π(t₁) − ∫_{B_{R_k}} π(t₀) = −∫_{t₀}^{t₁}∮_{∂B_{R_k}} Πn,
which → 0; dominated convergence gives P(t₁) = P(t₀) = 0. Then 0 = P(t₁) = P_R(t₁) +
∫_{|x|>R} g(t₁) by (SE4), and |g| ≤ u/c (EM-A3.6 / EM-A2.6). Matter momentum: g(·, t₁) is
continuous, hence integrable on B̄_{R₀}, and equals π(·, t₁) ∈ L¹ outside B̄_{R₀} by (SE4); so
g(·, t₁) ∈ L¹, π_nem(·, t₁) = π − g ∈ L¹, it vanishes outside B̄_{R₀} (so its integral over ℝ³ equals
that over B_R), and ∫π_nem(t₁) = P(t₁) − G(t₁) = −G(t₁). Finally |G(t₁)| ≤ ∫|g(t₁)| ≤ U(t₁)/c
(trivial if U(t₁) = ∞), and U(t₁) = U_{B_R}(t₁) + U^ext_R(t₁) (the sphere ∂B_R has measure 0). ∎

Reading: from a static start, the **total momentum in B_R, field momentum included**, is bounded by
(EM energy outside B_R at t₁)/c. That energy is not only energy that has left the device: it
includes the static exterior field energy present at t₀ (small for large R when the static fields
decay as in the check of (D0)). For the **matter** alone the bound is (U_{B_R}(t₁) + U^ext_R(t₁))/c,
which does contain a stored-energy term: the matter's momentum can be balanced by field momentum
inside B_R, which is bounded only by the stored field energy there. So a large matter momentum
without energy outside B_R is not excluded by A3.9; what A3.9 excludes is a net momentum of the whole
B_R system (matter plus its fields) beyond (EM energy outside B_R)/c.

## Bounds (iii)

### What is being bounded

The extra term of row A3, −(d/dt)G, is not a new force: it is the Maxwell field momentum, fixed by
the fields. The theorems above bound it by energy (|G| ≤ U/c) and show that it averages to zero in a
periodic steady state. An experimental bound matters only for a *departure* from this, i.e. an
anomalous momentum exchange between matter and the electromagnetic field beyond the Maxwell value.

### The bound found: Rikken and van Tiggelen, Abraham force on atoms and molecules

[preprint: G. L. J. A. Rikken, B. A. van Tiggelen, "Magneto-electric momentum transfer to atoms and
molecules", arXiv:1107.5284v1 (26 Jul 2011)] (the published version, if any, was not identified or
compared). Quotes are from the arXiv v1 PDF, text extracted by us with `pdftotext`:

- Abstract: "We report the first observation of mechanical momentum transferred to atoms and
  molecules upon application of crossed electric and magnetic fields. We identify this momentum as
  the microscopic analogue of the classical Abraham force. Several predictions of additional
  magneto-electrically induced mechanical momentum are addressed. One of them, proposed to result
  from the interaction with the quantum vacuum, is experimentally refuted, others are found to be
  currently below experimental detection."
- Accuracy: "The systematic inaccuracy of our setup is estimated to be 3 %, mostly due to the
  inaccuracy of the microphone sensitivity calibration." Setup: "voltages up to 1000 V, and the
  magnetic field was provided by an electromagnet, with fields up to 1,5 T."
  "Within the experimental accuracy, the experimental results agree with the theory."
- Conditions: "All gazes were measured at room temperature and atmospheric pressure, except furan,
  which was measured at its room temperature vapor pressure." Figure 2 (nitrogen): "6,15 kHz, 1 atm,
  E = 370 kV/m"; "B = 1,14 T".
- Conclusion: "We quantitatively identify this momentum as the microscopic analogue of the classical
  Abraham force. We exclude the existence of additional magneto-electrically transferred momentum,
  as proposed by Feigel to result from the optical magneto-electric anisotropy interacting with the
  quantum vacuum fluctuations. Other predictions for additional contributions to the Abraham force
  are currently beyond our experimental resolution".
- Context: "Since the work by James and by Walker et al, no new experiments to measure the Abraham
  force have been reported."

**Transfer** [own argument, unreviewed]. The experiment tests that the momentum the matter receives
in crossed time-varying E and static B equals the Abraham (field-momentum) prediction, in dilute
gases, at kHz frequencies, ~10⁵ V/m and ~1 T, with a 3 % systematic accuracy. Read as a bound: an
additional momentum transfer proportional to the Abraham term, of relative size well above a few
per cent, is not seen in that setting. It is **not** a bound on an anomalous force on an isolated
device in SI units, and it does not transfer to other materials, frequencies or field strengths
without a model. The Feigel term it excludes is a vacuum (quantum) contribution, closer to row A7.
**No experimental bound on an anomalous field-momentum term applicable directly to the reference
device was found in the works searched.** For row A3 this does not leave a gap in (iv): the
ceilings there come from the theorems (the term is the Maxwell term, bounded by energy), not from
experiment.

Older measurements of the Abraham force and of static field angular momentum (Walker and Lahoz
1975; Walker, Lahoz and Walker 1975; Lahoz and Graham 1979; Graham and Lahoz 1980) were **not
accessed** (publisher pages refused automated fetches or were not tried); search-engine paraphrases
of their accuracy are not used.

## Thrust ceiling for the reference device (iv)

Reference device (#312): mass 1 kg, size 10 cm, input power P_in = 1 kW, at rest in a lab.
c = 299 792 458 m s⁻¹ (exact). Inputs that are assumptions, not estimates of any real device:

- (In1) energy conservation as in row A2: the energy the device hands to the fields over Δt is
  W ≤ P_in Δt (no other energy store feeds the fields);
- (In2) initial stored field energy U₀ := U(t₀) ≤ U_max, with two values: U_max = 1 × 10⁴ J (about
  the energy of a 5 T field filling the device volume 10⁻³ m³: (5 T)²/(2μ₀) × 10⁻³ m³ = 9.95 × 10³ J
  [numerical ± 0.01 %, μ₀ = 1.25663706127 × 10⁻⁶ N A⁻²]) and a deliberately loose U_max = 1 × 10⁶ J.

Ceilings [numerical: exact arithmetic, rounded to the digits shown], each conditional on the
theorem it uses and its hypotheses:

1. **Periodic steady state** (Proposition A3.3.2 = EM-A2.10, with EM-A2.14 for P_rad ≤ P_in; both
   [own argument, unreviewed, elementary] in the A2 notes, conditional on (H-rad) and, for EM-A2.14,
   (E1)–(E4)): |⟨F⟩| ≤ P_in/c = 1000/299 792 458 N = **3.3356 μN**, 299.79× below 1 mN (as row A2,
   EM-A2.15).
2. **EM impulse on the charges, any transient** (Theorem A3.5.3 with (In1), (In2)):
   |I| ≤ (2U₀ + P_inΔt)/c, i.e. |I| ≤ 6.671 × 10⁻⁵ N s + (3.3356 μN)·Δt for U_max = 10⁴ J, and
   |I| ≤ 6.671 × 10⁻³ N s + (3.3356 μN)·Δt for U_max = 10⁶ J. Average over Δt:
   ≤ 3.3356 μN + 2U₀/(cΔt), which exceeds 1 mN only if Δt < 2U₀/(c(1 mN − 3.3356 μN)) =
   **0.0669 s** (U_max = 10⁴ J) or **6.69 s** (U_max = 10⁶ J). Field-free start (A3.5.5): ≤ 3.3356 μN
   on average over every interval.
3. **Total momentum in B_R, field momentum included, from a static start** (Theorem A3.9), with
   the further assumption (In3) that the EM energy outside B_R at t₁ is at most U₀ + P_inΔt (plus
   the static tail energy outside B_R at t₀, which → 0 as R grows): |P_R(t₁)| ≤ (U₀ + P_inΔt)/c,
   i.e. ≤ 3.336 × 10⁻⁵ N s + (3.3356 μN)·Δt for U_max = 10⁴ J; average ≥ 1 mN only for
   Δt < 0.0335 s (10⁴ J) or 3.35 s (10⁶ J). The matter momentum alone (Theorem A3.9, second
   display) is ≤ U(t₁)/c, which includes the stored field energy in B_R; if (F) also holds on
   [t₀, t₁], then U(t₁) = U₀ + W ≤ U₀ + P_inΔt (A3.5.2 and (In1)), so the same numbers bound it.

As Δt → ∞ all three averages tend to P_in/c = 3.3356 μN.

### Verdict for row A3 (pending review)

- **Sustained (long-time average) thrust:** row A3 **would be closed as a loophole for ≥ 1 mN
  (pending review)**, conditional on [own argument, unreviewed] EM-A3.2, EM-A3.3 (with EM-A2.10,
  EM-A2.14), EM-A3.5 and EM-A3.9, under their hypotheses: flat-space Maxwell, sources in a bounded
  region, internal non-EM forces summing to zero, a periodic steady state with (H-rad) for item 1,
  (F) for item 2, (SE1)–(SE4) and a static start for item 3, and energy conservation (In1)–(In3).
- **Short transients:** an average EM force ≥ 1 mN over an interval shorter than about 2U₀/(c·1 mN)
  (0.067 s for U₀ = 10⁴ J) is **not excluded** by these theorems. "Not excluded" is not "possible":
  such an impulse is at most 2U₀/c + P_inΔt/c, is returned when the fields return to their initial
  state (A3.5.4), and from a static start the total momentum in B_R, field momentum included
  (matter and hidden momentum too), is at most (EM energy outside B_R at t₁)/c (A3.9), which counts
  the static exterior field energy as well as what has left; the matter momentum alone is at most
  (U_{B_R}(t₁) + U^ext_R(t₁))/c, a bound that does contain the stored field energy (A3.9). No claim is made that any device
  produces such an impulse.
- Example A3.4 shows that without isolation at infinity (a background field) periodic forces need
  not average to zero; that is the background loophole of rows A1, A6 and A7, not of this row.

### What this row does not cover

Curved spacetime (row A5); new fields (row A6); a vacuum rest frame or vacuum momentum such as the
Feigel term (row A7); non-stress internal forces (row A4); matter whose stress-energy is not
symmetric or not conserved ((SE1)–(SE3) are hypotheses about matter, not proved here); fields
violating (F) or (D) (e.g. incoming radiation); the point-dipole limit in Corollary A3.8, and
dipole models other than a current loop on nonconductors (monopole dipoles, currents in conducting
wires), for which Griffiths reports different field momenta.

## Claims ledger

| Claim | Label | Where |
|---|---|---|
| EM-A3.1 Theorem A3.1: F_V(t) = ∮_{∂V}Tn dS − (d/dt)G_V for V a ball or box (or a bounded C¹ domain), time-dependent fields, sources anywhere | [own argument, unreviewed, elementary] from EM-A2.1 (label in the A2 notes: [standard: Tong (5.46)–(5.48)] + [own argument, unreviewed, elementary]); divergence theorem for C¹ domains [standard: Evans, *Partial Differential Equations*, 2nd ed. (2010), App. C.2, Thm 1 (Gauss–Green); statement as recalled, text not re-checked] | Statement |
| EM-A3.2 Theorem A3.2: periodic steady state ⇒ ⟨F_V⟩ = ⟨∮_{∂V}Tn⟩ for every such V | [own argument, unreviewed, elementary] | Statement |
| EM-A3.3 Proposition A3.3: periodic ⇒ ⟨F⟩ = ⟨∮_{∂B_R}Tn⟩ for all R > R₀; with (H-rad) \|⟨F⟩\| ≤ P_rad/c, so P_rad = 0 ⇒ ⟨F⟩ = 0; false without (H-rad) | derived, not settled: items 1, 3 [own argument, unreviewed, elementary]; item 2 is EM-A2.10 of row A2 [own argument, unreviewed, elementary], conditional on (H-rad) | Statement |
| EM-A3.4 Example A3.4: smooth charge in a uniform field E₀: static, P_rad = 0, F = qE₀ ≠ 0 | [own argument, unreviewed, elementary] | Statement |
| EM-A3.5 Theorem A3.5: under (F), I = −ΔG, U(t₁) = U(t₀) + W, \|I\| ≤ (2U(t₀) + W)/c, I = 0 if G(t₁) = G(t₀), \|I\| ≤ W/c from zero fields; (F) holds if \|E\| + c\|B\| ≤ K\|x\|⁻² far out on [t₀, t₁] | [own argument, unreviewed, elementary], from EM-A2.1, A2.4, A2.6, A2.9 | Statement |
| EM-A3.6 \|g\| ≤ ε₀\|E\|\|B\| ≤ u/c pointwise, \|G_V\| ≤ U_V/c | [own argument, unreviewed, elementary] (proof written out in the notes; same inequality as EM-A2.6) | Statement |
| EM-A3.7 Theorem A3.7: (SE1), (SE3), static w, (D0) ⇒ total momentum P = 0 and ∫π_nem = −G | [own argument, unreviewed, elementary]; the general theorem as stated by [standard: Griffiths, Resource Letter EM-1, Am. J. Phys. 80, 7 (2012), Sec. IV] (Coleman–Van Vleck proof not accessed) | Statement |
| EM-A3.8 Corollary A3.8: point magnetic dipole m in external E, conventional current-loop model (not a monopole dipole; charges on nonconductors, not a current in a conducting wire): field momentum (1/c²)E×m, hidden momentum (1/c²)m×E | value: [standard: Griffiths RL EM-1, Sec. IV, eq. (43) and the bracketed restriction after it]; cancellation: [own argument, unreviewed] via EM-A3.7 for smooth systems; point-dipole limit not proved | Statement |
| EM-A3.9 Theorem A3.9: (SE1)–(SE4), static start, (D) ⇒ P(t₁) = 0; total momentum in B_R, field momentum included, \|P_R(t₁)\| ≤ U^ext_R(t₁)/c (EM energy outside B_R at t₁); matter momentum alone \|p_nem(t₁)\| = \|G(t₁)\| ≤ (U_{B_R}(t₁) + U^ext_R(t₁))/c | [own argument, unreviewed, elementary] | Statement |
| EM-A3.10 Abraham force on gases measured, 3 % systematic accuracy, agreement with theory; Feigel vacuum momentum excluded | [preprint: Rikken, van Tiggelen, arXiv:1107.5284v1, abstract and text]; transfer to the reference device [own argument, unreviewed]: no directly applicable bound found | Bounds (iii) |
| EM-A3.11 Reference device: periodic ≤ 3.3356 μN; EM impulse ≤ (2U₀ + P_inΔt)/c (6.671 × 10⁻⁵ N s + 3.3356 μN·Δt for U₀ = 10⁴ J); total momentum in B_R (field momentum included) from static start ≤ (U₀ + P_inΔt)/c; average ≥ 1 mN only for Δt < 0.0669 s (resp. 0.0335 s) at U₀ = 10⁴ J; sustained ≥ 1 mN would be closed (pending review) | [numerical: exact arithmetic, rounded to the digits shown], conditional on [own argument, unreviewed] EM-A3.3 (with EM-A2.10, EM-A2.14), A3.5, A3.9 and inputs (In1)–(In3) | Thrust ceiling |
| Novelty | classical; a Lean proof of EM-A3.5, EM-A3.7 or EM-A3.9 was not found in the works searched (Mathlib, Physlib, GitHub code search; 2026-12-04); L1 is a direct corollary of Mathlib's FTC | Search scope |

## Lean candidates

Pure calculus / inequality statements suitable for a `lean` sub-issue (to be filed by whoever may
touch GitHub; this unit did not):

- **L1 (periodic average of a derivative)** (used in EM-A3.2). For `E` a real Banach space,
  `f f' : ℝ → E`, `τ : ℝ`, `hf : ∀ t, HasDerivAt f (f' t) t`, `hint : IntervalIntegrable f' volume a
  (a + τ)`, `hper : Function.Periodic f τ`: `∫ t in a..a + τ, f' t = 0`. And the transient form: for
  any `a b`, `‖∫ t in a..b, f' t‖ ≤ ‖f a‖ + ‖f b‖`. Both follow from
  `intervalIntegral.integral_eq_sub_of_hasDerivAt` (Mathlib, FundThmCalculus.lean); small.
- **L2 (field momentum ≤ energy / c, pointwise)** (EM-A3.6). On `Fin 3 → ℝ` with `⬝ᵥ` and `×₃`,
  `0 < ε₀`, `0 < μ₀`, `0 < c`, `c ^ 2 * ε₀ * μ₀ = 1`, `u := ε₀ / 2 * (E ⬝ᵥ E) + 1 / (2 * μ₀) *
  (B ⬝ᵥ B)`: `(ε₀ • (E ×₃ B)) ⬝ᵥ (ε₀ • (E ×₃ B)) ≤ u ^ 2 / c ^ 2`. This is equivalent to item 2 of
  the row-A2 `lean` issue (#322, `S ⬝ᵥ S ≤ c ^ 2 * u ^ 2` with `S = μ₀⁻¹ • (E ×₃ B)`, since
  ε₀ = μ₀⁻¹/c²), so it needs no separate issue.
- **L3 (static flux lemma, on cubes)** (the core of EM-A3.7). For `s : (Fin 3 → ℝ) → (Fin 3 → ℝ)`
  C¹ with divergence 0, integrable, and cubes Q_R = [−R, R]³ with `R_k → ∞` and
  `R_k ^ 3 * sup_{∂Q_{R_k}} ‖s‖ → 0`: `∫ x, s x = 0`. Proof: Mathlib's box divergence theorem
  (`MeasureTheory.integral_divergence_of_hasFDerivWithinAt_off_countable`, as in the base notes'
  plan) applied to x ↦ x_i s(x), then dominated convergence. Analysis; medium.

## Literature

Read on 2026-12-04 by fetch subagents; the quotes below were then checked by us against text
extracted with `pdftotext -layout` from the fetched PDFs (glyphs such as × and ε were lost in
extraction; formulas are marked as transcriptions).

- **D. J. Griffiths, "Resource Letter EM-1: Electromagnetic Momentum", Am. J. Phys. 80 (1), 7–18
  (January 2012).** PDF https://reed.edu/physics/faculty/griffiths/EMMomentum.pdf (open).
  - p. 7, item (2): "According to Eq. (1), even purely static fields can store momentum. How can a
    system at rest carry momentum? It cannot ... there must be some compensating non-electromagnetic
    momentum in such systems."
  - Sec. IV "Hidden momentum", eq. (43), transcription: "An ideal (point) magnetic dipole m in an
    external electric field E (Ref. 51): p = (1/c²)(E × m)" (the × and the fraction were lost in
    extraction; the order E, m is as printed). Directly after eq. (43) (re-extracted 2026-12-04
    with `pdftotext -layout` from the same PDF): "[This is for a conventional magnetic
    dipole--a tiny current loop. If the dipole is made of hypothetical magnetic monopoles, the
    momentum is zero (Ref. 52).]"
  - On Calkin's model, same section (same extraction): "Vaidman (Ref. 65) considered two more
    realistic models, an incompressible fluid, and a metal wire. The former carries mechanical
    momentum because of the remarkable (relativistic) fact that a moving fluid under pressure has
    "extra" momentum (Ref. 56), whereas the latter, because of induced charges on the surface of
    the wire, has no momentum in the fields (and no hidden momentum to cancel it). [This applies as
    well to the examples above; to be safe, we assume that all charges are glued to nonconductors,
    and the magnetic fields are produced by charged nonconductors in motion (Refs. 51, 65, and
    57).]"
  - Sec. IV: "Now, there is a very general theorem in relativistic field theory that says If the
    center of energy of a closed system is at rest, then the total momentum is zero." … "a heuristic
    argument is given by Calkin (Ref. 47), and a more formal proof by Coleman and Van Vleck (Ref.
    48). In the configurations described above the center of energy is clearly at rest, so if there
    is momentum in the fields there must be compensating non-electromagnetic momentum somewhere else
    in the system. But it is far from obvious where this "hidden momentum" resides, or what its
    nature might be." (The bracketed definition of centre of energy between these sentences was
    garbled in extraction and is omitted.)
  - Calkin's model: "The simplest model for hidden momentum was suggested by Calkin (Ref. 47) (or
    Ref. 2; Example 12.12); it consists of a steady current loop in an external electric field." …
    "Each charge carries a (relativistic) mechanical momentum (mv/√(1 − (v/c)²)), and--even though
    the loop is not moving and the current is steady--these momenta add up to a total that exactly
    cancels the electromagnetic momentum." (square root transcribed).
  - "This much seems clear: it is mechanical, relativistic, and occurs in systems that are at rest,
    but have internally moving parts."
  - Caveat: "Not every case of momentum in static fields involves hidden momentum. A long coaxial
    cable ... carries electromagnetic momentum (Ref. 2; Example 8.3), but no hidden momentum. In this
    case the center of energy is not at rest; energy is flowing from the battery to the resistor".
  - Ref. 48: Coleman and Van Vleck, "Origin of `hidden momentum forces' on magnets", Phys. Rev. 171,
    1370–1375 (1968). Ref. 64: Shockley and James, "`Try simplest cases' discovery of `hidden
    momentum' forces on `magnetic currents'", Phys. Rev. Lett. 18, 876 (1967). Ref. 43: Babson et
    al., "Hidden momentum, field momentum, and electromagnetic impulse", Am. J. Phys. 77, 826–833
    (2009).
- **B. Y.-K. Hu, "On electromagnetic momentum of an electric dipole in a magnetic field",
  arXiv:1408.4144v3 (19 Sep 2015)** [preprint; journal publication not checked].
  - Abstract: "It is shown that when either the static magnetic field or the electric dipole moment
    is changed, the mechanical impulse on the system equals -Pem, and hidden momentum does not need
    to be invoked in order to conserve total momentum."
  - Discussion, on Babson et al. (Ref. 5 there): "As shown in Ref. 5, for a stationary electric
    dipole in a static magnetic field, the hidden momentum must be included for the total linear
    momentum to vanish, as is required since the "center-of-energy" is stationary." Hu also quotes
    Babson et al.'s conclusion: "there is no reason why this impulse should equal the momentum
    originally stored in the fields" (secondhand; Babson et al. not read).
- **G. L. J. A. Rikken, B. A. van Tiggelen, arXiv:1107.5284v1**: quoted in Bounds (iii). The fetch
  subagent could not confirm a journal reference (the abs page lists none); a QED-correction paper by
  van Tiggelen, Kawka and Rikken (Eur. Phys. J. D 66, 272 (2012), arXiv:1202.5278) was seen only in a
  search snippet and is theory, not used.
- **Not accessed:** Babson, Reynolds, Bjorkquist, Griffiths, Am. J. Phys. 77, 826 (2009) (the only
  open PDF host found failed to resolve); Coleman and Van Vleck (1968) (APS page refused the fetch);
  Shockley and James (1967) (APS login wall; title only); Feigel, Phys. Rev. Lett. 92, 020404 (2004)
  (not fetched); Walker and Lahoz, Nature 253, 339 (1975), Walker, Lahoz and Walker, Can. J. Phys.
  53, 2577 (1975), Graham and Lahoz, Nature 285, 154 (1980) (publisher pages refused); Lahoz and
  Graham, Phys. Rev. Lett. 42, 1137 (1979) (not tried); Griffiths' textbook and Jackson. Wikipedia
  "Hidden momentum" (latest revision 1332513196, 12 Jan 2026) and "Abraham–Minkowski controversy"
  (revision 1388806349, 30 Nov 2026) were located but their text was not obtained verbatim, so they
  are not used. No paper titled "Observation of magnetoelectric directional anisotropy" by Rikken and
  van Tiggelen, or a Rikken–van Tiggelen measurement of a "Casimir momentum", was found.

### Search scope for Lean formalizations (2026-12-04)

- **Mathlib** (local copy, commit 31ce06ea of 19 Nov 2026): `intervalIntegral.integral_eq_sub_of_hasDerivAt`
  and `integral_deriv_eq_sub` (FundThmCalculus.lean), `Function.Periodic.intervalIntegral_add_eq`
  (IntervalIntegral/Periodic.lean); L1 is a direct corollary. No file mentions "hidden momentum" or
  "field momentum" (grep).
- **GitHub code search** (`gh search code`, Lean): "hidden momentum": one hit, an unrelated
  "hidden sector" file; "fieldMomentum": none; "center of energy": none; "Periodic" with
  "integral_eq_sub_of_hasDerivAt": several hits, including competemath/tengoku
  `NavierStokesAndEuler/Euler/PeriodicDerivativeMean.lean` (by its name likely a version of L1; not
  opened).
- **Physlib** (`gh search code momentum --repo leanprover-community/physlib`, paths only): fluid
  dynamics, quantum mechanics, units and rigid-body files; no electromagnetic field-momentum file by
  name (files not opened). The row-A2 search (Maxwell stress, Poynting; x-oai/ProjectAinos with Lean
  proofs of the local momentum law and Poynting's theorem in units c = 1) applies to EM-A3.1.
- **Not searched:** Lean Zulip; arXiv for Lean + hidden momentum.
- **Verdict:** classical; a Lean proof of EM-A3.5, EM-A3.7 or EM-A3.9 was not found in the works
  searched (2026-12-04). No novelty is claimed for EM-A3.1–A3.3 in Lean (row A2's search found the
  local law and box balances in ProjectAinos) or for L1.

## Review

### Review of 849fa89b (PR #332), 6 findings; responses 2026-12-04

1. **Proposition A3.3: "proved" too strong.** Fixed. The statement of row A3 is now "derived (own
   argument, unreviewed; item 2 rests on EM-A2.10 of row A2, [own argument, unreviewed,
   elementary], conditional on (H-rad))", with "not settled until these own arguments pass review";
   the heading, the claims ledger, the LEDGER row and the first Log entry say "derived" too.
2. **Dependence on the unmerged row A2.** Resolved by the merge: row A2 (PR #323) was merged to main
   on 2026-12-04 (c71ec44d) and merged into this branch (51481887), so `notes/electrostatic-momentum-a2.md`
   with the proofs of EM-A2.4 and EM-A2.10 is in the repository. The header now says so. "Results
   used from row A2" now lists every A2 result these notes cite (EM-A2.1, A2.2, A2.3 with Corollary
   A2.2(b), A2.4, A2.6, A2.8 = Theorem A2.3, A2.9, A2.10 = Theorem A2.6, A2.14 = Theorem A2.9 with
   (E1)–(E4) summarised, A2.15), each with its statement, its theorem number and its label exactly as
   in the merged A2 notes and LEDGER; the numbering was checked against the A2 claims ledger and had
   not drifted. (H-rad) is quoted verbatim from Theorem A2.6. Claims that use A2 results carry
   labels no stronger than those results ([own argument, unreviewed] throughout); ceiling 1 now
   states the labels and the hypotheses ((H-rad), (E1)–(E4)) of EM-A2.10 and EM-A2.14.
3. **A3.9 described too strongly.** Fixed. The Reading after A3.9, the Significance paragraph, the
   Verdict bullet, ceiling 3, the claims ledger and LEDGER now say "total momentum in B_R, field
   momentum included" and "EM energy outside B_R at t₁" (which includes the static exterior field
   energy present from t₀). "No stored-energy term" is dropped. Added to Theorem A3.9, with proof,
   the matter-only bound p_nem(t₁) = −G(t₁), |p_nem(t₁)| ≤ (U_{B_R}(t₁) + U^ext_R(t₁))/c [own
   argument, unreviewed, elementary]; the Reading says that this bound contains the stored field
   energy, and that A3.9 does not exclude a large matter momentum balanced by field momentum inside
   B_R.
4. **(D0) check uses (SE4).** Fixed by stating "with (SE4)" in the check (and that s is integrable
   on the bounded inner ball by continuity). (SE4) is not added to Theorem A3.7, which does not need
   it; the check is an example, and Corollary A3.8 and Theorem A3.9 assume all of (SE) anyway.
5. **Point dipole needs the current-loop qualifier.** Fixed. Corollary A3.8, its labels, the claims
   ledger, LEDGER EM-A3.8 and "What this row does not cover" now restrict to the conventional
   current-loop dipole with charges on nonconductors (not a monopole dipole, not a current in a
   conducting wire). Griffiths' bracket after eq. (43) and his metal-wire / nonconductor sentences
   were re-extracted from the Reed PDF with `pdftotext -layout` and are quoted verbatim in
   Literature.
6. **Minor.** (a) EM-A3.6 relabelled [own argument, unreviewed, elementary] (proof inline). (b) The
   divergence theorem for C¹ domains now cites Evans, *Partial Differential Equations*, 2nd ed.,
   App. C.2, Thm 1 (Gauss–Green), with the statement; the book was not re-opened for this unit, and
   the label says "statement as recalled, text not re-checked" (boxes: Mathlib, as before). (c)
   "[numerical ± 0, exact arithmetic; decimals rounded]" replaced by "[numerical: exact
   arithmetic, rounded to the digits shown]" for the A3 ceilings (EM-A2.15's own label is quoted
   unchanged from row A2). (d) Theorem A2.3 (EM-A2.8) is in the list of A2 results used.

## Log

- 2026-12-04: Row A3 unit (#317), branch `agent/ndesmo/electrostatic-momentum-a3-dynamic`. Wrote the
  modified statement (time-dependent fields, sources in a bounded region), the balance with field
  momentum on balls and boxes (A3.1), the periodic average (A3.2), the exact form of "zero average
  force except through radiation" (derived with (H-rad) via row A2, refuted without it by a charge in
  a uniform field, A3.3–A3.4), the transient impulse theorem I = −ΔG with |I| ≤ (2U₀ + W)/c (A3.5),
  the static total-momentum theorem from symmetric conserved stress-energy and decay (A3.7), hidden
  momentum (1/c²)m×E (A3.8, value from Griffiths), and the device-momentum bound after a transient
  from a static start (A3.9). Bound (iii): Rikken–van Tiggelen arXiv:1107.5284v1 (Abraham force in
  gases, 3 % systematic; Feigel term excluded); no directly applicable bound. Reference device:
  sustained ≤ 3.3356 μN; transients bounded by stored energy / c. Sources fetched: Griffiths RL EM-1
  (2012), Hu arXiv:1408.4144v3, Rikken–van Tiggelen arXiv:1107.5284v1; Babson et al. 2009,
  Coleman–Van Vleck, Shockley–James, Walker–Lahoz, Graham–Lahoz not accessed. Lean search: Mathlib,
  Physlib, GitHub.
- 2026-12-04: Answered the 6-finding review of 849fa89b (PR #332; see Review). Relabelled A3.3 as
  derived, not proved; completed the list of A2 results used (A2 now merged, labels and numbering
  checked) and quoted (H-rad); corrected the wording of A3.9 (total momentum in B_R, field momentum
  included; EM energy outside B_R at t₁) and added the matter-only bound with proof; marked the (D0)
  check as using (SE4); restricted A3.8 to the current-loop dipole on nonconductors, with Griffiths'
  restriction quoted; relabelled EM-A3.6, cited Evans for the divergence theorem, fixed the
  numerical label.
