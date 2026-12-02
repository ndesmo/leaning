"""Float coordinate line-search of deltas over the grid j/240 in [0,1/2] for dens.py. Not rigorous.
usage: python opt_dens2.py 3,5,7,11,13,17,19 [--plain]"""
import sys
from fractions import Fraction as F
from dens import run
S = [int(t) for t in sys.argv[1].split(",")]
plain = "--plain" in sys.argv
G = [F(j, 240) for j in range(121)]
f = lambda ds: run(S, ds, plain, exact=False)
ds = [F(1, 4), F(1, 3), F(2, 5)] + [F(1, 2)] * (len(S) - 4)
best = f(ds)
for it in range(6):
    for i in range(len(ds)):
        for g in G:
            t = list(ds); t[i] = g; v = f(t)
            if v < best - 1e-13: best, ds = v, t
print(S, "plain" if plain else "density", "grid best", best, [str(d) for d in ds])
print("exact", float(run(S, ds, plain)), "deltas", ",".join(str(d) for d in ds))
