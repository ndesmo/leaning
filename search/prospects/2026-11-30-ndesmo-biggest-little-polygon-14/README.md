# Reproduction

Probe report: `prospects/2026-11-30-ndesmo-biggest-little-polygon-14.md`.
Needs only the Python standard library.

```
python bounds.py
```

`bounds.py` prints, for n = 6, 8, ..., 16, the Foster-Szabo upper bound
(n/2) sin(π/n) − ((n−1)/2) tan(π/(2n−2)) for the area of a unit-diameter n-gon, and the area
(n/8) sin(2π/n) of the regular n-gon of unit diameter. Floating point: the values are [numerical].
