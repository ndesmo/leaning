"""For each model in a dir_*.txt file: does some direction admit a top-level deep-below partition
(not requiring the parts to be decomposable)? Also: largest decomposable subset is not computed.
Usage: python stats.py file N [maxlines]"""
import sys, itertools
from decomp import chi_fn, top_partitions
from directions import enumerate_cuts, order_from_cut, relabeled_sig

fn, N = sys.argv[1], int(sys.argv[2]); lim = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
trip = list(itertools.combinations(range(N), 3))
n = withtop = 0; sizes = {}
for line in open(fn):
    if n >= lim: break
    bits = line.split()[-1]
    sig = {t: bits[i] == '1' for i, t in enumerate(trip)}
    best = None
    for T in enumerate_cuts(sig, N):
        s2 = relabeled_sig(sig, N, order_from_cut(T, N))
        for A, B in top_partitions(chi_fn(s2), tuple(range(N))):
            sp = (min(len(A), len(B)), max(len(A), len(B)))
            if best is None or sp[0] > best[0]: best = sp
    n += 1
    if best: withtop += 1
    sizes[best] = sizes.get(best, 0) + 1
print(fn, 'models', n, 'with a top-level split in some direction', withtop, 'split-size histogram', sizes)
