"""Search among automata whose letters permute the blocks of a fixed partition of Q into r blocks,
so every image has rank >= r. Usage: python search_blocks.py m r k trials seed   (n = m*r)"""
import random, sys
from kur import fast_ic, reachable

if __name__ == "__main__":
    m, r, k, trials, seed = map(int, sys.argv[1:6])
    n = m * r; rng = random.Random(seed); best = 0
    for t in range(trials):
        delta = []
        for a in range(k):
            bp = list(range(r)); rng.shuffle(bp)
            mp = [0] * n
            for b in range(r):
                if rng.random() < 0.5:
                    img = list(range(m)); rng.shuffle(img)
                    if rng.random() < 0.6: img[rng.randrange(m)] = rng.randrange(m)
                else:
                    img = [rng.randrange(m) for _ in range(m)]
                for j in range(m): mp[b * m + j] = bp[b] * m + img[j]
            delta.append(tuple(mp))
        delta = tuple(delta)
        if not reachable(delta, n): continue
        for _ in range(12):
            fm = rng.randrange(1, 2 ** n - 1)
            F = {q for q in range(n) if fm >> q & 1}
            v, rk, cnt = fast_ic(delta, F, n)
            if v > best:
                best = v
                print(f"n={n} k={k} sc(ic)={v} F={sorted(F)} minrank={rk} #minimages={cnt} delta={delta} (2^n-1={2**n-1})", flush=True)
