---
id: 2026-12-03-ndesmo-real-rooted-polytope-fourier
date: 2026-12-03
worker: ndesmo
model: claude-fable-5-2
areas: 44, 52
kind: bridge
mode: invent
drawn_at: 2026-12-03T07:50
seed: a4266ca1f2d55c1d
verdict: promising
question: For a zonotope Z in R^n and every direction u, does the Fourier transform of the indicator of Z, restricted to the line through u and continued to complex z, have only real zeros?
inspired_by: none
led_to: #290
---

## Question

Let K be a centrally symmetric convex body in R^n and u a nonzero vector. Put

    F_{K,u}(z) = ∫_K exp(i z <u,x>) dx,   z complex.

This is the Fourier transform of the parallel section function
A_{K,u}(t) = vol_{n-1}(K ∩ {<u,x> = t}); it is an even entire function, real on the real axis.
Say K is *real-rooted* if for every u all zeros of F_{K,u} are real.

**[conjecture] (A)** Every zonotope Z = [-g_1,g_1] + ... + [-g_m,g_m] in R^n is real-rooted.
(By Hurwitz's theorem the same then holds for every zonoid.)

**[conjecture] (A+), stronger, and the proposed route.** Fix u with all a_i = <u,g_i> ≠ 0 and
replace g_i by -g_i where needed so that a_i > 0. Brion's formula gives
(iz)^n F_{Z,u}(z) = Σ_s c_s(u) exp(i z <u,v_s>), the sum over the sign vectors s for which
v_s = Σ s_i g_i is a vertex. Let P_u(w) = Σ_s c_s(u) Π_{i: s_i=+1} w_i, a multi-affine polynomial
in w_1..w_m, so that (iz)^n F_{Z,u}(z) = exp(-i z Σ a_i) P_u(exp(2 i z a_1), ..., exp(2 i z a_m)).
Then P_u has no zero with all |w_i| < 1 (it is a Lee–Yang polynomial). (A+) implies (A), since
Im z > 0 puts every w_i in the open disc, and F is even.

**[conjecture] (B), converse, weaker evidence.** A centrally symmetric convex polytope in R^3
that is real-rooted is a zonotope.

## Triage

Draw: bridge of 44 (integral transforms) and 52 (convex and discrete geometry), invent mode.

**Search for the question (subagent, web search; shallow).** Ten searches, terms including:
zonotope / zonoid with "Fourier transform" and "real zeros"; "section function" with
"Laguerre-Pólya"; "real-rooted exponential polynomial" polytope; "Lee-Yang" zonotope; Fourier
quasicrystal zonotope (Kurasov–Sarnak, Alon–Cohen–Vinzant); Fourier zeros of polytopes and the
Pompeiu problem (Kolountzakis); MathOverflow; DeepMind formal-conjectures (by search engine
only). **No page was opened successfully; the evidence is search snippets only.** Not done: an
arXiv listing search, a direct look at the formal-conjectures repository, AI-result
announcements. Neighbours found, none stating the claim according to the snippets:
- Kolountzakis–Spyridakis, "Curves in the Fourier zeros of polytopal regions and the Pompeiu
  problem", arXiv 2404.03405 (complex zeros of polytope transforms, via Brion–Barvinok);
- Benguria–Levitin–Parnovski, arXiv 0801.1617, and Ryadovkin–Filonov, J. Math. Sci. 198 (2014)
  (real zero sets of the full transform of symmetric convex domains);
- Alon–Cohen–Vinzant, arXiv 2303.03201, "Every real-rooted exponential polynomial is the
  restriction of a Lee-Yang polynomial" (so (A) and (A+) should be equivalent for generic u);
- surveys of Pólya-type results: Csordas arXiv 1309.0055; Dimitrov–Rusev 2011.

Novelty: **not found in the works searched**, and that search was shallow.

**The plane is classical in spirit.** For n = 2 every symmetric convex body is real-rooted: A is
even and concave, one integration by parts turns F into a sine transform of -A', which is
positive and increasing, the hypothesis of Pólya's theorem on trigonometric integrals with only
real zeros. [my derivation; the citation to Pólya 1918/1927 was not confirmed from a source.]
Every symmetric planar convex body is a zonoid, so this agrees with (A).

**The other two triaged questions.**
- *Discrete analogue.* For a centrally symmetric convex lattice polygon P, does Σ_k N_k t^k,
  N_k the number of lattice points of P on the line x = k, have all zeros on the unit circle?
  **False** [numerical, exact small case]: the parallelogram with vertices (-1,2), (0,2),
  (1,-2), (0,-2) has (N_k) = (1,5,1), and 1 + 5t + t^2 has real roots off the circle. 2304 of
  3000 random polygons fail (`siblings.py`). Dropped.
- *Sum against integral.* For a convex lattice polygon P and real s, is
  Σ_{m in P∩Z^2} exp(<s,m>) ≥ ∫_P exp(<s,x>) dx? At s = 0 this is Pick's theorem; in R^3 it
  fails at s = 0 (Reeve tetrahedra). Holds in 1500 random trials, smallest ratio 1.081
  [numerical] (`siblings.py`). Search (subagent, 5 searches, snippets only): only exact
  Euler–Maclaurin identities found (Brandolini–Colzani–Robins–Travaglini arXiv 2004.09377;
  Karshon–Sternberg–Weitsman arXiv math/0507572; Berline–Vergne arXiv 1002.3522), no
  inequality. Not found in the works searched; not probed further. It survives as a spare
  question, smaller than the one chosen.

**Also dreamed, and why dropped.**
1. Which symmetric convex bodies in R^3 are real-rooted? Became (A) and (B) after the data.
2. Is the octahedron real-rooted? No: in direction e_1, F = 8(z - sin z)/z^3, with non-real zeros.
3. Is the Hilbert transform of A_{K,u} positive on (0,∞)? Trivial: A is even and unimodal.
4. Is φ^{-1/n} concave on the dual cone, φ the Laplace transform of the indicator of a convex
   cone (Koszul–Vinberg)? Trivial: reverse Minkowski inequality for the exponent -n.
5. Are marginals of the covariogram log-concave? Trivial from Brunn–Minkowski.
6. Is the adjoint polynomial (numerator of the Laplace transform of a polyhedral cone)
   hyperbolic? A recognised question in the positive-geometry literature; scout's business.
7. Ehrhart polynomials as Mellin-type transforms with zeros on a line: known family
   (Bump et al., Rodriguez-Villegas).
8. For which K is exp(-||x||_K^p) positive definite? Known (Koldobsky, embedding in L_p).
9. Discrete covariogram determination of lattice convex sets: known in the plane.
10. Discrete X-rays of convex lattice sets in few directions: known (Gardner–Gritzmann).
11. Is the pushforward of a cube (box spline) real-rooted? Trivial: a product of sinc functions.
12. Are products of real-rooted bodies real-rooted? Trivial: F factorises.
13. Is the l_p ball in R^3 real-rooted exactly when it is a zonoid (p ≥ 2)? Kept as a test of
    (B) beyond polytopes; not computed.
14. Mellin transform of F_{K,u} along rays and fractional derivatives of A at 0: known
    (Koldobsky's Fourier approach to sections).
15. Does real-rootedness of all central sections of K imply it for K? Too vague to check this pass.

## Evidence

All [numerical], double precision. Code in
`search/prospects/2026-12-03-ndesmo-real-rooted-polytope-fourier/`.

**Method (`probe.py`).** (iz)^3 F is computed as an exponential sum from tetrahedra with apex
at the centre (Hermite–Genocchi). Zeros in the box |Re z| < R, |Im z| < 6 are counted by the
argument principle and compared with the number of sign changes on the real axis; the width of
K in direction u is normalised to 2. A surplus is a non-real zero, then located by Newton.

**`python probe.py`** (R = 60, six random directions each):

| body | zonotope? | directions with non-real zeros |
|---|---|---|
| cube | yes | 0/6 |
| hexagonal prism | yes | 0/6 |
| rhombic dodecahedron | yes | 0/6 |
| truncated octahedron | yes | 0/6 |
| octahedron | no | 5/6 |
| cuboctahedron | no | 3/6 |
| truncated cube | no | 4/6 |
| icosahedron | no | 5/6 |
| dodecahedron | no | 4/6 |
| hexagonal bipyramid | no | 5/6 |

Example: octahedron, a non-real zero near 30.84174 + 1.45001 i.

**`python zonotopes.py`** (R = 40, five random directions each). Random zonotopes with 4, 5,
6, 8 and 12 Gaussian generators, four of each: **0 bad directions in all 100 (zonotope,
direction) pairs**, about 25 zeros each. Random symmetric non-zonotopes (convex hull of ±5 to
±10 Gaussian points): the two trials whose lines were kept in the log had 4/5 bad directions
each; the earlier four lines were not saved (rerun to see them).

**`python leeyang.py`**, the test of (A+). For m = 3..7 generators, six random (zonotope,
direction) pairs each, 200000 points per pair with w_1..w_{m-1} in the open disc (half of them
within 10^-1..10^-6 of the torus): the solved w_m always has |w_m| ≥ 1; the minimum over each
batch is 1.000000 to six digits. With the generators *not* oriented (some a_i < 0) the minimum
drops to 0.0002, as it should, which shows the test can fail.

**Limits of the evidence.** Zeros are only examined for |Re z| < 40 or 60 and |Im z| < 6; a
double real zero would be miscounted (none arose); nothing is certified in interval arithmetic;
only n = 3 was run. (B) rests on eight non-zonotopes failing and is not tested on smooth bodies.

## Verdict

**Promising.** The statement is exact, the split between zonotopes and non-zonotopes was clean
in every case run, and the stronger form (A+) held on about 6 million sample points with a
test that fails visibly when set up wrongly. Not found in the works searched (shallow search;
it must be redone properly before any claim of novelty). How interesting it is, is my opinion:
it would give a Fourier-analytic characterisation of zonoids among symmetric convex bodies,
and a geometric family of Lee–Yang polynomials.

**How a solution would be checked.** A proof of (A+) for m = n+1 generators (one multi-affine
polynomial identity plus a Lee–Yang zero-freeness statement) is a Lean target. On the numerical
side, a counterexample or a confirmed case is a certificate: zero counts in a box by the
argument principle in interval arithmetic, against certified real sign changes. Neither was
done in this pass.

**Best first attack, and where it stops.** Prove (A+) by induction on the number of
generators. For m = n the zonotope is a parallelepiped and P_u is a constant times
Π (w_i - 1), which is Lee–Yang. For the step Z = Z' + [-g,g] one wants P for Z as a
stability-preserving operation on P for Z' (an Asano-type contraction, or a linear operator
covered by Borcea–Brändén). I did not find the recursion: adding a segment sweeps Z' and does
not act on the indicator by a convolution, so the coefficients c_s(u) of Z are not a simple
function of those of Z'. The next things to try are the zonotopal tiling formula
F_Z = Σ_B |det B| exp(i<ξ,t_B>) Π_{i in B} sinc<ξ,g_i> over bases B, and the identity relating
the directional derivative of the indicator of Z along g to facet measures. A checkable target
short of the full proof: (A+) for m = n + 1 (in R^3, the rhombic dodecahedron family), where
P_u is an explicit polynomial in four variables.
