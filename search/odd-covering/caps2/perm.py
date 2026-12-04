# EXPLORATORY: Lemma B' with the slots processed in a permuted order (soundness argued in SUMMARY.md,
# unreviewed; NOT accepted by ../floor/check.py, which assumes increasing order).
# For each failing profile, try permutations of the slots (all adjacent swaps, then random perms), with caps
# optimised by greedy + full-range coordinate descent; 'cond' allowed only at the first processed slot.
# Usage: python perm.py fails.txt seconds  -> bulk/perm_results.json
import sys, json, math, random, time, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'floor'))
from search import P
from fractions import Fraction as Fr
from multiprocessing import Pool

def Mb(p, e, s, one):
    if s == 'cond':
        w = sum(one / p**l for l in range(1, e + 1)); return [one] + [min(one, one / p**l / (one - w)) for l in range(1, e + 1)]
    M = [one]
    for c in s: M.append(M[-1] * one / (p - c))
    return M

def Vp(ps, es, sch, one=1.0, cap=math.inf):
    law = {1: one}; tot = 0 * one
    for i, (p, e) in enumerate(zip(ps, es)):
        s = sch[i]; M = Mb(p, e, s, one)
        if s != 'cond':
            for l in range(1, e + 1):
                cl = s[l - 1]; tot += M[l] * sum(pv * (v - cl) for v, pv in law.items() if v > cl)
            if tot >= cap: return tot
        nl = {}
        for v, pv in law.items():
            for t in range(e + 1):
                pt = M[t] - (M[t + 1] if t < e else 0)
                if pt > 0: nl[v * (t + 1)] = nl.get(v * (t + 1), 0) + pv * pt
        law = nl
    return tot

def optimise(ps, es):
    k = len(ps); sch = ['cond'] + [tuple(min(p - 1, 2 ** l) for l in range(e)) for p, e in zip(ps[1:], es[1:])]
    # greedy init stage by stage
    law = {1: 1.0}; sch = ['cond']
    for i in range(1, k): sch.append(tuple(max(1, min(ps[i] - 1, round(ps[i] * 0.6))) for _ in range(es[i])))
    val = Vp(ps, es, sch); imp = True
    while imp:
        imp = False
        for i in range(k):
            opts = ['cond', tuple([1] * es[i])] if i == 0 else [sch[i][:l] + (c,) + sch[i][l + 1:] for l in range(es[i]) for c in range(ps[i])]
            if i == 0 and ps[0] ** es[0] <= 400: opts += [tuple(c) for c in itertools.product(range(ps[0]), repeat=es[0])]
            for o in opts:
                if o == sch[i]: continue
                s2 = sch[:i] + [o] + sch[i + 1:]; v = Vp(ps, es, s2, cap=val)
                if v < val - 1e-14: val, sch, imp = v, s2, True
    return val, sch

def work(a):
    prof, secs, seed = a; rng = random.Random(seed); k = len(prof); t0 = time.time()
    base = optimise(P[:k], prof); best = (base[0], tuple(range(k)), base[1]); tried = {tuple(range(k))}
    cands = []
    for i in range(k):
        for j in range(i + 1, k):
            q = list(range(k)); q[i], q[j] = q[j], q[i]; cands.append(tuple(q))
    while time.time() - t0 < secs:
        if cands: q = cands.pop(0)
        else:
            q = list(best[1]); i, j = rng.sample(range(k), 2); q[i], q[j] = q[j], q[i]; q = tuple(q)
        if q in tried: continue
        tried.add(q)
        v, s = optimise([P[x] for x in q], [prof[x] for x in q])
        if v < best[0]: best = (v, q, s)
    q = best[1]; ex = Vp([P[x] for x in q], [prof[x] for x in q], best[2], one=Fr(1))
    return prof, base[0], float(ex), str(ex), list(q), [x if x == 'cond' else list(x) for x in best[2]], len(tried)

if __name__ == '__main__':
    fails = [eval(l.split(' ', 2)[2].rsplit(' ', 1)[0]) for l in open(sys.argv[1]) if l.startswith('FAIL')]
    if len(sys.argv) > 3: fails = fails[:int(sys.argv[3])]
    with Pool(min(20, len(fails))) as pool: res = pool.map(work, [(f, float(sys.argv[2]), j) for j, f in enumerate(fails)])
    out = []
    for prof, b, vf, ex, q, s, n in res:
        N = math.prod(P[i]**e for i, e in enumerate(prof))
        print(N, prof, 'incr-order %.6f best-perm %.6f order %s' % (b, vf, [P[x] for x in q]), s, 'perms tried', n, flush=True)
        out.append({'N': N, 'prof': list(prof), 'incr': b, 'best': vf, 'exact': ex, 'order': [P[x] for x in q], 'sch': s})
    json.dump(out, open('bulk/perm_results.json', 'w'))
