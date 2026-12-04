"""Triage of another candidate: growth of the monoid <x,y | u = v>, |u| = |v| = k.
Counts classes of words of each length (union-find) and compares with the
coefficients of 1/(1 - 2t + t^k). Usage: python onerel.py k maxlen"""
import sys, itertools
k, L = int(sys.argv[1]), int(sys.argv[2])
def generic(k, L):
    c = [0] * (L + 1); c[0] = 1
    for n in range(1, L + 1):
        c[n] = 2 * c[n - 1] - (c[n - k] if n >= k else 0)
    return c
def growth(u, v, L):
    out = []
    for n in range(L + 1):
        if n < k: out.append(2 ** n); continue
        par = list(range(2 ** n))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        mask = (1 << k) - 1
        for w in range(2 ** n):
            for s in range(n - k + 1):
                if (w >> s) & mask == u:
                    w2 = w ^ ((u ^ v) << s)
                    a, b = find(w), find(w2)
                    if a != b: par[a] = b
        out.append(sum(1 for x in range(2 ** n) if find(x) == x))
    return out
g = generic(k, L); seen = {}
for u in range(2 ** k):
    for v in range(u + 1, 2 ** k):
        seen.setdefault(tuple(growth(u, v, L)), []).append((format(u, f"0{k}b"), format(v, f"0{k}b")))
print("generic", g)
for h, prs in sorted(seen.items()):
    print(list(h), "GENERIC" if list(h) == g else "", len(prs), prs[:6])
