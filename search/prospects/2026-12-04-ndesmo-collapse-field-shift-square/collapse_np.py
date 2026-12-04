"""Exact rt(p) for primes p < 64 with numpy bitmasks, and a beam-search upper bound for any p.
rt(p) = least length of a word in a: x -> x+1, s: x -> x^2 that is constant on Z/p.
Usage: python collapse_np.py exact PMIN PMAX [cap]   |   python collapse_np.py beam PMIN PMAX [width]"""
import sys
import numpy as np

def primes(lo, hi):
    return [p for p in range(max(lo, 3), hi + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def exact(p, cap):
    one = np.uint64(1)
    full = np.uint64((1 << p) - 1)
    roots = {}
    for x in range(p):
        roots.setdefault(x * x % p, []).append(x)
    def shift(m):
        return ((m << one) | (m >> np.uint64(p - 1))) & full
    def square(m):
        out = np.zeros_like(m)
        for y, rs in roots.items():
            b = np.zeros_like(m)
            for r in rs:
                b |= (m >> np.uint64(r)) & one
            out |= b << np.uint64(y)
        return out
    prev = np.array([], dtype=np.uint64)
    layer = np.array([full], dtype=np.uint64)
    L = 0
    while True:
        if np.any((layer & (layer - one)) == 0):
            return L
        if len(layer) > cap:
            return None
        nxt = np.unique(np.concatenate([shift(layer), square(layer)]))
        nxt = nxt[~np.isin(nxt, layer)]
        nxt = nxt[~np.isin(nxt, prev)]
        prev, layer = layer, nxt
        L += 1

def beam(p, width):
    """Upper bound: breadth-first, keeping the `width` smallest image sets per layer."""
    sq = [x * x % p for x in range(p)]
    layer = {frozenset(range(p)): ""}
    L = 0
    while True:
        for S, w in layer.items():
            if len(S) == 1:
                return L, w
        nxt = {}
        for S, w in layer.items():
            for T, c in ((frozenset((x + 1) % p for x in S), "a"), (frozenset(sq[x] for x in S), "s")):
                if T not in nxt:
                    nxt[T] = w + c
        layer = dict(sorted(nxt.items(), key=lambda kv: len(kv[0]))[:width])
        L += 1

def check(p, w):
    S = set(range(p))
    for c in w:
        S = {(x + 1) % p for x in S} if c == "a" else {x * x % p for x in S}
    return len(S) == 1

if __name__ == "__main__":
    mode, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for p in primes(lo, hi):
        if mode == "exact":
            print(p, exact(p, int(sys.argv[4]) if len(sys.argv) > 4 else 30_000_000), flush=True)
        else:
            L, w = beam(p, int(sys.argv[4]) if len(sys.argv) > 4 else 2000)
            assert check(p, w)
            print(p, L, w, flush=True)
