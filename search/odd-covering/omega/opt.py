"""Float optimisation (NOT rigorous) of per-stage deltas for S = first k odd primes,
and for alternative processing orders (rank permutations, 3 always first)."""
import numpy as np, itertools, sys
from scipy.optimize import minimize
from explore import sieve, total, law, conv, ED
import math

PR = [p for p in sieve(2000) if p > 2]

def total_order(order, deltas, H):
    # order: list of primes after 3 in processing order
    dist = np.zeros(H + 1); dist[1] = 1.0
    dist = conv(dist, law(2.0, 3, H)); EX = ED(2.0, 3)
    U = np.arange(H + 1, dtype=float); tot = 0.0
    for p, d in zip(order, deltas):
        c = 1 / (1 - d); a = d * (p - 1); kk = int(math.ceil(a))
        tot += c / (p - 1) * (EX - a + np.sum((a - U[1:kk]) * dist[1:kk]))
        dist = conv(dist, law(c, p, H)); EX *= ED(c, p)
    return tot

def best(order, x0=None):
    H = max(order) // 2 + 2
    n = len(order)
    x0 = x0 if x0 is not None else [0.35] * n
    r = minimize(lambda x: total_order(order, x, H), x0, method="L-BFGS-B",
                 bounds=[(0.0, 0.5)] * n)
    return r.fun, r.x

if __name__ == "__main__":
    for k in range(5, 11):
        order = PR[1:k]
        v, x = best(order)
        print("k=%d inc-order best %.4f deltas %s" % (k, v, np.round(x, 3)), flush=True)
    for k in (6, 7, 8):
        res = []
        for perm in itertools.permutations(PR[1:k]):
            v = total_order(list(perm), [0.35] * (k - 1), max(PR[1:k]) // 2 + 2)
            res.append((v, perm))
        res.sort()
        print("k=%d top orders at delta=.35:" % k, [(round(v, 4), p) for v, p in res[:3]], flush=True)
        v, x = best(list(res[0][1]))
        print("   optimised best order %.4f" % v, flush=True)
