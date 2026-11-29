#!/usr/bin/env python3
"""psisolve.py M n PATJSON CLS [--time T] [--workers W] [--tasks LIST] [--outdir DIR] [--nosym]

Fixed-pattern instance of Sigma_H (see README.md section 2).  M = H factors + r (e.g. 3,3,25,13),
PATJSON from zpat.py (computed for H and b = |H|/(n/r)... here b = 15), CLS = class index.

Unknowns: psi(l) in G for primes l <= n, extended additively to [n], psi(1) = 0.
Constraints (W = X minus Z_cls, Z_cls the maximal zero pattern of the class):
  (F0) every Z_r-fibre A_k = { psi_H(a) : psi_r(a) = k } has exactly n/r elements (as a multiset);
  (F1) for every kernel class kt in W and every fibre k: sum_{a in A_k} chi_kt(psi_H(a)) = 0,
       encoded exactly as linear equations over the Q-basis of Q(zeta_d) (common.basis_coef);
  (inj, redundant) psi is injective on [n]  (implied by F0+F1, see README).
By README Lemma 2, (F0)+(F1) <=> psi([n]) + (B_cls x 0) = G for the class witness B_cls, and the
instance is SAT iff some B' with Z(B') contained in Z_cls tiles with some psi.
Symmetry: psi_r(2) in {0,1} (Aut(Z_r) acts transitively on nonzero values) and psi_H(2) runs over
orbit representatives of Stab(Z_cls) <= Aut(H) (tasks).  Each task writes outdir/task_<i>.txt.
"""
import sys, os, json, time, itertools
from ortools.sat.python import cp_model
from common import Group, primes_upto, spf


def arg(name, default):
    return type(default)(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def factor(a):
    f = {}
    while a > 1:
        p = spf(a); f[p] = f.get(p, 0) + 1; a //= p
    return f


def stab_auts(g, Z):
    """automorphisms of H (as functions on H tuples) whose action on X fixes Z setwise."""
    comp_auts = [c.auts() for c in g.comps]
    Zs = set(g.X[i] for i in Z)
    res = []
    for combo in itertools.product(*comp_auts):
        # kernel permutation of each component
        kp = []
        for p, c in enumerate(g.comps):
            kp.append([c.keridx[frozenset(c.apply(combo[p], x) for x in k[2])] for k in c.kers])
        img = set(tuple(kp[p][kt[p]] for p in range(len(kt))) for kt in Zs)
        if img == Zs:
            def f(h, combo=combo):
                parts = g.split(h); out = []
                for p, c in enumerate(g.comps): out.extend(c.apply(combo[p], parts[p]))
                return tuple(out)
            res.append(f)
    return res


def tasks_for(g, Z, r, nosym):
    if nosym:
        return [(None, None)]
    St = stab_auts(g, Z)
    seen = set(); reps = []
    for h in g.Hel:
        if h in seen: continue
        orb = set(f(h) for f in St); seen |= orb; reps.append(h)
    return [(h, k) for k in (0, 1) for h in reps]


def build(g, n, Z, fix2):
    M = g.M; r = g.r; nc = len(M)
    m = cp_model.CpModel()
    P = primes_upto(n)
    W = [g.X[i] for i in range(len(g.X)) if i not in set(Z)]
    x = {}
    for l in P:
        for c in range(nc): x[l, c] = m.NewIntVar(0, M[c] - 1, "x%d_%d" % (l, c))
    if fix2 is not None and fix2[0] is not None:
        h2, k2 = fix2
        for c in range(nc - 1): m.Add(x[2, c] == h2[c])
        m.Add(x[2, nc - 1] == k2)
    elif fix2 is not None:
        m.Add(x[2, nc - 1] <= 1)
    # coordinates of psi(a) for all a (y[1] = 0)
    y = {(1, c): 0 for c in range(nc)}
    for a in range(2, n + 1):
        l = spf(a)
        for c in range(nc):
            if l == a: y[a, c] = x[a, c]; continue
            s = m.NewIntVar(0, 2 * M[c] - 2, "")
            m.Add(s == (y[a // l, c] if not isinstance(y[a // l, c], int) else y[a // l, c]) + x[l, c])
            v = m.NewIntVar(0, M[c] - 1, "y%d_%d" % (a, c))
            m.AddModuloEquality(v, s, M[c]); y[a, c] = v
    # injectivity (redundant): mixed-radix index
    gid = []
    for a in range(1, n + 1):
        e = 0; mult = 1
        for c in reversed(range(nc)):
            e = e + mult * y[a, c]; mult *= M[c]
        gid.append(e)
    gv = []
    for a, e in enumerate(gid):
        if isinstance(e, int): gv.append(m.NewConstant(e)); continue
        v = m.NewIntVar(0, g.nH * r - 1, "g%d" % (a + 1)); m.Add(v == e); gv.append(v)
    m.AddAllDifferent(gv)
    per = n // r
    # fibre one-hot + sizes (F0)
    fib = {}
    for a in range(1, n + 1):
        ys = y[a, nc - 1]
        if isinstance(ys, int):
            for k in range(r): fib[a, k] = 1 if k == ys else 0
            continue
        bs = [m.NewBoolVar("") for k in range(r)]
        m.AddMapDomain(ys, bs, 0)
        for k in range(r): fib[a, k] = bs[k]
    for k in range(r): m.Add(sum(fib[a, k] for a in range(1, n + 1)) == per)
    # (F1)
    hc = list(range(nc - 1))
    for kt in W:
        ds = g.kdims(kt); coef = g.basis_coef(kt)
        # value of the p-component character at psi(a): linear in coords mod d_p
        vecs = []
        for p, (a0, b0) in enumerate(g.comp_slices):
            d, vec, _ = g.comps[p].kers[kt[p]]
            vecs.append((d, a0, vec))
        jvars = {}
        for a in range(1, n + 1):
            js = []
            for (d, a0, vec) in vecs:
                if d == 1: js.append(0); continue
                lin = sum(vec[t] * y[a, a0 + t] for t in range(len(vec)) if not isinstance(y[a, a0 + t], int) and vec[t])
                if isinstance(lin, int) or a == 1: js.append(0); continue
                ub = sum(vec[t] * (M[a0 + t] - 1) for t in range(len(vec)))
                s = m.NewIntVar(0, ub, ""); m.Add(s == lin)
                v = m.NewIntVar(0, d - 1, ""); m.AddModuloEquality(v, s, d); js.append(v)
            jvars[a] = js
        # combined index z = k*D + mixed(j)
        dl = [d for (d, _, _) in vecs]; D = 1
        for d in dl: D *= d
        vals = list(itertools.product(*[range(d) for d in dl]))
        cvec = [coef(js) for js in vals]
        nb = len(cvec[0])
        cnt = {}  # cnt[k][vi] = list of bools
        for a in range(1, n + 1):
            js = jvars[a]
            if all(isinstance(j, int) for j in js) and isinstance(y[a, nc - 1], int):
                vi = 0; k = y[a, nc - 1]
                cnt.setdefault((k, vi), []).append(1); continue
            e = 0; mult = 1
            for j, d in reversed(list(zip(js, dl))):
                e = e + mult * j; mult *= d
            e = e + D * y[a, nc - 1]
            zv = m.NewIntVar(0, D * r - 1, ""); m.Add(zv == e)
            bs = [m.NewBoolVar("") for _ in range(D * r)]
            m.AddMapDomain(zv, bs, 0)
            for t in range(D * r):
                cnt.setdefault((t // D, t % D), []).append(bs[t])
        for k in range(r):
            for t in range(nb):
                terms = []
                for vi in range(D):
                    cf = cvec[vi][t]
                    if cf:
                        for b in cnt.get((k, vi), []): terms.append(cf * b)
                if terms: m.Add(sum(terms) == 0)
    return m, x, P


def main():
    M = tuple(int(t) for t in sys.argv[1].split(',')); n = int(sys.argv[2])
    pat = json.load(open(sys.argv[3])); cls = int(sys.argv[4])
    T = arg('--time', 600.0); workers = arg('--workers', 1)
    outdir = arg('--outdir', 'out'); os.makedirs(outdir, exist_ok=True)
    nosym = '--nosym' in sys.argv
    g = Group(M)
    assert tuple(pat['M'][:-1]) == g.HM
    Z = pat['classes'][cls]['Z']; Bw = [tuple(h) for h in pat['classes'][cls]['B']]
    tasks = tasks_for(g, Z, g.r, nosym)
    only = None
    if '--tasks' in sys.argv:
        only = set(int(t) for t in sys.argv[sys.argv.index('--tasks') + 1].split(','))
    print("M=%s n=%d cls=%d |Z|=%d |W|=%d tasks=%d" % (M, n, cls, len(Z), len(g.X) - len(Z), len(tasks)), flush=True)
    summary = {}
    for ti, fx in enumerate(tasks):
        if only is not None and ti not in only: continue
        fn = os.path.join(outdir, "task_%d.txt" % ti)
        if os.path.exists(fn):
            st = open(fn).read().split()[0]; summary[st] = summary.get(st, 0) + 1; continue
        t0 = time.time()
        mdl, x, P = build(g, n, Z, fx if not nosym else (None, None))
        s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = T
        res = s.Solve(mdl); st = s.StatusName(res); dt = time.time() - t0
        st = {'OPTIMAL': 'SAT', 'FEASIBLE': 'SAT', 'INFEASIBLE': 'UNSAT'}.get(st, 'UNKNOWN')
        summary[st] = summary.get(st, 0) + 1
        print("task %d fix2=%s -> %s %.1fs" % (ti, fx, st, dt), flush=True)
        if st == 'UNKNOWN':
            open(fn[:-4] + '.unk', 'w').write("UNKNOWN %.1f\n" % dt); continue
        with open(fn, 'w') as f:
            f.write("%s %.1f fix2=%s\n" % (st, dt, fx))
        if st == 'SAT':
            wf = os.path.join(outdir, "wit_task_%d.txt" % ti)
            with open(wf, 'w') as f:
                f.write("n=%d G=%s\n" % (n, ",".join(map(str, M))))
                f.write(" ".join("%d=%s" % (l, ",".join(str(s.Value(x[l, c])) for c in range(len(M)))) for l in P) + "\n")
                f.write("B=" + ";".join(",".join(map(str, h)) for h in Bw) + "\n")
            print("witness ->", wf, flush=True)
            if '--first' in sys.argv: break
    print("SUMMARY", summary, flush=True)


if __name__ == '__main__':
    main()
