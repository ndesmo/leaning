"""Where the Best Fit waste sits for x_k = frac(k*phi): bins by number of items, and waste by bin type.
Usage: python anatomy.py"""
import bisect, math
phi = (1 + 5 ** 0.5) / 2
def bf(N):
    gaps = []; cnt = []          # parallel sorted lists: remaining gap, items in bin
    for k in range(1, N + 1):
        x = (k * phi) % 1.0
        i = bisect.bisect_left(gaps, x)
        if i < len(gaps):
            g = gaps.pop(i); c = cnt.pop(i)
            j = bisect.bisect_left(gaps, g - x)
            gaps.insert(j, g - x); cnt.insert(j, c + 1)
        else:
            j = bisect.bisect_left(gaps, 1.0 - x)
            gaps.insert(j, 1.0 - x); cnt.insert(j, 1)
    return gaps, cnt
print("N bins waste/sqrtN | bins with 1,2,3,4+ items | waste in each class | single bins with gap>1/2, their waste | #gaps<1/sqrtN")
pts = []
for N in [1597, 4181, 10946, 28657, 75025, 196418, 514229]:
    gaps, cnt = bf(N)
    w = sum(gaps)
    nb = [sum(1 for c in cnt if c == t) for t in (1, 2, 3)] + [sum(1 for c in cnt if c >= 4)]
    wb = [sum(g for g, c in zip(gaps, cnt) if c == t) for t in (1, 2, 3)] + [sum(g for g, c in zip(gaps, cnt) if c >= 4)]
    s_big = [(g) for g, c in zip(gaps, cnt) if c == 1 and g > 0.5]
    tiny = sum(1 for g in gaps if g < N ** -0.5)
    pts.append((math.log(N), math.log(w)))
    print(N, len(gaps), f"{w / math.sqrt(N):.3f}", "|", nb, "|", [round(v, 1) for v in wb], "|", len(s_big), round(sum(s_big), 1), "|", tiny)
n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
slope = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
print(f"least-squares exponent of waste on these N: {slope:.4f}")
