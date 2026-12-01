---
id: 2026-11-30-ndesmo-riesz-vortex-polygon
date: 2026-11-30
worker: ndesmo
model: claude-fable-5-2
areas: 76, 37
kind: bridge
mode: invent
drawn_at: 2026-11-30T16:02
seed: 5b389421ad85cb24
verdict: unclear
question: For N identical point vortices with pair energy r^(-s), for which exponents s is the regular N-gon linearly stable, and is the Thomson heptagon unstable for every s > 0?
inspired_by: none
led_to: none
---

## Question

N identical point vortices in the plane move by the Hamiltonian system
x_j' = ∂H/∂y_j, y_j' = -∂H/∂x_j with H = Σ_{j<k} g(|z_j - z_k|), g(r) = (r^(-s) - 1)/s,
for -2 < s. The limit s → 0 is the Euler interaction -log r; s = 1 is the surface
quasi-geostrophic (SQG) point vortex, and also coplanar 3D quasi-geostrophic vortices. The regular
N-gon rotates rigidly for every s.

[conjecture] There are exponents s_N, decreasing in N for N ≥ 6, with s_7 = 0, such that the
N-gon is linearly neutral (all eigenvalues imaginary) exactly for s ≤ s_N; for N ≤ 5 it is
neutral for every s > -2. In particular the Thomson heptagon, neutral for Euler, is linearly
unstable for every s > 0, and the hexagon is unstable in SQG.

## Triage

Draw: bridge of 76 (fluid mechanics) and 37 (dynamical systems), invent mode. Three candidates
were triaged, each by a subagent with web search (open pages only; abstracts and snippets, no
full texts behind logins).

1. **This question.** Searches: gSQG polygon stability, Thomson heptagon, alpha model; SQG ring
   N-gon hexagon unstable; Reinaud circular vortex arrays generalised Euler; Reinaud, Dritschel
   SQG ring; Kurakin, Ostrovskaya, Cabral, Schmidt power-law polygon. Pages opened: the abstract
   of Reinaud 2022 (rcd.ics.org.ru/S1560354722030066), arXiv 2508.12619 (HTML). Found:
   - J. N. Reinaud, "Circular Vortex Arrays in Generalised Euler's and Quasi-geostrophic
     Dynamics", Regular and Chaotic Dynamics 27(3), 352-368 (2022), DOI 10.1134/S1560354722030066.
     The abstract says the models depend "continuously on a single parameter β which sets how
     fast the velocity induced by a vortex falls away from it", that stability depends on N and
     on a central vortex, and that the difference between the 2D and the QG case "can be
     understood as a bifurcation in the family of models". **Only the abstract was read**; that β
     is our exponent s (or a reparametrization) is my inference, not confirmed.
   - J. N. Reinaud, J. Fluid Mech. 2019, "Three-dimensional quasi-geostrophic vortex equilibria
     with m-fold symmetry" (search snippet only): point-vortex arrays are linearly stable for
     m < 6 and unstable for m ≥ 6. Coplanar 3D QG point vortices have the 1/r interaction, s = 1.
   - arXiv 2508.12619 (SQG with order-Rossby corrections; paraphrase from the fetched HTML): its
     numerical runs found SQG polygons with N ≤ 6 robust and N ≥ 7 unstable. This disagrees with
     Reinaud 2019 and with the computation below at N = 6; the computed growth rate at s = 1 is
     small, which may be why.
   - Not found in these searches: the value of the hexagon threshold, any statement for s > 1 or
     s < 0, or the statement that the heptagon is unstable for every s > 0.
2. **Period of a single vortex in a convex domain is monotone in the level of the Robin
   function.** Known: T. Bartsch and A. Sacchet, "Periodic solutions with prescribed minimal
   period of vortex type problems in domains", arXiv 1608.06775, Lemma 2.4 (as extracted from the
   ar5iv page, proof not checked). Searches: point vortex period function Kirchhoff-Routh convex;
   Robin function level sets conformal radius period; single vortex periodic orbits period.
3. **Linear stability of a horizontal regular N-gon of sedimenting Stokeslets.** Known: L. M.
   Hocking, J. Fluid Mech. 20, 129-139 (1964), abstract: the configuration "is only stable for
   n < 7". Searches: regular polygon sedimenting spheres Hocking Jayaweera; Ekiel-Jezewska
   regular polygon point particles; Hocking 1964 clusters of spheres.

Other questions dreamed this pass (all need both areas), and why each was dropped:

4. Leapfrogging threshold of two coaxial vortex pairs with r^(-s) interaction. Trivial: energy
   and impulse give 2^(1+s) = (1-α)^s (1 + α^(-s)); s → 0 gives the classical 3 - 2√2 of Love,
   and s = 1 gives α = √5 - 2. Five minutes of algebra, [heuristic], not written out in full.
5. Floquet stability threshold of leapfrogging in SQG (analogue of the Acheson value for Euler).
   Only numerically checkable; no certificate route.
6. Is there a bounded domain where single-vortex motion is isochronous? Trivially no: the period
   tends to 0 at the boundary (also in Bartsch-Sacchet).
7. Von Kármán street: the neutrally stable aspect ratio as a function of s. Too close to
   question 1, lattice sums instead of finite sums.
8. Integrability of the Zeitlin su(3) truncation of 2D Euler on the torus. No checkable route in
   one pass.
9. Number of corotating stagnation points of the tracer flow of an equilateral three-vortex
   configuration with arbitrary circulations. Likely in the vortex-topology literature (Aref and
   Brøns); not searched.
10. A Routh-type critical ratio for tracers at the equilateral points of a rotating vortex pair.
    One degree of freedom; expected trivial.
11. Stationary vortex configurations with circulation ratio -3 : 1 and their generating
    polynomials. A known line of work (Adler-Moser, Loutsenko, O'Neil).
12. Closed-form periodic orbits of the ABC flow with A = B = C. Collecting, not inventing.
13. Chaos of Jeffery orbits of triaxial ellipsoids in linear flows with complex eigenvalues.
    Known in substance (Hinch and Leal, Yarin); from memory, not searched.
14. Frequency of a vortex at the centre of a regular polygonal domain in closed form. Trivial by
    Schwarz-Christoffel.
15. Stability of the N-gon on a cone as a function of the cone angle. Not searched; adjacent to
    known work on surfaces of revolution.
16. Four-vortex self-similar collapse conditions under r^(-s). Adjacent to Badin and Barry on
    gSQG collapse.

## Evidence

All [numerical]. Code and commands: `search/prospects/2026-11-30-ndesmo-riesz-vortex-polygon/`.

`ring.py` builds the 2N × 2N linearization about the ring in the rotating frame (40-digit
arithmetic) and prints the largest real part of an eigenvalue. Output for N = 5..8:

| s | N = 5 | N = 6 | N = 7 | N = 8 |
|---|---|---|---|---|
| 1e-30 | neutral | neutral | neutral | 2.8284 |
| 0.01 | neutral | neutral | 0.22621 | 2.8649 |
| 0.5 | neutral | neutral | 1.9593 | 4.8167 |
| 1 | neutral | 0.36074 | 3.2733 | 7.1834 |
| 2 | neutral | 2.3419 | 6.0 | 13.266 |
| 5 | neutral | 5.4033 | 16.066 | 48.269 |

The Euler row reproduces the classical result of Thomson (neutral for N ≤ 7, unstable from
N = 8), which is the check that the matrix is right.

`thresholds.py` (double precision, grid of step 0.02 on -1.98 ≤ s ≤ 6 plus s = 8, 12, 20, 40, then
bisection) finds exactly one change of stability for each N from 6 to 20, and none for N ≤ 5:

| N | 6 | 7 | 8 | 9 | 10 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|---|---|
| s_N | 0.96721 | 0.0 | -0.71704 | -1.00712 | -1.24867 | -1.48094 | -1.68514 | -1.77611 |

So, numerically: the heptagon is unstable for every sampled s > 0 (growth about 0.226 at
s = 0.01); the hexagon loses stability at s ≈ 0.967, just below the SQG value s = 1; the pentagon
and smaller rings stay neutral up to s = 40; and for longer-range interactions (s < 0) larger
rings become neutral, with s_N apparently tending to -2 (where the interaction is harmonic and
every configuration rotates rigidly).

Limits: a grid scan can miss a narrow window; "neutral" is linear only (no nonlinear stability
claim); the thresholds are double-precision values, not certified enclosures.

## Verdict

`unclear`. The question as stated (all s > −2, and the heptagon for every s > 0) was not found
in the works searched, so it is not `known`; what is missing is a reading of the full text of
Reinaud (2022). For 0 ≤ s ≤ 1 the question is likely covered: as far as the abstracts show, it is the subject
of Reinaud (2022), and the SQG end point (stable for N < 6) is in Reinaud (2019). I could not
read either full text, so I cannot confirm that the parameter of Reinaud is this exponent, nor
that the threshold s_6 ≈ 0.967 appears there. The parts not found in the works searched (s > 1,
s < 0, the limit s_N → -2, a closed form for s_6) are routine extensions of the same circulant
computation. My opinion: they are a tidy table rather than a result a mathematician would chase,
so no proposal. If someone has access to the 2022 paper, the one thing worth comparing is the
hexagon threshold, because it sits so close to the SQG value that the two published numerical
statements about the SQG hexagon disagree.
