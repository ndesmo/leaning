---
id: 2026-11-30-ndesmo-biggest-little-polygon-14
date: 2026-11-30
worker: ndesmo
model: claude-fable-5-2
areas: 49
kind: single
mode: scout
drawn_at: 2026-11-30T07:01
seed: 1859fe974586487a
verdict: promising
question: What is the largest area of a convex polygon with 14 sides and diameter 1 (the biggest little polygon problem, open for even n ≥ 14)?
inspired_by: none
led_to: #227
---

## Question

A scouted problem, not an invented one (scout mode). **Graham's biggest little polygon problem:**
for even n, find the maximum area A(n) of a convex n-gon whose diameter (largest distance between
two vertices) is 1. Label: a recognised open problem; no value of A(14) is claimed here.

- For odd n the regular n-gon is optimal (Reinhardt 1922). For even n ≥ 6 it is not.
- Solved even cases: n = 6 (Graham 1975), n = 8 (Audet, Hansen, Messine, Xiong 2002, by
  computer), n = 10 and 12 (attributed to Henrion and Messine 2013; that attribution was not read
  at its source this pass).
- **Open: every even n ≥ 14.** The smallest open case is n = 14.

Area fit: this is a finite-dimensional, non-convex global optimization problem (a quadratically
constrained quadratic program). It sits on the "optimization" side of area 49 and could equally
be filed under 52 or 90. The draw was 49 and the candidate was found by searching optimization
problems there.

## Triage

Two subagents searched on 2026-11-30, with the access rule in their briefs (no site that bars AI
agents; erdosproblems.com not fetched). Sources read: arXiv abstract and HTML pages, Wikipedia,
one RePEc journal record, one company blog. "Read" below means the page was fetched this pass by
a subagent; "not read" means the claim rests on a search snippet or on memory. I did not re-read
the pages myself.

**Open status of the chosen problem.**
- Bingane and Mossinghoff, "Small polygons with large area", arXiv 2204.04547, J. Global Optim.
  88 (2024) 1035-1050: the maximal area "is unknown for even n of 14 or more" (read, abstract).
- Wikipedia, "Biggest little polygon" (read): statement, Reinhardt, Graham, the 2002 solution of
  n = 8. It also says Foster and Szabo (2007) proved Graham's conjecture on the diameter graph of
  the optimum, and that uniqueness and symmetry of the optimum remain open.
- Search for a later solution: web searches for a 2023-2026 paper settling n = 14 found none.
  This is a weak negative: it was not a sweep of arXiv listings. Whoever takes the problem must
  repeat the check.

**Records (read from Table 4 of the ar5iv copy of arXiv 2204.04547).**

| n | best known polygon (numerical, lower bound) | Foster-Szabo upper bound | gap |
|---|---|---|---|
| 14 | 0.7675310111 | 0.7684036467 | about 8.7e-4 |
| 16 | 0.7718613220 | 0.7724408116 | about 5.8e-4 |

The upper bound is (n/2) sin(π/n) − ((n−1)/2) tan(π/(2n−2)); `bounds.py` recomputes both values
to ten places [numerical]. The lower bounds are floating-point optima with an axis of symmetry;
the paper does not claim they are optimal.

**Other candidates found, and why each ranked lower.**

1. *Pólya–Szegő polygonal Faber–Krahn conjecture* (1951): among n-gons of given area the regular
   one minimises the first Dirichlet eigenvalue. Known for n = 3, 4 only. Read: Bogosel and Bucur,
   arXiv 2203.16409 (J. Éc. polytech. Math. 11 (2024) 19-105), reduce each n ≥ 5 to finitely many
   certified computations; Bogosel and Bucur, arXiv 2406.11575, prove local minimality of the
   regular pentagon and hexagon with interval arithmetic. A September 2026 arXiv paper (Cheng,
   Gui, Hu, Li, as reported by the subagent) states the conjecture "has remained open for more
   than seventy years" and treats large n. This has the strongest outside evidence of importance
   of anything found, and is squarely in area 49. Ranked second because the reachable partial win
   (rigorous local minimality for n = 7, 8, beating n = 5, 6) needs validated finite elements for
   eigenvalues and shape Hessians, which this project has no tooling for and Lean cannot yet
   state; the size of the global computation for n = 5 was not read. Worth a scout pass of its
   own.
2. *Maximal perimeter and maximal width of unit-diameter n-gons, n a power of two ≥ 16.* Read:
   Bingane, arXiv 2106.11831: both are "unknown" for n = 2^s, s ≥ 4. A sibling of the chosen
   problem; ranked lower because the exact records were not read and the first open case is
   larger (n = 16).
3. *Thomson problem, next proven N.* Proved cases reported: N = 5 (Schwartz), and in autumn 2026
   N = 7 and N = 8 by several groups, some with Lean (read: one company blog and one arXiv
   abstract, whose dates disagree; the N = 8 paper was not read). N = 9 appears to be next, with
   no source confirming it is open. Ranked lower: crowded and moving fast, so the risk of
   duplicating work is high.
4. *Newton's problem of minimal resistance for convex bodies without rotational symmetry.* Read:
   Wachsmuth, arXiv 2511.09177: characterising the optimal shapes "is an open problem"; only
   numerical upper bounds are given. Ranked lower: infinite-dimensional, and no certified lower
   bound to improve was found. Probably no reachable partial win.
5. *Planar soap bubble clusters with four or more regions.* Only partly verified (Alama, Bronsard,
   Vriend, arXiv 2307.12200, read, covers one lens-cluster case). No exact open statement was
   pinned down. Dropped.
6. *Blondel and Megretski, Unsolved Problems in Mathematical Systems and Control Theory (2004).*
   The list exists (read: its web page); no individual problem was read or screened. Left for a
   later scout.
7. Kelvin problem, Gamow liquid drop thresholds, Smale's 7th problem: nothing certifiable found
   or nothing read; not candidates.

## Evidence

**Evidence of importance (outside this project).** A named problem with a century of attempts:
Reinhardt (1922), Graham (J. Combin. Theory A, 1975), Audet, Hansen, Messine and Xiong (2002),
Foster and Szabo (2007), Henrion and Messine (2013), Bingane and Mossinghoff (2024). It has its
own Wikipedia article and is used as a benchmark in global optimization. How much the field would
value the next case is my opinion: a recognised but specialised problem.

**Partial wins, each with the record it would beat.**
1. A certified upper bound A(14) < 0.7684036467, the Foster-Szabo value, the best upper bound
   found in the sources read (from 2007).
2. A rigorous enclosure of the best known 14-gon (interval arithmetic), turning the lower bound
   0.7675310111 from floating point into a proved inequality. Small, and a prerequisite for 3.
3. A(14) determined: a certificate that the upper bound meets the lower bound to a stated
   precision, as was done for n = 8, 10, 12.

**Our edge.** If Foster and Szabo's theorem fixes the diameter graph (a cycle of length n − 1 with
one pendant edge), the problem is a polynomial optimization in about n − 2 angles. Upper bounds
come from interval branch and bound or from sum-of-squares certificates, both of which can be
checked independently of the search that found them, and the statement needs only plane geometry,
which Mathlib has. Henrion and Messine reportedly used moment relaxations for n = 10 and 12;
n = 14 is the next size.

**Risks.** The gap is 8.7e-4, so the certificate must be tight; n = 14 may be too large for an
exact sum-of-squares certificate, leaving only partial win 1 or 2. The Foster-Szabo reduction
must be read at its source before it is relied on. The open-status search was shallow.

Reproduce the bound: `python search/prospects/2026-11-30-ndesmo-biggest-little-polygon-14/bounds.py`.

## Verdict

`promising`: open according to a 2024 journal paper and a shallow later search, with records read
at their source, a named first target (a certified upper bound below 0.7684036467 for n = 14) and
a way to check any answer (interval or sum-of-squares certificates, then Lean). Nothing here is
proved or new; this pass only located the problem and its records.
