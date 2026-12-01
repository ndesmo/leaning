"""Float coordinate line-search of deltas (grid j/240 in [0,1/2]) for f1dp.run. Not rigorous.
usage: python opt.py 3,5,7,... [g95|c1] [--plain] [--init=d5,d7,...]   -> prints best float U and the deltas"""
import sys
from fractions import Fraction as F
from f1dp import run

S = [int(t) for t in sys.argv[1].split(",")]
start = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "g95"
plain = "--plain" in sys.argv
G = [F(j, 240) for j in range(121)]
f = lambda ds: run(S, ds, start, plain, exact=False)
ds = [F(1, 4), F(1, 3), F(2, 5)] + [F(1, 2)] * (len(S) - 4)
ds = ds[:len(S) - 1]
for a in sys.argv:
    if a.startswith('--init='): ds = [F(t) for t in a[7:].split(',')]
best = f(ds)
for it in range(8):
    old = best
    for i in range(len(ds)):
        for g in G:
            t = list(ds); t[i] = g; v = f(t)
            if v < best - 1e-14: best, ds = v, t
    if best > old - 1e-14: break
print(",".join(map(str, S)), start, "plain" if plain else "density", "best", best)
print("deltas", ",".join(str(d) for d in ds))
