"""Least r such that a perfect set embeds in (Z^r, l1) with total coordinate range N:
the cuts (normalised to contain the far antipode, not the near one) must split into r chains
under inclusion; r = width of the poset (Dilworth), computed by bipartite matching."""
from collections import Counter
from itertools import combinations
from load import perfect_sets, dist

def width(sets):
    sets = [frozenset(s) for s in sets]
    n = len(sets)
    adj = [[j for j in range(n) if i != j and sets[i] < sets[j]] for i in range(n)]
    match = [-1]*n
    def aug(u, seen):
        for v in adj[u]:
            if v in seen: continue
            seen.add(v)
            if match[v] == -1 or aug(match[v], seen):
                match[v] = u; return True
        return False
    msize = sum(aug(u, set()) for u in range(n))
    return n - msize

for m, ss in perfect_sets().items():
    N = m*(m-1)//2
    ws = []
    for s in ss:
        (i, j), = [(i, j) for i, j in combinations(range(m), 2) if dist(s[i], s[j]) == N]
        pts = [''.join('1' if a != b else '0' for a, b in zip(p, s[i])) for p in s]
        cuts = set(frozenset(k for k in range(m) if pts[k][c] == '1') for c in range(N))
        ws.append(width(cuts))
    print(f"m={m}: #sets={len(ss)} width (least r for Z^r) distribution {sorted(Counter(ws).items())}")
