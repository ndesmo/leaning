"""Exhaustive check: for every antichain A in the Boolean lattice {0,1}^n,
N(A) = sum_S |sum_{x in A} (-1)^{S.x}|  >=  2^{n/2} |A| ?
Exact integer test: N(A)^2 >= 2^n |A|^2.   Usage: python exhaust.py n
"""
import sys
import numpy as np

def antichain_masks(n):
    N = 1 << n
    comp = []
    for x in range(N):
        m = 0
        for y in range(N):
            if (x & y) == x or (x & y) == y:
                m |= 1 << y
        comp.append(m)
    stack = [(0, (1 << N) - 1)]
    while stack:
        A, m = stack.pop()
        yield A
        while m:
            b = m & -m
            m ^= b
            stack.append((A | b, m & ~comp[b.bit_length() - 1]))

_H = {}
def hadamard(n):
    if n not in _H:
        N = 1 << n
        _H[n] = np.array([[1 - 2 * (bin(x & y).count('1') & 1) for y in range(N)] for x in range(N)], dtype=np.int32)
    return _H[n]

def process(chunk, n, stats):
    N = 1 << n
    arr = np.array(chunk, dtype=np.uint64)
    bits = ((arr[:, None] >> np.arange(N, dtype=np.uint64)) & np.uint64(1)).astype(np.int32)
    norm = np.abs(bits @ hadamard(n)).sum(axis=1).astype(np.int64)
    size = bits.sum(axis=1).astype(np.int64)
    lhs = norm * norm; rhs = (size * size) << n
    stats['viol'] += int((lhs < rhs).sum())
    for i in np.nonzero(lhs < rhs)[0][:3]:
        stats['viol_ex'].append((int(arr[i]), int(size[i]), int(norm[i])))
    for s in np.unique(size):
        sel = size == s
        mn = int(norm[sel].min())
        cur = stats['minnorm'].get(int(s))
        if cur is None or mn < cur[0]:
            j = np.nonzero(sel)[0][np.argmin(norm[sel])]
            stats['minnorm'][int(s)] = (mn, int(arr[j]))
    eq = (lhs == rhs) & (size > 0)
    stats['eq'] += int(eq.sum())
    for s in size[eq]:
        stats['eq_sizes'][int(s)] = stats['eq_sizes'].get(int(s), 0) + 1
    stats['count'] += len(chunk)

def main():
    n = int(sys.argv[1])
    stats = dict(viol=0, viol_ex=[], minnorm={}, eq=0, eq_sizes={}, count=0)
    chunk = []
    for A in antichain_masks(n):
        chunk.append(A)
        if len(chunk) == 1 << 14:
            process(chunk, n, stats); chunk = []
    if chunk:
        process(chunk, n, stats)
    print(f"n={n}: antichains (incl. empty) = {stats['count']}")
    print(f"violations of N(A)^2 >= 2^n |A|^2: {stats['viol']}", stats['viol_ex'])
    print(f"equality cases (nonempty): {stats['eq']}, by size: {dict(sorted(stats['eq_sizes'].items()))}")
    print("size: min N(A), ratio 2^(n/2)|A|/N, example mask")
    for s in sorted(stats['minnorm']):
        if s == 0: continue
        mn, ex = stats['minnorm'][s]
        print(f"  {s}: {mn}  {2**(n/2)*s/mn:.4f}  {ex:#x}")

main()
