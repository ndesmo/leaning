# Probe 2026-11-30-ndesmo-riesz-vortex-polygon

Needs Python 3 with `numpy` and `mpmath`.

```
python ring.py 1e-30,0.01,0.1,0.5,1,1.5,2,3,5 2 12   # growth rates, 40 digits (about a minute)
python thresholds.py                                 # critical exponents for N = 2..20, double precision
```

Both build the same matrix: the linearization, in the rotating frame, of N identical point vortices
with pair energy (r^-s - 1)/s about the regular N-gon. Outputs are quoted in the probe report.
