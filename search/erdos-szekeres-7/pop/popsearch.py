"""Cardinality-constrained C7 search. usage: popsearch.py QTY N t [seed] ; QTY in X,N0,R,Y,N0p
Prints JSON result line. Run under a hard timeout (see runall.py)."""
import sys, os, json, itertools, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upper'))
from menc import build
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

def encode(N, qty, t):
    nv, cls, S = build(N, 7, 6, 6, 'M', False)
    nv = [nv]
    def new():
        nv[0] += 1; return nv[0]
    pairs = list(itertools.combinations(range(N), 2))
    def lit_s(sign, tr):  # literal for "triple is of sign" (+1 cup)
        return S[tr] if sign > 0 else -S[tr]
    def OR(lits, v):  # v <=> OR lits
        cls.append([-v] + lits)
        for l in lits: cls.append([-l, v])
    def AND2(a, b):
        y = new(); cls.extend([[-y, a], [-y, b], [y, -a, -b]]); return y
    # E[sign][k][(u,v)]: longest chain of that sign ending exactly with u,v has >=k vertices
    # Bg[sign][k][(u,v)]: starting with u,v
    T = new(); cls.append([T])
    E = {}; B = {}
    for sg in (1, -1):
        for k in range(2, 6):
            for (u, v) in pairs:
                if k == 2:
                    E[sg, k, u, v] = T; B[sg, k, u, v] = T; continue
                x = new(); terms = []
                for w in range(u):
                    terms.append(AND2(lit_s(sg, (w, u, v)), E[sg, k-1, w, u]))
                OR(terms, x) if terms else cls.append([-x])
                E[sg, k, u, v] = x
                y = new(); terms = []
                for w in range(v+1, N):
                    terms.append(AND2(lit_s(sg, (u, v, w)), B[sg, k-1, v, w]))
                OR(terms, y) if terms else cls.append([-y])
                B[sg, k, u, v] = y
    def ends(sg, v):
        l = [E[sg, 5, u, v] for u in range(v)]
        z = new()
        if l: OR(l, z)
        else: cls.append([-z])
        return z
    def starts(sg, v):
        l = [B[sg, 5, v, w] for w in range(v+1, N)]
        z = new()
        if l: OR(l, z)
        else: cls.append([-z])
        return z
    Eu = [ends(1, v) for v in range(N)]; En = [ends(-1, v) for v in range(N)]
    Su = [starts(1, v) for v in range(N)]; Sn = [starts(-1, v) for v in range(N)]
    mem = []
    if qty == 'NR':
        allm = []
        for conds_f in (lambda v: [-En[v], -Eu[v]], lambda v: [En[v], Eu[v]]):
            ms = []
            for v in range(N):
                m = new()
                for c in conds_f(v): cls.append([-m, c])
                ms.append(m)
            card = CardEnc.atleast(lits=ms, bound=t, top_id=nv[0], encoding=EncType.seqcounter)
            nv[0] = max(nv[0], card.nv); cls.extend(card.clauses)
        return cls, S, None
    for v in range(N):
        m = new()
        if qty == 'X': conds = [Su[v], Eu[v]]
        elif qty == 'Y': conds = [Sn[v], En[v]]
        elif qty == 'R': conds = [En[v], Eu[v]]
        elif qty == 'L': conds = [Su[v], Sn[v]]
        elif qty == 'N0': conds = [-En[v], -Eu[v]]
        elif qty == 'N0p': conds = [-Sn[v], -Su[v]]
        for c in conds: cls.append([-m, c])
        mem.append(m)
    card = CardEnc.atleast(lits=mem, bound=t, top_id=nv[0], encoding=EncType.seqcounter)
    nv[0] = max(nv[0], card.nv)
    cls.extend(card.clauses)
    return cls, S, mem

if __name__ == '__main__':
    qty, N, t = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    cls, S, mem = encode(N, qty, t)
    if seed:
        random.seed(seed); random.shuffle(cls)
    with Solver(name='glucose4', bootstrap_with=cls) as s:
        r = s.solve()
        if r:
            ms = set(x for x in s.get_model() if x > 0)
            sig = ''.join('1' if S[tr] in ms else '0' for tr in itertools.combinations(range(N), 3))
            out = dict(status='SAT', N=N, n=7, a=6, b=6, mode='M', qty=qty, t=t, sig=sig)
        else:
            out = dict(status='UNSAT', N=N, qty=qty, t=t)
    print(json.dumps(out))
