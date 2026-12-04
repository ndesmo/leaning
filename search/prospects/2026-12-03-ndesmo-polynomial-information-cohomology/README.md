# Polynomial information cohomology, degree 2

Code for the probe `prospects/2026-12-03-ndesmo-polynomial-information-cohomology.md`.

- `infocoh.py`: builds the normalised bar complex of information cohomology with coefficients
  the homogeneous polynomials of degree alpha in the unnormalised law, for n variables with the
  given numbers of values, and prints the dimensions of the cohomology groups up to degree
  `kmax`. Ranks are taken modulo a prime, so each printed dimension is an upper bound for the
  rational one.

```
python infocoh.py <alpha> <kmax> <card_1> ... <card_n>
python infocoh.py 2 3 2 3      # alpha = 2, two variables with 2 and 3 values: dim H^2 = 3
python infocoh.py 3 3 2 2      # alpha = 3, two binary variables: dim H^2 = 5
```

Results (all modulo a prime, so upper bounds; the full table is in the probe): for two
variables dim H^0 = dim H^1 = 0, and dim H^2 = 1, 3, 6, 10, 13, 28, 61 at alpha = 2 for
cardinalities (2,2), (2,3), (2,4), (2,5), (3,3), (3,4), (4,4); dim H^2 = 5, 14, 29, 51 for
(2,2) at alpha = 3, 4, 5, 6. For three binary variables at alpha = 2, dim H^2 = 0.

Options:
- `kmax`: the script prints dim H^0 .. H^kmax, so `kmax` must be at least 2 to see H^2
  (`kmax = 3` also prints H^3 and costs one more differential).
- `PRIME=<p>` (environment variable, default 32003): the prime for the ranks. A second prime
  guards against an accidental rank drop.
- `SUB=<N>` (environment variable, default off): use only N random columns of the last
  differential. The printed top dimension is then only an upper bound; used once, for
  (alpha; 2,2,2) = (3; 2,2,2).

Each call reproduces one row of the table in the probe's Evidence section. Needs Python 3 and `numpy`. Runtimes were not recorded in the probe; the cost grows quickly with
the numbers of values and with `kmax`.
