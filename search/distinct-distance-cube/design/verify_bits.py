"""Independent checker, written from the definition only.
Input file: one bit string per line (blank lines / lines starting with # separate sets).
For each set: all strings same length n, compute all pairwise Hamming distances,
report whether they are distinct and whether they are exactly 1..C(m,2) (perfect)."""
import sys
from itertools import combinations

def check(strs):
    n = len(strs[0]); assert all(len(s) == n and set(s) <= {"0", "1"} for s in strs)
    m = len(strs)
    ds = [sum(a != b for a, b in zip(x, y)) for x, y in combinations(strs, 2)]
    distinct = len(set(ds)) == len(ds)
    perfect = distinct and n == m * (m - 1) // 2 and sorted(ds) == list(range(1, n + 1))
    return m, n, distinct, perfect, sorted(ds)

sets, cur = [], []
for line in open(sys.argv[1]):
    line = line.strip()
    if not line or line.startswith("#"):
        if cur: sets.append(cur); cur = []
        continue
    cur.append(line)
if cur: sets.append(cur)
for s in sets:
    m, n, d, p, ds = check(s)
    print(f"m={m} n={n} distinct={d} perfect={p}")
