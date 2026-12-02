# Better cap optimiser for Lemma B' (same V as ../floor/search.py, increasing prime order).
# Simulated annealing + random restarts over integer caps c_{i,l} (0<=c<p_i) and the slot-1 'cond' choice,
# polished by full coordinate descent (each cap over its whole range 0..p-1).
# Usage: python opt2.py fails.txt seconds_per_profile  -> bulk/opt2_results.json
import sys, json, math, random, time, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'floor'))
from search import P, V, opt
from fractions import Fraction as Fr
from multiprocessing import Pool

def Mb(p, e, s):
    if s == 'cond':
        w = sum(1.0 / p**l for l in range(1, e + 1)); return [1.0] + [min(1.0, p**-l / (1 - w)) for l in range(1, e + 1)]
    M = [1.0]
    for c in s: M.append(M[-1] / (p - c))
    return M

def Vf(prof, sch, cap=math.inf):
    law = {1: 1.0}; tot = 0.0
    for i, e in enumerate(prof):
        p = P[i]; s = sch[i]; M = Mb(p, e, s)
        if s != 'cond':
            for l in range(1, e + 1):
                cl = s[l - 1]; tot += M[l] * sum(pv * (v - cl) for v, pv in law.items() if v > cl)
            if tot >= cap: return tot
        if i == len(prof) - 1: break
        nl = {}
        for v, pv in law.items():
            for t in range(e + 1):
                pt = M[t] - (M[t + 1] if t < e else 0)
                if pt > 0: nl[v * (t + 1)] = nl.get(v * (t + 1), 0) + pv * pt
        law = nl
    return tot

def descent(prof, sch, val):
    k = len(prof); imp = True
    while imp:
        imp = False
        for i in range(k):
            p, e = P[i], prof[i]
            opts = []
            if i == 0: opts = ['cond'] + [tuple(c) for c in __import__('itertools').product(range(p), repeat=e)] if p**e <= 3000 else ['cond', (1,) * e]
            else:
                cur = sch[i]
                for l in range(e):
                    for c in range(p): opts.append(cur[:l] + (c,) + cur[l + 1:])
                # pair moves
                for l in range(e):
                    for l2 in range(l + 1, e):
                        for d1 in (-2, -1, 1, 2):
                            for d2 in (-2, -1, 1, 2):
                                a, b = cur[l] + d1, cur[l2] + d2
                                if 0 <= a < p and 0 <= b < p:
                                    o = list(cur); o[l] = a; o[l2] = b; opts.append(tuple(o))
            for o in opts:
                if o == sch[i]: continue
                s2 = sch[:i] + [o] + sch[i + 1:]
                v = Vf(prof, s2, val)
                if v < val - 1e-14: val, sch, imp = v, s2, True
        # cross-stage pair moves: shift caps on adjacent stages
        if not imp:
            for i in range(1, k):
                for j in range(i + 1, k):
                    for l in range(prof[i]):
                        for l2 in range(prof[j]):
                            for d1 in (-1, 1):
                                for d2 in (-1, 1):
                                    a, b = sch[i][l] + d1, sch[j][l2] + d2
                                    if 0 <= a < P[i] and 0 <= b < P[j]:
                                        s2 = list(sch); s2[i] = sch[i][:l] + (a,) + sch[i][l + 1:]; s2[j] = sch[j][:l2] + (b,) + sch[j][l2 + 1:]
                                        v = Vf(prof, s2, val)
                                        if v < val - 1e-14: val, sch, imp = v, s2, True
    return val, sch

def anneal(prof, sch, val, secs, rng):
    k = len(prof); cur, cv = list(sch), val; best, bv = list(sch), val
    t0 = time.time(); T0 = 0.01; n = 0
    while time.time() - t0 < secs:
        frac = (time.time() - t0) / secs; T = T0 * (1 - frac) + 1e-6
        s2 = list(cur)
        for _ in range(rng.choice((1, 1, 1, 2, 3))):
            i = rng.randrange(k)
            if i == 0:
                if rng.random() < 0.5: s2[0] = 'cond'
                else: s2[0] = tuple(rng.choice((0, 1, 1, 1, 2)) for _ in range(prof[0]))
                continue
            l = rng.randrange(prof[i]); c = s2[i][l] + rng.choice((-3, -2, -1, -1, 1, 1, 2, 3))
            if 0 <= c < P[i]: s2[i] = s2[i][:l] + (c,) + s2[i][l + 1:]
        v = Vf(prof, s2, cv + 20 * T)
        n += 1
        if v < cv or rng.random() < math.exp(-(v - cv) / T):
            cur, cv = s2, v
            if v < bv: best, bv = list(s2), v
    return bv, best

def work(args):
    prof, secs, seed = args; rng = random.Random(seed); t0 = time.time()
    v0, s0 = opt(list(prof), None, rounds=20, target=0.0); s0 = [x if x == 'cond' else tuple(x) for x in s0]
    cd = Vf(prof, s0)
    bv, bs = descent(prof, s0, cd)
    nrest = 4
    for r in range(nrest):
        start = bs if r % 2 == 0 else [('cond' if i == 0 else tuple(rng.randrange(P[i]) for _ in range(e))) for i, e in enumerate(prof)]
        sv = Vf(prof, start)
        v, s = anneal(prof, start, sv, secs / nrest, rng)
        v, s = descent(prof, s, v)
        if v < bv: bv, bs = v, s
    ex = V(prof, [x if x == 'cond' else tuple(x) for x in bs], one=Fr(1))[0]
    return prof, cd, float(ex), str(ex), [x if x == 'cond' else list(x) for x in bs], time.time() - t0

if __name__ == '__main__':
    fails = [eval(l.split(' ', 2)[2].rsplit(' ', 1)[0]) for l in open(sys.argv[1]) if l.startswith('FAIL')]
    secs = float(sys.argv[2])
    with Pool(min(20, len(fails))) as pool:
        res = pool.map(work, [(f, secs, 1 + j) for j, f in enumerate(fails)])
    out = []
    for prof, cd, vf, ex, s, dt in res:
        N = math.prod(P[i]**e for i, e in enumerate(prof))
        print(N, prof, 'cd %.6f best %.6f' % (cd, vf), s, '%.0fs' % dt, flush=True)
        out.append({'N': N, 'prof': list(prof), 'cd': cd, 'best': vf, 'exact': ex, 'sch': s})
    json.dump(out, open('bulk/opt2_results.json', 'w'))
