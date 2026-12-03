"""SAT search for D7-type signotopes (menc.build mode D: no 5-cap, no 7-cup, no 7-gon, no point
ending a 5-cup and starting a 4-cap) with exactly m distinct 6-cup LAST points E = (e1<...<em),
optionally such that deleting  D = E minus {e_k : k in keep}  (plus optional extra points) leaves a 6-cup.

usage: python gen.py N m keep(comma list, 1-based, or '-' for no deletion test) seed [out.json]
           [first=1]  -> instead delete  E\\{keep}  plus nothing; 'first' variants see --mode below
  env MODE: 'E' (default) deletion = {e_k : k not in keep};
            'EF' deletion = {e_k: k not in keep} + {f1} where f1 = first 6-cup first point.
Run under an external hard timeout (pysat cadical195 ignores interrupt())."""
import sys, os, itertools, json, random, time
sys.path.insert(0, r'C:\w\explorer\search\erdos-szekeres-7\upper')
from menc import build
from pysat.solvers import Solver

N = int(sys.argv[1]); m = int(sys.argv[2])
keep = None if sys.argv[3] == '-' else [int(x) for x in sys.argv[3].split(',')]
seed = int(sys.argv[4]); out = sys.argv[5] if len(sys.argv) > 5 else None
MODE = os.environ.get('MODE', 'E')
nv, cls, S = build(N, 7, 5, 7, 'D')
nv = [nv]


def new():
    nv[0] += 1; return nv[0]


# recover the chain variables X[6][(s0,i,j)] : rebuild deterministic numbering by re-running build's
# variable allocation is awkward; instead define our own exact cup-6 selectors both ways.
# y_I <-> I is a 6-cup (full equivalence)
Y = {}
for I in itertools.combinations(range(N), 6):
    y = new(); Y[I] = y
    lits = [S[I[r:r + 3]] for r in range(4)]
    for l in lits:
        cls.append([-y, l])
    cls.append([y] + [-l for l in lits])
# l_v <-> some 6-cup ends at v ; f_v <-> some 6-cup starts at v
l = {}; f = {}
for v in range(N):
    l[v] = new(); f[v] = new()
    endv = [Y[I] for I in Y if I[-1] == v]; stv = [Y[I] for I in Y if I[0] == v]
    cls.append([-l[v]] + endv)
    for y in endv:
        cls.append([-y, l[v]])
    cls.append([-f[v]] + stv)
    for y in stv:
        cls.append([-y, f[v]])
# sequential counter c[v][k]: exactly k of l_0..l_{v-1} (k<=m; overflow makes all false)
c = [[new() for k in range(m + 1)] for v in range(N + 1)]
cls.append([c[0][0]])
for k in range(1, m + 1):
    cls.append([-c[0][k]])
for v in range(N):
    for k in range(m + 1):
        a = c[v][k]; r = c[v + 1][k]
        cls += [[-a, l[v], r], [-r, l[v], a]]
        if k > 0:
            b = c[v][k - 1]
            cls += [[-b, -l[v], r], [-r, -l[v], b]]
        else:
            cls += [[-r, -l[v]]]
cls.append([c[N][m]])
# first-point counter for f1
cf = [new() for v in range(N + 1)]  # cf[v]: some f_u with u<v
cls.append([-cf[0]])
for v in range(N):
    cls += [[-cf[v], cf[v + 1]], [-f[v], cf[v + 1]], [-cf[v + 1], cf[v], f[v]]]
if keep is not None:
    Dv = {v: new() for v in range(N)}
    delk = [k for k in range(1, m + 1) if k not in keep]
    for v in range(N):
        for k in delk:
            cls.append([-l[v], -c[v][k - 1], Dv[v]])  # v = e_k -> deleted
        if 'F' in MODE:
            cls.append([-f[v], cf[v], Dv[v]])  # v = f1 -> deleted
    Z = []
    for I, y in Y.items():
        z = new(); Z.append(z)
        cls.append([-z, y])
        for v in I:
            cls.append([-z, -Dv[v]])
    cls.append(Z)
TAU = int(os.environ.get('TAU', '0'))
if TAU:
    # tau >= TAU: every (TAU-1)-set misses some 6-cup
    for Tset in itertools.combinations(range(N), TAU - 1):
        Ts = set(Tset)
        cls.append([y for I, y in Y.items() if not Ts & set(I)])
FMIN = int(os.environ.get('FMIN', '0'))
if FMIN:
    from pysat.card import CardEnc, EncType
    enc = CardEnc.atleast([f[v] for v in range(N)], bound=FMIN, top_id=nv[0], encoding=EncType.seqcounter)
    cls += enc.clauses; nv[0] = max(nv[0], enc.nv)
random.seed(seed)
t0 = time.time()
with Solver(name='cadical195', bootstrap_with=cls) as s:
    if seed:
        try:
            s.set_phases([x * random.choice((1, -1)) for x in S.values()])
        except Exception as e:
            print('no phases', e)
    r = s.solve()
    mdl = s.get_model() if r else None
print(f"N={N} m={m} keep={keep} MODE={MODE} TAU={TAU} seed={seed}: {'SAT' if r else 'UNSAT'} {time.time()-t0:.1f}s", flush=True)
if r and out:
    ms = set(x for x in mdl if x > 0)
    bits = ''.join('1' if S[t] in ms else '0' for t in itertools.combinations(range(N), 3))
    json.dump({'N': N, 'n': 7, 'a': 5, 'b': 7, 'mode': 'D', 'sig': bits,
               'note': f'gen.py N={N} |E|={m} keep={keep} MODE={MODE} TAU={TAU} FMIN={FMIN}'}, open(out, 'w'))
    print('witness', out)
