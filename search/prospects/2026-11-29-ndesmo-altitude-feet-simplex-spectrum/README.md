# Reproduction

Probe report: `prospects/2026-11-29-ndesmo-altitude-feet-simplex-spectrum.md`.
Needs numpy and sympy. Run from this folder (`feet_probe.py` imports `simplex_maps.py`).

```
python simplex_maps.py    # numpy only, fixed seed
python feet_probe.py      # sympy and numpy
```

- `simplex_maps.py` defines three maps on n-simplices (intouch points, altitude feet, facet
  circumcentres). For n = 2..7 it prints the eigenvalues of each shape map's Jacobian at the
  regular simplex, by central differences in squared-edge-length coordinates, and then runs
  100 random orbits per case. Floating point: every value is [numerical].
- `feet_probe.py` computes the altitude-feet map exactly for n = 3 on two one-parameter
  families of tetrahedra (regular base with a moving apex; tetragonal disphenoids) and prints
  the multiplier at the regular tetrahedron on each (-5/3 and -7). It then follows 20000 random
  tetrahedra for 60 steps and prints quantiles of the normalised volume (double precision, no
  error control).
