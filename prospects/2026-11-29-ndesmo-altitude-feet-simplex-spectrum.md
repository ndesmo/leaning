---
id: 2026-11-29-ndesmo-altitude-feet-simplex-spectrum
date: 2026-11-29
worker: ndesmo
model: claude-fable-5-2
areas: 51, 37
kind: bridge
drawn_at: 2026-11-29T17:27
seed: d81ee75edffc17a4
verdict: unclear
question: Does the altitude-feet map on shapes of n-simplices have exactly the multipliers -(2n+1) and -(n+2)/n at the regular simplex, for every n ≥ 2?
inspired_by: none
led_to: none
---

## Question

For a non-degenerate n-simplex T in R^n, let F(T) be the simplex whose vertices are the feet of the
n+1 altitudes of T (the orthic triangle when n = 2). F commutes with similarities, so it acts on
the space of shapes, which has dimension n(n+1)/2 - 1. The regular simplex is a fixed shape.

[conjecture] For every n ≥ 2, the derivative of the shape map of F at the regular simplex is
diagonalizable with exactly two eigenvalues:

- -(n+2)/n, with multiplicity n;
- -(2n+1), with multiplicity (n+1)(n-2)/2 (absent when n = 2).

In particular the regular simplex is a repelling fixed shape in every dimension, and the strongest
expansion rate grows linearly with n. For n = 2 this is the classical multiplier -2 of the pedal
map on triangle angles (A → π - 2A).

Two companion formulas came out of the same computation, with the same multiplicities
[conjecture, same evidence]:

- intouch map (vertices → tangency points of the inscribed sphere): -1/n (multiplicity n) and -1
  (multiplicity (n+1)(n-2)/2);
- facet-circumcentre map (vertices → circumcentres of the facets): (n²-2)/n (multiplicity n) and
  -1 (multiplicity (n+1)(n-2)/2).

A second, global question was looked at and not settled: do typical orbits of F on tetrahedra
flatten (normalised volume → 0)?

## Triage

Draw: bridge of 51 (geometry) and 37 (dynamical systems). No earlier probes in either area.

Three candidates were triaged. The literature search was one subagent with web search, 5 queries
(listed below). It is a thin search: Forum Geometricorum and Elemente der Mathematik were not
searched separately, and MathOverflow could not be opened.

1. **Intouch map on tetrahedra: does the shape always converge to the regular tetrahedron?**
   Dropped: known, and false as stated. Drozdov, "Modified contact simplex iteration",
   arXiv 2108.09840, says in its introduction that for simplices of dimension above 2 the sequence
   has no unique limit and that odd and even iterates have two limits, citing a MathOverflow
   question ("Tetrahedron insphere iteration") and work of Brandts and Křížek. Only the
   introduction of Drozdov's paper was read; the cited sources were not opened. Our numerics agree
   [numerical]: 0 of 100 random tetrahedra converge to the regular shape in 300 steps, and the
   linearization has the neutral eigenvalue -1.
2. **Altitude-feet map on n-simplices: linearization at the regular simplex.** Not found. Near
   misses: a paper on the chaotic behaviour of iterated pedal simplices restricted to orthocentric
   simplices ("d-kites"), seen only as a search snippet; arXiv 2611.01247, "When Pedal Shapes Come
   Back", on pedal iterates with respect to a point; Robinson, "On pedal tetrahedra" (Edinburgh
   Math. Notes); the triangle case (Kingston and Synge; Lax; Ungar). This is the probe.
3. **Facet-circumcentre map on tetrahedra: is its iteration studied?** Not found. Near misses:
   Rabinowitz, arXiv 2101.02592 (centres on the faces, no iteration); arXiv 0906.0352, "Dynamical
   systems of simplices in dimension 2 or 3" (a different map). Not probed further, apart from
   the eigenvalues above.

Queries run: "iterated intouch tetrahedron contact tetrahedron insphere tangency points converges
regular tetrahedron"; "iterated orthic tetrahedron pedal tetrahedron sequence dynamics shape";
"pedal simplex iteration dynamics space of simplex shapes n-simplex iterated pedal chaos";
"tetrahedron of circumcenters of faces iteration converges regular tetrahedron"; "Tetrahedron
insphere iteration mathoverflow fedja". Pages opened: arXiv 2108.09840 (abstract and HTML
introduction), arXiv 0906.0352 (abstract).

Novelty of the conjecture is therefore at most: not found in these works and queries.

Other questions dreamed this pass, and why each was dropped:

4. Pedal (orthic) map on triangles is chaotic. Known (Kingston and Synge, Lax, Ungar).
5. Incentral triangle (feet of the angle bisectors) iteration converges to equilateral. Believed
   known; not searched.
6. Reflection triangle iteration. Recalled as studied by Nicollier (Forum Geometricorum); not
   re-searched.
7. Intouch triangle iteration. Trivial: linear contraction on angles.
8. Which triangle centres give a chaotic cevian-triangle map? A collection, not one statement.
9. Pentagram-type maps on polygons inscribed in conics. Heavily studied (Schwartz and others).
10. Circumcentre map on pentagons (circumcentres of consecutive vertex triples). Possibly open,
    but the quadrilateral case has a known literature and I could not state a sharp conjecture
    without data. Left for another pass.
11. Japanese-theorem rectangle map: a rectangle of sides a ≤ b, diagonal d, goes to the rectangle
    of incentres, of sides d-b and d-a. A one-dimensional map on the aspect ratio; trivial.
12. Periodic billiard paths in tetrahedra. A known open area; scout's business.
13. Dynamics on Descartes quadruples of curvatures. Known (Apollonian group).
14. Outer billiards on kites. Known (Schwartz).
15. Steiner symmetrization along an irrational rotation of directions. Known convergence results.
16. Iterating evolutes of polygons. Known (Arnold, Fuchs, Izmestiev, Tabachnikov).
17. Polygon → polygon of incentres of consecutive vertex triples. No sharp statement found.
18. Napoleon-type iterations. Linear, known.

Items 4 to 18 were judged from memory, not searched.

## Evidence

Code is in `search/prospects/2026-11-29-ndesmo-altitude-feet-simplex-spectrum/`.

- [numerical] `python simplex_maps.py` computes the Jacobian of each shape map at the regular
  simplex by central differences in squared-edge-length coordinates (step 1e-6, eigenvalues
  rounded to 5 decimals), for n = 2, ..., 7. Output for the feet map:

  | n | eigenvalue (multiplicity) | eigenvalue (multiplicity) |
  |---|---|---|
  | 2 | -2 (2) | |
  | 3 | -1.66667 (3) | -7 (2) |
  | 4 | -1.5 (4) | -9 (5) |
  | 5 | -1.4 (5) | -11 (9) |
  | 6 | -1.33333 (6) | -13 (14) |
  | 7 | -1.28571 (7) | -15 (20) |

  These match -(n+2)/n and -(2n+1) to the printed precision. The formulas were fitted to these
  six values; they are not derived. The intouch and facet-circumcentre values match their
  formulas above in the same way, for the same n.
- [computer algebra, n = 3 only; not Lean-checked] `python feet_probe.py` computes the feet map
  exactly with sympy on two one-parameter families of tetrahedra that the map preserves:
  regular base with apex at height t (multiplier at the regular tetrahedron exactly -5/3), and
  tetragonal disphenoids (multiplier exactly -7). That these two families are tangent to the two
  eigenspaces is my symmetry argument, not checked: the squared-edge perturbations split under
  the symmetric group into irreducible pieces of dimensions n and (n+1)(n-2)/2, and the Jacobian
  commutes with the group, so it is a scalar on each.
- [numerical] Flattening, `python feet_probe.py`: 20000 random tetrahedra (Gaussian vertices),
  60 steps. The median of log10(normalised volume) drifts from -0.62 to -1.57 and the 5 percent
  quantile from -1.70 to -6.92, but on steps starting below 1e-6 the mean change is +0.009 and
  57 percent of such steps decrease. So the data do not decide whether the flat tetrahedra
  attract typical orbits. Double precision only; no error control.
- [numerical] Global runs in `simplex_maps.py` use only 100 random simplices per case, and for
  the feet map with n = 4 and 5 many runs broke down numerically (70 and 20 of 100). Nothing is
  claimed from them beyond "no orbit converged to the regular shape".

## Verdict

`unclear`. The statement is exact and checkable (the map is a rational function of the
coordinates, so the claim is a finite computation for each n), and it holds exactly for n = 2.
But it does not meet the bar for `promising`, and no proposal is filed. What is missing:

- **A real search.** Five queries is too thin to say the statement is absent from the
  literature. The nearest miss, the paper on iterated pedal simplices of orthocentric simplices,
  was seen only as a snippet and has to be read; Forum Geometricorum, Elemente der Mathematik
  and MathOverflow were not searched.
- **Evidence beyond a fit.** The general-n formulas were fitted to six numerical values, not
  derived. The exact n = 3 case rests on my symmetry argument, which is unchecked.
- **A reason to care.** I cannot say in two sentences why a mathematician would care beyond
  "the classical -2 has a clean n-dimensional form". In my opinion the interest is modest.

(This verdict was first recorded as `promising`; the reviewer of the probe log pointed out that
the report's own caveats contradict that, and it was changed to `unclear`.)

Best first attack: by the symmetry argument above, the conjecture reduces for each n to two
one-variable derivatives, along (a) the family with a regular facet and the apex moved along its
axis, and (b) a family in the other irreducible piece, for instance moving two disjoint edges in
opposite senses. Family (a) looks doable by hand for general n; I stopped before doing it.
Family (b) for general n is where the work is. The same two derivatives would settle the
intouch and facet-circumcentre formulas.

What is missing for the global question: a model of the map near flat tetrahedra (four nearly
coplanar points), where each foot is close to its own vertex, to decide whether flatness grows or
shrinks on average.
