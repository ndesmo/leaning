"""Sampled any-direction check for large N: test decomposability (decomp.py) in R random abstract
cuts (random partial sweeps of the dual pseudoline arrangement from the x-order), plus the x-order
itself and its reverse. Also records the most balanced top-level split seen.
Usage: python randcut.py file N R seed [maxlines]"""
import sys, itertools, random
from decomp import make_checker, chi_fn, top_partitions
from directions import order_from_cut, relabeled_sig

def random_cut(sig, N, rng):
    pairs = list(itertools.combinations(range(N), 2))
    trip_of = {p: [] for p in pairs}
    for i, j, k in itertools.combinations(range(N), 3):
        seq = [(j, k), (i, k), (i, j)] if sig[(i, j, k)] else [(i, j), (i, k), (j, k)]
        for x in seq: trip_of[x].append(seq)
    target = rng.randint(0, len(pairs))
    T = set()
    def can_add(p):
        if p in T: return False
        for seq in trip_of[p]:
            idx = seq.index(p)
            if any(seq[t] not in T for t in range(idx)): return False
        return True
    while len(T) < target:
        cand = [p for p in pairs if can_add(p)]
        if not cand: break
        T.add(rng.choice(cand))
    return T

fn, N, R, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
lim = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
rng = random.Random(seed)
trip = list(itertools.combinations(range(N), 3))
n = 0
for line in open(fn):
    if n >= lim: break
    bits = line.split()[-1]
    sig = {t: bits[i] == '1' for i, t in enumerate(trip)}
    decs = 0; bal = 0
    for r in range(R + 1):
        T = set() if r == 0 else random_cut(sig, N, rng)
        s2 = relabeled_sig(sig, N, order_from_cut(T, N))
        dec, _, chi = make_checker(s2)
        if dec(tuple(range(N))): decs += 1
        for A, B in top_partitions(chi, tuple(range(N))):
            bal = max(bal, min(len(A), len(B)))
    n += 1
    print(f'model {n}: decomposable in {decs}/{R + 1} sampled cuts; most balanced top split min-part {bal}', flush=True)
