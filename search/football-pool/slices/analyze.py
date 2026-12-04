"""Task 1: slice structure of 73-word codes.
usage: python analyze.py NFRESH   (generates NFRESH fresh SA 73-codes into bulk/, analyses them + upper/code73.txt)
For each code and each coordinate i: slice profile (|A_0|,|A_1|,|A_2|) and the number of internal holes
of each slice (words of the 5-dim slice not within distance 1 of the slice's own words)."""
import sys, os, glob, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'upper')); sys.path.insert(0, os.path.join(HERE, '..'))

def gen(seed):
    import sa
    b, c = sa.run(73, 20_000_000, 0.6, 0.15, 7_000_000 + seed, sa.B)
    if b == 0:
        open(os.path.join(HERE, 'bulk', f'sa73_{seed}.txt'), 'w').write('\n'.join(sa.tostr(int(w)) for w in sorted(c)) + '\n')
    return seed, b

def load(f): return [tuple(int(ch) for ch in l.strip()) for l in open(f) if l.strip()]

def analyse(code):
    from itertools import product
    out = []
    for i in range(6):
        sl = [set(w[:i] + w[i + 1:] for w in code if w[i] == a) for a in range(3)]
        holes = []
        for a in range(3):
            h = 0
            for v in product(range(3), repeat=5):
                if not any(sum(x != y for x, y in zip(v, u)) <= 1 for u in sl[a]): h += 1
            holes.append(h)
        prof = sorted(zip([len(s) for s in sl], holes))
        out.append(prof)
    return out

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    if n:
        with mp.Pool(min(n, 20)) as p:
            for s, b in p.imap_unordered(gen, range(n)): print('seed', s, 'holes', b, flush=True)
    files = [os.path.join(HERE, '..', 'upper', 'code73.txt')] + sorted(glob.glob(os.path.join(HERE, 'bulk', 'sa73_*.txt')))
    for f in files:
        c = load(f); assert len(c) == 73
        print(os.path.basename(f), ' | '.join(' '.join(f'{s}/{h}h' for s, h in prof) for prof in analyse(c)))
