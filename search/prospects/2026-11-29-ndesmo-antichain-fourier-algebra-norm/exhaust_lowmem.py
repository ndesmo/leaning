"""Same check as exhaust.py, low memory: depth-first over antichains of {0,1}^n,
updating the Walsh transform incrementally.  Exact integers.
Usage: python exhaust_lowmem.py n
"""
import sys
import numpy as np

def main():
    n = int(sys.argv[1]); N = 1 << n
    comp = [sum(1 << y for y in range(N) if (x & y) in (x, y)) for x in range(N)]
    H = np.array([[1 - 2 * (bin(x & y).count('1') & 1) for y in range(N)] for x in range(N)], dtype=np.int32)
    count = viol = 0
    eq = {}; best = {}
    stack = [(0, (1 << N) - 1, np.zeros(N, dtype=np.int32), 0)]
    while stack:
        A, m, vec, size = stack.pop()
        count += 1
        if size:
            norm = int(np.abs(vec).sum())
            lhs = norm * norm; rhs = (size * size) << n
            if lhs < rhs:
                viol += 1
                if viol <= 5: print("VIOLATION", hex(A), size, norm)
            elif lhs == rhs:
                eq[size] = eq.get(size, 0) + 1
            if size not in best or norm < best[size][0]:
                best[size] = (norm, A)
        while m:
            b = m & -m
            m ^= b
            x = b.bit_length() - 1
            stack.append((A | b, m & ~comp[x], vec + H[x], size + 1))
    print(f"n={n}: antichains (incl. empty) = {count}")
    print(f"violations of N(A)^2 >= 2^n |A|^2: {viol}")
    print(f"equality cases by size: {dict(sorted(eq.items()))}")
    print("size: min N(A), ratio 2^(n/2)|A|/N, example mask")
    for s in sorted(best):
        print(f"  {s}: {best[s][0]}  {2**(n/2)*s/best[s][0]:.4f}  {best[s][1]:#x}")

main()
