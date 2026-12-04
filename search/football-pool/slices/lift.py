"""Task 3: lift. Slices A_a subset of g_a(C_a), C_a an optimal (5,27) covering code, g_a an isometry of F_3^5.
For a triple, CP-SAT finds the least |A_0|+|A_1|+|A_2| (81 Booleans) such that the 6-dim code covers:
every (v,a) has v in B(A_a) or v in A_b (b != a).
usage: python lift.py gen NCODES          -> SA (5,27) codes, rough dedupe, bulk/codes27.txt
       python lift.py sample NTRIPLES PROCS SEED -> random triples, histogram of minimum sizes, bulk/lift_SEED.log
"""
import sys, os, time, random, collections, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sym import dig, num, ball, W, N
from itertools import permutations
BALL = [set(ball(w)) for w in range(W)]

def dist(a, b): return sum(x != y for x, y in zip(dig(a), dig(b)))

def invariant(code):
    return tuple(sorted(tuple(sorted(collections.Counter(dist(a, b) for b in code).items())) for a in code))

def sa27(seed, iters=2_000_000):
    import numba as nb
    B = np.array([ball(w) for w in range(W)], np.int32)
    @nb.njit(cache=True)
    def run(K, B, iters, seed):
        np.random.seed(seed); Wn = B.shape[0]
        cnt = np.zeros(Wn, np.int32); inC = np.zeros(Wn, np.bool_); code = np.zeros(K, np.int32); k = 0
        while k < K:
            w = np.random.randint(Wn)
            if not inC[w]:
                inC[w] = True; code[k] = w; k += 1
                for j in range(11): cnt[B[w, j]] += 1
        holes = 0
        for w in range(Wn):
            if cnt[w] == 0: holes += 1
        for it in range(iters):
            T = 0.8 * (0.08 / 0.8) ** (it / iters)
            i = np.random.randint(K); old = code[i]; new = np.random.randint(Wn)
            if inC[new]: continue
            d = 0
            for j in range(11):
                y = B[old, j]; cnt[y] -= 1
                if cnt[y] == 0: d += 1
            for j in range(11):
                y = B[new, j]
                if cnt[y] == 0: d -= 1
                cnt[y] += 1
            if d <= 0 or np.random.random() < np.exp(-d / T):
                inC[old] = False; inC[new] = True; code[i] = new; holes += d
                if holes == 0: break
            else:
                for j in range(11): cnt[B[new, j]] -= 1
                for j in range(11): cnt[B[old, j]] += 1
        return holes, code
    h, c = run(27, B, iters, seed)
    return h, sorted(int(x) for x in c)

def gen(n):
    import multiprocessing as mp
    seen = {}
    with mp.Pool(4) as p:
        for h, c in p.imap_unordered(sa27, range(n)):
            if h == 0:
                inv = invariant(c)
                seen.setdefault(inv, c)
    print('found', len(seen), 'rough classes of (5,27) codes from', n, 'SA runs')
    with open(os.path.join(HERE, 'bulk', 'codes27.txt'), 'w') as f:
        for c in seen.values(): f.write(' '.join(map(str, c)) + '\n')

def rand_iso(rng):
    perm = list(range(N)); rng.shuffle(perm)
    sym = [rng.choice(list(permutations(range(3)))) for _ in range(N)]
    def g(w):
        d = dig(w); out = [0] * N
        for i in range(N): out[perm[i]] = sym[i][d[i]]
        return num(out)
    return g

def solve_triple(slices, tl=10.0):
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    x = [{u: m.NewBoolVar('') for u in S} for S in slices]
    for a in range(3):
        for v in range(W):
            lits = [x[a][u] for u in BALL[v] if u in x[a]]
            lits += [x[b][v] for b in range(3) if b != a and v in x[b]]
            m.AddBoolOr(lits)
    m.Minimize(sum(sum(d.values()) for d in x))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 1
    st = s.Solve(m)
    sol = [[u for u in x[a] if s.Value(x[a][u])] for a in range(3)]
    return int(s.ObjectiveValue()), s.StatusName(st), sol

def work(args):
    seed, codes = args
    rng = random.Random(seed)
    i, j, k = (rng.randrange(len(codes)) for _ in range(3))
    g1, g2 = rand_iso(rng), rand_iso(rng)
    sl = [list(codes[i]), [g1(w) for w in codes[j]], [g2(w) for w in codes[k]]]
    val, st, sol = solve_triple(sl)
    return seed, (i, j, k), val, st, sol

def sample(n, procs, seed0):
    import multiprocessing as mp
    codes = [list(map(int, l.split())) for l in open(os.path.join(HERE, 'bulk', 'codes27.txt'))]
    hist = collections.Counter(); best = 10 ** 9; t = time.time()
    log = open(os.path.join(HERE, 'bulk', f'lift_{seed0}.log'), 'w')
    with mp.Pool(procs) as p:
        for seed, ijk, val, st, sol in p.imap_unordered(work, [(seed0 * 10 ** 6 + r, codes) for r in range(n)]):
            hist[(val, st)] += 1
            log.write(json.dumps([seed, ijk, val, st]) + '\n')
            if val < best:
                best = val
                code = [''.join(map(str, dig(v) + [a])) for a in range(3) for v in sol[a]]
                open(os.path.join(HERE, 'bulk', f'lift_best_{seed0}.txt'), 'w').write('\n'.join(code) + '\n')
                print('new best', val, st, 'seed', seed, 'slices', [len(s) for s in sol], round(time.time() - t), 's', flush=True)
    print('HIST', sorted(hist.items()), 'time', round(time.time() - t), flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'gen': gen(int(sys.argv[2]))
    else: sample(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
