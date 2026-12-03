"""Cell sizes and cup/cap structure of the two split variants on Q7-type witnesses
(no 6-cap, no 7-gon). For a set with no 6-cup as well, the y-reflection is also tried.
Usage: python witnesses.py"""
import sys, glob, os, itertools, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'decomp'))
from lib import load, stats, cells, restrict
import es_construction as esc

def yflip(sig):
    return {t: not v for t, v in sig.items()}

def report(name, N, sig):
    cu, ca, po = stats(sig, N)
    if ca >= 6 or po >= 7:
        return False
    c = cells(sig, N)
    row = ' '.join(f"{k}:{v[0]}({v[1]},{v[2]})" for k, v in c.items())
    print(f"{name:34s} N={N} cup={cu} cap={ca} poly={po} | {row}")
    return True

sets = []
n, s = esc.ES(7)
# remove a root whose triples are all caps (then no 6-cap remains) or all cups (then y-flip)
for r in (0, n - 1):
    others = [i for i in range(n) if i != r]
    tr = [s[tuple(sorted((r, i, j)))] for i, j in itertools.combinations(others, 2)]
    nn, ss = restrict(s, others)
    sets.append((f'ES7-minus-{r}', nn, ss)); sets.append((f'ES7-minus-{r}-yflip', nn, yflip(ss)))
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), '..', 'upper', 'certs', '*n7*.json'))):
    N, sig = load(f)
    b = os.path.basename(f)
    sets.append((b, N, sig)); sets.append((b + '-yflip', N, yflip(sig)))
for name, N, sig in sets:
    if not report(name, N, sig):
        print(f"{name:34s} skipped (not a Q7 set)")
