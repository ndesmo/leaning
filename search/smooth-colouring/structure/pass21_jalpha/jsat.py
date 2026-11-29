#!/usr/bin/env python3
"""jsat.py -- SAT encoding of (J_alpha) (pass20_descent/README.md sec. 3), adapted from
pass17_R_sat/rsat.py.  G = Z_{p^ea} x Z_{q^eb} x Z_r (r: the prime with alpha_r = 1).
Each Z_r-fibre must be a complement of [0,p^(ea-1)) x [0,q^(eb-1)) (pass21 README sec. 2):
C-type: all Z_{q^eb}-coords congruent mod q^(eb-1), and equal Z_{q^eb}-coord => Z_{p^ea}-coords
congruent mod p^(ea-1); D-type symmetric.  With ea = eb = 2 this is exactly rsat.py.
Usage: python jsat.py N P EA Q EB R [flags as rsat.py]
--- original rsat docstring follows (p^2 -> p^ea, mod p -> mod p^(ea-1)) ---

Written from SPEC.md only (rsearch.rs / brute_r.py / symcheck.py were not read).

General parameters (p, q, r), n = p*q*r:
  G = Z_{p^2} x Z_{q^2} x Z_r,  coordinates c = 0, 1, 2.
  Unknown: psi(l) in G for each prime l <= n, psi additive on exponent vectors.
  (R1) psi injective on {1..n}.
  (R2') each Z_r-fibre is C-consistent or D-consistent:
     C-consistent X: all Z_{q^2}-coords congruent mod q, and points with equal
        Z_{q^2}-coord have Z_{p^2}-coords congruent mod p.
     D-consistent: same with the roles of (p, coord 0) and (q, coord 1) swapped.
  Large primes l > n/2 are eliminated (SPEC section 4; re-proved in README) unless --alllarge.

Usage:
  python rsat.py N P Q R [--alllarge] [--onlyC] [--onlyD] [--count] [--fix2 a,b,c]
                 [--split 0|1|2] [--procs K] [--outdir DIR] [--wit FILE] [--solver NAME]
  --split 0: one task, no symmetry breaking (needed for --count without --fix2)
  --split 1: tasks = Aut(G)-orbit reps of psi(2)
  --split 2: tasks = (orbit rep of psi(2), Stab(psi(2))-orbit rep of psi(3))
  Each finished task writes DIR/task_<id>.txt (checkpoint); existing files are skipped (resume).
"""
import sys, os, time, itertools, json
from math import gcd

def primes_upto(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i): s[j] = False
    return [i for i in range(n + 1) if s[i]]

def spf(a):
    d = 2
    while d * d <= a:
        if a % d == 0: return d
        d += 1
    return a

def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1] if m > 1 else [0]

class Enc:
    def __init__(self, n, p, ea, q, eb, r, alllarge=False, onlyC=False, onlyD=False, need="", card=False):
        assert n == p * q * r
        self.n, self.p, self.q, self.r = n, p, q, r
        self.ea, self.eb = ea, eb
        self.M = [p ** ea, q ** eb, r]
        self.mp, self.mq = p ** (ea - 1), q ** (eb - 1)
        mp, mq = self.mp, self.mq
        self.nv = 0
        self.cl = []
        pr = primes_upto(n)
        self.large = [l for l in pr if 2 * l > n]
        if alllarge:
            self.large_elim = []
        else:
            self.large_elim = self.large
        le = set(self.large_elim)
        self.primes = [l for l in pr if l not in le]
        self.T = [a for a in range(1, n + 1) if a not in le]
        M = self.M
        X = {}
        for a in self.T:
            X[a] = [[self.new() for v in range(M[c])] for c in range(3)]
        self.X = X
        C = self.cl
        # a = 1 -> 0
        for c in range(3):
            for v in range(M[c]):
                C.append([X[1][c][v]] if v == 0 else [-X[1][c][v]])
        for a in self.T[1:]:
            for c in range(3):
                # exactly one
                C.append(list(X[a][c]))
                for v1 in range(M[c]):
                    for v2 in range(v1 + 1, M[c]):
                        C.append([-X[a][c][v1], -X[a][c][v2]])
            l = spf(a)
            if l != a:
                b = a // l
                for c in range(3):
                    m = M[c]
                    for v1 in range(m):
                        for v2 in range(m):
                            C.append([-X[b][c][v1], -X[l][c][v2], X[a][c][(v1 + v2) % m]])
        # injectivity: for each pair, not all three coordinates equal
        for i, a in enumerate(self.T):
            for b in self.T[i + 1:]:
                E = []
                for c in range(3):
                    e = self.new(); E.append(e)
                    for v in range(M[c]):
                        C.append([-X[a][c][v], -X[b][c][v], e])
                C.append([-E[0], -E[1], -E[2]])
        # residues
        rp = {}; rq = {}
        for a in self.T:
            rp[a] = [self.new() for _ in range(mp)]
            rq[a] = [self.new() for _ in range(mq)]
            for v in range(M[0]): C.append([-X[a][0][v], rp[a][v % mp]])
            for v in range(M[1]): C.append([-X[a][1][v], rq[a][v % mq]])
            for vs in (rp[a], rq[a]):  # residues exact
                for i in range(len(vs)):
                    for j in range(i + 1, len(vs)): C.append([-vs[i], -vs[j]])
        # fibre types
        self.TC = [self.new() for k in range(r)]
        self.TD = [self.new() for k in range(r)]
        for k in range(r):
            C.append([self.TC[k], self.TD[k]])
            if onlyC: C.append([self.TC[k]])
            if onlyD: C.append([self.TD[k]])
            if onlyC and not onlyD: C.append([-self.TD[k]])
            if onlyD and not onlyC: C.append([-self.TC[k]])
        def amo(vs):
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    C.append([-vs[i], -vs[j]])
        for k in range(r):
            TC, TD = self.TC[k], self.TD[k]
            Rc = [self.new() for _ in range(mq)]; amo(Rc)
            Sc = [[self.new() for _ in range(mp)] for y in range(M[1])]
            for y in range(M[1]): amo(Sc[y])
            Rd = [self.new() for _ in range(mp)]; amo(Rd)
            Sd = [[self.new() for _ in range(mq)] for x in range(M[0])]
            for x in range(M[0]): amo(Sd[x])
            for a in self.T:
                z = X[a][2][k]
                for rho in range(mq):
                    C.append([-z, -TC, -rq[a][rho], Rc[rho]])
                for y in range(M[1]):
                    for t in range(mp):
                        C.append([-z, -TC, -X[a][1][y], -rp[a][t], Sc[y][t]])
                for t in range(mp):
                    C.append([-z, -TD, -rp[a][t], Rd[t]])
                for x in range(M[0]):
                    for mu in range(mq):
                        C.append([-z, -TD, -X[a][0][x], -rq[a][mu], Sd[x][mu]])

        # --card: redundant (implied) constraints. A C- or D-consistent set of distinct points has
        # at most p*q points (SPEC sec. 2 proof), so |fibre k| <= p*q; and within a C-fibre a row
        # (fixed Z_{q^2}-coord) holds at most p points, within a D-fibre a column at most q.
        if card:
            from pysat.card import CardEnc, EncType
            for k in range(r):
                lits = [X[a][2][k] for a in self.T]
                enc_ = CardEnc.atmost(lits=lits, bound=p * q, top_id=self.nv, encoding=EncType.seqcounter)
                self.nv = max(self.nv, enc_.nv); C.extend(enc_.clauses)
        # --need C: some fibre is a genuine C shape (C-consistent, two points with different
        # Z_{p^2}-residue mod p, hence not a P-coset); --need D symmetric.  Only meaningful
        # with --alllarge (full fibres).
        for kind in need:
            res, T_, mod = (rp, self.TC, mp) if kind == "C" else (rq, self.TD, mq)
            alts = []
            for k in range(r):
                w = []
                for t in range(mod):
                    wt = self.new(); w.append(wt)
                    ands = []
                    for a in self.T:
                        g = self.new(); ands.append(g)
                        C.append([-g, X[a][2][k]]); C.append([-g, res[a][t]])
                    C.append([-wt] + ands)
                for t1 in range(mod):
                    for t2 in range(t1 + 1, mod):
                        h = self.new(); alts.append(h)
                        C.append([-h, T_[k]]); C.append([-h, w[t1]]); C.append([-h, w[t2]])
            C.append(alts)

    def new(self):
        self.nv += 1
        return self.nv

    def lits_for(self, a, g):
        return [self.X[a][c][g[c]] for c in range(3)]

    def decode(self, model):
        ms = set(l for l in model if l > 0)
        psi = {}
        for a in self.T:
            psi[a] = tuple(next(v for v in range(self.M[c]) if self.X[a][c][v] in ms) for c in range(3))
        return psi

    def complete(self, psi):
        """Extend a partial solution to the eliminated large primes (SPEC sec. 4)."""
        p, q, r, M = self.mp, self.mq, self.r, self.M
        used = set(psi[a] for a in self.T)
        free = []
        for k in range(r):
            pts = [(g[0], g[1]) for a, g in psi.items() if g[2] == k]
            slots = None
            if all(y % q == pts[0][1] % q for x, y in pts) if pts else True:
                ok = True; rho = pts[0][1] % q if pts else 0; tau = {}
                for x, y in pts:
                    if tau.setdefault(y, x % p) != x % p: ok = False
                if ok:
                    slots = [(x, y) for y in range(M[1]) if y % q == rho for x in range(M[0])
                             if x % p == tau.get(y, 0)]
            if slots is None:
                tau0 = pts[0][0] % p; mu = {}
                for x, y in pts:
                    assert x % p == tau0
                    assert mu.setdefault(x, y % q) == y % q
                slots = [(x, y) for x in range(M[0]) if x % p == tau0 for y in range(M[1])
                         if y % q == mu.get(x, 0)]
            assert len(slots) == self.p * self.q
            free += [(x, y, k) for (x, y) in slots if (x, y, k) not in used]
        assert len(free) == len(self.large_elim), (len(free), len(self.large_elim))
        full = dict(psi)
        for l, g in zip(self.large_elim, free):
            full[l] = g
        return full

def write_wit(path, enc, full):
    with open(path, "w") as f:
        f.write("%d %d %d %d %d %d\n" % (enc.n, enc.p, enc.ea, enc.q, enc.eb, enc.r))
        f.write(" ".join("%d=%d,%d,%d" % (l, *full[l]) for l in primes_upto(enc.n)) + "\n")

def _coord_orbits(m, U):
    seen = set(); reps = []
    for g in range(m):
        if g in seen: continue
        orb = set((u * g) % m for u in U)
        seen |= orb; reps.append((g, len(orb)))
    return reps

def orbit_reps_psi2(M):
    # Aut(G) = U(M0) x U(M1) x U(M2) acting coordinatewise, so orbits are products of
    # coordinate orbits; output in lexicographic order of reps, as in rsat.py.
    per = [_coord_orbits(m, units(m)) for m in M]
    return [(tuple(x[0] for x in c), c[0][1] * c[1][1] * c[2][1]) for c in itertools.product(*per)]

def stab_orbit_reps(M, g2):
    per = []
    for c in range(3):
        U = [u for u in units(M[c]) if (u * g2[c]) % M[c] == g2[c]]
        per.append(_coord_orbits(M[c], U))
    return [(tuple(x[0] for x in c), c[0][1] * c[1][1] * c[2][1]) for c in itertools.product(*per)]

def make_tasks(M, split, fix2=None):
    if split == 0:
        return [((), 1)] if fix2 is None else [((fix2,), 1)]
    tasks = []
    for g2, w2 in orbit_reps_psi2(M):
        if split == 1:
            tasks.append(((g2,), w2))
        else:
            for g3, w3 in stab_orbit_reps(M, g2):
                tasks.append(((g2, g3), w2 * w3))
    return tasks

# ---- worker ----
_W = {}
def worker_init(args):
    n, p, ea, q, eb, r, alllarge, onlyC, onlyD, solver, need, card = args
    from pysat.solvers import Solver
    t = time.time()
    enc = Enc(n, p, ea, q, eb, r, alllarge, onlyC, onlyD, need, card)
    s = Solver(name=solver, bootstrap_with=enc.cl)
    enc.cl = None
    _W['enc'] = enc; _W['s'] = s; _W['tbuild'] = time.time() - t

def run_task(job):
    tid, vals, count, outdir, witdir = job
    enc, s = _W['enc'], _W['s']
    t = time.time()
    assum = []
    for a, g in zip([2, 3], vals):
        assum += enc.lits_for(a, g)
    if not count:
        tl = float(os.environ.get("JSAT_TLIMIT", "0"))  # per-task wall limit (s); 0 = none
        if tl > 0:
            import threading
            tm = threading.Timer(tl, s.interrupt); tm.start()
            res = s.solve_limited(assumptions=assum, expect_interrupt=True)
            tm.cancel(); s.clear_interrupt()
        else:
            res = s.solve(assumptions=assum)
        if res is None:  # interrupted: record separately, NOT a checkpoint (retried on resume)
            out = {"id": tid, "vals": vals, "result": "TIMEOUT", "time": time.time() - t}
            if outdir:
                with open(os.path.join(outdir, "timeout_%d.txt" % tid), "w") as f:
                    f.write(json.dumps(out) + chr(10))
            return out
        out = {"id": tid, "vals": vals, "result": "SAT" if res else "UNSAT", "time": time.time() - t}
        if res:
            psi = enc.decode(s.get_model())
            full = enc.complete(psi)
            wp = os.path.join(witdir, "wit_task_%d.txt" % tid)
            write_wit(wp, enc, full)
            out["wit"] = wp
    else:
        # enumerate distinct prime-value assignments (projection), via blocking clauses on a
        # fresh solver so the shared one stays clean
        from pysat.solvers import Solver
        cnt = 0
        sel = enc.new()  # activation literal for blocking clauses
        while s.solve(assumptions=assum + [sel]):
            psi = enc.decode(s.get_model())
            cnt += 1
            s.add_clause([-sel] + [-enc.X[l][c][psi[l][c]] for l in enc.primes for c in range(3)])
        s.add_clause([-sel])
        out = {"id": tid, "vals": vals, "result": "COUNT", "count": cnt, "time": time.time() - t}
    if outdir:
        with open(os.path.join(outdir, "task_%d.txt" % tid), "w") as f:
            f.write(json.dumps(out) + "\n")
    return out

def main():
    a = sys.argv[1:]
    n, p, ea, q, eb, r = map(int, a[:6])
    flags = a[6:]
    def opt(name, default=None):
        return flags[flags.index(name) + 1] if name in flags else default
    alllarge = "--alllarge" in flags; onlyC = "--onlyC" in flags; onlyD = "--onlyD" in flags
    count = "--count" in flags
    split = int(opt("--split", "2"))
    procs = int(opt("--procs", "1"))
    solver = opt("--solver", "cadical195")
    outdir = opt("--outdir", None)
    fix2 = tuple(map(int, opt("--fix2").split(","))) if opt("--fix2") else None
    M = [p ** ea, q ** eb, r]
    tasks = make_tasks(M, split, fix2)
    if fix2 is not None and split != 0:
        tasks = [t for t in tasks if t[0][0] == fix2]
    if opt("--only"):  # run only listed task ids (testing); ids refer to the full task list
        keep = set(map(int, opt("--only").split(",")))
        tasks = [t if i in keep else None for i, t in enumerate(tasks)]
    if outdir: os.makedirs(outdir, exist_ok=True)
    witdir = outdir or "."
    jobs = []
    for i, tw in enumerate(tasks):
        if tw is None: continue
        vals, w = tw
        if outdir and os.path.exists(os.path.join(outdir, "task_%d.txt" % i)):
            continue
        jobs.append((i, vals, count, outdir, witdir))
    weight = {i: tw[1] for i, tw in enumerate(tasks) if tw is not None}
    print("n=%d (p,ea,q,eb,r)=(%d,%d,%d,%d,%d) alllarge=%s onlyC=%s onlyD=%s split=%d tasks=%d todo=%d"
          % (n, p, ea, q, eb, r, alllarge, onlyC, onlyD, split, len(tasks), len(jobs)), flush=True)
    t0 = time.time()
    results = []
    initargs = (n, p, ea, q, eb, r, alllarge, onlyC, onlyD, solver, opt("--need", ""), "--card" in flags)
    if procs <= 1:
        worker_init(initargs)
        print("built: vars=%d build %.1fs" % (_W['enc'].nv, _W['tbuild']), flush=True)
        it = map(run_task, jobs)
    else:
        import multiprocessing as mp
        pool = mp.Pool(procs, initializer=worker_init, initargs=(initargs,))
        it = pool.imap_unordered(run_task, jobs)
    nsat = 0; tot = 0
    for k, out in enumerate(it):
        results.append(out)
        if out["result"] == "SAT": nsat += 1
        if count: tot += out["count"] * weight[out["id"]]
        print("[%d/%d] task %d %s %s %s %.1fs (elapsed %.0fs)" % (
            k + 1, len(jobs), out["id"], out["vals"], out["result"],
            out.get("count", out.get("wit", "")), out["time"], time.time() - t0), flush=True)
        if nsat and "--first" in flags:
            break
    if count:
        print("WEIGHTED TOTAL COUNT (this run's tasks) = %d" % tot)
    else:
        print("SUMMARY: tasks this run %d, SAT %d, UNSAT %d" % (
            len(results), nsat, sum(1 for o in results if o["result"] == "UNSAT")))
    if procs > 1:
        pool.terminate()

if __name__ == "__main__":
    main()
