"""Best Fit / First Fit bin packing of the Kronecker sequence x_k = frac(k*alpha), k = 1..N.
Prints waste W(N) = (bins used) - (sum of items) at checkpoints.
Usage: python pack.py <alpha: phi|sqrt2|e|pi|random> <N> [bf|ff]
Floats are used; the smallest slack margin seen in a fit decision is printed as a sanity check."""
import sys, math, bisect, random

def run(alpha_name, N, rule="bf"):
    rnd = random.Random(1)
    alpha = {"phi": (1 + 5 ** 0.5) / 2, "sqrt2": 2 ** 0.5, "e": math.e, "pi": math.pi,
             "sqrt3": 3 ** 0.5, "random": None}[alpha_name]
    fibs = {1, 2}
    a, b = 1, 2
    while b < 10 * N:
        a, b = b, a + b
        fibs.add(b)
    checks = set(f for f in fibs if f <= N) | {10 ** j for j in range(1, 9) if 10 ** j <= N} | {N}
    gaps = []            # sorted remaining capacities of open bins (best fit)
    order = []           # remaining capacities in opening order (first fit)
    bins = 0
    total = 0.0
    margin = 1.0
    out = []
    for k in range(1, N + 1):
        x = rnd.random() if alpha is None else (k * alpha) % 1.0
        total += x
        if rule == "bf":
            i = bisect.bisect_left(gaps, x)
            if i < len(gaps):
                g = gaps.pop(i)
                margin = min(margin, g - x)
                if i > 0:
                    margin = min(margin, x - gaps[i - 1])
                r = g - x
                bisect.insort(gaps, r)
            else:
                if gaps:
                    margin = min(margin, x - gaps[-1])
                bins += 1
                bisect.insort(gaps, 1.0 - x)
        else:
            for j, g in enumerate(order):
                if g >= x:
                    order[j] = g - x
                    break
            else:
                bins += 1
                order.append(1.0 - x)
        if k in checks:
            out.append((k, bins, bins - total, k in fibs))
    return out, margin

if __name__ == "__main__":
    name, N = sys.argv[1], int(sys.argv[2])
    rule = sys.argv[3] if len(sys.argv) > 3 else "bf"
    out, margin = run(name, N, rule)
    print(f"alpha={name} rule={rule}  (min decision margin {margin:.3e})")
    for k, bins, w, isfib in out:
        print(f"N={k:>9} bins={bins:>8} waste={w:10.4f} {'F' if isfib else ''}")
