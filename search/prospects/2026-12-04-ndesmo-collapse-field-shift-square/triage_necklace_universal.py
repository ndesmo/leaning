"""f(n): length of the shortest binary word containing, as a factor, at least one
conjugate (rotation) of every binary word of length n.  Exact BFS over
(window, set of necklace classes seen).  Usage: python necklace_universal.py NMAX"""
import sys
import numpy as np

def classes(n):
    rep = {}
    cls = [0] * (1 << n)
    for w in range(1 << n):
        m = min(((w << i) | (w >> (n - i))) & ((1 << n) - 1) for i in range(n))
        cls[w] = rep.setdefault(m, len(rep))
    return cls, len(rep)

def f(n):
    cls, N = classes(n)
    full = (1 << N) - 1
    M = 1 << n
    cl = np.array(cls, dtype=np.int64)
    w = np.arange(M, dtype=np.int64)
    front = (np.int64(1) << cl) * M + w          # state = mask*M + window
    seen = np.zeros((1 << N) * M, dtype=np.bool_)
    seen[front] = True
    length = n
    while True:
        if np.any(front // M == full):
            return length, N
        nxt = []
        for b in (0, 1):
            win = ((front % M) * 2 + b) % M
            mask = (front // M) | (np.int64(1) << cl[win])
            nxt.append(mask * M + win)
        cand = np.unique(np.concatenate(nxt))
        cand = cand[~seen[cand]]
        seen[cand] = True
        front = cand
        length += 1

if __name__ == "__main__":
    for n in range(1, int(sys.argv[1]) + 1):
        L, N = f(n)
        print(f"n={n} necklaces={N} lower={N+n-1} f={L} excess={L-(N+n-1)}", flush=True)
