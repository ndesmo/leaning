"""Task 3b: structured lift. Hill-climb the isometries g1,g2 (C_0 fixed) to maximise the number of 'deletable'
words: (a,w) with every word privately covered by w in slice a lying in another slice's code. Then CP-SAT
(lift.solve_triple) gives the least subset size. usage: python lift_hc.py NRUNS PROCS STEPS"""
import sys, os, random, json, collections, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lift import solve_triple, BALL, dig, num, N, W
from itertools import permutations
PERMS = list(permutations(range(3)))
def apply(iso, code):
    perm, sym = iso
    out = []
    for w in code:
        d = dig(w); o = [0] * N
        for i in range(N): o[perm[i]] = PERMS[sym[i]][d[i]]
        out.append(num(o))
    return out
def private(code):
    cnt = collections.Counter(v for u in code for v in BALL[u])
    return {u: [v for v in BALL[u] if cnt[v] == 1] for u in code}
def score(sl, privs):
    sets = [set(s) for s in sl]; sc = 0
    for a in range(3):
        other = sets[(a + 1) % 3] | sets[(a + 2) % 3]
        for P in privs[a].values():
            k = sum(v in other for v in P); sc += k * k + (50 if k == len(P) else 0)
    return sc
def run(args):
    seed, codes, steps = args
    rng = random.Random(seed); ijk = [rng.randrange(len(codes)) for _ in range(3)]
    base = [codes[t] for t in ijk]
    isos = [(list(range(N)), [0] * N)] + [([*rng.sample(range(N), N)], [rng.randrange(6) for _ in range(N)]) for _ in range(2)]
    def build(isos):
        sl = [apply(isos[a], base[a]) for a in range(3)]
        return sl, [private(s) for s in sl]
    sl, pv = build(isos); cur = score(sl, pv)
    for _ in range(steps):
        a = rng.choice((1, 2)); perm, sym = isos[a]; perm = perm[:]; sym = sym[:]
        if rng.random() < 0.3: i, j = rng.sample(range(N), 2); perm[i], perm[j] = perm[j], perm[i]
        else: sym[rng.randrange(N)] = rng.randrange(6)
        new = list(isos); new[a] = (perm, sym)
        s2, p2 = build(new); sc = score(s2, p2)
        if sc >= cur: isos, sl, pv, cur = new, s2, p2, sc
    val, st, sol = solve_triple(sl)
    return seed, ijk, cur, val, st, sol
if __name__ == '__main__':
    import multiprocessing as mp
    n, procs, steps = map(int, sys.argv[1:4])
    codes = [list(map(int, l.split())) for l in open(os.path.join(HERE, 'bulk', 'codes27.txt'))]
    hist = collections.Counter(); best = 999; t = time.time()
    with mp.Pool(procs) as p:
        for seed, ijk, sc, val, st, sol in p.imap_unordered(run, [(s, codes, steps) for s in range(n)]):
            hist[val] += 1
            if val < best:
                best = val
                open(os.path.join(HERE, 'bulk', 'lift_hc_best.txt'), 'w').write('\n'.join(''.join(map(str, dig(v) + [a])) for a in range(3) for v in sol[a]) + '\n')
                print('new best', val, st, 'score', sc, 'codes', ijk, 'slices', [len(s) for s in sol], round(time.time() - t), 's', flush=True)
    print('HIST', sorted(hist.items()), 'time', round(time.time() - t))
