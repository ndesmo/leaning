"""Annealing in H(5,3)=F^4 x F (block j = words with top coordinate j) with fixed block sizes prof, minimising
sum_j max(0, v_j - cap_j), v_j = uncovered words in block j. python hls.py a0 a1 a2 c0 c1 c2 iters"""
import sys, os, random, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
N = 243; B = [ball(w, 5) for w in range(N)]
def pen(v, cap): return sum(max(0, v[j] - cap[j]) for j in range(3))
def run(prof, cap, iters, seed):
    rnd = random.Random(seed)
    S = []
    for j in range(3): S += rnd.sample(range(81 * j, 81 * j + 81), prof[j])
    inS = [False] * N
    for s in S: inS[s] = True
    cov = [0] * N
    for s in S:
        for v in B[s]: cov[v] += 1
    v = [sum(1 for w in range(81 * j, 81 * j + 81) if cov[w] == 0) for j in range(3)]
    cur = pen(v, cap); best = (cur, list(v), list(S))
    for it in range(iters):
        T = max(0.05, 1.5 * (1 - it / iters))
        i = rnd.randrange(len(S)); out = S[i]; j = out // 81
        inn = 81 * j + rnd.randrange(81)
        if inS[inn]: continue
        for w in B[out]: cov[w] -= 1
        for w in B[inn]: cov[w] += 1
        nv = list(v)
        for w in set(B[out]) | set(B[inn]):
            pass
        nv = [sum(1 for w in range(81 * k, 81 * k + 81) if cov[w] == 0) for k in range(3)]
        d = pen(nv, cap) - cur
        if d <= 0 or rnd.random() < math.exp(-d / T):
            inS[out] = False; inS[inn] = True; S[i] = inn; v = nv; cur += d
            if cur < best[0]: best = (cur, list(v), list(S))
            if cur == 0: return best
        else:
            for w in B[inn]: cov[w] -= 1
            for w in B[out]: cov[w] += 1
    return best
if __name__ == "__main__":
    a = list(map(int, sys.argv[1:7])); it = int(sys.argv[7])
    for seed in range(6):
        b = run(a[:3], a[3:], it, seed)
        print("prof", a[:3], "cap", a[3:], "penalty", b[0], "v", b[1], "S", sorted(b[2]), flush=True)
        if b[0] == 0: break
