"""Random / structured search for large sc(icL) and sc(cicL). Usage: python search.py n k trials seed"""
import random, sys, itertools
from kur import fast_ic, fast_cic, reachable, minimize

def best_over_F(delta, n):
    b = (0, None, None, None)
    for fm in range(1, 2 ** n - 1):
        F = {q for q in range(n) if fm >> q & 1}
        v, r, m = fast_ic(delta, F, n)
        if v > b[0]: b = (v, sorted(F), r, m)
    return b

if __name__ == "__main__":
    n, k, trials, seed = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    best = (0,)
    for t in range(trials):
        # bias: letters are permutations or low-defect maps, so the minimal rank stays >= 2 often
        delta = []
        for a in range(k):
            p = list(range(n)); rng.shuffle(p)
            for _ in range(rng.choice([0, 0, 1, 1, 2, 3])):
                p[rng.randrange(n)] = rng.randrange(n)
            delta.append(tuple(p))
        delta = tuple(delta)
        if not reachable(delta, n): continue
        b = best_over_F(delta, n)
        if b[0] > best[0]:
            best = b + (delta,)
            print(f"n={n} k={k} sc(ic)={b[0]} F={b[1]} minrank={b[2]} #minimages={b[3]} delta={delta} (2^n-1={2**n-1})", flush=True)
