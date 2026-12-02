# Exhaustive search over ALL caps of slots 2 and 3 (p=5,7; every c in 0..p-1) and slot-1 choice in {cond, (1,..,1)},
# with the tail (slots >= 4) re-optimised by full-range coordinate descent from the best known tail.
# Usage: python exh.py fails.txt [nprofiles]   -> bulk/exh_results.json
import sys, json, math, itertools, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from opt2 import Vf, P, opt, descent
from multiprocessing import Pool

def tail_desc(prof, sch, val, start):
    imp = True
    while imp:
        imp = False
        for i in range(start, len(prof)):
            cur = sch[i]
            for l in range(prof[i]):
                for c in range(P[i]):
                    o = cur[:l] + (c,) + cur[l + 1:]
                    if o == sch[i]: continue
                    s2 = sch[:i] + [o] + sch[i + 1:]; v = Vf(prof, s2, val)
                    if v < val - 1e-14: val, sch, imp, cur = v, s2, True, o
    return val, sch

def job(a):
    prof, base, first, s5 = a; best = (9, None)
    for s7 in itertools.product(range(7), repeat=prof[2]):
        sch = [first, s5, s7] + base[3:]
        v = Vf(prof, sch, best[0] + 0.05)
        if v < best[0] + 0.02:
            v, s = tail_desc(prof, sch, Vf(prof, sch), 3)
            if v < best[0]: best = (v, s)
    return best

if __name__ == '__main__':
    fails = [eval(l.split(' ', 2)[2].rsplit(' ', 1)[0]) for l in open(sys.argv[1]) if l.startswith('FAIL')]
    if len(sys.argv) > 2: fails = fails[:int(sys.argv[2])]
    out = []
    with Pool(20) as pool:
        for prof in fails:
            t0 = time.time()
            v0, s0 = opt(list(prof), None, rounds=20, target=0.0); s0 = [x if x == 'cond' else tuple(x) for x in s0]
            tasks = [(prof, s0, f, s5) for f in ('cond', (1,) * prof[0]) for s5 in itertools.product(range(5), repeat=prof[1])]
            res = min(pool.map(job, tasks), key=lambda t: t[0])
            v, s = descent(prof, res[1], res[0])
            N = math.prod(P[i]**e for i, e in enumerate(prof))
            print(N, prof, 'cd %.6f exh %.6f' % (v0, v), s, '%.0fs' % (time.time() - t0), flush=True)
            out.append({'N': N, 'prof': list(prof), 'cd': v0, 'exh': v, 'sch': [x if x == 'cond' else list(x) for x in s]})
    json.dump(out, open('bulk/exh_results.json', 'w'))
