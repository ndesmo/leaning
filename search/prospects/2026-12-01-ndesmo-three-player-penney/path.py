"""The conjectured equilibrium path a = H^(k-3) T H H, b = H^(k-4) T T H H, c = H^(k-2) T H.
usage: python path.py KEXACT KCHECK
 - for 6 <= k <= KEXACT: exact win probabilities of (a, b, c);
 - for 6 <= k <= KCHECK: check (floats) player 3's best replies to (a, b), and the most that
   player 2 can get after a, over all words b', when player 3 breaks ties for / against player 2."""
import sys, numpy as np
from spe import words, lead, exact, EPS


def triple(k):
    return 'H' * (k - 3) + 'THH', 'H' * (k - 4) + 'TTHH', 'H' * (k - 2) + 'TH'


if __name__ == '__main__':
    for k in range(6, int(sys.argv[1]) + 1):
        print(k, [str(x) for x in exact(list(triple(k)))])
    for k in range(6, int(sys.argv[2]) + 1):
        W = words(k)
        N = len(W)
        a, b, c = (W.index(x) for x in triple(k))
        Lm = np.array([[lead(x, y) for y in W] for x in W], float)
        hi = lo = -1
        p3ab = None
        for b2 in range(N):
            if b2 == a:
                continue
            cs = np.array([x for x in range(N) if x != a and x != b2])
            M = np.zeros((len(cs), 4, 4))
            idx = [a, b2]
            for i in range(2):
                for j in range(2):
                    M[:, i, j] = Lm[idx[j], idx[i]]
                M[:, i, 2] = Lm[cs, idx[i]]
                M[:, 2, i] = Lm[idx[i], cs]
            M[:, 2, 2] = Lm[cs, cs]
            M[:, :3, 3] = -1
            M[:, 3, :3] = 1
            rhs = np.zeros((len(cs), 4, 1))
            rhs[:, 3, 0] = 1
            P = np.linalg.solve(M, rhs)[:, :3, 0]
            tie = np.where(P[:, 2] > P[:, 2].max() - EPS)[0]
            hi = max(hi, P[tie, 1].max())
            lo = max(lo, P[tie, 1].min())
            if b2 == b:
                p3ab = ([W[cs[t]] for t in tie], [tuple(float(v) for v in P[t].round(6)) for t in tie])
        print(k, 'P3 best replies to (a,b):', p3ab,
              '| max over b of P2 payoff, P3 ties for/against P2:', round(float(hi), 6), round(float(lo), 6), flush=True)
