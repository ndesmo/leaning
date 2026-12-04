"""Signed 2-hole 72-configurations near the 73-codes: x = 1_C - delta_a - delta_b + delta_g (sum 72), C a 73-code
class representative, a,b,g arbitrary words (a=b allowed; a or b not in C or g in C give entries -1 or 2).
Records hole sets with exactly 2 holes, no point with f < 0, and tallies the hole distance, separately for
'true' (x in {0,1}) and 'signed' configurations.  f recomputed from scratch for each hit (independent check)."""
import glob, numpy as np, collections
from common6 import ball, Q, dist, Bmat
NB = np.array([ball(w) for w in range(Q)])
B = Bmat()
tally = {"true": collections.Counter(), "signed": collections.Counter()}
for path in sorted(glob.glob("../anatomy/bulk/class73_*.txt"))[:2]:
    C = [sum(int(ch) * 3 ** i for i, ch in enumerate(l.strip())) for l in open(path) if l.strip()]
    x0 = np.zeros(Q, int); x0[C] = 1; f0 = B @ x0
    assert f0.min() >= 1 and x0.sum() == 73
    for a in range(Q):
        fa = f0.copy(); fa[NB[a]] -= 1
        for b in range(a, Q):
            F = fa.copy(); F[NB[b]] -= 1
            Z = np.nonzero(F <= 0)[0]
            if len(Z) > 15 or F.min() < -1: continue
            if (F == -1).sum() > 0:
                pass
            # g must cover every point with F = -1 (to reach 0, a hole) and all but exactly 2 of the points with F <= 0 end at 0
            cand = set(NB[Z].ravel()) if len(Z) else set()
            if len(Z) <= 2: cand |= set(range(Q))  # g anywhere if already <= 2 holes
            for g in cand:
                G = F.copy(); G[NB[g]] += 1
                if G.min() < 0: continue
                H = np.nonzero(G == 0)[0]
                if len(H) != 2: continue
                x = x0.copy(); x[a] -= 1; x[b] -= 1; x[g] += 1
                f = B @ x; assert np.array_equal(f, G) and x.sum() == 72
                kind = "true" if x.min() >= 0 and x.max() <= 1 else "signed"
                tally[kind][dist(int(H[0]), int(H[1]))] += 1
    print(path, {k: dict(v) for k, v in tally.items()}, flush=True)
