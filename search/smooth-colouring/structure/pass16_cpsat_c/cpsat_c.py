"""cpsat_c.py -- CP-SAT model for the family (c_{x,y}) (pass13_mixed.md §2), pass 16.

Second, independent program for the exact (c_{x,y}) search (the first is pass14_c22/c22.rs; this
file was written from the definition only, see README.md for the derivations used).

(c_{x,y}) at n = p*q*r: values psi(l) in G = Z_{p^x} x Z_{q^y} x Z_r for every prime l <= n,
extended additively to T = {1..n} via factorisation, with
  (C1) psi injective on T,
  (C2) every Z_r-fibre {psi(a) : psi_r(a) = k} is a coset (u_k + P) x {k}, P = p^{x-1}Z x q^{y-1}Z.

Model (README §2 proves equivalence):
  per a in S (S = T, or T minus the large primes l > n/2 in --reduced mode) and per coordinate
  j in {p, q, r}: an integer v_j(a) in [0, M_j) and, for composite a = l*a', v_j(a) = v_j(a') +
  v_j(l) - M_j*t, t in {0,1}.  Label lab_j(a) = v_j(a) mod L_j (L_p = p^{x-1}, L_q = q^{y-1}),
  written v_j = lab_j + L_j*hi_j.  Label code lab(a) = lab_p*L_q + lab_q.
  Fibre booleans B[a][k] (exactly one, sum k*B[a][k] = v_r(a)); fibre labels F_k; B[a][k] =>
  lab(a) = F_k.  Injectivity: AllDifferent of codes (v_p*M_q + v_q)*r + v_r.  Fibre sizes:
  sum_a B[a][k] = pq (full) or <= pq (reduced; redundant there, kept as a cut).

Modes:
  find   (default): one solution or INFEASIBLE.  --split2 runs one solve per Aut(G)-orbit
          representative of psi(2) (README §4); --split23 one per orbit rep of (psi(2), psi(3)).
  --count: enumerate all solutions (full mode only, 1 worker, no symmetry), print the count.
  --genuine T|S: require a in T (resp. a in S) with lab_p(a) != 0 and a in T (S) with lab_q(a) != 0
          (only for components with x >= 2, y >= 2).
Usage: python cpsat_c.py n p x q y r [--reduced] [--count] [--genuine T|S] [--split2|--split23 [--fix2 a,b,c]]
          [--workers W] [--time S] [--wit FILE] [--log FILE] [--skip-done LOG]
"""
import sys, time, argparse
from ortools.sat.python import cp_model


def primes_upto(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(n + 1) if s[i]]


def spf(a):
    d = 2
    while d * d <= a:
        if a % d == 0:
            return d
        d += 1
    return a


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def orbit_reps_single(m):
    """orbit reps of Z_m under U(m), m a prime power or prime: v ~ gcd(v, m)."""
    return sorted({gcd(v, m) % m for v in range(m)})


def orbit_reps_pairs(m):
    """orbit reps of Z_m x Z_m under the diagonal action of U(m) (brute force, lex-min rep)."""
    units = [u for u in range(1, m + 1) if gcd(u, m) == 1] if m > 1 else [0]
    seen, reps = set(), []
    for a in range(m):
        for b in range(m):
            if (a, b) in seen:
                continue
            orb = {((u * a) % m, (u * b) % m) for u in units} if m > 1 else {(0, 0)}
            seen |= orb
            reps.append(min(orb))
    return reps


class Model:
    def __init__(self, n, p, x, q, y, r, reduced, genuine, fix=None, strong=False, table=False):
        self.n, self.p, self.x, self.q, self.y, self.r = n, p, x, q, y, r
        self.M = [p ** x, q ** y, r]
        self.L = [p ** (x - 1), q ** (y - 1), 1]
        self.primes = primes_upto(n)
        self.large = [l for l in self.primes if 2 * l > n] if reduced else []
        self.S = [a for a in range(1, n + 1) if a not in set(self.large)]
        self.reduced = reduced
        m = cp_model.CpModel()
        self.m = m
        v = {}
        lab = {}
        self.hi = {}
        for a in self.S:
            for j in range(3):
                if a == 1:
                    v[a, j] = m.NewConstant(0)
                elif spf(a) == a:
                    v[a, j] = m.NewIntVar(0, self.M[j] - 1, f"v{a}_{j}")
                else:
                    l = spf(a)
                    b = a // l
                    v[a, j] = m.NewIntVar(0, self.M[j] - 1, f"v{a}_{j}")
                    if self.M[j] > 1:
                        if table:   # v(a) = v(b) + v(l) mod M as an explicit table
                            Mj = self.M[j]
                            m.AddAllowedAssignments([v[b, j], v[l, j], v[a, j]],
                                                    [(u, w, (u + w) % Mj) for u in range(Mj) for w in range(Mj)])
                        else:
                            t = m.NewBoolVar(f"t{a}_{j}")
                            m.Add(v[a, j] == v[b, j] + v[l, j] - self.M[j] * t)
                    else:
                        m.Add(v[a, j] == 0)
            for j in range(2):
                if self.L[j] == 1:
                    lab[a, j] = m.NewConstant(0)
                else:
                    lab[a, j] = m.NewIntVar(0, self.L[j] - 1, f"lab{a}_{j}")
                    hi = m.NewIntVar(0, self.M[j] // self.L[j] - 1, f"hi{a}_{j}")
                    m.Add(v[a, j] == lab[a, j] + self.L[j] * hi)
                    self.hi[a, j] = hi
        self.v, self.lab = v, lab
        NL = self.L[0] * self.L[1]
        F = [m.NewIntVar(0, NL - 1, f"F{k}") for k in range(r)]
        Bk = {}
        for a in self.S:
            code_lab = lab[a, 0] * self.L[1] + lab[a, 1]
            bs = [m.NewBoolVar(f"B{a}_{k}") for k in range(r)]
            m.AddExactlyOne(bs)
            m.Add(sum(k * bs[k] for k in range(r)) == v[a, 2])
            for k in range(r):
                Bk[a, k] = bs[k]
                m.Add(code_lab == F[k]).OnlyEnforceIf(bs[k])
        for k in range(r):
            s = sum(Bk[a, k] for a in self.S)
            if reduced:
                m.Add(s <= p * q)
            else:
                m.Add(s == p * q)
        codes = [(v[a, 0] * self.M[1] + v[a, 1]) * r + v[a, 2] for a in self.S]
        m.AddAllDifferent(codes)
        if strong:
            # redundant (README §2): given the label constraint, injectivity <=> w injective, where
            # w(a) = (v_r(a), hi_p(a), hi_q(a)) in a set of size r*p*q = n.
            for a in self.S:
                m.AddElement(v[a, 2], F, lab[a, 0] * self.L[1] + lab[a, 1])
            hp, hq = self.M[0] // self.L[0], self.M[1] // self.L[1]
            hv = lambda a, j: self.hi.get((a, j), v[a, j] if self.L[j] == 1 else None)
            w = [(v[a, 2] * hp + hv(a, 0)) * hq + hv(a, 1) for a in self.S]
            m.AddAllDifferent(w)
        if genuine:
            small = [a for a in range(1, n + 1) if not (spf(a) == a and 2 * a > n)]
            dom = small if genuine == "S" else list(range(1, n + 1))
            assert genuine == "S" or not reduced, "--genuine T needs full mode"
            for j in range(2):
                if self.L[j] > 1:
                    nz = []
                    for a in dom:
                        bb = m.NewBoolVar(f"nz{a}_{j}")
                        m.Add(lab[a, j] != 0).OnlyEnforceIf(bb)
                        nz.append(bb)
                    m.AddBoolOr(nz)
        if fix:
            for l, val in fix.items():
                for j in range(3):
                    m.Add(v[l, j] == val[j])
        self.F = F

    def psi_of(self, solver):
        return {l: tuple(solver.Value(self.v[l, j]) for j in range(3)) for l in self.primes if l not in self.large}


def complete(psi, n, p, x, q, y, r, large):
    """README §3: complete a reduced solution by placing the large primes in free coset slots."""
    M = [p ** x, q ** y, r]
    L = [p ** (x - 1), q ** (y - 1)]

    def ev(a):
        s = [0, 0, 0]
        d, b = 2, a
        while b > 1:
            while b % d == 0:
                for j in range(3):
                    s[j] += psi[d][j]
                b //= d
            d += 1
        return tuple(s[j] % M[j] for j in range(3))
    used = {ev(a) for a in range(1, n + 1) if a not in set(large)}
    flab = {}
    for g in used:
        flab[g[2]] = (g[0] % L[0], g[1] % L[1])
    free = []
    for k in range(r):
        u = flab.get(k, (0, 0))
        for i in range(p):
            for jj in range(q):
                g = ((u[0] + i * L[0]) % M[0], (u[1] + jj * L[1]) % M[1], k)
                if g not in used:
                    free.append(g)
    assert len(free) == len(large)
    out = dict(psi)
    for l, g in zip(large, free):
        out[l] = g
    return out


def write_wit(fn, psi, n, p, x, q, y, r):
    with open(fn, "w") as f:
        f.write(f"{n} {p} {x} {q} {y} {r} 1\n")
        f.write(" ".join(f"{l}={a},{b},{c}" for l, (a, b, c) in sorted(psi.items())) + "\n")


class Counter(cp_model.CpSolverSolutionCallback):
    def __init__(self, mod):
        super().__init__()
        self.mod, self.seen, self.raw = mod, set(), 0

    def on_solution_callback(self):
        self.raw += 1
        self.seen.add(tuple(self.Value(self.mod.v[l, j]) for l in self.mod.primes if l not in self.mod.large
                            for j in range(3)) + tuple(self.Value(f) for f in self.mod.F))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nums", type=int, nargs=6)
    ap.add_argument("--reduced", action="store_true")
    ap.add_argument("--nolp", action="store_true", help="linearization_level = 0")
    ap.add_argument("--table", action="store_true", help="modular addition as table constraints")
    ap.add_argument("--strong", action="store_true", help="add the redundant constraints of README §2")
    ap.add_argument("--count", action="store_true")
    ap.add_argument("--genuine", choices=["T", "S"])
    ap.add_argument("--split2", action="store_true")
    ap.add_argument("--split23", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--time", type=float, default=0)
    ap.add_argument("--fix2", help="with --split23: only splits with this psi(2) rep, e.g. 3,5,0")
    ap.add_argument("--wit")
    ap.add_argument("--log")
    ap.add_argument("--skip-done")
    A = ap.parse_args()
    n, p, x, q, y, r = A.nums
    assert n == p * q * r and x >= 1 and y >= 1
    logf = open(A.log, "a") if A.log else None

    def out(s):
        print(s, flush=True)
        if logf:
            logf.write(s + "\n")
            logf.flush()
    out(f"# cpsat_c n={n} p={p} x={x} q={q} y={y} r={r} reduced={A.reduced} genuine={A.genuine} "
        f"strong={A.strong} table={A.table} count={A.count} split2={A.split2} split23={A.split23} workers={A.workers}")
    if A.count:
        # full mode: count distinct psi.  reduced mode (README §3): every auxiliary variable is
        # determined by psi except the labels F_k of fibres left empty by S, which are free in
        # [0, L); a reduced solution (psi|S, F) has exactly f! completions (large primes into the
        # f free slots), and distinct (psi|S, F, bijection) give distinct psi.  So
        # #psi = (#raw CP-SAT solutions) * f!.
        mod = Model(n, p, x, q, y, r, A.reduced, A.genuine, strong=A.strong, table=A.table)
        s = cp_model.CpSolver()
        s.parameters.enumerate_all_solutions = True
        s.parameters.num_workers = 1
        s.parameters.linearization_level = 0   # no LP: ~20x faster enumeration here
        cb = Counter(mod)
        t0 = time.time()
        st = s.Solve(mod.m, cb)
        import math
        if A.reduced:
            out(f"COUNT {cb.raw * math.factorial(len(mod.large))} raw={cb.raw} f={len(mod.large)} "
                f"status={s.StatusName(st)} time={time.time() - t0:.1f}s")
        else:
            assert cb.raw == len(cb.seen)
            out(f"COUNT {len(cb.seen)} status={s.StatusName(st)} time={time.time() - t0:.1f}s")
        return
    M = [p ** x, q ** y, r]
    if A.split2:
        splits = [{2: (a, b, c)} for a in orbit_reps_single(M[0]) for b in orbit_reps_single(M[1])
                  for c in orbit_reps_single(M[2])]
    elif A.split23:
        P = [orbit_reps_pairs(M[j]) for j in range(3)]
        splits = [{2: (a[0], b[0], c[0]), 3: (a[1], b[1], c[1])} for a in P[0] for b in P[1] for c in P[2]]
        if A.fix2:
            f2 = tuple(map(int, A.fix2.split(",")))
            splits = [s for s in splits if s[2] == f2]
    else:
        splits = [None]
    done = set()
    if A.skip_done:
        for line in open(A.skip_done):
            if line.startswith("SPLIT ") and " INFEASIBLE " in line:
                done.add(line.split()[1])
    out(f"# splits={len(splits)} already_done={len(done)}")
    tot0 = time.time()
    nfeas = ninf = nunk = 0
    for i, fx in enumerate(splits):
        sid = f"{i}"
        if sid in done:
            ninf += 1
            continue
        mod = Model(n, p, x, q, y, r, A.reduced, A.genuine, fx, strong=A.strong, table=A.table)
        s = cp_model.CpSolver()
        s.parameters.num_workers = A.workers
        if A.nolp:
            s.parameters.linearization_level = 0
        if A.time:
            s.parameters.max_time_in_seconds = A.time
        t0 = time.time()
        st = s.Solve(mod.m)
        name = s.StatusName(st)
        out(f"SPLIT {sid} fix={fx} {name} time={time.time() - t0:.1f}s conflicts={s.NumConflicts()} "
            f"branches={s.NumBranches()}")
        if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
            nfeas += 1
            psi = mod.psi_of(s)
            if A.reduced:
                psi = complete(psi, n, p, x, q, y, r, mod.large)
            out("WITNESS " + " ".join(f"{l}={a},{b},{c}" for l, (a, b, c) in sorted(psi.items())))
            if A.wit:
                write_wit(A.wit, psi, n, p, x, q, y, r)
            break
        elif st == cp_model.INFEASIBLE:
            ninf += 1
        else:
            nunk += 1
    verdict = "FOUND" if nfeas else ("NONE" if nunk == 0 else "UNKNOWN")
    out(f"{verdict} splits_infeasible={ninf}/{len(splits)} unknown={nunk} total_time={time.time() - tot0:.1f}s")


if __name__ == "__main__":
    main()
