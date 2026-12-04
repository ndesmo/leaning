# Independent falsification test of Lemma B' (floor/SUMMARY.md). Written from the statement only.
# Usage: python falsify.py [seed] [trials]
import sys, random, itertools
from fractions import Fraction as F

def divisors_struct(fac):  # fac: list of (p,e), increasing p
    return [dict(zip([p for p,_ in fac], ex)) for ex in itertools.product(*[range(e+1) for _,e in fac])]

def Mbounds(p, e, sch):
    if sch == 'cond':
        w = sum(F(1, p**l) for l in range(1, e+1))
        return [F(1)] + [min(F(1), F(1, p**l)/(1-w)) for l in range(1, e+1)]
    M = [F(1)]
    for c in sch: M.append(M[-1]/(p-c))
    return M

def Vbound(fac, schs):
    law = {1: F(1)}; tot = F(0); stages = []; Ds = []
    for (p, e), s in zip(fac, schs):
        M = Mbounds(p, e, s); Ds.append(dict(law))
        st = []
        for l in range(1, e+1):
            if s == 'cond': st.append(F(0)); continue
            c = s[l-1]; st.append(M[l]*sum(pr*(v-c) for v, pr in law.items() if v > c))
        stages.append(st); tot += sum(st)
        new = {}
        for v, pr in law.items():
            for t in range(e+1):
                pt = M[t] - (M[t+1] if t < e else 0)
                if pt: new[v*(t+1)] = new.get(v*(t+1), 0) + pr*pt
        law = new
    return tot, stages, Ds

def build(fac, cls, schs, rng, mode='rand'):
    """cls: dict divisor-exponent-tuple -> residue mod d. Returns list of (prefix tuple, mass) measure,
    plus actual per-stage new-coverage probs and E(N_l - c)_+ values."""
    ps = [p for p,_ in fac]
    k = len(fac)
    def dval(ex): 
        d = 1
        for (p,_), x in zip(fac, ex): d *= p**x
        return d
    # classes grouped by largest prime index and level
    meas = {(): F(1)}
    stage_hit = []; stageN = []  # stageN[i][l] = list of (N value, mass)
    for i, (p, e) in enumerate(fac):
        s = schs[i]
        newmeas = {}
        hit = F(0); Nd = [dict() for _ in range(e+1)]
        for pre, mass in meas.items():
            # x_{<p} as integer mod L_{<p} via CRT
            # active classes: d with exponent tuple ex, ex[i]=l>=1, ex[j]=0 for j>i
            act = {l: [] for l in range(1, e+1)}
            for ex, a in cls.items():
                if ex[i] == 0 or any(ex[j] for j in range(i+1, k)): continue
                ok = all(pre[j] % ps[j]**ex[j] == a % ps[j]**ex[j] for j in range(i))
                if ok: act[ex[i]].append(a % p**ex[i])
            for l in range(1, e+1):
                Nd[l][len(act[l])] = Nd[l].get(len(act[l]), 0) + mass
            # build distribution on Z/p^e
            if s == 'cond':
                bad = set(r for r in range(p**e) if any(r % p**l == a for l in act for a in act[l]))
                good = [r for r in range(p**e) if r not in bad]
                dist = {r: F(1, len(good)) for r in good}
            else:
                nodes = {0: F(1)}  # residues mod p^(l-1)
                for l in range(1, e+1):
                    c = s[l-1]; nn = {}
                    actset = set(act[l])
                    for v, mv in nodes.items():
                        ch = [v + j*p**(l-1) for j in range(p)]
                        a_ch = [x for x in ch if x in actset]; i_ch = [x for x in ch if x not in actset]
                        rng.shuffle(a_ch); rng.shuffle(i_ch)
                        if mode == 'fewest':  # adversarial: kill active children with fewest classes
                            a_ch.sort(key=lambda x: act[l].count(x))
                        kill = set((a_ch + i_ch)[:c])
                        for x in ch:
                            if x not in kill: nn[x] = mv/(p-c)
                    nodes = nn
                dist = nodes
                # check mass bound for every class mod p^l
                M = Mbounds(p, e, s)
                for l in range(1, e+1):
                    agg = {}
                    for r, m in dist.items(): agg[r % p**l] = agg.get(r % p**l, 0) + m
                    assert max(agg.values()) <= M[l]
            if s == 'cond':
                M = Mbounds(p, e, s)
                for l in range(1, e+1):
                    agg = {}
                    for r, m in dist.items(): agg[r % p**l] = agg.get(r % p**l, 0) + m
                    assert max(agg.values()) <= M[l], (p, e, l)
            for r, m in dist.items():
                if any(r % p**l == a for l in act for a in act[l]): hit += mass*m
                newmeas[pre + (r,)] = newmeas.get(pre + (r,), 0) + mass*m
        stage_hit.append(hit); stageN.append(Nd)
        meas = newmeas
    # exact covered mass
    cov = F(0)
    for x, m in meas.items():
        if any(all(x[j] % ps[j]**ex[j] == a % ps[j]**ex[j] for j in range(k)) for ex, a in cls.items()): cov += m
    assert sum(meas.values()) == 1
    return cov, stage_hit, stageN

def rand_classes(fac, rng):
    cls = {}
    for ex in itertools.product(*[range(e+1) for _,e in fac]):
        if not any(ex): continue
        d = 1
        for (p,_), x in zip(fac, ex): d *= p**x
        cls[ex] = rng.randrange(d)
    return cls

def rand_sch(fac, rng, first_cond):
    out = []
    for i, (p, e) in enumerate(fac):
        if i == 0 and first_cond and rng.random() < .5: out.append('cond')
        else: out.append(tuple(rng.randrange(p) for _ in range(e)))
    return out

def test(fac, cls, schs, rng, mode='rand'):
    V, stages, Ds = Vbound(fac, schs)
    cov, sh, sN = build(fac, cls, schs, rng, mode)
    viol = []
    if cov > V: viol.append(('total', cov, V))
    for i, (p, e) in enumerate(fac):
        s = schs[i]; M = Mbounds(p, e, s)
        mid = F(0)
        for l in range(1, e+1):
            c = 0 if s == 'cond' else s[l-1]
            EN = sum(m*(n-c) for n, m in sN[i][l].items() if n > c)
            if s != 'cond': mid += M[l]*EN
            # comparison for all thresholds c'
            for cc in range(0, 40):
                a = sum(m*(n-cc) for n, m in sN[i][l].items() if n > cc)
                b = sum(m*(n-cc) for n, m in Ds[i].items() if n > cc)
                if a > b: viol.append(('compare', p, l, cc, a, b))
        if s == 'cond':
            if sh[i] != 0: viol.append(('condstage', p, sh[i]))
        elif sh[i] > mid: viol.append(('stage', p, sh[i], mid))
        if mid > sum(stages[i]): viol.append(('stage2', p, mid, sum(stages[i])))
    return cov, V, viol, sh, stages

if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    rng = random.Random(seed)
    facs = [[(3,2),(5,1),(7,1)], [(3,3),(5,1)], [(3,2),(5,2),(7,1)], [(3,1),(5,1),(7,1),(11,1)],
            [(3,2),(5,1),(7,1),(11,1)], [(2,2),(3,1)], [(2,3),(3,1)], [(2,2),(3,2)], [(2,2),(3,1),(5,1)], [(3,2),(5,1),(7,2)]]
    nviol = 0; worst = 0
    for fac in facs:
        for t in range(trials):
            cls = rand_classes(fac, rng); schs = rand_sch(fac, rng, True)
            cov, V, viol, _, _ = test(fac, cls, schs, rng, mode=rng.choice(['rand', 'fewest']))
            if V > 0: worst = max(worst, float(cov/V))
            if viol: nviol += 1; print('VIOLATION', fac, schs, viol[:3])
        print(fac, 'done, worst cov/V so far %.4f' % worst, flush=True)
    print('violations:', nviol)
