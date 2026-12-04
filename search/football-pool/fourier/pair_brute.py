"""Independent brute-force check (no solver) of the coordinate-pair projection bound: a 3x3 nonneg integer table n
(marginal of e on coordinates i,j) with total X = 13M - 729 whose row sums and column sums are pairwise
congruent mod 10 and whose two diagonal families (u = (1,1), (1,2)) have class sums pairwise congruent mod 7."""
import itertools
def comps(s, k):
    if k == 1: yield (s,); return
    for a in range(s + 1):
        for r in comps(s - a, k - 1): yield (a,) + r
for M in (57, 58, 59):
    X = 13 * M - 729; cnt = 0
    for r0 in range(X + 1):
        for r1 in range(X - r0 + 1):
            r2 = X - r0 - r1
            if (r0 - r1) % 10 or (r0 - r2) % 10: continue
            for a in comps(r0, 3):
                for b in comps(r1, 3):
                    for c in comps(r2, 3):
                        t = (a, b, c)
                        cols = [sum(t[i][j] for i in range(3)) for j in range(3)]
                        if (cols[0] - cols[1]) % 10 or (cols[0] - cols[2]) % 10: continue
                        ok = True
                        for (u1, u2) in ((1, 1), (1, 2)):
                            E = [0, 0, 0]
                            for i in range(3):
                                for j in range(3): E[(u1 * i + u2 * j) % 3] += t[i][j]
                            if (E[0] - E[1]) % 7 or (E[0] - E[2]) % 7: ok = False
                        if ok: cnt += 1
    print(f"M={M} X={X}: {cnt} admissible pair tables")
