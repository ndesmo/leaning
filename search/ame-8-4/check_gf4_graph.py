"""Independent checker (shares no code with the search): is a symmetric 8x8 GF(4) matrix an
AME(8,4) graph? For every 4-set A, the block Gamma[A, A^c] must be injective on GF(4)^4,
tested by brute force over all 255 nonzero vectors. GF(4) = {0,1,w,w^2} coded 0,1,2,3, with
w^2 = w + 1; multiplication via log tables.
Usage: python check_gf4_graph.py FILE   (lines: optional 'z=..' tag, then 64 entries)
"""
import sys
from itertools import combinations, product

LOG = {1: 0, 2: 1, 3: 2}
EXP = [1, 2, 3]


def mul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[(LOG[a] + LOG[b]) % 3]


def is_ame(G):
    assert all(G[i][j] == G[j][i] for i in range(8) for j in range(8))
    for A in combinations(range(8), 4):
        B = [v for v in range(8) if v not in A]
        for x in product(range(4), repeat=4):
            if not any(x):
                continue
            y = []
            for a in A:
                s = 0
                for xb, b in zip(x, B):
                    s ^= mul(G[a][b], xb)
                y.append(s)
            if not any(y):
                return False
    return True


if __name__ == "__main__":
    n = good = 0
    for line in open(sys.argv[1]):
        t = [x for x in line.split() if not x.startswith("z=")]
        if len(t) != 64:
            continue
        G = [[int(t[8 * i + j]) for j in range(8)] for i in range(8)]
        n += 1
        good += is_ame(G)
    print(f"checked {n} matrices, {good} AME")
