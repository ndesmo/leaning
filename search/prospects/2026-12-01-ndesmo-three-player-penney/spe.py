"""Sequential three-player Penney game: subgame-perfect values by exhaustive search.
usage: python spe.py KMAX [KMIN]
Floats (tolerance EPS) for the search, exact fractions for the reported triple.
Each k is run twice: ties broken in favour of earlier movers (+) and against them (-)."""
import numpy as np, itertools, sys
from fractions import Fraction
EPS = 1e-10


def words(k):
    return [''.join(p) for p in itertools.product('HT', repeat=k)]


def lead(x, y):
    k = len(x)
    return sum(2 ** r for r in range(1, k + 1) if x[k - r:] == y[:r])


def exact(pats):
    """Win probabilities from the Conway/Guibas-Odlyzko linear system, in fractions."""
    m = len(pats)
    M = [[Fraction(lead(pats[j], pats[i])) for j in range(m)] + [Fraction(-1)] for i in range(m)]
    M.append([Fraction(1)] * m + [Fraction(0)])
    b = [Fraction(0)] * m + [Fraction(1)]
    n = m + 1
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0)
        M[i], M[p] = M[p], M[i]
        b[i], b[p] = b[p], b[i]
        for r in range(n):
            if r != i and M[r][i] != 0:
                f = M[r][i] / M[i][i]
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
                b[r] -= f * b[i]
    return [b[i] / M[i][i] for i in range(m)]


def run(k, kind):
    W = words(k)
    N = len(W)
    Lm = np.array([[lead(x, y) for y in W] for x in W], float)
    best1 = None
    for a in range(N // 2):  # H/T symmetry: the first word starts with H
        best2 = None
        for b in range(N):
            if b == a:
                continue
            cs = np.array([c for c in range(N) if c != a and c != b])
            M = np.zeros((len(cs), 4, 4))
            idx = [a, b]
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
            top = P[:, 2].max()
            tie = np.where(P[:, 2] > top - EPS)[0]
            j = max(tie, key=lambda t: (kind * P[t, 1], kind * P[t, 0]))
            cand = (P[j], b, cs[j], len(tie))
            if (best2 is None or cand[0][1] > best2[0][1] + EPS or
                    (abs(cand[0][1] - best2[0][1]) <= EPS and kind * cand[0][0] > kind * best2[0][0] + EPS)):
                best2 = cand
        cand = (best2[0], a, best2[1], best2[2], best2[3])
        if best1 is None or cand[0][0] > best1[0][0] + EPS:
            best1 = cand
    p, a, b, c, t = best1
    ex = exact([W[a], W[b], W[c]])
    print(k, 'ties' + ('+' if kind > 0 else '-'), W[a], W[b], W[c], [str(x) for x in ex],
          [round(float(x), 5) for x in ex], 'p3ties', t, flush=True)


if __name__ == '__main__':
    for k in range(int(sys.argv[2]) if len(sys.argv) > 2 else 2, int(sys.argv[1]) + 1):
        run(k, 1)
        run(k, -1)
