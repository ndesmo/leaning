"""Independent check from the definition: each block of lines = one point set in {0,1}^n.
Reports m, n, whether all C(m,2) Hamming distances are distinct, and whether the set is perfect
(n = C(m,2) and distances are exactly 1..n).  usage: python verify.py file"""
import sys
blocks = [b.split() for b in open(sys.argv[1]).read().strip().split('\n\n')]
allok = True
for b in blocks:
    m = len(b); n = len(b[0])
    assert all(len(r) == n and set(r) <= set('01') for r in b)
    D = sorted(sum(x != y for x, y in zip(b[i], b[j])) for i in range(m) for j in range(i + 1, m))
    distinct = len(set(D)) == len(D)
    perfect = n == m * (m - 1) // 2 and D == list(range(1, n + 1))
    allok &= perfect
    print(f'm={m} n={n} distinct={distinct} perfect={perfect} rows_distinct={len(set(b))==m}')
print('ALL PERFECT' if allok else 'NOT ALL PERFECT')
