"""Structure of the known perfect sets: antipodal pair, middle weights, parity classes, cuts."""
from collections import Counter
from itertools import combinations
from load import perfect_sets, dist

for m, ss in perfect_sets().items():
    N = m*(m-1)//2
    print(f"=== m={m} N={N}: {len(ss)} sets")
    for idx, s in enumerate(ss[:6] if m == 6 else ss):
        # antipodal pair = pair at distance N
        (i, j), = [(i, j) for i, j in combinations(range(m), 2) if dist(s[i], s[j]) == N]
        x0 = s[i]
        pts = [''.join('1' if a != b else '0' for a, b in zip(p, x0)) for p in s]  # translate x0 -> 0
        mid = [k for k in range(m) if k not in (i, j)]
        w = sorted(min(pts[k].count('1'), N - pts[k].count('1')) for k in mid)
        par = [pts[k].count('1') % 2 for k in range(m)]
        a = par.count(0); b = m - a
        # cuts: columns as sets of points (normalised to exclude point i)
        cols = Counter(tuple(k for k in range(m) if pts[k][c] == '1') for c in range(N))
        sizes = sorted((len(S), wgt) for S, wgt in cols.items())
        middist = sorted(dist(pts[p], pts[q]) for p, q in combinations(mid, 2))
        print(f" set{idx}: split(a,b)=({a},{b}) mid min(w,N-w)={w} #cuts={len(cols)} (|S|,wt)={sizes}")
        print(f"   middle-pair distances={middist}")
