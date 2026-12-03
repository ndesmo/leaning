"""enum.py mode seed : mode 'diff' = decisive query (hole set != witness H); 'enum' = iterate blocking found used-sets.
Writes bulk/found_<mode>_<seed>.jsonl progressively. Run via run.sh with a hard timeout."""
import sys, json, random, itertools, hashlib
sys.path.insert(0, '../upper'); sys.path.insert(0, '.')
import menc, states
from pysat.solvers import Solver
N, n, a, b = 25, 7, 5, 6
mode, seed = sys.argv[1], int(sys.argv[2]); random.seed(seed)
nv, cls, S = menc.build(N, n, a, b)
cnt = [nv]
def new(): cnt[0] += 1; return cnt[0]
# exact existence vars: G[('u',k)][(i,j)] : cup of length k ends at (i,j); caps likewise
def chain(sign, maxk):
    G = {2: {(i, j): None for i in range(N) for j in range(i + 1, N)}}  # None = true
    for k in range(3, maxk + 1):
        G[k] = {}
        for j in range(N):
            for l in range(j + 1, N):
                v = new(); G[k][(j, l)] = v; terms = []
                for i in range(j):
                    if k == 3: t = None
                    else: t = G[k - 1][(i, j)]
                    sl = sign * S[(i, j, l)]
                    if t is None: terms.append(sl)
                    else:
                        x = new(); cls.append([-x, t]); cls.append([-x, sl]); cls.append([x, -t, -sl]); terms.append(x)
                cls.append([-v] + terms)
                for tt in terms: cls.append([v, -tt])
    return G
GU = chain(+1, 5); GC = chain(-1, 4)
R, B = 4, 3
cell = {}
for v in range(N):
    for r in range(1, R + 1):
        for bb in range(1, B + 1):
            c = new(); cell[(v, r, bb)] = c; terms = []
            for u in range(v):
                lits = [g[(u, v)] for g in (GU[r + 1], GC[bb + 1]) if g[(u, v)] is not None]
                # r>=1,b>=1 -> k>=2: GU[2] is None (true)
                lits = [x for x in lits]
                if len(lits) == 0: terms.append(True); continue
                if len(lits) == 1: terms.append(lits[0]); continue
                x = new(); cls.append([-x, lits[0]]); cls.append([-x, lits[1]]); cls.append([x, -lits[0], -lits[1]]); terms.append(x)
            if True in terms:
                cls.append([c])
            else:
                cls.append([-c] + terms)
                for t in terms: cls.append([c, -t])
ALL = states.all_states()
E = {}
for v in range(N):
    for D in ALL:
        e = new(); E[(v, D)] = e
        for r in range(1, R + 1):
            for bb in range(1, B + 1):
                lit = cell[(v, r, bb)]
                cls.append([-e, lit if bb <= D[r - 1] else -lit])
        # reverse direction not needed for "some point uses D" clauses (only E->state used)
witness = [(2,1,0,0),(2,1,1,1),(2,2,1,0),(2,2,1,1),(2,2,2,0),(3,1,1,1),(3,2,1,1),(3,2,2,1),(3,2,2,2),(3,3,1,1)]
known = []
def block(Hset):
    used = set(ALL) - set(Hset)
    cls.append([E[(v, D)] for v in range(N) for D in Hset])  # some point uses a state of H  => used set != complement of H
if mode == 'diff':
    block(witness)
    if len(sys.argv) > 3: dump = open('bulk/diff.cnf', 'w'); dump.write('p cnf %d %d\n' % (cnt[0], len(cls))); [dump.write(' '.join(map(str, c)) + ' 0\n') for c in cls]; dump.close()
out = open('bulk/found_%s_%d.jsonl' % (mode, seed), 'a')
sv = Solver(name='cadical195', bootstrap_with=cls)
Svars = list(S.values())
while True:
    ph = [x if random.random() < 0.5 else -x for x in Svars]
    sv.set_phases(ph)
    r = sv.solve()
    if not r:
        out.write(json.dumps({'unsat': True}) + '\n'); out.flush(); print('UNSAT'); break
    m = set(x for x in sv.get_model() if x > 0)
    sig = ''.join('1' if S[t] in m else '0' for t in itertools.combinations(range(N), 3))
    s = {t: S[t] in m for t in S}
    H = states.holes(N, s)
    out.write(json.dumps({'holes': H, 'sig': sig}) + '\n'); out.flush()
    print(H, flush=True)
    if mode == 'enum' or mode == 'diff':
        # block this hole set: need some point to use a state of H, or some point to use ... i.e. used set != complement(H):
        # used set is 25 distinct states; used != comp(H) iff some point uses a state in H.
        sv.add_clause([E[(v, D)] for v in range(N) for D in H])
        if mode == 'diff': pass
