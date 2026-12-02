# Floor sweep (search side). Profile reduction + fiberwise tree measure (Lemma B, tree/cond schemes only).
# A profile e=(e_1..e_k) stands for N_e = prod p_i^{e_i}, p_i = i-th odd prime. Any odd Q whose sorted
# exponent profile is e has Q >= N_e and sigma(Q)/Q <= sigma(N_e)/N_e, and V(Q) <= V_formal(e) (monotone
# in the class-mass bounds M). So certifying every abundant profile with N_e <= X excludes every lcm <= X.
# Usage: python search.py X [mode]   mode: all (default) | 45  ; writes bulk/certs_<mode>_<X>.json
import sys, json, math, os
from fractions import Fraction as Fr

def oddprimes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(3, n + 1) if s[i]]
P = oddprimes(200)

def Mb(p, e, sch, one):
    if sch == 'cond':
        w = sum(one / p**l for l in range(1, e + 1)); return [one] + [min(one, one / p**l / (one - w)) for l in range(1, e + 1)]
    M = [one]
    for c in sch: M.append(M[-1] * one / (p - c))
    return M

def V(prof, schs, one=1.0, upto=None):
    law = {1: one}; tot = 0 * one; parts = []
    for i, (e, s) in enumerate(zip(prof, schs)):
        p = P[i]; M = Mb(p, e, s, one); c = 0 * one
        if s != 'cond':
            for l in range(1, e + 1):
                cl = s[l - 1]; c += M[l] * sum(pv * (v - cl) for v, pv in law.items() if v > cl)
        tot += c; parts.append(c)
        tl = {t + 1: M[t] - (M[t + 1] if t < e else 0) for t in range(e + 1)}
        nl = {}
        for v, pv in law.items():
            for t, pt in tl.items():
                if pt: nl[v * t] = nl.get(v * t, 0) + pv * pt
        law = nl
    return tot, parts

def step(p, e, s, law, one=1.0):
    M = Mb(p, e, s, one); c = 0 * one
    if s != 'cond':
        for l in range(1, e + 1):
            cl = s[l - 1]; c += M[l] * sum(pv * (v - cl) for v, pv in law.items() if v > cl)
    tl = {t + 1: M[t] - (M[t + 1] if t < e else 0) for t in range(e + 1)}
    nl = {}
    for v, pv in law.items():
        for t, pt in tl.items():
            if pt: nl[v * t] = nl.get(v * t, 0) + pv * pt
    return c, nl

def greedy(p, e, law):
    # choose caps level by level minimising this stage's own cost
    caps = []; m = 1.0
    for l in range(e):
        best = None
        for c in range(p):
            val = m / (p - c) * sum(pv * (v - c) for v, pv in law.items() if v > c)
            if best is None or val < best[0] - 1e-15: best = (val, c)
        caps.append(best[1]); m /= (p - best[1])
    return tuple(caps)

def opt(prof, init=None, rounds=3, target=0.985):
    k = len(prof); sch = list(init[:k]) if init else []
    laws = [{1: 1.0}]; costs = []
    for i in range(k):
        if i >= len(sch): sch.append('cond' if i == 0 else greedy(P[i], prof[i], laws[i]))
        c, nl = step(P[i], prof[i], sch[i], laws[i]); costs.append(c); laws.append(nl)
    best = sum(costs)
    if best < target: return best, sch
    for _ in range(rounds):
        imp = False
        for i in range(k):
            p, e = P[i], prof[i]
            if i == 0: cands = [(1,) * e, 'cond']
            else:
                cur = sch[i]; cands = set()
                for l in range(e):
                    for c in range(max(0, cur[l] - 4), min(p, cur[l] + 5)): cands.add(cur[:l] + (c,) + cur[l + 1:])
                cands = list(cands) + [greedy(p, e, laws[i])]
            for o in cands:
                if o == sch[i]: continue
                tot = sum(costs[:i]); law = laws[i]; s2 = sch[:i] + [o] + sch[i + 1:]
                for j in range(i, k):
                    c, law = step(P[j], prof[j], s2[j], law); tot += c
                    if tot >= best: break
                if tot < best - 1e-13:
                    best, sch, imp = tot, s2, True
                    laws = [{1: 1.0}]; costs = []
                    for j in range(k):
                        c, nl = step(P[j], prof[j], sch[j], laws[j]); costs.append(c); laws.append(nl)
        if not imp or best < target: break
    return best, sch

def sigma_ok(prof):
    N = 1; S = 1
    for p, e in zip(P, prof): N *= p**e; S *= (p**(e + 1) - 1) // (p - 1)
    return S >= 2 * N, N

def profiles(X, mode):
    out = []
    def dfs(prof, N):
        if prof:
            ok, _ = sigma_ok(prof)
            if ok and (mode != '45' or prof[0] >= 2): out.append((tuple(prof), N))
        p = P[len(prof)]
        if N * p > X: return
        e = 1; q = p
        while N * q <= X:
            dfs(prof + [e], N * q); e += 1; q *= p
    dfs([], 1); return sorted(out, key=lambda t: t[1])

if __name__ == '__main__':
    X = int(float(sys.argv[1])); mode = sys.argv[2] if len(sys.argv) > 2 else 'all'
    profs = profiles(X, mode); print('abundant profiles with N_e <=', X, ':', len(profs), flush=True)
    certs = []; fails = []; worst = (0, None); cache = {}
    for prof, N in profs:
        init = cache.get(prof[:-1])
        b, s = opt(prof, init)
        if b >= 0.999: b2, s2 = opt(prof, None, rounds=8, target=0.9); b, s = min((b, s), (b2, s2), key=lambda t: t[0])
        cache[prof] = s
        ex = V(prof, s, one=Fr(1))[0]
        if ex < 1:
            certs.append([list(prof), [x if x == 'cond' else list(x) for x in s], str(ex)])
            if ex > worst[0]: worst = (ex, N)
        else:
            fails.append((N, prof, float(ex))); print('FAIL', N, prof, float(ex), flush=True)
    print('certified', len(certs), 'failed', len(fails), 'worst certified V %.6f at N=%s' % (float(worst[0]), worst[1]))
    if fails: print('first failure N_e =', min(fails)[0])
    os.makedirs('bulk', exist_ok=True)
    json.dump({'X': X, 'mode': mode, 'certs': certs}, open('bulk/certs_%s_%s.json' % (mode, sys.argv[1]), 'w'))
