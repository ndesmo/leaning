"""Float coordinate search of the deltas for the density-dependent bound (dens.py). Not rigorous.
usage: python opt_dens.py 3,5,7,11,13,17,19 [--plain]
Prints the best value and a rational delta vector (denominators <= 60) to feed into dens.py."""
import sys
from fractions import Fraction as F
from dens import run

S = [int(t) for t in sys.argv[1].split(",")]
plain = "--plain" in sys.argv
f = lambda ds: run(S, ds, plain, exact=False)
ds = [0.25, 1 / 3, 0.4] + [0.5] * (len(S) - 4)
best = f(ds)
step = 0.05
while step > 1e-4:
    imp = False
    for i in range(len(ds)):
        for s in (step, -step):
            t = list(ds); t[i] = min(0.5, max(0.0, t[i] + s))
            v = f(t)
            if v < best - 1e-13: best, ds, imp = v, t, True
    if not imp: step /= 2
rat = [F(d).limit_denominator(60) for d in ds]
print(S, "plain" if plain else "density", "float best", best, [round(d, 4) for d in ds])
print("rational", [str(r) for r in rat], "exact", float(run(S, rat, plain)))
