"""E5: simulated annealing for m points with distinct distances in a product space
(factors: P c = path of length c, C c = cycle Z_{2c}; cost = sum c).  Objective = number of
excess collisions sum_v max(0, cnt[v]-1).  Usage:
  python sa.py m seconds seed K1 c1 [K2 c2 ...]      prints the best found; appends hits to certs.txt"""
import sys, time, numpy as np, numba as nb
from math import comb
from prod import factor

def space(spec):
    Ds = [factor(k, c) for k, c in spec]
    D = np.zeros((1, 1), np.int64)
    for F in Ds:
        a, b = len(D), len(F)
        D = (D[:, None, :, None] + F[None, :, None, :]).reshape(a*b, a*b)
    return np.ascontiguousarray(D.astype(np.int64))

@nb.njit(cache=True)
def anneal(D, m, iters, T0, seed):
    np.random.seed(seed)
    P = D.shape[0]; maxd = D.max()
    sel = np.random.choice(P, m, replace=False)
    cnt = np.zeros(maxd + 1, np.int64)
    for i in range(m):
        for j in range(i+1, m): cnt[D[sel[i], sel[j]]] += 1
    def cost_of(cnt):
        s = cnt[0] * 100
        for v in range(1, len(cnt)):
            if cnt[v] > 1: s += cnt[v] - 1
        return s
    cur = cost_of(cnt); best = cur; bestsel = sel.copy()
    for it in range(iters):
        T = T0 * (1.0 - it / iters) + 1e-3
        i = np.random.randint(m); old = sel[i]; new = np.random.randint(P)
        ok = True
        for j in range(m):
            if sel[j] == new: ok = False
        if not ok: continue
        delta = 0
        for j in range(m):
            if j == i: continue
            v = D[old, sel[j]]
            cnt[v] -= 1
            if v == 0: delta -= 100
            elif cnt[v] >= 1: delta -= 1
        for j in range(m):
            if j == i: continue
            v = D[new, sel[j]]
            if v == 0: delta += 100
            elif cnt[v] >= 1: delta += 1
            cnt[v] += 1
        if delta <= 0 or np.random.random() < np.exp(-delta / T):
            sel[i] = new; cur += delta
            if cur < best:
                best = cur; bestsel = sel.copy()
                if best == 0: return 0, bestsel
        else:
            for j in range(m):
                if j == i: continue
                cnt[D[new, sel[j]]] -= 1
                cnt[D[old, sel[j]]] += 1
    return best, bestsel

if __name__ == '__main__':
    m, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    a = sys.argv[4:]; spec = [(a[i], int(a[i+1])) for i in range(0, len(a), 2)]
    D = space(spec); n = sum(c for _, c in spec)
    sizes = [len(factor(k, c)) for k, c in spec]
    t0 = time.time(); best = 10**9; r = 0
    while time.time() - t0 < secs:
        b, s = anneal(D, m, 2_000_000, 1.0, seed * 100003 + r); r += 1
        best = min(best, b)
        if b == 0:
            pts = []
            for idx in s:
                idx = int(idx); coords = []
                for z in reversed(sizes): coords.append(idx % z); idx //= z
                pts.append(tuple(reversed(coords)))
            pts.sort()
            line = f"m={m} n={n} C={comb(m,2)} spec={spec} pts={pts}"
            print(line, flush=True)
            with open('certs.txt', 'a') as f: f.write(line + '\n')
            break
    print(f"done m={m} n={n} spec={spec} best={best} restarts={r} {time.time()-t0:.0f}s", flush=True)
