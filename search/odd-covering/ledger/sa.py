"""Near-cover search on Z/L: one residue per divisor d>1 of L, maximise the covered fraction.
Simulated annealing on single-residue moves + best-response polishing (numba). [numerical]
usage: python sa.py L seeds sweeps [out.json]"""
import sys, json, time, numpy as np
from numba import njit

def divisors(L):
    return sorted(d for d in range(2, L + 1) if L % d == 0)

@njit(cache=True)
def init_counts(L, mods, res):
    cnt = np.zeros(L, np.int32)
    for k in range(len(mods)):
        d = mods[k]
        for x in range(res[k], L, d): cnt[x] += 1
    return cnt

@njit(cache=True)
def best_response(L, mods, res, cnt, k):
    """best residue for modulus k given the others; returns (r, gain in covered cells vs current)"""
    d = mods[k]; r0 = res[k]
    for x in range(r0, L, d): cnt[x] -= 1
    score = np.zeros(d, np.int64)
    for x in range(L):
        if cnt[x] == 0: score[x % d] += 1
    rb = r0; sb = score[r0]
    for r in range(d):
        if score[r] > sb: sb = score[r]; rb = r
    for x in range(rb, L, d): cnt[x] += 1
    res[k] = rb
    return rb

@njit(cache=True)
def anneal(L, mods, res, sweeps, T0, T1, seed):
    np.random.seed(seed)
    cnt = init_counts(L, mods, res)
    unc = 0
    for x in range(L):
        if cnt[x] == 0: unc += 1
    best = unc; bestres = res.copy()
    nm = len(mods)
    nsteps = sweeps * nm
    for s in range(nsteps):
        T = T0 * (T1 / T0) ** (s / nsteps)
        k = np.random.randint(nm); d = mods[k]
        r0 = res[k]; r1 = np.random.randint(d)
        if r1 == r0: continue
        delta = 0
        for x in range(r0, L, d):
            if cnt[x] == 1: delta += 1
        for x in range(r1, L, d):
            if cnt[x] == 0: delta -= 1
            elif cnt[x] == 1 and (x - r0) % d == 0: delta -= 0  # handled: x in both classes impossible (same d)
        if delta <= 0 or np.random.random() < np.exp(-delta / T):
            for x in range(r0, L, d): cnt[x] -= 1
            for x in range(r1, L, d): cnt[x] += 1
            res[k] = r1; unc += delta
            if unc < best: best = unc; bestres[:] = res
    return best, bestres

def polish(L, mods, res):
    cnt = init_counts(L, mods, res)
    while True:
        u0 = int((cnt == 0).sum())
        for k in range(len(mods)): best_response(L, mods, res, cnt, k)
        u1 = int((cnt == 0).sum())
        if u1 >= u0: return u1, res

if __name__ == "__main__":
    L = int(sys.argv[1]); seeds = int(sys.argv[2]); sweeps = int(sys.argv[3])
    out = sys.argv[4] if len(sys.argv) > 4 else f"bulk/sa_{L}.json"
    mods = np.array(divisors(L), np.int64)
    print("L", L, "moduli", len(mods), "sum 1/d", sum(1 / d for d in mods))
    results = []
    t = time.time()
    for sd in range(seeds):
        rng = np.random.default_rng(sd)
        res = np.array([rng.integers(d) for d in mods], np.int64)
        for k in range(len(mods)):  # greedy start
            pass
        b, br = anneal(L, mods, res, sweeps, 3.0 * L / 1000 + 2, 0.05, sd)
        u, pr = polish(L, mods, br.copy())
        results.append((u, [int(v) for v in pr]))
        print(f"seed {sd}: anneal {b} polish {u} uncovered frac {u / L:.6f}  t={time.time() - t:.0f}s", flush=True)
    results.sort(key=lambda z: z[0])
    json.dump({"L": L, "mods": [int(d) for d in mods], "results": results[:10]}, open(out, "w"))
    print("BEST uncovered", results[0][0], "of", L, "=", results[0][0] / L)
