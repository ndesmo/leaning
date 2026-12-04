"""Side checks: (a) offline lower bound vs Best Fit for frac(k*phi); (b) FFD on harmonic items 1/2..1/n;
(c) min sum lcm(i, sigma(i)) by the Hungarian method."""
import math, sys
from fractions import Fraction
sys.path.insert(0, __file__.rsplit("side.py", 1)[0])
from pack import run

print("(a) rule comparison, waste / sqrt(N)")
for name in ["phi", "sqrt2", "sqrt3", "e", "pi", "random"]:
    out, _ = run(name, 300000, "bf")
    print(name, " ".join(f"{k}:{w / math.sqrt(k):.3f}" for k, b, w, f in out if k >= 1000 and not f or k in (317811 - 121393, 121393, 10946)))
for name in ["phi", "sqrt2"]:
    out, _ = run(name, 30000, "ff")
    print("FF", name, " ".join(f"{k}:{w / math.sqrt(k):.3f}" for k, b, w, f in out if k >= 1000))

# offline: two-per-bin matching bound for phi: sort, match largest with smallest greedily (items may also triple up; this is an upper bound on OPT)
phi = (1 + 5 ** 0.5) / 2
for N in [1000, 10000, 100000, 1000000]:
    xs = sorted((k * phi) % 1.0 for k in range(1, N + 1))
    # first-fit-decreasing style upper bound using best fit decreasing
    import bisect
    gaps = []; bins = 0
    for x in reversed(xs):
        i = bisect.bisect_left(gaps, x)
        if i < len(gaps):
            g = gaps.pop(i); bisect.insort(gaps, g - x)
        else:
            bins += 1; bisect.insort(gaps, 1 - x)
    print(f"offline BFD N={N}: bins={bins} waste={bins - sum(xs):.3f}  ceil(sum)={math.ceil(sum(xs))}")

print("(b) FFD on 1/2..1/n vs ceil(H_n - 1)")
bad = []
for n in range(2, 400):
    items = [Fraction(1, k) for k in range(2, n + 1)]
    bins = []
    for x in items:
        for j in range(len(bins)):
            if bins[j] + x <= 1:
                bins[j] += x; break
        else:
            bins.append(x)
    lb = math.ceil(sum(items))
    if len(bins) != lb: bad.append((n, len(bins), lb))
print("n where FFD > lower bound:", bad[:40], "count", len(bad))

print("(c) min sum lcm(i, sigma(i))")
try:
    import numpy as np
    from scipy.optimize import linear_sum_assignment
    vals = []
    for n in range(1, 41):
        C = np.array([[math.lcm(i, j) for j in range(1, n + 1)] for i in range(1, n + 1)])
        r, c = linear_sum_assignment(C)
        vals.append(int(C[r, c].sum()))
    print(vals)
    print("identity sum n(n+1)/2:", [n * (n + 1) // 2 for n in range(1, 41)] == vals)
except Exception as e:
    print("scipy missing:", e)
