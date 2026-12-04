# Real zeros of the Fourier transform of a zonotope along lines

Code for the probe `prospects/2026-12-03-ndesmo-real-rooted-polytope-fourier.md`. Everything
here is double-precision numerics; nothing is certified. Needs Python 3 with `numpy` and
`scipy`. Run each script from this folder (`zonotopes.py` imports `probe.py`).

| Script | What it does | Reproduces |
|---|---|---|
| `probe.py` | For centrally symmetric polytopes in R^3 and random directions u, counts the zeros of z → FT(1_P)(zu) in the box abs(Re z) < 60, abs(Im z) < 6 by the argument principle, compares with the real sign changes, and locates any non-real zero by Newton | the `python probe.py` table in Evidence |
| `zonotopes.py` | The same test (R = 40) on random zonotopes and on random centrally symmetric non-zonotopes | the `python zonotopes.py` paragraph |
| `leeyang.py` | Tests the stronger form (A+): samples w_1..w_{m-1} in the open disc, solves the multi-affine polynomial P_u for w_m and records the least modulus; a value below 1 would refute it | the `python leeyang.py` paragraph |
| `siblings.py` | Quick triage of two sibling questions (lattice-point section polynomials; discrete against continuous exponential sums over a lattice polygon) | the "Also dreamed" notes in Triage |

```
python probe.py
python zonotopes.py
python leeyang.py
python siblings.py
```

`python leeyang.py --unoriented` is the control for `leeyang.py`: the generators are left
unoriented and the least modulus falls well below 1.

Each prints its results to the terminal. The random seeds are fixed in the scripts. Measured on
a laptop: `leeyang.py` about 20 seconds, `zonotopes.py` about 6 minutes; `probe.py` takes
longer than 10 minutes.

Results in one line: no zonotope tested had a non-real zero (4 named, 20 random, 5 or 6
directions each); every non-zonotope tested had one in some direction (7 named, 6 random); the
Lee–Yang test (A+) held on all samples and its control failed as it should.
