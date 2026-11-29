#!/usr/bin/env python3
"""lift.py WIT_a G3 G5 OUT -- lift a case-(a) witness psi: primes -> Z3 x Z5 x Zr (b = 1) to
H = G3 x G5 (G3 in {9, 3x3}, G5 in {25, 5x5}) by Theorem-1-style embeddings; B = transversal.
Prints the lifted psi(2), psi(3) (for use as --fix2/--fix3)."""
import sys, itertools
L = open(sys.argv[1]).read().split("\n"); G3, G5, out = sys.argv[2], sys.argv[3], sys.argv[4]
hd = dict(t.split("=") for t in L[0].split()); n = int(hd['n']); r = int(hd['G'].split(',')[-1])
val = {int(t.split('=')[0]): tuple(map(int, t.split('=')[1].split(','))) for t in L[1].split()}
e3 = {'9': (lambda x: (3 * x,), [(0,), (1,), (2,)], [9]), '3x3': (lambda x: (x, 0), [(0, i) for i in range(3)], [3, 3])}[G3]
e5 = {'25': (lambda x: (5 * x,), [(j,) for j in range(5)], [25]), '5x5': (lambda x: (x, 0), [(0, j) for j in range(5)], [5, 5])}[G5]
M = e3[2] + e5[2] + [r]
psi = {l: e3[0](v[0]) + e5[0](v[1]) + (v[2],) for l, v in val.items()}
B = [a + b for a in e3[1] for b in e5[1]]
with open(out, 'w') as f:
    f.write("n=%d G=%s\n" % (n, ",".join(map(str, M))))
    f.write(" ".join("%d=%s" % (l, ",".join(map(str, psi[l]))) for l in sorted(psi)) + "\n")
    f.write("B=" + ";".join(",".join(map(str, h)) for h in B) + "\n")
print(",".join(map(str, M)), ",".join(map(str, psi[2])), ",".join(map(str, psi[3])))
