"""Load the known perfect sets (m = 6, 9, 11) from the repo's certificate files."""
import os
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)

def read_sets(path):
    sets, cur = [], []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#"):
            if cur: sets.append(cur); cur = []
            continue
        cur.append(line)
    if cur: sets.append(cur)
    return sets

def dist(x, y):
    return sum(a != b for a, b in zip(x, y))

def is_perfect(s):
    m, n = len(s), len(s[0])
    ds = sorted(dist(x, y) for x, y in combinations(s, 2))
    return n == m*(m-1)//2 and ds == list(range(1, n+1))

def perfect_sets():
    out = {}
    for m, f in [(6, "design/m6_all_perfect_bits.txt"), (9, "design/m9_perfect_bits_all24.txt"),
                 (11, "obstruction/found_perfect_11_55_seed3.txt")]:
        ss = [s for s in read_sets(os.path.join(BASE, f)) if len(s) == m]
        assert all(is_perfect(s) for s in ss), f
        out[m] = ss
    return out
