#!/usr/bin/env python3
r"""zpat.py M b [--out FILE] [--workers 4] -- enumerate the maximal zero patterns of b-subsets of H.

Z(B) = { kernel tuples kt in X : B^(chi_kt) = 0 }.  A pattern Z is *realizable* if Z is contained
in Z(B) for some B subset of H with |B| = b.  We list the inclusion-maximal realizable patterns up to
the action of Aut(H) on X, each with a witness B (0 in B).  Method: CP-SAT, maximise |Z| subject to
"Z not contained in any Aut-image of an already found maximum"; an optimum is then maximal
(if Z were strictly inside a realizable Z', Z' would also satisfy the side constraints and be larger).
Loop until infeasible.  Also reports, per class, whether the complement W = X \ Z is realizable by an
(|H|/b)-set (necessary for a tiling partner of size |H|/b).
"""
import sys, json, time
from ortools.sat.python import cp_model
from common import Group


def build(g, size, fixZ=None):
    m = cp_model.CpModel()
    b = [m.NewBoolVar("b%d" % i) for i in range(g.nH)]
    m.Add(sum(b) == size)
    m.Add(b[g.Hel.index(tuple([0] * len(g.HM)))] == 1)
    z = [m.NewBoolVar("z%d" % i) for i in range(len(g.X))]
    for xi, kt in enumerate(g.X):
        coef = g.basis_coef(kt)
        cs = [coef(g.hval(kt, h)) for h in g.Hel]
        for t in range(len(cs[0])):
            m.Add(sum(cs[i][t] * b[i] for i in range(g.nH) if cs[i][t]) == 0).OnlyEnforceIf(z[xi])
    if fixZ is not None:
        for xi in fixZ: m.Add(z[xi] == 1)
    return m, b, z


def solve(m, workers, tl=None):
    s = cp_model.CpSolver(); s.parameters.num_workers = workers
    if tl: s.parameters.max_time_in_seconds = tl
    r = s.Solve(m); return s, r


def main():
    M = tuple(int(x) for x in sys.argv[1].split(',')); size = int(sys.argv[2])
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None
    workers = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 4
    g = Group(M); perms = g.X_perms()
    print("M=%s |X|=%d |Aut perms on X|=%d b=%d" % (M, len(g.X), len(perms), size), flush=True)
    m, b, z = build(g, size)
    m.Maximize(sum(z))
    found = []; t0 = time.time()
    while True:
        s, r = solve(m, workers)
        if r not in (cp_model.OPTIMAL,):
            print("loop end status", s.StatusName(r), flush=True); break
        Z = sorted(i for i in range(len(g.X)) if s.Value(z[i]))
        B = [g.Hel[i] for i in range(g.nH) if s.Value(b[i])]
        # recompute exact zero set of B (may be larger than Z only if not optimal - sanity)
        ZB = sorted(i for i, kt in enumerate(g.X) if g.vanishes(B, kt))
        assert set(Z) <= set(ZB)
        Z = ZB
        imgs = set(tuple(sorted(p[i] for i in Z)) for p in perms)
        for im in imgs:
            m.AddBoolOr([z[i] for i in range(len(g.X)) if i not in im])
        found.append({'Z': Z, 'B': B, 'orbit': len(imgs)})
        print("class %d |Z|=%d orbit=%d Z=%s (%.1fs)" % (len(found) - 1, len(Z), len(imgs), [g.X[i] for i in Z], time.time() - t0), flush=True)
    # partner test: W = X \ Z realizable by a (|H|/size)-set ?
    other = g.nH // size
    for c in found:
        W = [i for i in range(len(g.X)) if i not in c['Z']]
        m2, b2, z2 = build(g, other, fixZ=W)
        s2, r2 = solve(m2, workers, 120)
        c['partner'] = s2.StatusName(r2)
        if r2 in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            A = [g.Hel[i] for i in range(g.nH) if s2.Value(b2[i])]
            # exact tiling check of A + B = H
            sums = set(tuple((a[j] + bb[j]) % g.HM[j] for j in range(len(g.HM))) for a in A for bb in c['B'])
            c['A'] = A; c['tiles'] = (len(sums) == g.nH)
        print("class |Z|=%d partner %s %s" % (len(c['Z']), c['partner'], c.get('tiles')), flush=True)
    if out:
        json.dump({'M': M, 'b': size, 'X': g.X, 'classes': found}, open(out, 'w'))
    print("DONE classes=%d (%.1fs)" % (len(found), time.time() - t0))


if __name__ == '__main__':
    main()
