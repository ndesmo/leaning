"""Labelled capacity K_n: max size of an abstract signotope T whose points carry labels
b ('right-extendable': U1&L2) or c ('left-extendable': L1&U2), with no n-gon and, for every
cup/cap from s to t,   cap_len + [s in c] + [t in b] <= n-2,   cup_len + [s in c] + [t in b] <= n-1.
Soundness [own argument, unreviewed]: in a Q_n set (no (n-1)-cap, no n-gon), the cell b|c of the
two-variant split satisfies these (both extensions add a point strictly outside [s,t]).
Usage: python ksat.py n N timeout [minb minc]"""
import sys, itertools, threading, time
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType


def build(N, n):
    nv = [0]
    def new():
        nv[0] += 1; return nv[0]
    S = {t: new() for t in itertools.combinations(range(N), 3)}
    cls = []
    for i, j, k, l in itertools.combinations(range(N), 4):
        seq = [S[(i, j, k)], S[(i, j, l)], S[(i, k, l)], S[(j, k, l)]]
        for x, y, z in itertools.combinations(seq, 3):
            cls.append([-x, y, -z]); cls.append([x, -y, z])
    lab = {x: new() for x in range(N)}   # True = b, False = c
    def chains(sign, maxlen):
        X = {p: {t: new() for t in itertools.combinations(range(N), 3)} for p in range(3, maxlen + 1)}
        for t in itertools.combinations(range(N), 3):
            cls.append([-sign * S[t], X[3][t]])
        for p in range(3, maxlen + 1):
            for (s0, i, j), v in X[p].items():
                for l in range(j + 1, N):
                    if p < maxlen: cls.append([-v, -sign * S[(i, j, l)], X[p + 1][(s0, j, l)]])
                    else: cls.append([-v, -sign * S[(i, j, l)]])
        E = {}
        for p in range(3, maxlen + 1):
            for s0 in range(N):
                for t in range(s0 + 2, N):
                    e = new(); E[(p, s0, t)] = e
                    for i in range(s0 + 1, t): cls.append([-X[p][(s0, i, t)], e])
        return E
    CU = chains(+1, n - 1); CA = chains(-1, n - 2)
    # n-gon: p-cup and q-cap on same endpoints, p+q = n+2
    for s0 in range(N):
        for t in range(s0 + 2, N):
            for p in range(2, n):
                q = n + 2 - p
                if q < 2 or q > n - 2 or (p == 2 and q == 2): continue
                lit = []
                if p >= 3: lit.append(-CU[(p, s0, t)])
                if q >= 3: lit.append(-CA[(q, s0, t)])
                cls.append(lit)
    # labelled length constraints. [s in c] = -lab[s], [t in b] = lab[t]
    def labrule(E, maxlen, budget):
        for (p, s0, t), e in E.items():
            extra_allowed = budget - p
            if extra_allowed >= 2: continue
            if extra_allowed == 1:
                cls.append([-e, lab[s0], -lab[t]])       # not (s in c and t in b)
            elif extra_allowed == 0:
                cls.append([-e, lab[s0]]); cls.append([-e, -lab[t]])
    labrule(CA, n - 2, n - 2); labrule(CU, n - 1, n - 1)
    # 2-chains (single edges) with both extensions: 2+2 <= budget always true for n>=6
    return nv, cls, S, lab


def run(n, N, timeout, minb=0, minc=0):
    nv, cls, S, lab = build(N, n)
    if minb: 
        enc = CardEnc.atleast([lab[x] for x in range(N)], bound=minb, top_id=nv[0], encoding=EncType.seqcounter)
        nv[0] = enc.nv; cls += enc.clauses
    if minc:
        enc = CardEnc.atleast([-lab[x] for x in range(N)], bound=minc, top_id=nv[0], encoding=EncType.seqcounter)
        nv[0] = enc.nv; cls += enc.clauses
    s = Glucose4(bootstrap_with=cls)
    tm = threading.Timer(timeout, s.interrupt); tm.start(); t0 = time.time()
    r = s.solve_limited(expect_interrupt=True); tm.cancel()
    out = None
    if r:
        m = set(l for l in s.get_model() if l > 0)
        out = ({t: (v in m) for t, v in S.items()}, {x: (lab[x] in m) for x in range(N)})
    s.delete()
    return r, out, time.time() - t0

if __name__ == '__main__':
    import json
    n, N, to = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    minb = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    minc = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    r, out, dt = run(n, N, to, minb, minc)
    tag = {True: 'SAT', False: 'UNSAT', None: 'UNKNOWN'}[r]
    extra = ''
    if out:
        sig, lab = out
        nb = sum(lab.values())
        extra = f"#b={nb} #c={N - nb} labels={''.join('b' if lab[x] else 'c' for x in range(N))}"
        trip = list(itertools.combinations(range(N), 3))
        with open(f"K_n{n}_N{N}_b{minb}_c{minc}.json", 'w') as f:
            json.dump({'n': n, 'N': N, 'sig': ''.join('1' if sig[t] else '0' for t in trip),
                       'labels': ''.join('b' if lab[x] else 'c' for x in range(N))}, f)
    print(f"K n={n} N={N} minb={minb} minc={minc} -> {tag} {dt:.1f}s {extra}", flush=True)
