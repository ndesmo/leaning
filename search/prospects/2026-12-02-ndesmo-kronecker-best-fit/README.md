# Best Fit bin packing of the Kronecker sequence frac(k·phi)

Needs Python 3 only (standard library). Probe: `prospects/2026-12-02-ndesmo-kronecker-best-fit.md`.

    python pack.py phi 1000000 bf    # bins and waste W(N) at Fibonacci N and powers of 10 (slow)
    python pack.py phi 30000 ff      # the same for First Fit (quadratic time; keep N small)
    python anatomy.py                # bins by number of items, waste by bin type, fitted exponent
    python side.py                   # other alpha, First Fit, offline Best Fit Decreasing

- `pack.py <phi|sqrt2|sqrt3|e|pi|random> <N> [bf|ff]` packs x_k = frac(k·alpha), k = 1..N, in
  order and prints, at each checkpoint, N, the number of bins and the waste
  W(N) = bins − sum of items. It also prints the smallest slack margin seen in a fit decision.
- `anatomy.py` runs Best Fit for phi at seven Fibonacci N from 1597 to 514229 and prints the
  number of bins holding 1, 2, 3 and 4 or more items, the waste in each class, and a
  least-squares exponent of W against N.
- `side.py` prints W/sqrt(N) for several alpha under Best Fit at N = 300000 and under First Fit
  at N = 30000, and the waste of offline Best Fit Decreasing at N = 10^3 .. 10^6. It also holds
  the quick checks of the two other triaged candidates (harmonic items; lcm assignment).

Run times were not recorded. The Best Fit runs keep a sorted Python list, so expect N = 10^6
to be slow.

**Floating-point caveat.** Everything here is double precision; no run uses exact arithmetic.
The smallest margin in any fit decision up to N = 10^6 was 2.0e-7, far above rounding error, so
the packings are believed to be the true ones, but that is not certified. All output is
[numerical].
