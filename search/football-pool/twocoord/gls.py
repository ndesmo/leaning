"""Upper bounds on g(m) (min uncovered in H(5,3) with m words) by simulated annealing. python gls.py lo hi iters"""
import sys, os, random, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
n, N = 5, 243
B = [ball(w, n) for w in range(N)]
def run(m, iters, seed):
    rnd = random.Random(seed)
    S = rnd.sample(range(N), m); inS = [False]*N
    for s in S: inS[s] = True
    cov = [0]*N
    for s in S:
        for v in B[s]: cov[v] += 1
    unc = sum(1 for v in range(N) if cov[v] == 0)
    best = unc; T = 2.0
    for it in range(iters):
        T = max(0.05, 2.0 * (1 - it / iters))
        i = rnd.randrange(m); out = S[i]
        # pick an uncovered point's ball member as candidate when possible
        inn = rnd.randrange(N)
        if inS[inn]: continue
        d = 0
        for v in B[out]:
            if cov[v] == 1: d += 1
        for v in B[inn]:
            c = cov[v] - (1 if v in B[out] else 0)
            if c == 0: d -= 1
        if d <= 0 or rnd.random() < math.exp(-d / T):
            for v in B[out]: cov[v] -= 1
            for v in B[inn]: cov[v] += 1
            inS[out] = False; inS[inn] = True; S[i] = inn
            unc += d
            if unc < best: best = unc
    return best
if __name__ == "__main__":
    lo, hi, iters = map(int, sys.argv[1:4])
    for m in range(lo, hi + 1):
        print(m, min(run(m, iters, s) for s in range(4)), flush=True)
