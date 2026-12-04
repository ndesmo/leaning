"""Variant B (float, NOT rigorous): allow delta_p in [0, 1-1/p] (gamma_p = c_p <= p)."""
import numpy as np
from scipy.optimize import minimize
from opt import PR, total_order
for k in range(5, 10):
    order = PR[1:k]; H = max(order) + 2
    bnds = [(0.0, 1 - 1 / p - 1e-9) for p in order]
    bestv = None
    for x0 in ([0.35] * len(order), [0.5] * len(order), [0.25] * len(order)):
        r = minimize(lambda x: total_order(order, x, H), x0, method="L-BFGS-B", bounds=bnds)
        if bestv is None or r.fun < bestv[0]: bestv = (r.fun, r.x)
    print("k=%d variantB %.4f deltas %s" % (k, bestv[0], np.round(bestv[1], 3)), flush=True)
