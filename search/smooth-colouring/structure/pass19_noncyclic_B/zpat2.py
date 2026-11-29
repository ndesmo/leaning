#!/usr/bin/env python3
"""zpat2.py [--tilecut] M b [--out FILE] [--workers W] -- maximal zero patterns of b-subsets of H (faster variant
of zpat.py, same output format).

Z(B) = { kernel tuples kt in X : B^(chi_kt) = 0 } (exact, over the Q-basis of Q(zeta_d)).  The family
of realizable patterns {Z : Z subset of Z(B) for some b-set B with 0 in B} is closed under subsets and
under Aut(H).  Loop: (1) feasibility query for a realizable Z NOT contained in any Aut-image of an
already found class; (2) extend greedily: for each kt not in Z, query Z+{kt} forced; keep if feasible.
The result of (2) is inclusion-maximal (a class kt rejected at some stage stays infeasible later, as
the forced set only grows).  Loop ends when (1) is INFEASIBLE, so every realizable pattern is inside an
Aut-image of a found class.  With --tilecut the query in (1) also demands a tiling partner A (|A| = |H|/b, A^ or B^ zero at every
nontrivial character class, which is equivalent to A + B = H): then the loop end certifies that the
zero set of every b-set that TILES H lies inside an Aut-image of a found class.  Any UNKNOWN (time limit) aborts with an error (no silent gaps).
"""
import sys, json, time
from ortools.sat.python import cp_model
from common import Group
from zpat import build


def feas(g, size, forced, cuts, workers, partner=False):
    m, b, z = build(g, size, fixZ=forced)
    if partner:  # tiling partner A, |A| = |H|/size: for every kt, B or A vanishes (A + B = H)
        a = [m.NewBoolVar("a%d" % i) for i in range(g.nH)]
        m.Add(sum(a) == g.nH // size); m.Add(a[g.Hel.index(tuple([0] * len(g.HM)))] == 1)
        for xi, kt in enumerate(g.X):
            yv = m.NewBoolVar("y%d" % xi)
            coef = g.basis_coef(kt); cs = [coef(g.hval(kt, h)) for h in g.Hel]
            for t in range(len(cs[0])):
                m.Add(sum(cs[i][t] * a[i] for i in range(g.nH) if cs[i][t]) == 0).OnlyEnforceIf(yv)
            m.AddBoolOr([z[xi], yv])
    for im in cuts:
        m.AddBoolOr([z[i] for i in range(len(g.X)) if i not in im])
    s = cp_model.CpSolver(); s.parameters.num_workers = workers
    r = s.Solve(m)
    if r == cp_model.INFEASIBLE: return None
    assert r in (cp_model.OPTIMAL, cp_model.FEASIBLE), s.StatusName(r)
    return [g.Hel[i] for i in range(g.nH) if s.Value(b[i])]


def main():
    M = tuple(int(x) for x in sys.argv[1].split(',')); size = int(sys.argv[2])
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None
    workers = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 1
    nopartner = '--nopartner' in sys.argv
    g = Group(M); perms = g.X_perms()
    print("M=%s |X|=%d |Aut perms on X|=%d b=%d" % (M, len(g.X), len(perms), size), flush=True)
    cuts = []; found = []; t0 = time.time(); nq = 0
    while True:
        B = feas(g, size, None, cuts, workers, partner='--tilecut' in sys.argv); nq += 1
        if B is None: break
        Z = set(i for i, kt in enumerate(g.X) if g.vanishes(B, kt))
        for i in range(len(g.X)):
            if i in Z: continue
            B2 = feas(g, size, sorted(Z | {i}), [], workers); nq += 1
            if B2 is not None:
                B = B2; Z = set(j for j, kt in enumerate(g.X) if g.vanishes(B, kt))
        Z = sorted(Z)
        imgs = set(tuple(sorted(p[i] for i in Z)) for p in perms)
        cuts.extend(imgs)
        found.append({'Z': Z, 'B': B, 'orbit': len(imgs)})
        print("class %d |Z|=%d orbit=%d Z=%s (%.1fs, %d queries)" % (len(found) - 1, len(Z), len(imgs), [g.X[i] for i in Z], time.time() - t0, nq), flush=True)
        if out: json.dump({'M': M, 'b': size, 'X': g.X, 'classes': found, 'complete': False}, open(out, 'w'))
    other = g.nH // size
    for c in found:
        if nopartner: break
        W = [i for i in range(len(g.X)) if i not in c['Z']]
        m2, b2, z2 = build(g, other, fixZ=W)
        s2 = cp_model.CpSolver(); s2.parameters.num_workers = workers; s2.parameters.max_time_in_seconds = 60
        r2 = s2.Solve(m2); c['partner'] = s2.StatusName(r2)
        if r2 in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            A = [g.Hel[i] for i in range(g.nH) if s2.Value(b2[i])]
            sums = set(tuple((a[j] + bb[j]) % g.HM[j] for j in range(len(g.HM))) for a in A for bb in c['B'])
            c['A'] = A; c['tiles'] = (len(sums) == g.nH)
        print("class |Z|=%d partner %s tiles=%s" % (len(c['Z']), c['partner'], c.get('tiles')), flush=True)
    if out:
        json.dump({'M': M, 'b': size, 'X': g.X, 'classes': found, 'complete': True}, open(out, 'w'))
    print("DONE classes=%d (%.1fs, %d queries)" % (len(found), time.time() - t0, nq))


if __name__ == '__main__':
    main()
