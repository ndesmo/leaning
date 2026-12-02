"""Float coordinate-descent over a grid of a_p = delta_p (p-1) (step 1/40), no flags,
delta <= dmax. NOT rigorous; finalists are re-evaluated exactly by gen.py/verify_omega.py."""
import numpy as np, sys
from opt import PR, total_order
k = int(sys.argv[1]); dmax = float(sys.argv[2])
order = PR[1:k]; H = 2 * max(order) + 2
a = [min(dmax, 0.4) * (p - 1) for p in order]
f = lambda a: total_order(order, [ai / (p - 1) for ai, p in zip(a, order)], H)
best = f(a)
for sweep in range(12):
    improved = False
    for i, p in enumerate(order):
        top = min(dmax, 1 - 1 / p - 1e-9) * (p - 1)
        for ai in np.arange(0, top + 1e-12, 0.025):
            b = list(a); b[i] = ai; v = f(b)
            if v < best - 1e-12: best, a, improved = v, b, True
    if not improved: break
print(k, dmax, "%.6f" % best, [round(x, 3) for x in a])
