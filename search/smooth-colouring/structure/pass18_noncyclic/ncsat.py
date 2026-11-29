#!/usr/bin/env python3
"""ncsat.py -- SAT search for the general finite system Sigma_H (SPEC.md section 2).

  find psi: primes <= n -> G = H x K (additive on exponents), injective on [n], and B' subset of
  H x {0}, 0 in B', |B'| >= b, such that psi([n]) + B' is a packing (hence, by counting, a tiling).

usage: python ncsat.py n --G 3,3,25,13 [--b 15] [--aper] [--split 0|1|2] [--procs 6]
          [--solver glucose4] [--outdir DIR] [--count] [--first] [--fix2 v,v,..] [--fix3 v,..]
          [--only TASKIDS] [--card]
The last factor of --G is K (must be a prime r not dividing |H|); the other factors form H.
Default b = |G| / n.
"""
import sys, os, time, itertools, json
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


def primes_upto(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i): s[j] = False
    return [i for i in range(n + 1) if s[i]]


def spf(a):
    d = 2
    while d * d <= a:
        if a % d == 0: return d
        d += 1
    return a


def prime_of(m):
    return spf(m)


class Enc:
    def __init__(self, n, M, b, aper=False, card=False, ocard=False, cover=False):
        self.n, self.M, self.b = n, M, b
        self.nc = len(M); self.hc = list(range(self.nc - 1)); kc = self.nc - 1; self.kc = kc
        HM = M[:-1]
        self.Hel = list(itertools.product(*[range(m) for m in HM]))
        self.Hidx = {h: i for i, h in enumerate(self.Hel)}
        self.nH = len(self.Hel)
        self.primes = primes_upto(n)
        pool = IDPool(); self.pool = pool; cl = []
        V = lambda *k: pool.id(k)
        self.V = V
        def exactly_one(vs):
            cl.append(list(vs))
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)): cl.append([-vs[i], -vs[j]])
        # one-hot coordinates for every a in [n]
        for a in range(1, n + 1):
            for c in range(self.nc):
                exactly_one([V('x', a, c, v) for v in range(M[c])])
        for c in range(self.nc): cl.append([V('x', 1, c, 0)])
        # additivity psi(a) = psi(a/l) + psi(l), l = spf(a)
        for a in range(2, n + 1):
            l = spf(a)
            if l == a: continue
            bb = a // l
            for c in range(self.nc):
                m = M[c]
                for v1 in range(m):
                    for v2 in range(m):
                        cl.append([-V('x', bb, c, v1), -V('x', l, c, v2), V('x', a, c, (v1 + v2) % m)])
        # joint H position XH[a][h] <- AND coords ; XH -> coords
        for a in range(1, n + 1):
            for h in self.Hel:
                hv = V('xh', a, self.Hidx[h])
                cl.append([hv] + [-V('x', a, c, h[c]) for c in self.hc])
                for c in self.hc: cl.append([-hv, V('x', a, c, h[c])])
        # occupancy O[k][h] <- XH[a][h] & x[a][K]=k
        for a in range(1, n + 1):
            for k in range(M[kc]):
                for hi in range(self.nH):
                    cl.append([-V('xh', a, hi), -V('x', a, kc, k), V('o', k, hi)])
        # difference indicators D[d] <- b_h & b_{h+d}
        def add(h, d): return tuple((h[c] + d[c]) % HM[c] for c in range(len(HM)))
        def sub(h, d): return tuple((h[c] - d[c]) % HM[c] for c in range(len(HM)))
        self.add, self.sub = add, sub
        cl.append([V('b', self.Hidx[tuple([0] * len(HM))])])
        for h in self.Hel:
            for h2 in self.Hel:
                if h == h2: continue
                cl.append([-V('b', self.Hidx[h]), -V('b', self.Hidx[h2]), V('d', self.Hidx[sub(h2, h)])])
        # packing within each K-fibre: no two occupied positions differ by an element of B'-B'
        for k in range(M[kc]):
            for i in range(self.nH):
                for j in range(i + 1, self.nH):
                    d = sub(self.Hel[j], self.Hel[i])
                    cl.append([-V('o', k, i), -V('o', k, j), -V('d', self.Hidx[d])])
        # injectivity: suffices on coprime pairs (psi(a)-psi(b) = psi(a/g)-psi(b/g))
        from math import gcd
        for a in range(1, n + 1):
            for b2 in range(a + 1, n + 1):
                if gcd(a, b2) != 1: continue
                es = []
                for c in range(self.nc):
                    e = V('e', a, b2, c); es.append(-e)
                    for v in range(M[c]):
                        cl.append([-V('x', a, c, v), -V('x', b2, c, v), e])
                cl.append(es)
        # |B'| >= b (and <= b, implied by packing+counting, added for propagation)
        bl = [V('b', i) for i in range(self.nH)]
        top = pool.top
        ce = CardEnc.equals(lits=bl, bound=b, top_id=top, encoding=EncType.seqcounter)
        pool.occupy(top + 1, ce.nv); cl.extend(ce.clauses)
        if card:  # implied: each K-fibre has exactly n / |K| elements
            for k in range(M[kc]):
                lits = [V('x', a, kc, k) for a in range(1, n + 1)]
                top = max(pool.top, ce.nv)
                ce = CardEnc.equals(lits=lits, bound=n // M[kc], top_id=top, encoding=EncType.seqcounter)
                pool.occupy(top + 1, ce.nv); cl.extend(ce.clauses)
        top = max(pool.top, ce.nv)
        nk = M[kc]; per = n // nk
        if ocard or cover:  # implied: each fibre occupies exactly n/|K| positions (=> O is exact)
            for k in range(nk):
                ce = CardEnc.equals(lits=[V('o', k, i) for i in range(self.nH)], bound=per, top_id=top,
                                    encoding=EncType.seqcounter)
                top = max(top, ce.nv); cl.extend(ce.clauses)
        if cover:  # implied: every h in H is covered in every fibre: OR_h' O[k][h'] & b[h-h']
            for k in range(nk):
                for h in self.Hel:
                    ws = []
                    for h2 in self.Hel:
                        top += 1; w = top; ws.append(w)
                        cl.append([-w, V('o', k, self.Hidx[h2])]); cl.append([-w, V('b', self.Hidx[sub(h, h2)])])
                    cl.append(ws)
        self.top = top
        if aper:  # B' aperiodic: for every g of prime order in H, some h in B' with h+g notin B'
            for g in self.Hel:
                if all(x == 0 for x in g): continue
                o = 1; s = g
                while any(x != 0 for x in s): s = add(s, g); o += 1
                if o not in (2, 3, 5, 7, 11, 13) or spf(o) != o: continue
                ws = []
                for h in self.Hel:
                    top += 1; w = top; ws.append(w)
                    cl.append([-w, V('b', self.Hidx[h])]); cl.append([-w, -V('b', self.Hidx[add(h, g)])])
                cl.append(ws)
        self.top = top
        self.clauses = cl
        self.primevars = [V('x', l, c, v) for l in self.primes for c in range(self.nc) for v in range(M[c])]

    def lits_for(self, a, g):
        return [self.V('x', a, c, g[c]) for c in range(self.nc)]

    def decode(self, model):
        ms = set(x for x in model if x > 0)
        psi = {}
        for l in self.primes:
            psi[l] = tuple(next(v for v in range(self.M[c]) if self.V('x', l, c, v) in ms) for c in range(self.nc))
        B = [self.Hel[i] for i in range(self.nH) if self.V('b', i) in ms]
        return psi, B


def write_wit(path, n, M, psi, B):
    with open(path, 'w') as f:
        f.write("n=%d G=%s\n" % (n, ",".join(map(str, M))))
        f.write(" ".join("%d=%s" % (l, ",".join(map(str, psi[l]))) for l in sorted(psi)) + "\n")
        f.write("B=" + ";".join(",".join(map(str, h)) for h in B) + "\n")


# ---------------- symmetry: Aut(G) = prod over Sylow components of Aut(component) -------------
def components(M):
    comps = {}
    for c, m in enumerate(M):
        comps.setdefault(spf(m), []).append(c)
    return list(comps.values())


def auts(Ms):
    """all automorphisms of Z_{Ms[0]} x ... (a p-group), as functions on tuples."""
    els = list(itertools.product(*[range(m) for m in Ms]))
    def order(g):
        o = 1; s = g
        while any(s): s = tuple((s[i] + g[i]) % Ms[i] for i in range(len(Ms))); o += 1
        return o
    cand = [[g for g in els if Ms[i] % order(g) == 0] for i in range(len(Ms))]
    res = []
    for imgs in itertools.product(*cand):
        def f(x, imgs=imgs):
            return tuple(sum(x[i] * imgs[i][j] for i in range(len(Ms))) % Ms[j] for j in range(len(Ms)))
        im = set(f(x) for x in els)
        if len(im) == len(els): res.append(f)
    return els, res


def comp_pairs(Ms):
    """list of (g2, g3) pairs: g2 Aut-orbit reps, g3 Stab(g2)-orbit reps."""
    els, A = auts(Ms)
    seen = set(); out = []
    for g2 in els:
        if g2 in seen: continue
        orb = set(f(g2) for f in A); seen |= orb
        St = [f for f in A if f(g2) == g2]
        s3 = set()
        for g3 in els:
            if g3 in s3: continue
            s3 |= set(f(g3) for f in St)
            out.append((g2, g3))
    return out


def make_tasks(M, split, fix2=None, fix3=None):
    if split == 0:
        if fix2 is None: return [(None, None)]
        return [(fix2, fix3)]
    comps = components(M)
    per = []
    for cs in comps:
        Ms = [M[c] for c in cs]
        prs = comp_pairs(Ms)
        if split == 1:
            prs = sorted(set((g2, None) for g2, _ in prs))
        per.append((cs, prs))
    tasks = []
    for combo in itertools.product(*[p for _, p in per]):
        g2 = [0] * len(M); g3 = [0] * len(M)
        for (cs, _), (a2, a3) in zip(per, combo):
            for i, c in enumerate(cs):
                g2[c] = a2[i]
                if a3 is not None: g3[c] = a3[i]
        tasks.append((tuple(g2), tuple(g3) if split == 2 else None))
    if fix2 is not None:
        tasks = [t for t in tasks if t[0] == fix2]
    return tasks


# ---------------- workers ----------------
G_ENC = None; G_SOLVER = None; G_ARGS = None


def worker_init(args):
    global G_ENC, G_SOLVER, G_ARGS
    G_ARGS = args
    G_ENC = Enc(args['n'], args['M'], args['b'], args['aper'], args['card'], args['ocard'], args['cover'])
    G_SOLVER = Solver(name=args['solver'], bootstrap_with=G_ENC.clauses)


def run_task(job):
    tid, (g2, g3) = job
    a = G_ARGS; e = G_ENC; s = G_SOLVER
    path = os.path.join(a['outdir'], "task_%d.txt" % tid) if a['outdir'] else None
    if path and os.path.exists(path) and not a['count']:
        return tid, open(path).read().split()[0], 0.0, None
    assum = []
    if g2 is not None: assum += e.lits_for(2, g2)
    if g3 is not None: assum += e.lits_for(3, g3)
    if a.get('fixpsi'):  # control only: force psi on primes (as assumptions)
        for l, g in a['fixpsi'].items():
            if l in e.primes and (a['fixpsi_max'] == 0 or l <= a['fixpsi_max']): assum += e.lits_for(l, g)
    if a.get('fixB'):  # control only: force B' to a given set (as assumptions)
        Bs = set(a['fixB'])
        assum += [(1 if h in Bs else -1) * e.V('b', e.Hidx[h]) for h in e.Hel]
    t0 = time.time()
    if a['count']:
        cnt = 0; blocks = []
        sub = Solver(name=a['solver'], bootstrap_with=e.clauses)
        while sub.solve(assumptions=assum):
            psi, B = e.decode(sub.get_model()); cnt += 1
            sub.add_clause([-e.V('x', l, c, psi[l][c]) for l in e.primes for c in range(e.nc)])
        sub.delete()
        return tid, "COUNT %d" % cnt, time.time() - t0, None
    if a['budget']:
        s.conf_budget(a['budget']); r = s.solve_limited(assumptions=assum)
    else:
        r = s.solve(assumptions=assum)
    dt = time.time() - t0
    if r is None:  # conflict budget exhausted: not a result; recorded separately, redone on resume
        if a['outdir']:
            with open(os.path.join(a['outdir'], "task_%d.unk" % tid), 'w') as f:
                f.write("UNKNOWN %.2f budget=%d %s %s\n" % (dt, a['budget'], g2, g3))
        return tid, "UNKNOWN", dt, None
    wit = None
    if r:
        psi, B = e.decode(s.get_model()); wit = (psi, B)
        if a['outdir']:
            write_wit(os.path.join(a['outdir'], "wit_task_%d.txt" % tid), a['n'], a['M'], psi, B)
    res = "SAT" if r else "UNSAT"
    if path:
        with open(path, 'w') as f: f.write("%s %.2f %s %s\n" % (res, dt, g2, g3))
    return tid, res, dt, wit


def main():
    argv = sys.argv[1:]
    def opt(name, default=None, flag=False):
        if name in argv:
            i = argv.index(name)
            return True if flag else argv[i + 1]
        return default
    n = int(argv[0]); M = tuple(int(x) for x in opt('--G').split(','))
    G = 1
    for m in M: G *= m
    b = int(opt('--b', G // n))
    split = int(opt('--split', 2)); procs = int(opt('--procs', 1))
    fix2 = opt('--fix2'); fix2 = tuple(int(x) for x in fix2.split(',')) if fix2 else None
    fix3 = opt('--fix3'); fix3 = tuple(int(x) for x in fix3.split(',')) if fix3 else None
    args = dict(n=n, M=M, b=b, aper=opt('--aper', flag=True), card=opt('--card', flag=True), ocard=opt('--ocard', flag=True), cover=opt('--cover', flag=True),
                solver=opt('--solver', 'glucose4'), outdir=opt('--outdir'), count=opt('--count', flag=True), budget=int(opt('--budget', 0)))
    fb = opt('--fixB')
    if fb:
        line = [x for x in open(fb).read().split(chr(10)) if x.startswith("B=")][0]
        if opt('--fixpsi', flag=True):
            pl = open(fb).read().split(chr(10))[1].split()
            args['fixpsi'] = {int(t.split('=')[0]): tuple(int(y) for y in t.split('=')[1].split(',')) for t in pl}
            args['fixpsi_max'] = int(opt('--fixpsimax', 0))
        args['fixB'] = [tuple(int(y) for y in h.split(',')) for h in line[2:].split(';')]
    first = opt('--first', flag=True)
    if args['outdir']: os.makedirs(args['outdir'], exist_ok=True)
    tasks = make_tasks(M, split, fix2, fix3)
    only = opt('--only')
    jobs = list(enumerate(tasks))
    if only:
        lo, hi = map(int, only.split('-')); jobs = [j for j in jobs if lo <= j[0] <= hi]
    print("n=%d G=%s b=%d split=%d tasks=%d opts=%s" % (n, M, b, split, len(tasks), {k: args[k] for k in ('aper','card','ocard','cover','solver')}), flush=True)
    t0 = time.time(); res = {}; total = 0
    if procs <= 1:
        worker_init(args); it = map(run_task, jobs)
    else:
        import multiprocessing as mp
        pool = mp.Pool(procs, initializer=worker_init, initargs=(args,))
        it = pool.imap_unordered(run_task, jobs)
    print("encoding built / pool started %.1fs" % (time.time() - t0), flush=True)
    for tid, r, dt, wit in it:
        key = r.split()[0]; res[key] = res.get(key, 0) + 1
        if key == "COUNT": total += int(r.split()[1])
        print("task %d %s %s %.2fs" % (tid, tasks[tid], r, dt), flush=True)
        if r == "SAT" and first:
            print("FIRST SAT found", flush=True)
            if procs > 1: pool.terminate()
            break
    print("DONE", res, "count_total=%d" % total if args['count'] else "", "%.1fs" % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
