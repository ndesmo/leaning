#!/usr/bin/env python3
"""jcnf.py -- an independent checker for the (J_alpha) task problems (pass 23).

Written from the definition (pass20_descent/README.md sec. 3) in its tiling form (lemma L1 there):
with G = Z_{p^ea} x Z_{q^eb} x Z_r and B = [0,p^(ea-1)) x [0,q^(eb-1)) x {0}, a homomorphism psi
(given by its values on the primes <= n) is a (J_alpha) solution iff A = psi({1..n}) is a set of n
distinct points with A (+) B = G.  NOTHING from the C/D fibre analysis of pass21 sec. 2 is used:
the fibre rule is not encoded, only the exact cover of G by translates a + B.

Shares no code with jsat.py / jdfs.rs.  Encoding (CNF, solved by CaDiCaL 1.9.5 via pysat):
  * one-hot psi_c(l) per prime l and coordinate c (exactly-one);
  * for composite t = t' * l (l = largest prime factor of t):  psi_c(t') = x & psi_c(l) = y
    -> psi_c(t) = x + y  (these force a superset of the true value; every other clause is
    monotone decreasing in psi_c(t), so this is exact);
  * u_g  ("g in A") for g in G; psi(t) = g -> u_g for every element t handled;
  * exact cover: every cell h is in at least one u_g + B (one clause of |B| literals) and
    u_g, u_g' are never both true when g' - g in (B - B) \\ {0} (binary clauses);
  * injectivity: psi(t) != psi(t') for every coprime pair of handled elements (t, t') (this
    suffices: psi(t) - psi(t') = psi(t/d) - psi(t'/d) with d = gcd, and t/d, t'/d are handled);
  * large primes l (2l > n) are, by default, not variables: they occur in {1..n} only as l itself,
    so they fill the n - |handled| cells of A not hit by the small elements; exact cover gives
    |A| = n and injectivity gives |psi(small)| = #small, so the count matches automatically.
    With --alllarge every prime is a variable (used for counting).

Usage:
  python jcnf.py N P EA Q EB R count [--maxsol K]
        count all prime assignments (--alllarge implied) by model enumeration
  python jcnf.py N P EA Q EB R tasks TASKFILE OUTFILE [--tlimit SEC] [--witdir DIR] [--chunk C]
        TASKFILE lines: "<id> <psi2 x,y,z> <psi3 x,y,z>" ; appends to OUTFILE lines
        "task <id> <psi2> <psi3> SAT|UNSAT|UNKNOWN time <s> conflicts <budget used>"
        tasks already decided (SAT/UNSAT) in OUTFILE are skipped (resume).
R = 1 means two-prime case (third coordinate trivial).
"""
import sys, os, time, math, itertools
from pysat.solvers import Solver


def primes_upto(n):
    return [l for l in range(2, n + 1) if all(l % d for d in range(2, int(l ** 0.5) + 1))]


def lpf(t):  # largest prime factor
    best, d, x = 1, 2, t
    while d * d <= x:
        while x % d == 0:
            best = d; x //= d
        d += 1
    return max(best, x) if x > 1 else best


class Enc:
    def __init__(self, n, p, ea, q, eb, r, alllarge=False):
        self.n = n
        self.m = (p ** ea, q ** eb, r)
        self.Bdim = (p ** (ea - 1), q ** (eb - 1), 1)
        self.nv = 0
        self.clauses = []
        P = primes_upto(n)
        self.large = [l for l in P if 2 * l > n] if not alllarge else []
        self.varprimes = [l for l in P if l not in self.large]
        self.elems = [t for t in range(1, n + 1) if t not in self.large]  # handled elements
        m = self.m
        self.a = {}  # a[t][c] = list of vars, a[t][c][x] <-> psi_c(t) = x
        for t in self.elems:
            self.a[t] = [[self.new() for _ in range(m[c])] for c in range(3)]
        cl = self.clauses
        # psi(1) = 0
        for c in range(3):
            cl.append([self.a[1][c][0]])
        # primes: exactly one
        for l in self.varprimes:
            for c in range(3):
                vs = self.a[l][c]
                cl.append(list(vs))
                self.amo(vs)
        # composites
        for t in self.elems:
            if t == 1 or t in self.varprimes:
                continue
            l = lpf(t); s = t // l
            for c in range(3):
                A, Bv, Cv = self.a[s][c], self.a[l][c], self.a[t][c]
                mc = m[c]
                for x in range(mc):
                    for y in range(mc):
                        cl.append([-A[x], -Bv[y], Cv[(x + y) % mc]])
                cl.append(list(Cv))  # ALO (implied, helps)
        # u variables
        self.u = {}
        for g in itertools.product(range(m[0]), range(m[1]), range(m[2])):
            self.u[g] = self.new()
        # link psi(t) = g -> u_g, via pair vars over the two smallest coordinates
        order = sorted(range(3), key=lambda c: m[c])
        c1, c2, c3 = order  # c3 largest
        for t in self.elems:
            at = self.a[t]
            for x in range(m[c1]):
                for z in range(m[c2]):
                    pv = self.new()
                    cl.append([-at[c1][x], -at[c2][z], pv])
                    for y in range(m[c3]):
                        g = [0, 0, 0]; g[c1] = x; g[c2] = z; g[c3] = y
                        cl.append([-pv, -at[c3][y], self.u[tuple(g)]])
        # exact cover by translates of B
        Bset = list(itertools.product(range(self.Bdim[0]), range(self.Bdim[1]), range(self.Bdim[2])))
        for h in self.u:
            cl.append([self.u[tuple((h[c] - b[c]) % m[c] for c in range(3))] for b in Bset])
        D = set()
        for b in Bset:
            for b2 in Bset:
                d = tuple((b[c] - b2[c]) % m[c] for c in range(3))
                if d != (0, 0, 0):
                    D.add(d)
        Dh = set()
        for d in D:
            nd = tuple((-d[c]) % m[c] for c in range(3))
            if nd not in Dh:
                Dh.add(d)
        for g, ug in self.u.items():
            for d in Dh:
                g2 = tuple((g[c] + d[c]) % m[c] for c in range(3))
                cl.append([-ug, -self.u[g2]])
        # injectivity on coprime pairs
        E = self.elems
        for i in range(len(E)):
            for j in range(i + 1, len(E)):
                t1, t2 = E[i], E[j]
                if math.gcd(t1, t2) != 1:
                    continue
                es = []
                for c in range(3):
                    if m[c] == 1:
                        continue
                    e = self.new(); es.append(e)
                    for x in range(m[c]):
                        cl.append([-self.a[t1][c][x], -self.a[t2][c][x], e])
                cl.append([-e for e in es])

    def new(self):
        self.nv += 1
        return self.nv

    def amo(self, vs):
        # sequential counter AMO
        if len(vs) <= 6:
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    self.clauses.append([-vs[i], -vs[j]])
            return
        s = [self.new() for _ in range(len(vs) - 1)]
        cl = self.clauses
        cl.append([-vs[0], s[0]])
        for i in range(1, len(vs) - 1):
            cl.append([-vs[i], s[i]]); cl.append([-s[i - 1], s[i]]); cl.append([-vs[i], -s[i - 1]])
        cl.append([-vs[-1], -s[-1]])

    def value(self, model_set, t):
        out = []
        for c in range(3):
            xs = [x for x, v in enumerate(self.a[t][c]) if v in model_set]
            out.append(xs)
        return out

    def witness(self, model):
        ms = set(v for v in model if v > 0)
        val = {}
        for l in self.varprimes:
            vs = self.value(ms, l)
            assert all(len(x) == 1 for x in vs)
            val[l] = tuple(x[0] for x in vs)
        # recompute psi on handled elements from the prime values (not from the CNF)
        def psi(t):
            s = [0, 0, 0]; x = t; d = 2
            while x > 1:
                while x % d == 0:
                    for c in range(3): s[c] = (s[c] + val[d][c]) % self.m[c]
                    x //= d
                d += 1
            return tuple(s)
        used = set(psi(t) for t in self.elems)
        assert len(used) == len(self.elems), "not injective"
        A = sorted(g for g in self.u if self.u[g] in ms)
        free = [g for g in A if g not in used]
        assert len(free) == len(self.large), (len(free), len(self.large))
        for l, g in zip(self.large, free):
            val[l] = g
        return val

    def task_assumptions(self, g2, g3):
        return [self.a[2][c][g2[c]] for c in range(3)] + [self.a[3][c][g3[c]] for c in range(3)]


def build_solver(enc):
    s = Solver(name='cadical195')
    s.append_formula(enc.clauses)
    enc.clauses = None
    return s


def write_wit(fn, n, p, ea, q, eb, r, val):
    with open(fn, "w") as f:
        f.write("%d %d %d %d %d %d\n" % (n, p, ea, q, eb, r))
        f.write(" ".join("%d=%d,%d,%d" % ((l,) + val[l]) for l in sorted(val)) + "\n")


def main():
    a = sys.argv[1:]
    n, p, ea, q, eb, r = map(int, a[:6])
    mode = a[6]
    opts = {}
    i = 7; pos = []
    while i < len(a):
        if a[i].startswith("--"):
            opts[a[i][2:]] = a[i + 1]; i += 2
        else:
            pos.append(a[i]); i += 1
    t0 = time.time()
    if mode == "count":
        enc = Enc(n, p, ea, q, eb, r, alllarge=True)
        nc = len(enc.clauses)
        s = build_solver(enc)
        proj = [v for l in enc.varprimes for c in range(3) for v in enc.a[l][c] if enc.m[c] > 1]
        cnt = 0; maxsol = int(opts.get("maxsol", 10 ** 9))
        while s.solve():
            ms = set(v for v in s.get_model() if v > 0)
            blk = [-v for v in proj if v in ms]
            cnt += 1
            if cnt >= maxsol:
                break
            s.add_clause(blk)
        print("COUNT n=%d (%d^%d,%d^%d,%d) vars=%d clauses=%d count=%d time=%.1f" %
              (n, p, ea, q, eb, r, enc.nv, nc, cnt, time.time() - t0), flush=True)
        return
    assert mode == "tasks"
    taskfile, outfile = pos
    tlimit = float(opts.get("tlimit", 0))
    chunk = int(opts.get("chunk", 20000))
    witdir = opts.get("witdir", os.path.dirname(outfile) or ".")
    done = set()
    if os.path.exists(outfile):
        for line in open(outfile):
            w = line.split()
            if len(w) > 4 and w[0] == "task" and w[4] in ("SAT", "UNSAT"):
                done.add(int(w[1]))
    tasks = []
    for line in open(taskfile):
        w = line.split()
        if not w:
            continue
        tid = int(w[0])
        if tid in done:
            continue
        tasks.append((tid, tuple(map(int, w[1].split(","))), tuple(map(int, w[2].split(",")))))
    enc = Enc(n, p, ea, q, eb, r)
    nc = len(enc.clauses)
    s = build_solver(enc)
    print("built n=%d m=%s B=%s vars=%d clauses=%d large=%d elems=%d in %.1fs; %d tasks to do" %
          (n, enc.m, enc.Bdim, enc.nv, nc, len(enc.large), len(enc.elems), time.time() - t0, len(tasks)),
          flush=True)
    out = open(outfile, "a")
    for tid, g2, g3 in tasks:
        ts = time.time(); asm = enc.task_assumptions(g2, g3); res = None; budget = 0
        while True:
            s.conf_budget(chunk); budget += chunk
            res = s.solve_limited(assumptions=asm)
            if res is not None:
                break
            if tlimit and time.time() - ts > tlimit:
                break
        dt = time.time() - ts
        verdict = {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[res]
        line = "task %d %s %s %s time %.2f conflicts_le %d" % (
            tid, ",".join(map(str, g2)), ",".join(map(str, g3)), verdict, dt, budget)
        if res:
            val = enc.witness(s.get_model())
            assert val[2] == g2 and val[3] == g3
            fn = os.path.join(witdir, "wit_%d_%d%d%d%d%d_task_%d.txt" % (n, p, ea, q, eb, r, tid))
            write_wit(fn, n, p, ea, q, eb, r, val)
            line += " wit " + fn
        out.write(line + "\n"); out.flush()
        print(line, flush=True)


if __name__ == "__main__":
    main()
