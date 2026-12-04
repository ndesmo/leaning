"""Orbital-shrinking integer relaxation (Fischetti-Liberti 2012) for the football pool problem K_3(n,1).

For a subgroup G of Aut(H(n,3)) (= S_3 wr S_n), z_O = |C cap O| for each G-orbit O.
Summing the covering constraints over u in O gives
    sum_{O'} c(O,O') z_{O'} >= |O|,   c(O,O') = |B(v) cap O| for any v in O',
and z_O integer in [0,|O|]. min sum z_O is a lower bound on K_3(n,1) [any code gives a feasible z].

Group generators are strings; each generator is x -> P(N(x)) + T, '|'-separated parts:
  C:i,j,k      coordinate cycle i->j->k->i  (y_j = x_i ...)
  N:i,j        negate coordinates i,j (symbol swap 1<->2)
  T:a0,a1,...  translation vector
  S:i,a,b      transposition of symbols a<->b in coordinate i (e.g. S:0,0,1)
Generators separated by ';'.
"""
import sys, json, time
from ortools.sat.python import cp_model

def digits(w, n):
    return [(w // 3 ** i) % 3 for i in range(n)]

def undigits(d):
    return sum(x * 3 ** i for i, x in enumerate(d))

def ball(w, n):
    out = [w]
    for i in range(n):
        d = (w // 3 ** i) % 3
        for e in range(3):
            if e != d:
                out.append(w + (e - d) * 3 ** i)
    return out

def parse_gen(s, n):
    """Return the generator as a permutation list on 3^n words."""
    parts = [p for p in s.split('|') if p]
    def f(d):
        d = list(d)
        for p in parts:
            k, a = p.split(':')
            v = [int(t) for t in a.split(',')]
            if k == 'C':
                e = d[:]
                for t in range(len(v)):
                    e[v[(t + 1) % len(v)]] = d[v[t]]
                d = e
            elif k == 'N':
                for i in v:
                    d[i] = (-d[i]) % 3
            elif k == 'T':
                d = [(x + y) % 3 for x, y in zip(d, v)]
            elif k == 'S':
                i, a1, b1 = v
                if d[i] == a1: d[i] = b1
                elif d[i] == b1: d[i] = a1
            else:
                raise ValueError(k)
        return d
    return [undigits(f(digits(w, n))) for w in range(3 ** n)]

def group_order(gens, N):
    ident = tuple(range(N))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nf = []
        for g in frontier:
            for h in gens:
                gh = tuple(h[g[x]] for x in range(N))
                if gh not in seen:
                    seen.add(gh); nf.append(gh)
        frontier = nf
        if len(seen) > 100000:
            return -1
    return len(seen)

def orbits(gens, N):
    orb = [-1] * N
    reps = []
    for w in range(N):
        if orb[w] >= 0: continue
        k = len(reps); reps.append(w); orb[w] = k
        st = [w]
        while st:
            x = st.pop()
            for g in gens:
                y = g[x]
                if orb[y] < 0:
                    orb[y] = k; st.append(y)
    return orb, len(reps)

def orbit_system(n, spec):
    N = 3 ** n
    gens = [parse_gen(s, n) for s in spec.split(';') if s.strip()]
    # each generator must preserve balls (it is an isometry): check
    for g in gens:
        for w in range(N):
            assert sorted(g[u] for u in ball(w, n)) == sorted(ball(g[w], n))
    orb, k = orbits(gens, N)
    size = [0] * k
    for w in range(N): size[orb[w]] += 1
    # c[O][O'] computed for every v in O', checked constant
    c = {}
    for v in range(N):
        cnt = {}
        for u in ball(v, n):
            cnt[orb[u]] = cnt.get(orb[u], 0) + 1
        key = orb[v]
        if key in c:
            assert c[key] == cnt, "c(O,O') not constant on orbit"
        else:
            c[key] = cnt
    # matrix A[O][O'] = c(O,O') = |B(v) cap O| for v in O'
    A = [dict() for _ in range(k)]
    for Op, cnt in c.items():
        for O, m in cnt.items():
            A[O][Op] = m
    return gens, orb, size, A

def solve(n, spec, tlim=60.0, workers=8, ub=None):
    gens, orb, size, A = orbit_system(n, spec)
    N = 3 ** n
    order = group_order(gens, N)
    m = cp_model.CpModel()
    z = [m.NewIntVar(0, size[O], f"z{O}") for O in range(len(size))]
    for O in range(len(size)):
        m.Add(sum(cf * z[Op] for Op, cf in A[O].items()) >= size[O])
    obj = sum(z)
    if ub is not None:
        m.Add(obj <= ub)
    m.Minimize(obj)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tlim
    s.parameters.num_workers = workers
    t = time.time()
    st = s.Solve(m)
    res = dict(n=n, spec=spec, order=order, norbits=len(size),
               status=s.StatusName(st), bound=s.BestObjectiveBound(),
               obj=(s.ObjectiveValue() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None),
               time=round(time.time() - t, 2))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        res['z'] = [s.Value(v) for v in z]
    return res

if __name__ == '__main__':
    n = int(sys.argv[1]); spec = sys.argv[2]
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    r = solve(n, spec, tl)
    r.pop('z', None)
    print(json.dumps(r))
