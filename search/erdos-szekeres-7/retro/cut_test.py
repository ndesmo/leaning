"""Random tests of the unconditional geometric lemmas in balanced-cut.tex (16/17 cut).

For random n-point sets (default n=33, k=16) it enumerates all strict k- and (k+1)-sides by
sampling one direction in every arc between consecutive critical directions, and checks:
  C1  #(k+1)-sides == #k-sides == M  and  #nested pairs (common direction) == 2M
  C2  removable points of each (k+1)-side are hull corners of it, and their total is 2M
  C3  if a (k+1)-side has >= 3 removable points, some three of them are consecutive hull corners
  C4  if a (k+1)-side has exactly 2 removable points B,b, then the complement lies strictly on one
      side of line Bb and V minus {B,b} strictly on the other (the 'tie property')
  C5  median-ray set-up: with A leftmost and B the 16th point by slope from A, V (16 after B) and
      V+{B} are strict sides and B is removable from V+{B}
Usage: python cut_test.py TRIALS [n] [seed]
"""
import sys, math, random
import numpy as np


def hull(P, idx):
    pts = sorted(idx, key=lambda i: (P[i][0], P[i][1]))

    def cr(o, a, b):
        return (P[a][0] - P[o][0]) * (P[b][1] - P[o][1]) - (P[a][1] - P[o][1]) * (P[b][0] - P[o][0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]   # ccw cycle


def sides(P, k):
    n = len(P)
    angs = []
    for i in range(n):
        for j in range(i + 1, n):
            d = P[j] - P[i]
            a = math.atan2(d[1], d[0]) + math.pi / 2
            angs += [a % (2 * math.pi), (a + math.pi) % (2 * math.pi)]
    angs = sorted(angs)
    mids = [(angs[i] + angs[(i + 1) % len(angs)] + (2 * math.pi if i == len(angs) - 1 else 0)) / 2
            for i in range(len(angs))]
    Sk, Sk1, pairs = set(), set(), set()
    for a in mids:
        u = np.array([math.cos(a), math.sin(a)])
        order = np.argsort(P @ u)
        A = frozenset(order[:k].tolist()); B = frozenset(order[:k + 1].tolist())
        Sk.add(A); Sk1.add(B); pairs.add((A, B))
    return Sk, Sk1, pairs


def trial(rng, n=33, k=16):
    P = np.array([[rng.random(), rng.random()] for _ in range(n)])
    Sk, Sk1, pairs = sides(P, k)
    M = len(Sk1)
    bad = []
    if len(Sk) != M or len(pairs) != 2 * M:
        bad.append(('C1', len(Sk), M, len(pairs)))
    rem = {}
    for A, B in pairs:
        (b,) = B - A
        rem.setdefault(B, set()).add(b)
    if sum(len(v) for v in rem.values()) != 2 * M:
        bad.append(('C2sum',))
    hist = {}
    for V, R in rem.items():
        hist[len(R)] = hist.get(len(R), 0) + 1
        H = hull(P, list(V))
        if not R <= set(H):
            bad.append(('C2hull',))
        if len(R) >= 3:
            m = len(H)
            if not any({H[i], H[(i + 1) % m], H[(i + 2) % m]} <= R for i in range(m)):
                bad.append(('C3',))
        if len(R) == 2:
            Bp, bp = sorted(R)
            d = P[bp] - P[Bp]
            sgn = lambda i: np.sign(d[0] * (P[i][1] - P[Bp][1]) - d[1] * (P[i][0] - P[Bp][0]))
            out = {sgn(i) for i in range(n) if i not in V}
            ins = {sgn(i) for i in V if i not in R}
            if len(out) != 1 or len(ins) > 1 or (ins and ins == out):
                bad.append(('C4',))
    # C5
    a = int(np.argmin(P[:, 0]))
    rest = sorted([i for i in range(n) if i != a], key=lambda i: (P[i][1] - P[a][1]) / (P[i][0] - P[a][0]))
    Bm = rest[k - 1]; V = frozenset(rest[k:])
    all16 = Sk | {frozenset(range(n)) - X for X in Sk1}  # 16-sides either way
    if V not in all16 or (frozenset(range(n)) - (V | {Bm})) not in Sk or (V | {Bm}) not in Sk1 \
            or Bm not in rem.get(V | {Bm}, set()):
        bad.append(('C5',))
    return bad, hist


if __name__ == '__main__':
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 33
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(seed)
    tot = {}
    nb = 0
    for t in range(T):
        bad, hist = trial(rng, n, (n - 1) // 2)
        for kk, v in hist.items():
            tot[kk] = tot.get(kk, 0) + v
        if bad:
            nb += 1
            print('trial', t, bad[:5])
    print(f'{T} trials, n={n}, failures={nb}; histogram of #removable per (k+1)-side: {dict(sorted(tot.items()))}')
